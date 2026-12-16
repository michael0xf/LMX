# Устройства, контексты и поверхности — 1

Устройства, контексты и поверхности — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `image.gpu`.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L54036) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2585) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`image.gpu\CreateGPUDevice`](../../docs/core_catalog/bindings/image.lm2#L43128)

  Создает context GPU.

  **Результат:** context GPU в случае успеха или NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_CreateGPUDevice`](../../docs/core_catalog/bindings/image.lm2#L43128):**

  ```lm2
  image.gpu\sdl\CreateGPUDevice(input_format_flags input_debug_mode input_name)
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

  Источник: [SDL_gpu.h:2230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2230) · [LMX adapter: image.lm2:43117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43117) · [SDL_gpu.h:2256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2256) · [LMX adapter: image.lm2:43117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43117)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_26204e4daf4a2afc).

  <a id="reading-method-capi_26204e4daf4a2afc"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\CreateGPUDeviceWithProperties`](../../docs/core_catalog/bindings/image.lm2#L10068)

  Создает context GPU.

  **Результат:** context GPU в случае успеха или NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_CreateGPUDeviceWithProperties`](../../docs/core_catalog/bindings/image.lm2#L10068):**

  ```lm2
  image.gpu\sdl\CreateGPUDeviceWithProperties(input_props)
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

  Источник: [SDL_gpu.h:2261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2261) · [LMX adapter: image.lm2:10061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10061) · [SDL_gpu.h:2373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2373) · [LMX adapter: image.lm2:10061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10061)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5faf67029ae8d9a9).

  <a id="reading-method-capi_5faf67029ae8d9a9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\CreateRenderer`](../../docs/core_catalog/bindings/image.lm2#L45661)

  Создайте context 2D-рендеринга для окна.

  **Результат:** действительный context рендеринга или NULL, если произошла ошибка; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_CreateRenderer`](../../docs/core_catalog/bindings/image.lm2#L45661):**

  ```lm2
  image.gpu\sdl\CreateRenderer(input_window input_name)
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

  Источник: [SDL_render.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-240) · [LMX adapter: image.lm2:45652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45652) · [SDL_render.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-273) · [LMX adapter: image.lm2:45652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45652)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9f59d28df6c71de3).

  <a id="reading-method-capi_9f59d28df6c71de3"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.gpu\CreateRendererWithProperties`](../../docs/core_catalog/bindings/image.lm2#L10079)

  Создайте context 2D-рендеринга для окна с указанными свойствами.

  **Результат:** действительный context рендеринга или NULL, если произошла ошибка; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_CreateRendererWithProperties`](../../docs/core_catalog/bindings/image.lm2#L10079):**

  ```lm2
  image.gpu\sdl\CreateRendererWithProperties(input_props)
  ```

  <a id="worked-capi_a20834f9274d360e"></a>
  **Пример на LMX · `SDL_CreateRendererWithProperties`**

  Сохраним адрес, возвращённый `CreateRendererWithProperties`, и проверим его перед обращением к данным.

  ```lm2
  address :@image.gpu\sdl\SDL_Renderer image.gpu\sdl\CreateRendererWithProperties(props)
  hasAddress :int (address != 0)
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

  Источник: [SDL_render.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-275) · [LMX adapter: image.lm2:10072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10072) · [SDL_render.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-337) · [LMX adapter: image.lm2:10072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10072)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a20834f9274d360e).

  <a id="reading-method-capi_a20834f9274d360e"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.gpu\CreateWindowAndRenderer`](../../docs/core_catalog/bindings/image.lm2#L43196)

  Создайте окно и средство рендеринга по умолчанию.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_CreateWindowAndRenderer`](../../docs/core_catalog/bindings/image.lm2#L43196):**

  ```lm2
  image.gpu\sdl\CreateWindowAndRenderer(input_title input_width input_height input_window_flags input_window input_renderer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateRenderer
  са: SDL_CreateWindow

  </details>

  **Реализация C:** [SDL_render.c:955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-955)

  Источник: [SDL_render.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-218) · [LMX adapter: image.lm2:43180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43180) · [SDL_render.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-238) · [LMX adapter: image.lm2:43180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43180)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a18861130f24a825).

  <a id="reading-method-capi_a18861130f24a825"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.gpu\DestroyGPUDevice`](../../docs/core_catalog/bindings/image.lm2#L46504)

  Уничтожает context GPU, ранее возвращенный SDL_CreateGPUDevice.

  **Форма вызова [`SDL_DestroyGPUDevice`](../../docs/core_catalog/bindings/image.lm2#L46504):**

  ```lm2
  image.gpu\sdl\DestroyGPUDevice(input_device)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateGPUDevice

  </details>

  **Реализация C:** [SDL_gpu.c:753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-753)

  Источник: [SDL_gpu.h:2426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2426) · [LMX adapter: image.lm2:46499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46499) · [SDL_gpu.h:2435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2435) · [LMX adapter: image.lm2:46499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46499)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9e655f4dfc3367e3).

  <a id="reading-method-capi_9e655f4dfc3367e3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\DestroyRenderer`](../../docs/core_catalog/bindings/image.lm2#L46661)

  Уничтожьте context рендеринга окна и освободите все связанные texture.

  **Форма вызова [`SDL_DestroyRenderer`](../../docs/core_catalog/bindings/image.lm2#L46661):**

  ```lm2
  image.gpu\sdl\DestroyRenderer(input_renderer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это следует вызывать перед уничтожением связанного окна.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateRenderer

  </details>

  **Реализация C:** [SDL_render.c:5704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-5704)

  Источник: [SDL_render.h:2640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2640) · [LMX adapter: image.lm2:46656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46656) · [SDL_render.h:2654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2654) · [LMX adapter: image.lm2:46656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46656)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c282c5e4470067c5).

  <a id="reading-method-capi_c282c5e4470067c5"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.gpu\Metal_CreateView`](../../docs/core_catalog/bindings/image.lm2#L46735)

  Создайте NSView/UIView на базе CAMetalLayer и прикрепите его к указанному окну.

  **Результат:** обрабатывать NSView или UIView.

  **Форма вызова [`SDL_Metal_CreateView`](../../docs/core_catalog/bindings/image.lm2#L46735):**

  ```lm2
  image.gpu\sdl\Metal_CreateView(input_window)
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

  Источник: [SDL_metal.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_metal.h&lang=ru#line-55) · [LMX adapter: image.lm2:46728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46728) · [SDL_metal.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_metal.h&lang=ru#line-75) · [LMX adapter: image.lm2:46728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46728)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1989e42c9a3e9c9c).

  <a id="reading-method-capi_1989e42c9a3e9c9c"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\Metal_DestroyView`](../../docs/core_catalog/bindings/image.lm2#L10032)

  Уничтожьте существующий object SDL_MetalView.

  **Форма вызова [`SDL_Metal_DestroyView`](../../docs/core_catalog/bindings/image.lm2#L10032):**

  ```lm2
  image.gpu\sdl\Metal_DestroyView(input_view)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Его следует вызывать до SDL_DestroyWindow, если SDL_Metal_CreateView был вызван после SDL_CreateWindow.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_Metal_CreateView

  </details>

  **Реализация C:** [SDL_video.c:6436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-6436)

  Источник: [SDL_metal.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_metal.h&lang=ru#line-77) · [LMX adapter: image.lm2:10027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10027) · [SDL_metal.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_metal.h&lang=ru#line-91) · [LMX adapter: image.lm2:10027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10027)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dff96527f562768d).

  <a id="reading-method-capi_dff96527f562768d"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\ReleaseWindowFromGPUDevice`](../../docs/core_catalog/bindings/image.lm2#L44052)

  Отменяет права окна, разрушая его structure цепочки обмена.

  **Форма вызова [`SDL_ReleaseWindowFromGPUDevice`](../../docs/core_catalog/bindings/image.lm2#L44052):**

  ```lm2
  image.gpu\sdl\ReleaseWindowFromGPUDevice(input_device input_window)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_ClaimWindowForGPUDevice

  </details>

  **Реализация C:** [SDL_gpu.c:3254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-3254)

  Источник: [SDL_gpu.h:4155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4155) · [LMX adapter: image.lm2:44045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44045) · [SDL_gpu.h:4165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4165) · [LMX adapter: image.lm2:44045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44045)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bf6f75dfeeb34f46).

  <a id="reading-method-capi_bf6f75dfeeb34f46"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\Vulkan_CreateSurface`](../../docs/core_catalog/bindings/image.lm2#L45647)

  Создайте поверхность рендеринга Vulkan для окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_Vulkan_CreateSurface`](../../docs/core_catalog/bindings/image.lm2#L45647):**

  ```lm2
  image.gpu\sdl\Vulkan_CreateSurface(input_window input_instance input_allocator input_surface)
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

  Источник: [SDL_vulkan.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_vulkan.h&lang=ru#line-202) · [LMX adapter: image.lm2:45633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45633) · [SDL_vulkan.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_vulkan.h&lang=ru#line-226) · [LMX adapter: image.lm2:45633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45633)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b96da2ef43159a23).

  <a id="reading-method-capi_b96da2ef43159a23"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\Vulkan_DestroySurface`](../../docs/core_catalog/bindings/image.lm2#L43175)

  Уничтожить поверхность рендеринга Vulkan окна.

  **Форма вызова [`SDL_Vulkan_DestroySurface`](../../docs/core_catalog/bindings/image.lm2#L43175):**

  ```lm2
  image.gpu\sdl\Vulkan_DestroySurface(input_instance input_surface input_allocator)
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

  Источник: [SDL_vulkan.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_vulkan.h&lang=ru#line-231) · [LMX adapter: image.lm2:43165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43165) · [SDL_vulkan.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_vulkan.h&lang=ru#line-254) · [LMX adapter: image.lm2:43165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43165)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_16b282c6567d0369).

  <a id="reading-method-capi_16b282c6567d0369"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\eglCreateContext`](../../docs/core_catalog/bindings/image.lm2#L10238)

  **Форма вызова [`eglCreateContext`](../../docs/core_catalog/bindings/image.lm2#L10238):**

  ```lm2
  image.gpu\sdl\eglCreateContext(input_dpy input_config input_share_context input_attrib_list)
  ```

  Источник: [SDL_egl.h:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-659) · [LMX adapter: image.lm2:10224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10224) · [eglCreateContext.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglCreateContext.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_38f1afe03ba3ee35).

  <a id="reading-method-capi_38f1afe03ba3ee35"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCreateDRMImageMESA`](../../docs/core_catalog/bindings/image.lm2#L11813)

  **Форма вызова [`eglCreateDRMImageMESA`](../../docs/core_catalog/bindings/image.lm2#L11813):**

  ```lm2
  image.gpu\sdl\eglCreateDRMImageMESA(input_dpy input_attrib_list)
  ```

  Источник: [SDL_egl.h:1945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1945) · [LMX adapter: image.lm2:11806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11806)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_edd6adb4012d2b5a).

  <a id="reading-method-capi_edd6adb4012d2b5a"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCreateFenceSyncNV`](../../docs/core_catalog/bindings/image.lm2#L11606)

  **Форма вызова [`eglCreateFenceSyncNV`](../../docs/core_catalog/bindings/image.lm2#L11606):**

  ```lm2
  image.gpu\sdl\eglCreateFenceSyncNV(input_dpy input_condition input_attrib_list)
  ```

  Источник: [SDL_egl.h:2277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2277) · [LMX adapter: image.lm2:11597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11597) · [egl.xml:1206](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1206)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9bb02722c026a8d2).

  <a id="reading-method-capi_9bb02722c026a8d2"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCreateImage`](../../docs/core_catalog/bindings/image.lm2#L10446)

  **Форма вызова [`eglCreateImage`](../../docs/core_catalog/bindings/image.lm2#L10446):**

  ```lm2
  image.gpu\sdl\eglCreateImage(input_dpy input_ctx input_target input_buffer input_attrib_list)
  ```

  Источник: [SDL_egl.h:855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-855) · [LMX adapter: image.lm2:10433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10433) · [egl.xml:1212](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1212)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c22d1c1827bd2c98).

  <a id="reading-method-capi_c22d1c1827bd2c98"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCreateImageKHR`](../../docs/core_catalog/bindings/image.lm2#L10464)

  **Форма вызова [`eglCreateImageKHR`](../../docs/core_catalog/bindings/image.lm2#L10464):**

  ```lm2
  image.gpu\sdl\eglCreateImageKHR(input_dpy input_ctx input_target input_buffer input_attrib_list)
  ```

  Источник: [SDL_egl.h:1062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1062) · [LMX adapter: image.lm2:10451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10451) · [egl.xml:1220](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1220)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a8bdced82d567450).

  <a id="reading-method-capi_a8bdced82d567450"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCreateNativeClientBufferANDROID`](../../docs/core_catalog/bindings/image.lm2#L46769)

  **Форма вызова [`eglCreateNativeClientBufferANDROID`](../../docs/core_catalog/bindings/image.lm2#L46769):**

  ```lm2
  image.gpu\sdl\eglCreateNativeClientBufferANDROID(input_attrib_list)
  ```

  Источник: [SDL_egl.h:1339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1339) · [LMX adapter: image.lm2:46764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46764)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_55db9b9fe25014fe).

  <a id="reading-method-capi_55db9b9fe25014fe"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCreatePbufferFromClientBuffer`](../../docs/core_catalog/bindings/image.lm2#L11548)

  **Форма вызова [`eglCreatePbufferFromClientBuffer`](../../docs/core_catalog/bindings/image.lm2#L11548):**

  ```lm2
  image.gpu\sdl\eglCreatePbufferFromClientBuffer(input_dpy input_buftype input_buffer input_config input_attrib_list)
  ```

  Источник: [SDL_egl.h:753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-753) · [LMX adapter: image.lm2:11532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11532) · [eglCreatePbufferFromClientBuffer.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglCreatePbufferFromClientBuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9171566abef70749).

  <a id="reading-method-capi_9171566abef70749"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCreatePbufferSurface`](../../docs/core_catalog/bindings/image.lm2#L10402)

  **Форма вызова [`eglCreatePbufferSurface`](../../docs/core_catalog/bindings/image.lm2#L10402):**

  ```lm2
  image.gpu\sdl\eglCreatePbufferSurface(input_dpy input_config input_attrib_list)
  ```

  Источник: [SDL_egl.h:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-660) · [LMX adapter: image.lm2:10391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10391) · [eglCreatePbufferSurface.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglCreatePbufferSurface.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_982c62c8700db0d4).

  <a id="reading-method-capi_982c62c8700db0d4"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCreatePixmapSurface`](../../docs/core_catalog/bindings/image.lm2#L10254)

  **Форма вызова [`eglCreatePixmapSurface`](../../docs/core_catalog/bindings/image.lm2#L10254):**

  ```lm2
  image.gpu\sdl\eglCreatePixmapSurface(input_dpy input_config input_pixmap input_attrib_list)
  ```

  Источник: [SDL_egl.h:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-661) · [LMX adapter: image.lm2:10243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10243) · [egl.xml:1246](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1246)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b5e8d23736f7b828).

  <a id="reading-method-capi_b5e8d23736f7b828"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCreatePixmapSurfaceHI`](../../docs/core_catalog/bindings/image.lm2#L10416)

  **Форма вызова [`eglCreatePixmapSurfaceHI`](../../docs/core_catalog/bindings/image.lm2#L10416):**

  ```lm2
  image.gpu\sdl\eglCreatePixmapSurfaceHI(input_dpy input_config input_pixmap)
  ```

  Источник: [SDL_egl.h:1906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1906) · [LMX adapter: image.lm2:10407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10407) · [egl.xml:1253](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1253)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_565790107e0894d2).

  <a id="reading-method-capi_565790107e0894d2"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCreatePlatformPixmapSurface`](../../docs/core_catalog/bindings/image.lm2#L10318)

  **Форма вызова [`eglCreatePlatformPixmapSurface`](../../docs/core_catalog/bindings/image.lm2#L10318):**

  ```lm2
  image.gpu\sdl\eglCreatePlatformPixmapSurface(input_dpy input_config input_native_pixmap input_attrib_list)
  ```

  Источник: [SDL_egl.h:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-859) · [LMX adapter: image.lm2:10307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10307) · [egl.xml:1259](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1259)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2bfd70533e5b6f87).

  <a id="reading-method-capi_2bfd70533e5b6f87"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCreatePlatformPixmapSurfaceEXT`](../../docs/core_catalog/bindings/image.lm2#L10351)

  **Форма вызова [`eglCreatePlatformPixmapSurfaceEXT`](../../docs/core_catalog/bindings/image.lm2#L10351):**

  ```lm2
  image.gpu\sdl\eglCreatePlatformPixmapSurfaceEXT(input_dpy input_config input_native_pixmap input_attrib_list)
  ```

  Источник: [SDL_egl.h:1756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1756) · [LMX adapter: image.lm2:10340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10340) · [egl.xml:1266](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1266)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7d8843da2e358674).

  <a id="reading-method-capi_7d8843da2e358674"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCreatePlatformWindowSurface`](../../docs/core_catalog/bindings/image.lm2#L10335)

  **Форма вызова [`eglCreatePlatformWindowSurface`](../../docs/core_catalog/bindings/image.lm2#L10335):**

  ```lm2
  image.gpu\sdl\eglCreatePlatformWindowSurface(input_dpy input_config input_native_window input_attrib_list)
  ```

  Источник: [SDL_egl.h:858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-858) · [LMX adapter: image.lm2:10322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10322) · [eglCreatePlatformWindowSurface.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglCreatePlatformWindowSurface.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_371fb568ecc4b1a6).

  <a id="reading-method-capi_371fb568ecc4b1a6"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCreatePlatformWindowSurfaceEXT`](../../docs/core_catalog/bindings/image.lm2#L10366)

  **Форма вызова [`eglCreatePlatformWindowSurfaceEXT`](../../docs/core_catalog/bindings/image.lm2#L10366):**

  ```lm2
  image.gpu\sdl\eglCreatePlatformWindowSurfaceEXT(input_dpy input_config input_native_window input_attrib_list)
  ```

  Источник: [SDL_egl.h:1755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1755) · [LMX adapter: image.lm2:10355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10355) · [egl.xml:1280](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1280)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a1936c364cfdda89).

  <a id="reading-method-capi_a1936c364cfdda89"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCreateStreamAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L11765)

  **Форма вызова [`eglCreateStreamAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L11765):**

  ```lm2
  image.gpu\sdl\eglCreateStreamAttribKHR(input_dpy input_attrib_list)
  ```

  Источник: [SDL_egl.h:1222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1222) · [LMX adapter: image.lm2:11758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11758)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_09ae6b1d0cd8b210).

  <a id="reading-method-capi_09ae6b1d0cd8b210"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCreateStreamFromFileDescriptorKHR`](../../docs/core_catalog/bindings/image.lm2#L10577)

  **Форма вызова [`eglCreateStreamFromFileDescriptorKHR`](../../docs/core_catalog/bindings/image.lm2#L10577):**

  ```lm2
  image.gpu\sdl\eglCreateStreamFromFileDescriptorKHR(input_dpy input_file_descriptor)
  ```

  Источник: [SDL_egl.h:1255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1255) · [LMX adapter: image.lm2:10570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10570) · [egl.xml:1287](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1287)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7c511b3722d6a48f).

  <a id="reading-method-capi_7c511b3722d6a48f"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCreateStreamKHR`](../../docs/core_catalog/bindings/image.lm2#L11824)

  **Форма вызова [`eglCreateStreamKHR`](../../docs/core_catalog/bindings/image.lm2#L11824):**

  ```lm2
  image.gpu\sdl\eglCreateStreamKHR(input_dpy input_attrib_list)
  ```

  Источник: [SDL_egl.h:1204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1204) · [LMX adapter: image.lm2:11817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11817)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_aa4d0fab086dd3fd).

  <a id="reading-method-capi_aa4d0fab086dd3fd"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCreateStreamProducerSurfaceKHR`](../../docs/core_catalog/bindings/image.lm2#L10286)

  **Форма вызова [`eglCreateStreamProducerSurfaceKHR`](../../docs/core_catalog/bindings/image.lm2#L10286):**

  ```lm2
  image.gpu\sdl\eglCreateStreamProducerSurfaceKHR(input_dpy input_config input_stream input_attrib_list)
  ```

  Источник: [SDL_egl.h:1286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1286) · [LMX adapter: image.lm2:10275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10275)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_54b527e282a85df0).

  <a id="reading-method-capi_54b527e282a85df0"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCreateStreamSyncNV`](../../docs/core_catalog/bindings/image.lm2#L10916)

  **Форма вызова [`eglCreateStreamSyncNV`](../../docs/core_catalog/bindings/image.lm2#L10916):**

  ```lm2
  image.gpu\sdl\eglCreateStreamSyncNV(input_dpy input_stream input_type input_attrib_list)
  ```

  Источник: [SDL_egl.h:2248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2248) · [LMX adapter: image.lm2:10905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10905) · [egl.xml:1309](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1309)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a24634ec9f080f46).

  <a id="reading-method-capi_a24634ec9f080f46"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCreateSync`](../../docs/core_catalog/bindings/image.lm2#L11578)

  **Форма вызова [`eglCreateSync`](../../docs/core_catalog/bindings/image.lm2#L11578):**

  ```lm2
  image.gpu\sdl\eglCreateSync(input_dpy input_type input_attrib_list)
  ```

  Источник: [SDL_egl.h:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-851) · [LMX adapter: image.lm2:11569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11569) · [egl.xml:1316](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1316)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5175e6615f3c64d9).

  <a id="reading-method-capi_5175e6615f3c64d9"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCreateSync64KHR`](../../docs/core_catalog/bindings/image.lm2#L11592)

  **Форма вызова [`eglCreateSync64KHR`](../../docs/core_catalog/bindings/image.lm2#L11592):**

  ```lm2
  image.gpu\sdl\eglCreateSync64KHR(input_dpy input_type input_attrib_list)
  ```

  Источник: [SDL_egl.h:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-916) · [LMX adapter: image.lm2:11583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11583) · [egl.xml:1328](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1328)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8f8f2ce21d31bf72).

  <a id="reading-method-capi_8f8f2ce21d31bf72"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCreateSyncKHR`](../../docs/core_catalog/bindings/image.lm2#L11619)

  **Форма вызова [`eglCreateSyncKHR`](../../docs/core_catalog/bindings/image.lm2#L11619):**

  ```lm2
  image.gpu\sdl\eglCreateSyncKHR(input_dpy input_type input_attrib_list)
  ```

  Источник: [SDL_egl.h:1008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1008) · [LMX adapter: image.lm2:11610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11610) · [egl.xml:1322](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1322)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ad9b89ee930bd333).

  <a id="reading-method-capi_ad9b89ee930bd333"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCreateWaylandBufferFromImageWL`](../../docs/core_catalog/bindings/image.lm2#L10515)

  **Форма вызова [`eglCreateWaylandBufferFromImageWL`](../../docs/core_catalog/bindings/image.lm2#L10515):**

  ```lm2
  image.gpu\sdl\eglCreateWaylandBufferFromImageWL(input_dpy input_image)
  ```

  Источник: [SDL_egl.h:2345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2345) · [LMX adapter: image.lm2:10508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10508)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c62e5603addd6902).

  <a id="reading-method-capi_c62e5603addd6902"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCreateWindowSurface`](../../docs/core_catalog/bindings/image.lm2#L10270)

  **Форма вызова [`eglCreateWindowSurface`](../../docs/core_catalog/bindings/image.lm2#L10270):**

  ```lm2
  image.gpu\sdl\eglCreateWindowSurface(input_dpy input_config input_win input_attrib_list)
  ```

  Источник: [SDL_egl.h:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-662) · [LMX adapter: image.lm2:10259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10259) · [egl.xml:1335](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1335)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e79ffc8635e69698).

  <a id="reading-method-capi_e79ffc8635e69698"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglDestroyContext`](../../docs/core_catalog/bindings/image.lm2#L10428)

  **Форма вызова [`eglDestroyContext`](../../docs/core_catalog/bindings/image.lm2#L10428):**

  ```lm2
  image.gpu\sdl\eglDestroyContext(input_dpy input_ctx)
  ```

  Источник: [SDL_egl.h:663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-663) · [LMX adapter: image.lm2:10421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10421) · [eglDestroyContext.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglDestroyContext.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_30e318bf6ae61d77).

  <a id="reading-method-capi_30e318bf6ae61d77"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglDestroyImage`](../../docs/core_catalog/bindings/image.lm2#L10492)

  **Форма вызова [`eglDestroyImage`](../../docs/core_catalog/bindings/image.lm2#L10492):**

  ```lm2
  image.gpu\sdl\eglDestroyImage(input_dpy input_image)
  ```

  Источник: [SDL_egl.h:856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-856) · [LMX adapter: image.lm2:10485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10485)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1d759ff97f806896).

  <a id="reading-method-capi_1d759ff97f806896"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglDestroyImageKHR`](../../docs/core_catalog/bindings/image.lm2#L10504)

  **Форма вызова [`eglDestroyImageKHR`](../../docs/core_catalog/bindings/image.lm2#L10504):**

  ```lm2
  image.gpu\sdl\eglDestroyImageKHR(input_dpy input_image)
  ```

  Источник: [SDL_egl.h:1063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1063) · [LMX adapter: image.lm2:10497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10497)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f0fdb3d25d35cd8d).

  <a id="reading-method-capi_f0fdb3d25d35cd8d"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglDestroyStreamKHR`](../../docs/core_catalog/bindings/image.lm2#L10695)

  **Форма вызова [`eglDestroyStreamKHR`](../../docs/core_catalog/bindings/image.lm2#L10695):**

  ```lm2
  image.gpu\sdl\eglDestroyStreamKHR(input_dpy input_stream)
  ```

  Источник: [SDL_egl.h:1205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1205) · [LMX adapter: image.lm2:10688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10688)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_936de90d0a0a858f).

  <a id="reading-method-capi_936de90d0a0a858f"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglDestroySurface`](../../docs/core_catalog/bindings/image.lm2#L11008)

  **Форма вызова [`eglDestroySurface`](../../docs/core_catalog/bindings/image.lm2#L11008):**

  ```lm2
  image.gpu\sdl\eglDestroySurface(input_dpy input_surface)
  ```

  Источник: [SDL_egl.h:664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-664) · [LMX adapter: image.lm2:11001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11001) · [eglDestroySurface.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglDestroySurface.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5ef122713e1d8dd7).

  <a id="reading-method-capi_5ef122713e1d8dd7"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglDestroySync`](../../docs/core_catalog/bindings/image.lm2#L11377)

  **Форма вызова [`eglDestroySync`](../../docs/core_catalog/bindings/image.lm2#L11377):**

  ```lm2
  image.gpu\sdl\eglDestroySync(input_dpy input_sync)
  ```

  Источник: [SDL_egl.h:852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-852) · [LMX adapter: image.lm2:11370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11370)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5d3e04820bde60d5).

  <a id="reading-method-capi_5d3e04820bde60d5"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglDestroySyncKHR`](../../docs/core_catalog/bindings/image.lm2#L11389)

  **Форма вызова [`eglDestroySyncKHR`](../../docs/core_catalog/bindings/image.lm2#L11389):**

  ```lm2
  image.gpu\sdl\eglDestroySyncKHR(input_dpy input_sync)
  ```

  Источник: [SDL_egl.h:1009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1009) · [LMX adapter: image.lm2:11382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11382)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f1001a3a41255367).

  <a id="reading-method-capi_f1001a3a41255367"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglDestroySyncNV`](../../docs/core_catalog/bindings/image.lm2#L4622)

  **Форма вызова [`eglDestroySyncNV`](../../docs/core_catalog/bindings/image.lm2#L4622):**

  ```lm2
  image.gpu\sdl\eglDestroySyncNV(input_sync)
  ```

  Источник: [SDL_egl.h:2278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2278) · [LMX adapter: image.lm2:4617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4617)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1b56682725dfa050).

  <a id="reading-method-capi_1b56682725dfa050"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglInitialize`](../../docs/core_catalog/bindings/image.lm2#L11753)

  **Форма вызова [`eglInitialize`](../../docs/core_catalog/bindings/image.lm2#L11753):**

  ```lm2
  image.gpu\sdl\eglInitialize(input_dpy input_major input_minor)
  ```

  Источник: [SDL_egl.h:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-672) · [LMX adapter: image.lm2:11745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11745) · [eglInitialize.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglInitialize.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7181ea6ed18121a6).

  <a id="reading-method-capi_7181ea6ed18121a6"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglReleaseTexImage`](../../docs/core_catalog/bindings/image.lm2#L11070)

  **Форма вызова [`eglReleaseTexImage`](../../docs/core_catalog/bindings/image.lm2#L11070):**

  ```lm2
  image.gpu\sdl\eglReleaseTexImage(input_dpy input_surface input_buffer)
  ```

  Источник: [SDL_egl.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-706) · [LMX adapter: image.lm2:11054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11054) · [eglReleaseTexImage.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglReleaseTexImage.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f8f35d4abaf1e1b0).

  <a id="reading-method-capi_f8f35d4abaf1e1b0"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglReleaseThread`](../../docs/core_catalog/bindings/image.lm2#L45889)

  **Форма вызова [`eglReleaseThread`](../../docs/core_catalog/bindings/image.lm2#L45889):**

  ```lm2
  image.gpu\sdl\eglReleaseThread()
  ```

  Источник: [SDL_egl.h:754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-754) · [LMX adapter: image.lm2:45884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45884)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2f120cba710f7b22).

  <a id="reading-method-capi_2f120cba710f7b22"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglStreamConsumerReleaseAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L10996)

  **Форма вызова [`eglStreamConsumerReleaseAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L10996):**

  ```lm2
  image.gpu\sdl\eglStreamConsumerReleaseAttribKHR(input_dpy input_stream input_attrib_list)
  ```

  Источник: [SDL_egl.h:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1226) · [LMX adapter: image.lm2:10973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10973)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c019dadbd54661eb).

  <a id="reading-method-capi_c019dadbd54661eb"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglStreamConsumerReleaseKHR`](../../docs/core_catalog/bindings/image.lm2#L10719)

  **Форма вызова [`eglStreamConsumerReleaseKHR`](../../docs/core_catalog/bindings/image.lm2#L10719):**

  ```lm2
  image.gpu\sdl\eglStreamConsumerReleaseKHR(input_dpy input_stream)
  ```

  Источник: [SDL_egl.h:1241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1241) · [LMX adapter: image.lm2:10688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10688)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a5cffa9378635bbc).

  <a id="reading-method-capi_a5cffa9378635bbc"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglStreamReleaseImageNV`](../../docs/core_catalog/bindings/image.lm2#L10752)

  **Форма вызова [`eglStreamReleaseImageNV`](../../docs/core_catalog/bindings/image.lm2#L10752):**

  ```lm2
  image.gpu\sdl\eglStreamReleaseImageNV(input_dpy input_stream input_image input_sync)
  ```

  Источник: [SDL_egl.h:2092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2092) · [LMX adapter: image.lm2:10741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10741)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_53230f7e38c893b1).

  <a id="reading-method-capi_53230f7e38c893b1"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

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

- [`image.gpu\AcquireGPUSwapchainTexture`](../../docs/core_catalog/bindings/image.lm2#L43515)

  Приобретите texture для использования в презентации.

  **Результат:** true в случае успеха, false в случае ошибки; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_AcquireGPUSwapchainTexture`](../../docs/core_catalog/bindings/image.lm2#L43515):**

  ```lm2
  image.gpu\sdl\AcquireGPUSwapchainTexture(input_command_buffer input_window input_swapchain_texture input_swapchain_texture_width input_swapchain_texture_height)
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

  Источник: [SDL_gpu.h:4242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4242) · [LMX adapter: image.lm2:43501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43501) · [SDL_gpu.h:4290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4290) · [LMX adapter: image.lm2:43501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43501)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_167c46efdcead039).

  <a id="reading-method-capi_167c46efdcead039"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\ClaimWindowForGPUDevice`](../../docs/core_catalog/bindings/image.lm2#L44020)

  Запрашивает окно, создавая для него structure цепочки обмена.

  **Результат:** true в случае успеха или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_ClaimWindowForGPUDevice`](../../docs/core_catalog/bindings/image.lm2#L44020):**

  ```lm2
  image.gpu\sdl\ClaimWindowForGPUDevice(input_device input_window)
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

  Источник: [SDL_gpu.h:4124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4124) · [LMX adapter: image.lm2:44011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44011) · [SDL_gpu.h:4151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4151) · [LMX adapter: image.lm2:44011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44011)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b1aaca0286ed11e9).

  <a id="reading-method-capi_b1aaca0286ed11e9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\GetGPUSwapchainTextureFormat`](../../docs/core_catalog/bindings/image.lm2#L44007)

  Получает texture format цепочки обмена для данного окна.

  **Результат:** texture format цепочки обмена.

  **Форма вызова [`SDL_GetGPUSwapchainTextureFormat`](../../docs/core_catalog/bindings/image.lm2#L44007):**

  ```lm2
  image.gpu\sdl\GetGPUSwapchainTextureFormat(input_device input_window)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что этот format может измениться, если изменяются parameter цепочки обмена.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gpu.c:3315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-3315)

  Источник: [SDL_gpu.h:4227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4227) · [LMX adapter: image.lm2:43998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43998) · [SDL_gpu.h:4238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4238) · [LMX adapter: image.lm2:43998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43998)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9de218b180dcd6f5).

  <a id="reading-method-capi_9de218b180dcd6f5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\GetRenderWindow`](../../docs/core_catalog/bindings/image.lm2#L46652)

  Получите окно, связанное с средством рендеринга.

  **Результат:** окно об успехе или NULL при неудаче; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetRenderWindow`](../../docs/core_catalog/bindings/image.lm2#L46652):**

  ```lm2
  image.gpu\sdl\GetRenderWindow(input_renderer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_render.c:1344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-1344)

  Источник: [SDL_render.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-436) · [LMX adapter: image.lm2:46645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46645) · [SDL_render.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-447) · [LMX adapter: image.lm2:46645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46645)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_52c331739395bf1b).

  <a id="reading-method-capi_52c331739395bf1b"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.gpu\RenderCoordinatesFromWindow`](../../docs/core_catalog/bindings/image.lm2#L44670)

  Получите точку в координатах рендеринга, если задана точка в координатах окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_RenderCoordinatesFromWindow`](../../docs/core_catalog/bindings/image.lm2#L44670):**

  ```lm2
  image.gpu\sdl\RenderCoordinatesFromWindow(input_renderer input_window_x input_window_y input_x input_y)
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

  Источник: [SDL_render.h:1628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1628) · [LMX adapter: image.lm2:44657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44657) · [SDL_render.h:1653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1653) · [LMX adapter: image.lm2:44657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44657)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f64398f70dac1b18).

  <a id="reading-method-capi_f64398f70dac1b18"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.gpu\RenderCoordinatesToWindow`](../../docs/core_catalog/bindings/image.lm2#L44687)

  Получите точку в координатах окна, если задана точка в координатах рендеринга.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_RenderCoordinatesToWindow`](../../docs/core_catalog/bindings/image.lm2#L44687):**

  ```lm2
  image.gpu\sdl\RenderCoordinatesToWindow(input_renderer input_x input_y input_window_x input_window_y)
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

  Источник: [SDL_render.h:1655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1655) · [LMX adapter: image.lm2:44674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44674) · [SDL_render.h:1683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1683) · [LMX adapter: image.lm2:44674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44674)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1772e3b4e4657f6e).

  <a id="reading-method-capi_1772e3b4e4657f6e"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.gpu\SetGPUSwapchainParameters`](../../docs/core_catalog/bindings/image.lm2#L44102)

  Изменяет parameter цепочки обмена для данного заявленного окна.

  **Результат:** true в случае успеха, false в случае ошибки; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_SetGPUSwapchainParameters`](../../docs/core_catalog/bindings/image.lm2#L44102):**

  ```lm2
  image.gpu\sdl\SetGPUSwapchainParameters(input_device input_window input_swapchain_composition input_present_mode)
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

  Источник: [SDL_gpu.h:4169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4169) · [LMX adapter: image.lm2:44089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44089) · [SDL_gpu.h:4192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4192) · [LMX adapter: image.lm2:44089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44089)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_16a4262fd84e55ff).

  <a id="reading-method-capi_16a4262fd84e55ff"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\Vulkan_GetPresentationSupport`](../../docs/core_catalog/bindings/image.lm2#L43160)

  Поддержка запросов для представления через данное физическое устройство и семейство queue.

  **Результат:** true, если поддерживается, false, если не поддерживается или произошла ошибка.

  **Форма вызова [`SDL_Vulkan_GetPresentationSupport`](../../docs/core_catalog/bindings/image.lm2#L43160):**

  ```lm2
  image.gpu\sdl\Vulkan_GetPresentationSupport(input_instance input_physicalDevice input_queueFamilyIndex)
  ```

  <a id="worked-capi_c63d4c01fba76858"></a>
  **Пример на LMX · `SDL_Vulkan_GetPresentationSupport`**

  Сохраним ответ `Vulkan_GetPresentationSupport` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool image.gpu\sdl\Vulkan_GetPresentationSupport(instance physicalDevice queueFamilyIndex)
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

  Источник: [SDL_vulkan.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_vulkan.h&lang=ru#line-258) · [LMX adapter: image.lm2:43149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43149) · [SDL_vulkan.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_vulkan.h&lang=ru#line-275) · [LMX adapter: image.lm2:43149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43149)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c63d4c01fba76858).

  <a id="reading-method-capi_c63d4c01fba76858"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\WaitAndAcquireGPUSwapchainTexture`](../../docs/core_catalog/bindings/image.lm2#L43526)

  Блокирует thread до тех пор, пока не станет доступна texture цепочки обмена, а затем получает ее.

  **Результат:** true в случае успеха, false в случае ошибки; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WaitAndAcquireGPUSwapchainTexture`](../../docs/core_catalog/bindings/image.lm2#L43526):**

  ```lm2
  image.gpu\sdl\WaitAndAcquireGPUSwapchainTexture(input_command_buffer input_window input_swapchain_texture input_swapchain_texture_width input_swapchain_texture_height)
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

  Источник: [SDL_gpu.h:4318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4318) · [LMX adapter: image.lm2:43501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43501) · [SDL_gpu.h:4360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4360) · [LMX adapter: image.lm2:43501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43501)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_119c32a498577973).

  <a id="reading-method-capi_119c32a498577973"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\WaitForGPUSwapchain`](../../docs/core_catalog/bindings/image.lm2#L44028)

  Блокирует thread до тех пор, пока не станет доступна texture цепочки обмена.

  **Результат:** true в случае успеха, false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WaitForGPUSwapchain`](../../docs/core_catalog/bindings/image.lm2#L44028):**

  ```lm2
  image.gpu\sdl\WaitForGPUSwapchain(input_device input_window)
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

  Источник: [SDL_gpu.h:4297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4297) · [LMX adapter: image.lm2:44011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44011) · [SDL_gpu.h:4314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4314) · [LMX adapter: image.lm2:44011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44011)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9338b756b647821b).

  <a id="reading-method-capi_9338b756b647821b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\WindowSupportsGPUPresentMode`](../../docs/core_catalog/bindings/image.lm2#L44068)

  Определяет, поддерживается ли окном режим представления.

  **Результат:** true, если поддерживается, false, если не поддерживается.

  **Форма вызова [`SDL_WindowSupportsGPUPresentMode`](../../docs/core_catalog/bindings/image.lm2#L44068):**

  ```lm2
  image.gpu\sdl\WindowSupportsGPUPresentMode(input_device input_window input_present_mode)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Окно должно быть заявлено перед вызовом этой function.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_ClaimWindowForGPUDevice

  </details>

  **Реализация C:** [SDL_gpu.c:3213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-3213)

  Источник: [SDL_gpu.h:4105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4105) · [LMX adapter: image.lm2:44057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44057) · [SDL_gpu.h:4119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4119) · [LMX adapter: image.lm2:44057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44057)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f632a4203167f714).

  <a id="reading-method-capi_f632a4203167f714"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\WindowSupportsGPUSwapchainComposition`](../../docs/core_catalog/bindings/image.lm2#L44084)

  Определяет, поддерживается ли окном композиция цепочки обмена.

  **Результат:** true, если поддерживается, false, если не поддерживается.

  **Форма вызова [`SDL_WindowSupportsGPUSwapchainComposition`](../../docs/core_catalog/bindings/image.lm2#L44084):**

  ```lm2
  image.gpu\sdl\WindowSupportsGPUSwapchainComposition(input_device input_window input_swapchain_composition)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Окно должно быть заявлено перед вызовом этой function.

  Представление/презентация

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_ClaimWindowForGPUDevice

  </details>

  **Реализация C:** [SDL_gpu.c:3191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-3191)

  Источник: [SDL_gpu.c:3189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-3189) · [SDL_gpu.h:4086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4086) · [LMX adapter: image.lm2:44073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44073)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4a57a05983b2c1cf).

  <a id="reading-method-capi_4a57a05983b2c1cf"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\eglCompositorBindTexWindowEXT`](../../docs/core_catalog/bindings/image.lm2#L4666)

  **Форма вызова [`eglCompositorBindTexWindowEXT`](../../docs/core_catalog/bindings/image.lm2#L4666):**

  ```lm2
  image.gpu\sdl\eglCompositorBindTexWindowEXT(input_external_win_id)
  ```

  Источник: [SDL_egl.h:1518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1518) · [LMX adapter: image.lm2:4661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4661) · [egl.xml:2018](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2018)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d666df53f68b1961).

  <a id="reading-method-capi_d666df53f68b1961"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCompositorSetWindowAttributesEXT`](../../docs/core_catalog/bindings/image.lm2#L12015)

  **Форма вызова [`eglCompositorSetWindowAttributesEXT`](../../docs/core_catalog/bindings/image.lm2#L12015):**

  ```lm2
  image.gpu\sdl\eglCompositorSetWindowAttributesEXT(input_external_win_id input_window_attributes input_num_entries)
  ```

  Источник: [SDL_egl.h:1517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1517) · [LMX adapter: image.lm2:12006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12006) · [egl.xml:2012](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2012)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6ad8503a390908cf).

  <a id="reading-method-capi_6ad8503a390908cf"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCompositorSetWindowListEXT`](../../docs/core_catalog/bindings/image.lm2#L12002)

  **Форма вызова [`eglCompositorSetWindowListEXT`](../../docs/core_catalog/bindings/image.lm2#L12002):**

  ```lm2
  image.gpu\sdl\eglCompositorSetWindowListEXT(input_external_ref_id input_external_win_ids input_num_entries)
  ```

  Источник: [SDL_egl.h:1516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1516) · [LMX adapter: image.lm2:11993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11993) · [egl.xml:2006](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2006)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_eb4de40e338b1a7c).

  <a id="reading-method-capi_eb4de40e338b1a7c"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCompositorSwapPolicyEXT`](../../docs/core_catalog/bindings/image.lm2#L4657)

  **Форма вызова [`eglCompositorSwapPolicyEXT`](../../docs/core_catalog/bindings/image.lm2#L4657):**

  ```lm2
  image.gpu\sdl\eglCompositorSwapPolicyEXT(input_external_win_id input_policy)
  ```

  Источник: [SDL_egl.h:1520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1520) · [LMX adapter: image.lm2:4651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4651) · [egl.xml:2028](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2028)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_92ee11db2f261533).

  <a id="reading-method-capi_92ee11db2f261533"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglGetCurrentSurface`](../../docs/core_catalog/bindings/image.lm2#L4686)

  **Форма вызова [`eglGetCurrentSurface`](../../docs/core_catalog/bindings/image.lm2#L4686):**

  ```lm2
  image.gpu\sdl\eglGetCurrentSurface(input_readdraw)
  ```

  Источник: [SDL_egl.h:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-668) · [LMX adapter: image.lm2:4681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4681) · [eglGetCurrentSurface.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglGetCurrentSurface.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1c893627e12d17f9).

  <a id="reading-method-capi_1c893627e12d17f9"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglLockSurfaceKHR`](../../docs/core_catalog/bindings/image.lm2#L11341)

  **Форма вызова [`eglLockSurfaceKHR`](../../docs/core_catalog/bindings/image.lm2#L11341):**

  ```lm2
  image.gpu\sdl\eglLockSurfaceKHR(input_dpy input_surface input_attrib_list)
  ```

  Источник: [SDL_egl.h:1102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1102) · [LMX adapter: image.lm2:11332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11332)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cdd85a00799aad41).

  <a id="reading-method-capi_cdd85a00799aad41"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglPresentationTimeANDROID`](../../docs/core_catalog/bindings/image.lm2#L11233)

  **Форма вызова [`eglPresentationTimeANDROID`](../../docs/core_catalog/bindings/image.lm2#L11233):**

  ```lm2
  image.gpu\sdl\eglPresentationTimeANDROID(input_dpy input_surface input_time)
  ```

  Источник: [SDL_egl.h:1415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1415) · [LMX adapter: image.lm2:11224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11224) · [egl.xml:1583](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1583)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ffb58995c2a714f1).

  <a id="reading-method-capi_ffb58995c2a714f1"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQueryNativeWindowNV`](../../docs/core_catalog/bindings/image.lm2#L11282)

  **Форма вызова [`eglQueryNativeWindowNV`](../../docs/core_catalog/bindings/image.lm2#L11282):**

  ```lm2
  image.gpu\sdl\eglQueryNativeWindowNV(input_dpy input_surf input_window)
  ```

  Источник: [SDL_egl.h:2050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2050) · [LMX adapter: image.lm2:11273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11273) · [egl.xml:1703](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1703)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3462df56baf1c063).

  <a id="reading-method-capi_3462df56baf1c063"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQuerySurface`](../../docs/core_catalog/bindings/image.lm2#L11160)

  **Форма вызова [`eglQuerySurface`](../../docs/core_catalog/bindings/image.lm2#L11160):**

  ```lm2
  image.gpu\sdl\eglQuerySurface(input_dpy input_surface input_attribute input_value)
  ```

  Источник: [SDL_egl.h:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-676) · [LMX adapter: image.lm2:11149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11149) · [eglQuerySurface.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglQuerySurface.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ba4094ab34627753).

  <a id="reading-method-capi_ba4094ab34627753"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQuerySurface64KHR`](../../docs/core_catalog/bindings/image.lm2#L11144)

  **Форма вызова [`eglQuerySurface64KHR`](../../docs/core_catalog/bindings/image.lm2#L11144):**

  ```lm2
  image.gpu\sdl\eglQuerySurface64KHR(input_dpy input_surface input_attribute input_value)
  ```

  Источник: [SDL_egl.h:1116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1116) · [LMX adapter: image.lm2:11133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11133) · [egl.xml:1794](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1794)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b78cd51c515e0b62).

  <a id="reading-method-capi_b78cd51c515e0b62"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQuerySurfacePointerANGLE`](../../docs/core_catalog/bindings/image.lm2#L11219)

  **Форма вызова [`eglQuerySurfacePointerANGLE`](../../docs/core_catalog/bindings/image.lm2#L11219):**

  ```lm2
  image.gpu\sdl\eglQuerySurfacePointerANGLE(input_dpy input_surface input_attribute input_value)
  ```

  Источник: [SDL_egl.h:1439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1439) · [LMX adapter: image.lm2:11208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11208) · [egl.xml:1801](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1801)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_70d63d0b9b7ae362).

  <a id="reading-method-capi_70d63d0b9b7ae362"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglSurfaceAttrib`](../../docs/core_catalog/bindings/image.lm2#L11111)

  **Форма вызова [`eglSurfaceAttrib`](../../docs/core_catalog/bindings/image.lm2#L11111):**

  ```lm2
  image.gpu\sdl\eglSurfaceAttrib(input_dpy input_surface input_attribute input_value)
  ```

  Источник: [SDL_egl.h:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-707) · [LMX adapter: image.lm2:11101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11101) · [eglSurfaceAttrib.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglSurfaceAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_160c83c84fac4f5d).

  <a id="reading-method-capi_160c83c84fac4f5d"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglSwapBuffers`](../../docs/core_catalog/bindings/image.lm2#L11014)

  **Форма вызова [`eglSwapBuffers`](../../docs/core_catalog/bindings/image.lm2#L11014):**

  ```lm2
  image.gpu\sdl\eglSwapBuffers(input_dpy input_surface)
  ```

  Источник: [SDL_egl.h:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-677) · [LMX adapter: image.lm2:11001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11001) · [eglSwapBuffers.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglSwapBuffers.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c8747871c1e17ce7).

  <a id="reading-method-capi_c8747871c1e17ce7"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglSwapBuffersRegion2NOK`](../../docs/core_catalog/bindings/image.lm2#L11176)

  **Форма вызова [`eglSwapBuffersRegion2NOK`](../../docs/core_catalog/bindings/image.lm2#L11176):**

  ```lm2
  image.gpu\sdl\eglSwapBuffersRegion2NOK(input_dpy input_surface input_numRects input_rects)
  ```

  Источник: [SDL_egl.h:1992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1992) · [LMX adapter: image.lm2:11165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11165) · [egl.xml:1946](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1946)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0e84e9cad279f4d2).

  <a id="reading-method-capi_0e84e9cad279f4d2"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglSwapBuffersRegionNOK`](../../docs/core_catalog/bindings/image.lm2#L11184)

  **Форма вызова [`eglSwapBuffersRegionNOK`](../../docs/core_catalog/bindings/image.lm2#L11184):**

  ```lm2
  image.gpu\sdl\eglSwapBuffersRegionNOK(input_dpy input_surface input_numRects input_rects)
  ```

  Источник: [SDL_egl.h:1984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1984) · [LMX adapter: image.lm2:11165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11165) · [egl.xml:1939](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1939)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_24692a229e4d3560).

  <a id="reading-method-capi_24692a229e4d3560"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglSwapBuffersWithDamageEXT`](../../docs/core_catalog/bindings/image.lm2#L11357)

  **Форма вызова [`eglSwapBuffersWithDamageEXT`](../../docs/core_catalog/bindings/image.lm2#L11357):**

  ```lm2
  image.gpu\sdl\eglSwapBuffersWithDamageEXT(input_dpy input_surface input_rects input_n_rects)
  ```

  Источник: [SDL_egl.h:1854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1854) · [LMX adapter: image.lm2:11346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11346) · [egl.xml:1925](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1925)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_36eec64f2f201c19).

  <a id="reading-method-capi_36eec64f2f201c19"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglSwapBuffersWithDamageKHR`](../../docs/core_catalog/bindings/image.lm2#L11365)

  **Форма вызова [`eglSwapBuffersWithDamageKHR`](../../docs/core_catalog/bindings/image.lm2#L11365):**

  ```lm2
  image.gpu\sdl\eglSwapBuffersWithDamageKHR(input_dpy input_surface input_rects input_n_rects)
  ```

  Источник: [SDL_egl.h:1299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1299) · [LMX adapter: image.lm2:11346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11346) · [egl.xml:1932](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1932)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f03df279bd2324a8).

  <a id="reading-method-capi_f03df279bd2324a8"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglSwapInterval`](../../docs/core_catalog/bindings/image.lm2#L11632)

  **Форма вызова [`eglSwapInterval`](../../docs/core_catalog/bindings/image.lm2#L11632):**

  ```lm2
  image.gpu\sdl\eglSwapInterval(input_dpy input_interval)
  ```

  Источник: [SDL_egl.h:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-708) · [LMX adapter: image.lm2:11624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11624) · [eglSwapInterval.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglSwapInterval.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dc74160211de13c4).

  <a id="reading-method-capi_dc74160211de13c4"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglUnlockSurfaceKHR`](../../docs/core_catalog/bindings/image.lm2#L11020)

  **Форма вызова [`eglUnlockSurfaceKHR`](../../docs/core_catalog/bindings/image.lm2#L11020):**

  ```lm2
  image.gpu\sdl\eglUnlockSurfaceKHR(input_dpy input_surface)
  ```

  Источник: [SDL_egl.h:1103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1103) · [LMX adapter: image.lm2:11001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11001)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b78e2afabd8ad065).

  <a id="reading-method-capi_b78e2afabd8ad065"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\glWindowPos2d`](../../docs/core_catalog/bindings/image.lm2#L5330)

  **Форма вызова [`glWindowPos2d`](../../docs/core_catalog/bindings/image.lm2#L5330):**

  ```lm2
  image.gpu\sdl\glWindowPos2d(input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-742) · [LMX adapter: image.lm2:5324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5324) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_af9d1d86483c02dd).

  <a id="reading-method-capi_af9d1d86483c02dd"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos2dARB`](../../docs/core_catalog/bindings/image.lm2#L5336)

  **Форма вызова [`glWindowPos2dARB`](../../docs/core_catalog/bindings/image.lm2#L5336):**

  ```lm2
  image.gpu\sdl\glWindowPos2dARB(input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:5218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5218) · [LMX adapter: image.lm2:5324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5324) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0b6bd85ad9357dbd).

  <a id="reading-method-capi_0b6bd85ad9357dbd"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos2dMESA`](../../docs/core_catalog/bindings/image.lm2#L5342)

  **Форма вызова [`glWindowPos2dMESA`](../../docs/core_catalog/bindings/image.lm2#L5342):**

  ```lm2
  image.gpu\sdl\glWindowPos2dMESA(input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:9746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9746) · [LMX adapter: image.lm2:5324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5324) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_db0bca9f7238e68b).

  <a id="reading-method-capi_db0bca9f7238e68b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos2dv`](../../docs/core_catalog/bindings/image.lm2#L47001)

  **Форма вызова [`glWindowPos2dv`](../../docs/core_catalog/bindings/image.lm2#L47001):**

  ```lm2
  image.gpu\sdl\glWindowPos2dv(input_v)
  ```

  Источник: [SDL_opengl_glext.h:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-743) · [LMX adapter: image.lm2:46975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46975) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ace40d6f646bb5bc).

  <a id="reading-method-capi_ace40d6f646bb5bc"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos2dvARB`](../../docs/core_catalog/bindings/image.lm2#L47007)

  **Форма вызова [`glWindowPos2dvARB`](../../docs/core_catalog/bindings/image.lm2#L47007):**

  ```lm2
  image.gpu\sdl\glWindowPos2dvARB(input_v)
  ```

  Источник: [SDL_opengl_glext.h:5219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5219) · [LMX adapter: image.lm2:46975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46975) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f0b0378399ed71b9).

  <a id="reading-method-capi_f0b0378399ed71b9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos2dvMESA`](../../docs/core_catalog/bindings/image.lm2#L47013)

  **Форма вызова [`glWindowPos2dvMESA`](../../docs/core_catalog/bindings/image.lm2#L47013):**

  ```lm2
  image.gpu\sdl\glWindowPos2dvMESA(input_v)
  ```

  Источник: [SDL_opengl_glext.h:9747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9747) · [LMX adapter: image.lm2:46975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46975) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c5460cb40d831be5).

  <a id="reading-method-capi_c5460cb40d831be5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos2f`](../../docs/core_catalog/bindings/image.lm2#L7348)

  **Форма вызова [`glWindowPos2f`](../../docs/core_catalog/bindings/image.lm2#L7348):**

  ```lm2
  image.gpu\sdl\glWindowPos2f(input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-744) · [LMX adapter: image.lm2:7342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7342) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_02952d612169e92e).

  <a id="reading-method-capi_02952d612169e92e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos2fARB`](../../docs/core_catalog/bindings/image.lm2#L7354)

  **Форма вызова [`glWindowPos2fARB`](../../docs/core_catalog/bindings/image.lm2#L7354):**

  ```lm2
  image.gpu\sdl\glWindowPos2fARB(input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:5220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5220) · [LMX adapter: image.lm2:7342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7342) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_846f27cfb95cc6fd).

  <a id="reading-method-capi_846f27cfb95cc6fd"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos2fMESA`](../../docs/core_catalog/bindings/image.lm2#L7360)

  **Форма вызова [`glWindowPos2fMESA`](../../docs/core_catalog/bindings/image.lm2#L7360):**

  ```lm2
  image.gpu\sdl\glWindowPos2fMESA(input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:9748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9748) · [LMX adapter: image.lm2:7342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7342) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f1b2f2faf058d058).

  <a id="reading-method-capi_f1b2f2faf058d058"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos2fv`](../../docs/core_catalog/bindings/image.lm2#L47454)

  **Форма вызова [`glWindowPos2fv`](../../docs/core_catalog/bindings/image.lm2#L47454):**

  ```lm2
  image.gpu\sdl\glWindowPos2fv(input_v)
  ```

  Источник: [SDL_opengl_glext.h:745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-745) · [LMX adapter: image.lm2:47428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47428) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_450e592010a2e50b).

  <a id="reading-method-capi_450e592010a2e50b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos2fvARB`](../../docs/core_catalog/bindings/image.lm2#L47460)

  **Форма вызова [`glWindowPos2fvARB`](../../docs/core_catalog/bindings/image.lm2#L47460):**

  ```lm2
  image.gpu\sdl\glWindowPos2fvARB(input_v)
  ```

  Источник: [SDL_opengl_glext.h:5221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5221) · [LMX adapter: image.lm2:47428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47428) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_039af14ffa71c585).

  <a id="reading-method-capi_039af14ffa71c585"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos2fvMESA`](../../docs/core_catalog/bindings/image.lm2#L47466)

  **Форма вызова [`glWindowPos2fvMESA`](../../docs/core_catalog/bindings/image.lm2#L47466):**

  ```lm2
  image.gpu\sdl\glWindowPos2fvMESA(input_v)
  ```

  Источник: [SDL_opengl_glext.h:9749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9749) · [LMX adapter: image.lm2:47428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47428) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_53165858bc9d64f1).

  <a id="reading-method-capi_53165858bc9d64f1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos2i`](../../docs/core_catalog/bindings/image.lm2#L8001)

  **Форма вызова [`glWindowPos2i`](../../docs/core_catalog/bindings/image.lm2#L8001):**

  ```lm2
  image.gpu\sdl\glWindowPos2i(input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-746) · [LMX adapter: image.lm2:7995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7995) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_902ee04c0b1dda2b).

  <a id="reading-method-capi_902ee04c0b1dda2b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos2iARB`](../../docs/core_catalog/bindings/image.lm2#L8007)

  **Форма вызова [`glWindowPos2iARB`](../../docs/core_catalog/bindings/image.lm2#L8007):**

  ```lm2
  image.gpu\sdl\glWindowPos2iARB(input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:5222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5222) · [LMX adapter: image.lm2:7995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7995) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c3e5b0c5852feeee).

  <a id="reading-method-capi_c3e5b0c5852feeee"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos2iMESA`](../../docs/core_catalog/bindings/image.lm2#L8013)

  **Форма вызова [`glWindowPos2iMESA`](../../docs/core_catalog/bindings/image.lm2#L8013):**

  ```lm2
  image.gpu\sdl\glWindowPos2iMESA(input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:9750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9750) · [LMX adapter: image.lm2:7995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7995) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_345a92efb0811fd0).

  <a id="reading-method-capi_345a92efb0811fd0"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos2iv`](../../docs/core_catalog/bindings/image.lm2#L47709)

  **Форма вызова [`glWindowPos2iv`](../../docs/core_catalog/bindings/image.lm2#L47709):**

  ```lm2
  image.gpu\sdl\glWindowPos2iv(input_v)
  ```

  Источник: [SDL_opengl_glext.h:747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-747) · [LMX adapter: image.lm2:47683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47683) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_558d646701edb072).

  <a id="reading-method-capi_558d646701edb072"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos2ivARB`](../../docs/core_catalog/bindings/image.lm2#L47715)

  **Форма вызова [`glWindowPos2ivARB`](../../docs/core_catalog/bindings/image.lm2#L47715):**

  ```lm2
  image.gpu\sdl\glWindowPos2ivARB(input_v)
  ```

  Источник: [SDL_opengl_glext.h:5223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5223) · [LMX adapter: image.lm2:47683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47683) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fa4a6b779ba58077).

  <a id="reading-method-capi_fa4a6b779ba58077"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos2ivMESA`](../../docs/core_catalog/bindings/image.lm2#L47721)

  **Форма вызова [`glWindowPos2ivMESA`](../../docs/core_catalog/bindings/image.lm2#L47721):**

  ```lm2
  image.gpu\sdl\glWindowPos2ivMESA(input_v)
  ```

  Источник: [SDL_opengl_glext.h:9751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9751) · [LMX adapter: image.lm2:47683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47683) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b4e0e46fe7f09e7c).

  <a id="reading-method-capi_b4e0e46fe7f09e7c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos2s`](../../docs/core_catalog/bindings/image.lm2#L8301)

  **Форма вызова [`glWindowPos2s`](../../docs/core_catalog/bindings/image.lm2#L8301):**

  ```lm2
  image.gpu\sdl\glWindowPos2s(input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-748) · [LMX adapter: image.lm2:8295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8295) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3ba0e9f83c3ac70b).

  <a id="reading-method-capi_3ba0e9f83c3ac70b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos2sARB`](../../docs/core_catalog/bindings/image.lm2#L8307)

  **Форма вызова [`glWindowPos2sARB`](../../docs/core_catalog/bindings/image.lm2#L8307):**

  ```lm2
  image.gpu\sdl\glWindowPos2sARB(input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:5224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5224) · [LMX adapter: image.lm2:8295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8295) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bf6b11f49c18389e).

  <a id="reading-method-capi_bf6b11f49c18389e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos2sMESA`](../../docs/core_catalog/bindings/image.lm2#L8313)

  **Форма вызова [`glWindowPos2sMESA`](../../docs/core_catalog/bindings/image.lm2#L8313):**

  ```lm2
  image.gpu\sdl\glWindowPos2sMESA(input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:9752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9752) · [LMX adapter: image.lm2:8295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8295) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c77f9bebff0c405d).

  <a id="reading-method-capi_c77f9bebff0c405d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos2sv`](../../docs/core_catalog/bindings/image.lm2#L47877)

  **Форма вызова [`glWindowPos2sv`](../../docs/core_catalog/bindings/image.lm2#L47877):**

  ```lm2
  image.gpu\sdl\glWindowPos2sv(input_v)
  ```

  Источник: [SDL_opengl_glext.h:749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-749) · [LMX adapter: image.lm2:47851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47851) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f120445fe018e017).

  <a id="reading-method-capi_f120445fe018e017"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos2svARB`](../../docs/core_catalog/bindings/image.lm2#L47883)

  **Форма вызова [`glWindowPos2svARB`](../../docs/core_catalog/bindings/image.lm2#L47883):**

  ```lm2
  image.gpu\sdl\glWindowPos2svARB(input_v)
  ```

  Источник: [SDL_opengl_glext.h:5225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5225) · [LMX adapter: image.lm2:47851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47851) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c366c909f7046907).

  <a id="reading-method-capi_c366c909f7046907"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos2svMESA`](../../docs/core_catalog/bindings/image.lm2#L47889)

  **Форма вызова [`glWindowPos2svMESA`](../../docs/core_catalog/bindings/image.lm2#L47889):**

  ```lm2
  image.gpu\sdl\glWindowPos2svMESA(input_v)
  ```

  Источник: [SDL_opengl_glext.h:9753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9753) · [LMX adapter: image.lm2:47851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47851) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_70a1ead431ea2bf4).

  <a id="reading-method-capi_70a1ead431ea2bf4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos3d`](../../docs/core_catalog/bindings/image.lm2#L5371)

  **Форма вызова [`glWindowPos3d`](../../docs/core_catalog/bindings/image.lm2#L5371):**

  ```lm2
  image.gpu\sdl\glWindowPos3d(input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-750) · [LMX adapter: image.lm2:5364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5364) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_96e8c778a512b3f5).

  <a id="reading-method-capi_96e8c778a512b3f5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos3dARB`](../../docs/core_catalog/bindings/image.lm2#L5378)

  **Форма вызова [`glWindowPos3dARB`](../../docs/core_catalog/bindings/image.lm2#L5378):**

  ```lm2
  image.gpu\sdl\glWindowPos3dARB(input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:5226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5226) · [LMX adapter: image.lm2:5364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5364) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_97d5e34e34a344f6).

  <a id="reading-method-capi_97d5e34e34a344f6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos3dMESA`](../../docs/core_catalog/bindings/image.lm2#L5385)

  **Форма вызова [`glWindowPos3dMESA`](../../docs/core_catalog/bindings/image.lm2#L5385):**

  ```lm2
  image.gpu\sdl\glWindowPos3dMESA(input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:9754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9754) · [LMX adapter: image.lm2:5364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5364) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e1195c5702351856).

  <a id="reading-method-capi_e1195c5702351856"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos3dv`](../../docs/core_catalog/bindings/image.lm2#L47019)

  **Форма вызова [`glWindowPos3dv`](../../docs/core_catalog/bindings/image.lm2#L47019):**

  ```lm2
  image.gpu\sdl\glWindowPos3dv(input_v)
  ```

  Источник: [SDL_opengl_glext.h:751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-751) · [LMX adapter: image.lm2:46975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46975) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_90160f55433b0666).

  <a id="reading-method-capi_90160f55433b0666"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos3dvARB`](../../docs/core_catalog/bindings/image.lm2#L47025)

  **Форма вызова [`glWindowPos3dvARB`](../../docs/core_catalog/bindings/image.lm2#L47025):**

  ```lm2
  image.gpu\sdl\glWindowPos3dvARB(input_v)
  ```

  Источник: [SDL_opengl_glext.h:5227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5227) · [LMX adapter: image.lm2:46975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46975) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2c3c9c32eab0dd7a).

  <a id="reading-method-capi_2c3c9c32eab0dd7a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos3dvMESA`](../../docs/core_catalog/bindings/image.lm2#L47031)

  **Форма вызова [`glWindowPos3dvMESA`](../../docs/core_catalog/bindings/image.lm2#L47031):**

  ```lm2
  image.gpu\sdl\glWindowPos3dvMESA(input_v)
  ```

  Источник: [SDL_opengl_glext.h:9755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9755) · [LMX adapter: image.lm2:46975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46975) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_70fe03361e5462cf).

  <a id="reading-method-capi_70fe03361e5462cf"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos3f`](../../docs/core_catalog/bindings/image.lm2#L7389)

  **Форма вызова [`glWindowPos3f`](../../docs/core_catalog/bindings/image.lm2#L7389):**

  ```lm2
  image.gpu\sdl\glWindowPos3f(input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-752) · [LMX adapter: image.lm2:7382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7382) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_37a324de5c924af8).

  <a id="reading-method-capi_37a324de5c924af8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos3fARB`](../../docs/core_catalog/bindings/image.lm2#L7396)

  **Форма вызова [`glWindowPos3fARB`](../../docs/core_catalog/bindings/image.lm2#L7396):**

  ```lm2
  image.gpu\sdl\glWindowPos3fARB(input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:5228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5228) · [LMX adapter: image.lm2:7382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7382) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c8b9120b36b66873).

  <a id="reading-method-capi_c8b9120b36b66873"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos3fMESA`](../../docs/core_catalog/bindings/image.lm2#L7403)

  **Форма вызова [`glWindowPos3fMESA`](../../docs/core_catalog/bindings/image.lm2#L7403):**

  ```lm2
  image.gpu\sdl\glWindowPos3fMESA(input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:9756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9756) · [LMX adapter: image.lm2:7382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7382) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_23d5c56b1aad73df).

  <a id="reading-method-capi_23d5c56b1aad73df"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos3fv`](../../docs/core_catalog/bindings/image.lm2#L47472)

  **Форма вызова [`glWindowPos3fv`](../../docs/core_catalog/bindings/image.lm2#L47472):**

  ```lm2
  image.gpu\sdl\glWindowPos3fv(input_v)
  ```

  Источник: [SDL_opengl_glext.h:753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-753) · [LMX adapter: image.lm2:47428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47428) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_44dab9b7eecac233).

  <a id="reading-method-capi_44dab9b7eecac233"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos3fvARB`](../../docs/core_catalog/bindings/image.lm2#L47478)

  **Форма вызова [`glWindowPos3fvARB`](../../docs/core_catalog/bindings/image.lm2#L47478):**

  ```lm2
  image.gpu\sdl\glWindowPos3fvARB(input_v)
  ```

  Источник: [SDL_opengl_glext.h:5229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5229) · [LMX adapter: image.lm2:47428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47428) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bf8b3cabfa664709).

  <a id="reading-method-capi_bf8b3cabfa664709"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos3fvMESA`](../../docs/core_catalog/bindings/image.lm2#L47484)

  **Форма вызова [`glWindowPos3fvMESA`](../../docs/core_catalog/bindings/image.lm2#L47484):**

  ```lm2
  image.gpu\sdl\glWindowPos3fvMESA(input_v)
  ```

  Источник: [SDL_opengl_glext.h:9757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9757) · [LMX adapter: image.lm2:47428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47428) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9f292029fbfdcbd9).

  <a id="reading-method-capi_9f292029fbfdcbd9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos3i`](../../docs/core_catalog/bindings/image.lm2#L8042)

  **Форма вызова [`glWindowPos3i`](../../docs/core_catalog/bindings/image.lm2#L8042):**

  ```lm2
  image.gpu\sdl\glWindowPos3i(input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-754) · [LMX adapter: image.lm2:8035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8035) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7e30bdab71f4ab56).

  <a id="reading-method-capi_7e30bdab71f4ab56"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos3iARB`](../../docs/core_catalog/bindings/image.lm2#L8049)

  **Форма вызова [`glWindowPos3iARB`](../../docs/core_catalog/bindings/image.lm2#L8049):**

  ```lm2
  image.gpu\sdl\glWindowPos3iARB(input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:5230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5230) · [LMX adapter: image.lm2:8035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8035) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1c18f88d098da870).

  <a id="reading-method-capi_1c18f88d098da870"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos3iMESA`](../../docs/core_catalog/bindings/image.lm2#L8056)

  **Форма вызова [`glWindowPos3iMESA`](../../docs/core_catalog/bindings/image.lm2#L8056):**

  ```lm2
  image.gpu\sdl\glWindowPos3iMESA(input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:9758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9758) · [LMX adapter: image.lm2:8035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8035) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3b5a4e69552e366f).

  <a id="reading-method-capi_3b5a4e69552e366f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos3iv`](../../docs/core_catalog/bindings/image.lm2#L47727)

  **Форма вызова [`glWindowPos3iv`](../../docs/core_catalog/bindings/image.lm2#L47727):**

  ```lm2
  image.gpu\sdl\glWindowPos3iv(input_v)
  ```

  Источник: [SDL_opengl_glext.h:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-755) · [LMX adapter: image.lm2:47683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47683) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8654ba83bae63f08).

  <a id="reading-method-capi_8654ba83bae63f08"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos3ivARB`](../../docs/core_catalog/bindings/image.lm2#L47733)

  **Форма вызова [`glWindowPos3ivARB`](../../docs/core_catalog/bindings/image.lm2#L47733):**

  ```lm2
  image.gpu\sdl\glWindowPos3ivARB(input_v)
  ```

  Источник: [SDL_opengl_glext.h:5231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5231) · [LMX adapter: image.lm2:47683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47683) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_efd0bdf137f84726).

  <a id="reading-method-capi_efd0bdf137f84726"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos3ivMESA`](../../docs/core_catalog/bindings/image.lm2#L47739)

  **Форма вызова [`glWindowPos3ivMESA`](../../docs/core_catalog/bindings/image.lm2#L47739):**

  ```lm2
  image.gpu\sdl\glWindowPos3ivMESA(input_v)
  ```

  Источник: [SDL_opengl_glext.h:9759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9759) · [LMX adapter: image.lm2:47683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47683) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a01c5b81a7f8929a).

  <a id="reading-method-capi_a01c5b81a7f8929a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos3s`](../../docs/core_catalog/bindings/image.lm2#L8342)

  **Форма вызова [`glWindowPos3s`](../../docs/core_catalog/bindings/image.lm2#L8342):**

  ```lm2
  image.gpu\sdl\glWindowPos3s(input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-756) · [LMX adapter: image.lm2:8335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8335) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0c72e4ca3a47bd11).

  <a id="reading-method-capi_0c72e4ca3a47bd11"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos3sARB`](../../docs/core_catalog/bindings/image.lm2#L8349)

  **Форма вызова [`glWindowPos3sARB`](../../docs/core_catalog/bindings/image.lm2#L8349):**

  ```lm2
  image.gpu\sdl\glWindowPos3sARB(input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:5232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5232) · [LMX adapter: image.lm2:8335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8335) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0bf3ad50b0bb4920).

  <a id="reading-method-capi_0bf3ad50b0bb4920"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos3sMESA`](../../docs/core_catalog/bindings/image.lm2#L8356)

  **Форма вызова [`glWindowPos3sMESA`](../../docs/core_catalog/bindings/image.lm2#L8356):**

  ```lm2
  image.gpu\sdl\glWindowPos3sMESA(input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:9760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9760) · [LMX adapter: image.lm2:8335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8335) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fe64270083d72eac).

  <a id="reading-method-capi_fe64270083d72eac"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos3sv`](../../docs/core_catalog/bindings/image.lm2#L47895)

  **Форма вызова [`glWindowPos3sv`](../../docs/core_catalog/bindings/image.lm2#L47895):**

  ```lm2
  image.gpu\sdl\glWindowPos3sv(input_v)
  ```

  Источник: [SDL_opengl_glext.h:757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-757) · [LMX adapter: image.lm2:47851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47851) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d153fb7dbacfa8bd).

  <a id="reading-method-capi_d153fb7dbacfa8bd"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos3svARB`](../../docs/core_catalog/bindings/image.lm2#L47901)

  **Форма вызова [`glWindowPos3svARB`](../../docs/core_catalog/bindings/image.lm2#L47901):**

  ```lm2
  image.gpu\sdl\glWindowPos3svARB(input_v)
  ```

  Источник: [SDL_opengl_glext.h:5233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5233) · [LMX adapter: image.lm2:47851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47851) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_64eea527d6605257).

  <a id="reading-method-capi_64eea527d6605257"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos3svMESA`](../../docs/core_catalog/bindings/image.lm2#L47907)

  **Форма вызова [`glWindowPos3svMESA`](../../docs/core_catalog/bindings/image.lm2#L47907):**

  ```lm2
  image.gpu\sdl\glWindowPos3svMESA(input_v)
  ```

  Источник: [SDL_opengl_glext.h:9761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9761) · [LMX adapter: image.lm2:47851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47851) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d74f39cca44b5ff6).

  <a id="reading-method-capi_d74f39cca44b5ff6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos4dMESA`](../../docs/core_catalog/bindings/image.lm2#L5432)

  **Форма вызова [`glWindowPos4dMESA`](../../docs/core_catalog/bindings/image.lm2#L5432):**

  ```lm2
  image.gpu\sdl\glWindowPos4dMESA(input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:9762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9762) · [LMX adapter: image.lm2:5424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5424) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d9c0b7a10c4c8f89).

  <a id="reading-method-capi_d9c0b7a10c4c8f89"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos4dvMESA`](../../docs/core_catalog/bindings/image.lm2#L47036)

  **Форма вызова [`glWindowPos4dvMESA`](../../docs/core_catalog/bindings/image.lm2#L47036):**

  ```lm2
  image.gpu\sdl\glWindowPos4dvMESA(input_v)
  ```

  Источник: [SDL_opengl_glext.h:9763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9763) · [LMX adapter: image.lm2:46975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46975) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_eeaef94130e75ac6).

  <a id="reading-method-capi_eeaef94130e75ac6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos4fMESA`](../../docs/core_catalog/bindings/image.lm2#L7450)

  **Форма вызова [`glWindowPos4fMESA`](../../docs/core_catalog/bindings/image.lm2#L7450):**

  ```lm2
  image.gpu\sdl\glWindowPos4fMESA(input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:9764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9764) · [LMX adapter: image.lm2:7442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7442) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_38273e95e9c9e1c8).

  <a id="reading-method-capi_38273e95e9c9e1c8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos4fvMESA`](../../docs/core_catalog/bindings/image.lm2#L47489)

  **Форма вызова [`glWindowPos4fvMESA`](../../docs/core_catalog/bindings/image.lm2#L47489):**

  ```lm2
  image.gpu\sdl\glWindowPos4fvMESA(input_v)
  ```

  Источник: [SDL_opengl_glext.h:9765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9765) · [LMX adapter: image.lm2:47428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47428) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_17b0ca8b39600851).

  <a id="reading-method-capi_17b0ca8b39600851"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos4iMESA`](../../docs/core_catalog/bindings/image.lm2#L8089)

  **Форма вызова [`glWindowPos4iMESA`](../../docs/core_catalog/bindings/image.lm2#L8089):**

  ```lm2
  image.gpu\sdl\glWindowPos4iMESA(input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:9766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9766) · [LMX adapter: image.lm2:8081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8081) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5e3f3e435c0e1d3f).

  <a id="reading-method-capi_5e3f3e435c0e1d3f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos4ivMESA`](../../docs/core_catalog/bindings/image.lm2#L47744)

  **Форма вызова [`glWindowPos4ivMESA`](../../docs/core_catalog/bindings/image.lm2#L47744):**

  ```lm2
  image.gpu\sdl\glWindowPos4ivMESA(input_v)
  ```

  Источник: [SDL_opengl_glext.h:9767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9767) · [LMX adapter: image.lm2:47683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47683) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d482c19d1246cde4).

  <a id="reading-method-capi_d482c19d1246cde4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos4sMESA`](../../docs/core_catalog/bindings/image.lm2#L8389)

  **Форма вызова [`glWindowPos4sMESA`](../../docs/core_catalog/bindings/image.lm2#L8389):**

  ```lm2
  image.gpu\sdl\glWindowPos4sMESA(input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:9768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9768) · [LMX adapter: image.lm2:8381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8381) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4ee7731d9b195fc8).

  <a id="reading-method-capi_4ee7731d9b195fc8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos4svMESA`](../../docs/core_catalog/bindings/image.lm2#L47912)

  **Форма вызова [`glWindowPos4svMESA`](../../docs/core_catalog/bindings/image.lm2#L47912):**

  ```lm2
  image.gpu\sdl\glWindowPos4svMESA(input_v)
  ```

  Источник: [SDL_opengl_glext.h:9769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9769) · [LMX adapter: image.lm2:47851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47851) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2fce9def3eb6e48e).

  <a id="reading-method-capi_2fce9def3eb6e48e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowRectanglesEXT`](../../docs/core_catalog/bindings/image.lm2#L21934)

  **Форма вызова [`glWindowRectanglesEXT`](../../docs/core_catalog/bindings/image.lm2#L21934):**

  ```lm2
  image.gpu\sdl\glWindowRectanglesEXT(input_mode input_count input_box)
  ```

  Источник: [SDL_opengl_glext.h:9375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9375) · [LMX adapter: image.lm2:21925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21925) · [gl.xml:29681](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29681)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_374453245da453b6).

  <a id="reading-method-capi_374453245da453b6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_acquire_swapchain`](../../docs/core_catalog/bindings/image.lm2#L55954)

  получить информацию о цепочке обмена для следующего прохода рендеринга цепочки обмена, вызывать ровно один раз за frame

  **Форма вызова [`sapp_acquire_swapchain`](../../docs/core_catalog/bindings/image.lm2#L55954):**

  ```lm2
  image.gpu\sokol\sapp_acquire_swapchain()
  ```

  **Реализация в заголовке:** [sokol_app.h:15066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15066) · [LMX adapter: image.lm2:55948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55948)

  Источник: [sokol_app.h:2200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2200) · [LMX adapter: image.lm2:55948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55948) · [sokol_app.h:2201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2201) · [LMX adapter: image.lm2:55948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55948)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_ea5fcb05c0ab645d).

  <a id="reading-method-capi_ea5fcb05c0ab645d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_android_get_native_window`](../../docs/core_catalog/bindings/image.lm2#L55609)

  Android: получить собственный window handle

  **Форма вызова [`sapp_android_get_native_window`](../../docs/core_catalog/bindings/image.lm2#L55609):**

  ```lm2
  image.gpu\sokol\sapp_android_get_native_window()
  ```

  **Реализация в заголовке:** [sokol_app.h:15231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15231) · [LMX adapter: image.lm2:55597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55597)

  Источник: [sokol_app.h:2318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2318) · [LMX adapter: image.lm2:55597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55597) · [sokol_app.h:2319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2319) · [LMX adapter: image.lm2:55597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55597)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_1caa34253c77e7de).

  <a id="reading-method-capi_1caa34253c77e7de"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_d3d11_get_swap_chain`](../../docs/core_catalog/bindings/image.lm2#L55615)

  D3D11: получить pointer на object IDXGISwapChain.

  **Форма вызова [`sapp_d3d11_get_swap_chain`](../../docs/core_catalog/bindings/image.lm2#L55615):**

  ```lm2
  image.gpu\sokol\sapp_d3d11_get_swap_chain()
  ```

  **Реализация в заголовке:** [sokol_app.h:15161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15161) · [LMX adapter: image.lm2:55597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55597)

  Источник: [sokol_app.h:2298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2298) · [LMX adapter: image.lm2:55597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55597) · [sokol_app.h:2299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2299) · [LMX adapter: image.lm2:55597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55597)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_56db0f47188acfa0).

  <a id="reading-method-capi_56db0f47188acfa0"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_ios_get_window`](../../docs/core_catalog/bindings/image.lm2#L55633)

  iOS: получить мостовой pointer на iOS UIWindow.

  **Форма вызова [`sapp_ios_get_window`](../../docs/core_catalog/bindings/image.lm2#L55633):**

  ```lm2
  image.gpu\sokol\sapp_ios_get_window()
  ```

  **Реализация в заголовке:** [sokol_app.h:15151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15151) · [LMX adapter: image.lm2:55597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55597)

  Источник: [sokol_app.h:2295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2295) · [LMX adapter: image.lm2:55597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55597) · [sokol_app.h:2296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2296) · [LMX adapter: image.lm2:55597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55597)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_c6812a963cca1085).

  <a id="reading-method-capi_c6812a963cca1085"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_is_fullscreen`](../../docs/core_catalog/bindings/image.lm2#L55848)

  запросить полноэкранный режим

  **Форма вызова [`sapp_is_fullscreen`](../../docs/core_catalog/bindings/image.lm2#L55848):**

  ```lm2
  image.gpu\sokol\sapp_is_fullscreen()
  ```

  **Реализация в заголовке:** [sokol_app.h:14753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14753) · [LMX adapter: image.lm2:55830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55830)

  Источник: [sokol_app.h:2227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2227) · [LMX adapter: image.lm2:55830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55830) · [sokol_app.h:2228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2228) · [LMX adapter: image.lm2:55830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55830)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_a8952dcd462fe061).

  <a id="reading-method-capi_a8952dcd462fe061"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_macos_get_window`](../../docs/core_catalog/bindings/image.lm2#L55639)

  macOS: получить мостовой pointer на macOS NSWindow.

  **Форма вызова [`sapp_macos_get_window`](../../docs/core_catalog/bindings/image.lm2#L55639):**

  ```lm2
  image.gpu\sokol\sapp_macos_get_window()
  ```

  **Реализация в заголовке:** [sokol_app.h:15141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15141) · [LMX adapter: image.lm2:55597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55597)

  Источник: [sokol_app.h:2293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2293) · [LMX adapter: image.lm2:55597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55597) · [sokol_app.h:2294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2294) · [LMX adapter: image.lm2:55597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55597)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_cb8db6d5b7fc4ce9).

  <a id="reading-method-capi_cb8db6d5b7fc4ce9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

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

- [`image.gpu\AddVulkanRenderSemaphores`](../../docs/core_catalog/bindings/image.lm2#L44540)

  Добавьте набор semaphore синхронизации для текущего frame.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_AddVulkanRenderSemaphores`](../../docs/core_catalog/bindings/image.lm2#L44540):**

  ```lm2
  image.gpu\sdl\AddVulkanRenderSemaphores(input_renderer input_wait_stage_mask input_wait_semaphore input_signal_semaphore)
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

  Источник: [SDL_render.h:2731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2731) · [LMX adapter: image.lm2:44527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44527) · [SDL_render.h:2759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2759) · [LMX adapter: image.lm2:44527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44527)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ff85759048bc7c25).

  <a id="reading-method-capi_ff85759048bc7c25"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.gpu\GetRenderMetalCommandEncoder`](../../docs/core_catalog/bindings/image.lm2#L46611)

  Получите кодировщик команды Metal для текущего frame.

  **Результат:** `id<MTLRenderCommandEncoder>` в случае успеха или NULL, если средство рендеринга не является средством рендеринга металла или произошла ошибка.

  **Форма вызова [`SDL_GetRenderMetalCommandEncoder`](../../docs/core_catalog/bindings/image.lm2#L46611):**

  ```lm2
  image.gpu\sdl\GetRenderMetalCommandEncoder(input_renderer)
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

  Источник: [SDL_render.h:2707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2707) · [LMX adapter: image.lm2:46603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46603) · [SDL_render.h:2728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2728) · [LMX adapter: image.lm2:46603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46603)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e31d5e05cd17a2fc).

  <a id="reading-method-capi_e31d5e05cd17a2fc"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.gpu\GetRenderMetalLayer`](../../docs/core_catalog/bindings/image.lm2#L46618)

  Получите CAMetalLayer, связанный с данным средством визуализации металла.

  **Результат:** `CAMetalLayer *` в случае успеха или NULL, если средство рендеринга не является средством рендеринга металла.

  **Форма вызова [`SDL_GetRenderMetalLayer`](../../docs/core_catalog/bindings/image.lm2#L46618):**

  ```lm2
  image.gpu\sdl\GetRenderMetalLayer(input_renderer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function возвращает `void *`, поэтому SDL не обязательно должен включать заголовки Metal, но его можно безопасно привести к `CAMetalLayer *`.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetRenderMetalCommandEncoder

  </details>

  **Реализация C:** [SDL_render.c:5735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-5735)

  Источник: [SDL_render.h:2689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2689) · [LMX adapter: image.lm2:46603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46603) · [SDL_render.h:2705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2705) · [LMX adapter: image.lm2:46603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46603)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_69a13b30f640408d).

  <a id="reading-method-capi_69a13b30f640408d"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.gpu\Metal_GetLayer`](../../docs/core_catalog/bindings/image.lm2#L10023)

  Получите pointer на резервный CAMetalLayer для данного представления.

  **Результат:** pointer.

  **Форма вызова [`SDL_Metal_GetLayer`](../../docs/core_catalog/bindings/image.lm2#L10023):**

  ```lm2
  image.gpu\sdl\Metal_GetLayer(input_view)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_video.c:6443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-6443)

  Источник: [SDL_metal.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_metal.h&lang=ru#line-93) · [LMX adapter: image.lm2:10016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10016) · [SDL_metal.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_metal.h&lang=ru#line-103) · [LMX adapter: image.lm2:10016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10016)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8ff9d1a675b80aa5).

  <a id="reading-method-capi_8ff9d1a675b80aa5"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\Vulkan_GetInstanceExtensions`](../../docs/core_catalog/bindings/image.lm2#L46759)

  Получите расширения instance Vulkan, необходимые для vkCreateInstance.

  **Результат:** array string имен расширений в случае успеха, NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_Vulkan_GetInstanceExtensions`](../../docs/core_catalog/bindings/image.lm2#L46759):**

  ```lm2
  image.gpu\sdl\Vulkan_GetInstanceExtensions(input_count)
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

  Источник: [SDL_vulkan.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_vulkan.h&lang=ru#line-178) · [LMX adapter: image.lm2:46751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46751) · [SDL_vulkan.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_vulkan.h&lang=ru#line-200) · [LMX adapter: image.lm2:46751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46751)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_da331fce399f40c0).

  <a id="reading-method-capi_da331fce399f40c0"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\Vulkan_GetVkGetInstanceProcAddr`](../../docs/core_catalog/bindings/image.lm2#L46288)

  Получите адрес function `vkGetInstanceProcAddr`.

  **Результат:** pointer function для `vkGetInstanceProcAddr` или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_Vulkan_GetVkGetInstanceProcAddr`](../../docs/core_catalog/bindings/image.lm2#L46288):**

  ```lm2
  image.gpu\sdl\Vulkan_GetVkGetInstanceProcAddr()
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

  Источник: [SDL_vulkan.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_vulkan.h&lang=ru#line-135) · [LMX adapter: image.lm2:46280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46280) · [SDL_vulkan.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_vulkan.h&lang=ru#line-154) · [LMX adapter: image.lm2:46280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46280)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c5feaaa2a1cf5798).

  <a id="reading-method-capi_c5feaaa2a1cf5798"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\Vulkan_LoadLibrary`](../../docs/core_catalog/bindings/image.lm2#L10125)

  Динамически загружайте библиотеку loader Vulkan.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_Vulkan_LoadLibrary`](../../docs/core_catalog/bindings/image.lm2#L10125):**

  ```lm2
  image.gpu\sdl\Vulkan_LoadLibrary(input_path)
  ```

  <a id="worked-capi_13a030c667f565b5"></a>
  **Пример на LMX · `SDL_Vulkan_LoadLibrary`**

  Сохраним ответ `Vulkan_LoadLibrary` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool image.gpu\sdl\Vulkan_LoadLibrary(path)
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

  Источник: [SDL_vulkan.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_vulkan.h&lang=ru#line-83) · [LMX adapter: image.lm2:10118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10118) · [SDL_vulkan.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_vulkan.h&lang=ru#line-133) · [LMX adapter: image.lm2:10118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10118)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_13a030c667f565b5).

  <a id="reading-method-capi_13a030c667f565b5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\Vulkan_UnloadLibrary`](../../docs/core_catalog/bindings/image.lm2#L46313)

  Выгрузите библиотеку Vulkan, ранее загруженную SDL_Vulkan_LoadLibrary().

  **Форма вызова [`SDL_Vulkan_UnloadLibrary`](../../docs/core_catalog/bindings/image.lm2#L46313):**

  ```lm2
  image.gpu\sdl\Vulkan_UnloadLibrary()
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

  Источник: [SDL_vulkan.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_vulkan.h&lang=ru#line-156) · [LMX adapter: image.lm2:46308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46308) · [SDL_vulkan.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_vulkan.h&lang=ru#line-176) · [LMX adapter: image.lm2:46308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46308)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c06199c5d4f35b81).

  <a id="reading-method-capi_c06199c5d4f35b81"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\eglBindAPI`](../../docs/core_catalog/bindings/image.lm2#L4637)

  **Форма вызова [`eglBindAPI`](../../docs/core_catalog/bindings/image.lm2#L4637):**

  ```lm2
  image.gpu\sdl\eglBindAPI(input_api)
  ```

  Источник: [SDL_egl.h:751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-751) · [LMX adapter: image.lm2:4632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4632) · [eglBindAPI.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglBindAPI.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_02ff8a4d25b10983).

  <a id="reading-method-capi_02ff8a4d25b10983"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglBindTexImage`](../../docs/core_catalog/bindings/image.lm2#L11063)

  **Форма вызова [`eglBindTexImage`](../../docs/core_catalog/bindings/image.lm2#L11063):**

  ```lm2
  image.gpu\sdl\eglBindTexImage(input_dpy input_surface input_buffer)
  ```

  Источник: [SDL_egl.h:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-705) · [LMX adapter: image.lm2:11054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11054) · [eglBindTexImage.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglBindTexImage.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_acdd6a7035213800).

  <a id="reading-method-capi_acdd6a7035213800"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglBindWaylandDisplayWL`](../../docs/core_catalog/bindings/image.lm2#L11858)

  **Форма вызова [`eglBindWaylandDisplayWL`](../../docs/core_catalog/bindings/image.lm2#L11858):**

  ```lm2
  image.gpu\sdl\eglBindWaylandDisplayWL(input_dpy input_display)
  ```

  Источник: [SDL_egl.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2333) · [LMX adapter: image.lm2:11851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11851) · [egl.xml:2033](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2033)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_28e82c32f1599d79).

  <a id="reading-method-capi_28e82c32f1599d79"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglChooseConfig`](../../docs/core_catalog/bindings/image.lm2#L11846)

  **Форма вызова [`eglChooseConfig`](../../docs/core_catalog/bindings/image.lm2#L11846):**

  ```lm2
  image.gpu\sdl\eglChooseConfig(input_dpy input_attrib_list input_configs input_config_size input_num_config)
  ```

  Источник: [SDL_egl.h:657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-657) · [LMX adapter: image.lm2:11829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11829) · [eglChooseConfig.xml:55](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglChooseConfig.xml#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8b67e40ca8786a7b).

  <a id="reading-method-capi_8b67e40ca8786a7b"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglClientSignalSyncEXT`](../../docs/core_catalog/bindings/image.lm2#L11520)

  **Форма вызова [`eglClientSignalSyncEXT`](../../docs/core_catalog/bindings/image.lm2#L11520):**

  ```lm2
  image.gpu\sdl\eglClientSignalSyncEXT(input_dpy input_sync input_attrib_list)
  ```

  Источник: [SDL_egl.h:1496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1496) · [LMX adapter: image.lm2:11511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11511)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9cf1637caff23144).

  <a id="reading-method-capi_9cf1637caff23144"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglClientWaitSync`](../../docs/core_catalog/bindings/image.lm2#L11490)

  **Форма вызова [`eglClientWaitSync`](../../docs/core_catalog/bindings/image.lm2#L11490):**

  ```lm2
  image.gpu\sdl\eglClientWaitSync(input_dpy input_sync input_flags input_timeout)
  ```

  Источник: [SDL_egl.h:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-853) · [LMX adapter: image.lm2:11479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11479) · [egl.xml:1167](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1167)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_99d9b2d8d7cf793d).

  <a id="reading-method-capi_99d9b2d8d7cf793d"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglClientWaitSyncKHR`](../../docs/core_catalog/bindings/image.lm2#L11444)

  **Форма вызова [`eglClientWaitSyncKHR`](../../docs/core_catalog/bindings/image.lm2#L11444):**

  ```lm2
  image.gpu\sdl\eglClientWaitSyncKHR(input_dpy input_sync input_flags input_timeout)
  ```

  Источник: [SDL_egl.h:1010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1010) · [LMX adapter: image.lm2:11433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11433) · [egl.xml:1174](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1174)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_73e4648a7988e49d).

  <a id="reading-method-capi_73e4648a7988e49d"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglClientWaitSyncNV`](../../docs/core_catalog/bindings/image.lm2#L11906)

  **Форма вызова [`eglClientWaitSyncNV`](../../docs/core_catalog/bindings/image.lm2#L11906):**

  ```lm2
  image.gpu\sdl\eglClientWaitSyncNV(input_sync input_flags input_timeout)
  ```

  Источник: [SDL_egl.h:2280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2280) · [LMX adapter: image.lm2:11897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11897) · [egl.xml:1182](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1182)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d3640ea2667cd59d).

  <a id="reading-method-capi_d3640ea2667cd59d"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCompositorSetContextAttributesEXT`](../../docs/core_catalog/bindings/image.lm2#L11989)

  **Форма вызова [`eglCompositorSetContextAttributesEXT`](../../docs/core_catalog/bindings/image.lm2#L11989):**

  ```lm2
  image.gpu\sdl\eglCompositorSetContextAttributesEXT(input_external_ref_id input_context_attributes input_num_entries)
  ```

  Источник: [SDL_egl.h:1515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1515) · [LMX adapter: image.lm2:11979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11979) · [egl.xml:2000](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2000)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e66565d37613f046).

  <a id="reading-method-capi_e66565d37613f046"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCompositorSetContextListEXT`](../../docs/core_catalog/bindings/image.lm2#L45673)

  **Форма вызова [`eglCompositorSetContextListEXT`](../../docs/core_catalog/bindings/image.lm2#L45673):**

  ```lm2
  image.gpu\sdl\eglCompositorSetContextListEXT(input_external_ref_ids input_num_entries)
  ```

  Источник: [SDL_egl.h:1514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1514) · [LMX adapter: image.lm2:45666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45666) · [egl.xml:1995](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1995)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2cfdd9b639b12574).

  <a id="reading-method-capi_2cfdd9b639b12574"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCompositorSetSizeEXT`](../../docs/core_catalog/bindings/image.lm2#L4677)

  **Форма вызова [`eglCompositorSetSizeEXT`](../../docs/core_catalog/bindings/image.lm2#L4677):**

  ```lm2
  image.gpu\sdl\eglCompositorSetSizeEXT(input_external_win_id input_width input_height)
  ```

  Источник: [SDL_egl.h:1519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1519) · [LMX adapter: image.lm2:4670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4670) · [egl.xml:2022](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2022)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_24b4406c7edf4399).

  <a id="reading-method-capi_24b4406c7edf4399"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCopyBuffers`](../../docs/core_catalog/bindings/image.lm2#L11034)

  **Форма вызова [`eglCopyBuffers`](../../docs/core_catalog/bindings/image.lm2#L11034):**

  ```lm2
  image.gpu\sdl\eglCopyBuffers(input_dpy input_surface input_target)
  ```

  Источник: [SDL_egl.h:658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-658) · [LMX adapter: image.lm2:11025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11025)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c37e95e2b34b0d90).

  <a id="reading-method-capi_c37e95e2b34b0d90"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglDebugMessageControlKHR`](../../docs/core_catalog/bindings/image.lm2#L10176)

  **Форма вызова [`eglDebugMessageControlKHR`](../../docs/core_catalog/bindings/image.lm2#L10176):**

  ```lm2
  image.gpu\sdl\eglDebugMessageControlKHR(input_callback input_attrib_list)
  ```

  Источник: [SDL_egl.h:981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-981) · [LMX adapter: image.lm2:10169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10169) · [egl.xml:1342](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1342)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_98571b849c3c91b5).

  <a id="reading-method-capi_98571b849c3c91b5"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglDupNativeFenceFDANDROID`](../../docs/core_catalog/bindings/image.lm2#L11400)

  **Форма вызова [`eglDupNativeFenceFDANDROID`](../../docs/core_catalog/bindings/image.lm2#L11400):**

  ```lm2
  image.gpu\sdl\eglDupNativeFenceFDANDROID(input_dpy input_sync)
  ```

  Источник: [SDL_egl.h:1407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1407) · [LMX adapter: image.lm2:11393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11393)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5f7cd0661362d713).

  <a id="reading-method-capi_5f7cd0661362d713"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglExportDMABUFImageMESA`](../../docs/core_catalog/bindings/image.lm2#L10548)

  **Форма вызова [`eglExportDMABUFImageMESA`](../../docs/core_catalog/bindings/image.lm2#L10548):**

  ```lm2
  image.gpu\sdl\eglExportDMABUFImageMESA(input_dpy input_image input_fds input_strides input_offsets)
  ```

  Источник: [SDL_egl.h:1956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1956) · [LMX adapter: image.lm2:10536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10536) · [egl.xml:1393](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1393)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_352ca68283566aa5).

  <a id="reading-method-capi_352ca68283566aa5"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglExportDMABUFImageQueryMESA`](../../docs/core_catalog/bindings/image.lm2#L10565)

  **Форма вызова [`eglExportDMABUFImageQueryMESA`](../../docs/core_catalog/bindings/image.lm2#L10565):**

  ```lm2
  image.gpu\sdl\eglExportDMABUFImageQueryMESA(input_dpy input_image input_fourcc input_num_planes input_modifiers)
  ```

  Источник: [SDL_egl.h:1955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1955) · [LMX adapter: image.lm2:10553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10553) · [egl.xml:1401](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1401)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3de6e5d21d1d9b4b).

  <a id="reading-method-capi_3de6e5d21d1d9b4b"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglExportDRMImageMESA`](../../docs/core_catalog/bindings/image.lm2#L10531)

  **Форма вызова [`eglExportDRMImageMESA`](../../docs/core_catalog/bindings/image.lm2#L10531):**

  ```lm2
  image.gpu\sdl\eglExportDRMImageMESA(input_dpy input_image input_name input_handle input_stride)
  ```

  Источник: [SDL_egl.h:1946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1946) · [LMX adapter: image.lm2:10520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10520) · [egl.xml:1409](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1409)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bc99abc5b933bb6d).

  <a id="reading-method-capi_bc99abc5b933bb6d"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglFenceNV`](../../docs/core_catalog/bindings/image.lm2#L4627)

  **Форма вызова [`eglFenceNV`](../../docs/core_catalog/bindings/image.lm2#L4627):**

  ```lm2
  image.gpu\sdl\eglFenceNV(input_sync)
  ```

  Источник: [SDL_egl.h:2279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2279) · [LMX adapter: image.lm2:4617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4617)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1e8d2965dcf8c0be).

  <a id="reading-method-capi_1e8d2965dcf8c0be"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglGetCompositorTimingANDROID`](../../docs/core_catalog/bindings/image.lm2#L11203)

  **Форма вызова [`eglGetCompositorTimingANDROID`](../../docs/core_catalog/bindings/image.lm2#L11203):**

  ```lm2
  image.gpu\sdl\eglGetCompositorTimingANDROID(input_dpy input_surface input_numTimestamps input_names input_values)
  ```

  Источник: [SDL_egl.h:1378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1378) · [LMX adapter: image.lm2:11189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11189) · [egl.xml:1595](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1595)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_094b715e8147cc7c).

  <a id="reading-method-capi_094b715e8147cc7c"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglGetCompositorTimingSupportedANDROID`](../../docs/core_catalog/bindings/image.lm2#L11083)

  **Форма вызова [`eglGetCompositorTimingSupportedANDROID`](../../docs/core_catalog/bindings/image.lm2#L11083):**

  ```lm2
  image.gpu\sdl\eglGetCompositorTimingSupportedANDROID(input_dpy input_surface input_name)
  ```

  Источник: [SDL_egl.h:1377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1377) · [LMX adapter: image.lm2:11074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11074) · [egl.xml:1589](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1589)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_463b11863bb588ba).

  <a id="reading-method-capi_463b11863bb588ba"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglGetConfigAttrib`](../../docs/core_catalog/bindings/image.lm2#L10302)

  **Форма вызова [`eglGetConfigAttrib`](../../docs/core_catalog/bindings/image.lm2#L10302):**

  ```lm2
  image.gpu\sdl\eglGetConfigAttrib(input_dpy input_config input_attribute input_value)
  ```

  Источник: [SDL_egl.h:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-665) · [LMX adapter: image.lm2:10291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10291) · [eglGetConfigAttrib.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglGetConfigAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4c8d39630269c996).

  <a id="reading-method-capi_4c8d39630269c996"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglGetConfigs`](../../docs/core_catalog/bindings/image.lm2#L11728)

  **Форма вызова [`eglGetConfigs`](../../docs/core_catalog/bindings/image.lm2#L11728):**

  ```lm2
  image.gpu\sdl\eglGetConfigs(input_dpy input_configs input_config_size input_num_config)
  ```

  Источник: [SDL_egl.h:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-666) · [LMX adapter: image.lm2:11717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11717) · [eglGetConfigs.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglGetConfigs.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7adc493f897365f7).

  <a id="reading-method-capi_7adc493f897365f7"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglGetCurrentContext`](../../docs/core_catalog/bindings/image.lm2#L45907)

  **Форма вызова [`eglGetCurrentContext`](../../docs/core_catalog/bindings/image.lm2#L45907):**

  ```lm2
  image.gpu\sdl\eglGetCurrentContext()
  ```

  Источник: [SDL_egl.h:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-787) · [LMX adapter: image.lm2:45902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45902)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ab5a3a363a74aa45).

  <a id="reading-method-capi_ab5a3a363a74aa45"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglGetCurrentDisplay`](../../docs/core_catalog/bindings/image.lm2#L45915)

  **Форма вызова [`eglGetCurrentDisplay`](../../docs/core_catalog/bindings/image.lm2#L45915):**

  ```lm2
  image.gpu\sdl\eglGetCurrentDisplay()
  ```

  Источник: [SDL_egl.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-667) · [LMX adapter: image.lm2:45910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45910)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_54ee7147a83a1121).

  <a id="reading-method-capi_54ee7147a83a1121"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglGetDisplay`](../../docs/core_catalog/bindings/image.lm2#L4612)

  **Форма вызова [`eglGetDisplay`](../../docs/core_catalog/bindings/image.lm2#L4612):**

  ```lm2
  image.gpu\sdl\eglGetDisplay(input_display_id)
  ```

  Источник: [SDL_egl.h:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-669) · [LMX adapter: image.lm2:4607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4607) · [egl.xml:1445](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1445)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9e3275b578cadc97).

  <a id="reading-method-capi_9e3275b578cadc97"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglGetDisplayDriverConfig`](../../docs/core_catalog/bindings/image.lm2#L4593)

  **Форма вызова [`eglGetDisplayDriverConfig`](../../docs/core_catalog/bindings/image.lm2#L4593):**

  ```lm2
  image.gpu\sdl\eglGetDisplayDriverConfig(input_dpy)
  ```

  Источник: [SDL_egl.h:1975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1975) · [LMX adapter: image.lm2:4588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4588)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_42c148a00f9aca83).

  <a id="reading-method-capi_42c148a00f9aca83"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglGetDisplayDriverName`](../../docs/core_catalog/bindings/image.lm2#L4602)

  **Форма вызова [`eglGetDisplayDriverName`](../../docs/core_catalog/bindings/image.lm2#L4602):**

  ```lm2
  image.gpu\sdl\eglGetDisplayDriverName(input_dpy)
  ```

  Источник: [SDL_egl.h:1976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1976) · [LMX adapter: image.lm2:4597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4597)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_91854af948eca44e).

  <a id="reading-method-capi_91854af948eca44e"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglGetError`](../../docs/core_catalog/bindings/image.lm2#L45931)

  **Форма вызова [`eglGetError`](../../docs/core_catalog/bindings/image.lm2#L45931):**

  ```lm2
  image.gpu\sdl\eglGetError()
  ```

  Источник: [SDL_egl.h:670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-670) · [LMX adapter: image.lm2:45926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45926)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e85821253b9e5969).

  <a id="reading-method-capi_e85821253b9e5969"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglGetFrameTimestampSupportedANDROID`](../../docs/core_catalog/bindings/image.lm2#L11096)

  **Форма вызова [`eglGetFrameTimestampSupportedANDROID`](../../docs/core_catalog/bindings/image.lm2#L11096):**

  ```lm2
  image.gpu\sdl\eglGetFrameTimestampSupportedANDROID(input_dpy input_surface input_timestamp)
  ```

  Источник: [SDL_egl.h:1380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1380) · [LMX adapter: image.lm2:11087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11087) · [egl.xml:1609](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1609)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5197d802c32c6150).

  <a id="reading-method-capi_5197d802c32c6150"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglGetFrameTimestampsANDROID`](../../docs/core_catalog/bindings/image.lm2#L11254)

  **Форма вызова [`eglGetFrameTimestampsANDROID`](../../docs/core_catalog/bindings/image.lm2#L11254):**

  ```lm2
  image.gpu\sdl\eglGetFrameTimestampsANDROID(input_dpy input_surface input_frameId input_numTimestamps input_timestamps input_values)
  ```

  Источник: [SDL_egl.h:1381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1381) · [LMX adapter: image.lm2:11238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11238) · [egl.xml:1615](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1615)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d5aa11ab7f5dd62c).

  <a id="reading-method-capi_d5aa11ab7f5dd62c"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglGetMscRateANGLE`](../../docs/core_catalog/bindings/image.lm2#L11313)

  **Форма вызова [`eglGetMscRateANGLE`](../../docs/core_catalog/bindings/image.lm2#L11313):**

  ```lm2
  image.gpu\sdl\eglGetMscRateANGLE(input_dpy input_surface input_numerator input_denominator)
  ```

  Источник: [SDL_egl.h:1451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1451) · [LMX adapter: image.lm2:11303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11303) · [egl.xml:1460](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1460)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a59b65810a58003f).

  <a id="reading-method-capi_a59b65810a58003f"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglGetNativeClientBufferANDROID`](../../docs/core_catalog/bindings/image.lm2#L48145)

  **Форма вызова [`eglGetNativeClientBufferANDROID`](../../docs/core_catalog/bindings/image.lm2#L48145):**

  ```lm2
  image.gpu\sdl\eglGetNativeClientBufferANDROID(input_buffer)
  ```

  Источник: [SDL_egl.h:1390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1390) · [LMX adapter: image.lm2:48140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48140) · [egl.xml:1467](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1467)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5c5d4deb6204f75b).

  <a id="reading-method-capi_5c5d4deb6204f75b"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglGetNextFrameIdANDROID`](../../docs/core_catalog/bindings/image.lm2#L11327)

  **Форма вызова [`eglGetNextFrameIdANDROID`](../../docs/core_catalog/bindings/image.lm2#L11327):**

  ```lm2
  image.gpu\sdl\eglGetNextFrameIdANDROID(input_dpy input_surface input_frameId)
  ```

  Источник: [SDL_egl.h:1379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1379) · [LMX adapter: image.lm2:11318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11318) · [egl.xml:1603](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1603)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6b4f8eb1a017d47a).

  <a id="reading-method-capi_6b4f8eb1a017d47a"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglGetOutputLayersEXT`](../../docs/core_catalog/bindings/image.lm2#L11783)

  **Форма вызова [`eglGetOutputLayersEXT`](../../docs/core_catalog/bindings/image.lm2#L11783):**

  ```lm2
  image.gpu\sdl\eglGetOutputLayersEXT(input_dpy input_attrib_list input_layers input_max_layers input_num_layers)
  ```

  Источник: [SDL_egl.h:1717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1717) · [LMX adapter: image.lm2:11770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11770) · [egl.xml:1471](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1471)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dfa941e5d1410ce4).

  <a id="reading-method-capi_dfa941e5d1410ce4"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglGetOutputPortsEXT`](../../docs/core_catalog/bindings/image.lm2#L11801)

  **Форма вызова [`eglGetOutputPortsEXT`](../../docs/core_catalog/bindings/image.lm2#L11801):**

  ```lm2
  image.gpu\sdl\eglGetOutputPortsEXT(input_dpy input_attrib_list input_ports input_max_ports input_num_ports)
  ```

  Источник: [SDL_egl.h:1718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1718) · [LMX adapter: image.lm2:11788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11788) · [egl.xml:1479](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1479)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_64c68904a6b7749e).

  <a id="reading-method-capi_64c68904a6b7749e"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglGetPlatformDisplay`](../../docs/core_catalog/bindings/image.lm2#L11934)

  **Форма вызова [`eglGetPlatformDisplay`](../../docs/core_catalog/bindings/image.lm2#L11934):**

  ```lm2
  image.gpu\sdl\eglGetPlatformDisplay(input_platform input_native_display input_attrib_list)
  ```

  Источник: [SDL_egl.h:857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-857) · [LMX adapter: image.lm2:11925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11925) · [eglGetPlatformDisplay.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglGetPlatformDisplay.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9432aca6bfeb9bbd).

  <a id="reading-method-capi_9432aca6bfeb9bbd"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglGetPlatformDisplayEXT`](../../docs/core_catalog/bindings/image.lm2#L11948)

  **Форма вызова [`eglGetPlatformDisplayEXT`](../../docs/core_catalog/bindings/image.lm2#L11948):**

  ```lm2
  image.gpu\sdl\eglGetPlatformDisplayEXT(input_platform input_native_display input_attrib_list)
  ```

  Источник: [SDL_egl.h:1754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1754) · [LMX adapter: image.lm2:11939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11939) · [egl.xml:1493](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1493)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_21909c6637748dac).

  <a id="reading-method-capi_21909c6637748dac"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglGetProcAddress`](../../docs/core_catalog/bindings/image.lm2#L10134)

  **Форма вызова [`eglGetProcAddress`](../../docs/core_catalog/bindings/image.lm2#L10134):**

  ```lm2
  image.gpu\sdl\eglGetProcAddress(input_procname)
  ```

  Источник: [SDL_egl.h:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-671) · [LMX adapter: image.lm2:10129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10129) · [egl.xml:1499](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1499)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_52d0bdfee9a587d9).

  <a id="reading-method-capi_52d0bdfee9a587d9"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglGetStreamFileDescriptorKHR`](../../docs/core_catalog/bindings/image.lm2#L10736)

  **Форма вызова [`eglGetStreamFileDescriptorKHR`](../../docs/core_catalog/bindings/image.lm2#L10736):**

  ```lm2
  image.gpu\sdl\eglGetStreamFileDescriptorKHR(input_dpy input_stream)
  ```

  Источник: [SDL_egl.h:1254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1254) · [LMX adapter: image.lm2:10729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10729)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5d67df6de337c54e).

  <a id="reading-method-capi_5d67df6de337c54e"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglGetSyncAttrib`](../../docs/core_catalog/bindings/image.lm2#L11506)

  **Форма вызова [`eglGetSyncAttrib`](../../docs/core_catalog/bindings/image.lm2#L11506):**

  ```lm2
  image.gpu\sdl\eglGetSyncAttrib(input_dpy input_sync input_attribute input_value)
  ```

  Источник: [SDL_egl.h:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-854) · [LMX adapter: image.lm2:11495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11495) · [egl.xml:1508](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1508)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6410fe2e956a774a).

  <a id="reading-method-capi_6410fe2e956a774a"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglGetSyncAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L11460)

  **Форма вызова [`eglGetSyncAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L11460):**

  ```lm2
  image.gpu\sdl\eglGetSyncAttribKHR(input_dpy input_sync input_attribute input_value)
  ```

  Источник: [SDL_egl.h:1011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1011) · [LMX adapter: image.lm2:11449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11449) · [egl.xml:1515](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1515)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_724b889b7a70ce6d).

  <a id="reading-method-capi_724b889b7a70ce6d"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglGetSyncAttribNV`](../../docs/core_catalog/bindings/image.lm2#L11920)

  **Форма вызова [`eglGetSyncAttribNV`](../../docs/core_catalog/bindings/image.lm2#L11920):**

  ```lm2
  image.gpu\sdl\eglGetSyncAttribNV(input_sync input_attribute input_value)
  ```

  Источник: [SDL_egl.h:2282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2282) · [LMX adapter: image.lm2:11911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11911) · [egl.xml:1522](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1522)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cc6045eb88ee89cb).

  <a id="reading-method-capi_cc6045eb88ee89cb"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglGetSystemTimeFrequencyNV`](../../docs/core_catalog/bindings/image.lm2#L45939)

  **Форма вызова [`eglGetSystemTimeFrequencyNV`](../../docs/core_catalog/bindings/image.lm2#L45939):**

  ```lm2
  image.gpu\sdl\eglGetSystemTimeFrequencyNV()
  ```

  Источник: [SDL_egl.h:2294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2294) · [LMX adapter: image.lm2:45934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45934)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5844014b1a6080c8).

  <a id="reading-method-capi_5844014b1a6080c8"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglGetSystemTimeNV`](../../docs/core_catalog/bindings/image.lm2#L45944)

  **Форма вызова [`eglGetSystemTimeNV`](../../docs/core_catalog/bindings/image.lm2#L45944):**

  ```lm2
  image.gpu\sdl\eglGetSystemTimeNV()
  ```

  Источник: [SDL_egl.h:2295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2295) · [LMX adapter: image.lm2:45934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45934)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_31568d14dd3f5e8c).

  <a id="reading-method-capi_31568d14dd3f5e8c"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglLabelObjectKHR`](../../docs/core_catalog/bindings/image.lm2#L11564)

  **Форма вызова [`eglLabelObjectKHR`](../../docs/core_catalog/bindings/image.lm2#L11564):**

  ```lm2
  image.gpu\sdl\eglLabelObjectKHR(input_display input_objectType input_object input_label)
  ```

  Источник: [SDL_egl.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-983) · [LMX adapter: image.lm2:11553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11553) · [egl.xml:1540](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1540)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8b1c41703cb9110d).

  <a id="reading-method-capi_8b1c41703cb9110d"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglMakeCurrent`](../../docs/core_catalog/bindings/image.lm2#L11049)

  **Форма вызова [`eglMakeCurrent`](../../docs/core_catalog/bindings/image.lm2#L11049):**

  ```lm2
  image.gpu\sdl\eglMakeCurrent(input_dpy input_draw input_read input_ctx)
  ```

  Источник: [SDL_egl.h:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-673) · [LMX adapter: image.lm2:11039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11039) · [eglMakeCurrent.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglMakeCurrent.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_774ae5dfcc26c862).

  <a id="reading-method-capi_774ae5dfcc26c862"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglOutputLayerAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L10607)

  **Форма вызова [`eglOutputLayerAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L10607):**

  ```lm2
  image.gpu\sdl\eglOutputLayerAttribEXT(input_dpy input_layer input_attribute input_value)
  ```

  Источник: [SDL_egl.h:1719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1719) · [LMX adapter: image.lm2:10596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10596) · [egl.xml:1560](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1560)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ca433c8c33a43473).

  <a id="reading-method-capi_ca433c8c33a43473"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglOutputPortAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L10653)

  **Форма вызова [`eglOutputPortAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L10653):**

  ```lm2
  image.gpu\sdl\eglOutputPortAttribEXT(input_dpy input_port input_attribute input_value)
  ```

  Источник: [SDL_egl.h:1722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1722) · [LMX adapter: image.lm2:10642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10642) · [egl.xml:1567](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1567)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4430342bed1c90ff).

  <a id="reading-method-capi_4430342bed1c90ff"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglPostSubBufferNV`](../../docs/core_catalog/bindings/image.lm2#L11128)

  **Форма вызова [`eglPostSubBufferNV`](../../docs/core_catalog/bindings/image.lm2#L11128):**

  ```lm2
  image.gpu\sdl\eglPostSubBufferNV(input_dpy input_surface input_x input_y input_width input_height)
  ```

  Источник: [SDL_egl.h:2064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2064) · [LMX adapter: image.lm2:11116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11116) · [egl.xml:1574](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1574)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_37d04b1e6e173cc4).

  <a id="reading-method-capi_37d04b1e6e173cc4"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQueryAPI`](../../docs/core_catalog/bindings/image.lm2#L45923)

  **Форма вызова [`eglQueryAPI`](../../docs/core_catalog/bindings/image.lm2#L45923):**

  ```lm2
  image.gpu\sdl\eglQueryAPI()
  ```

  Источник: [SDL_egl.h:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-752) · [LMX adapter: image.lm2:45918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45918)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8ed0edb11bff6bbe).

  <a id="reading-method-capi_8ed0edb11bff6bbe"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQueryContext`](../../docs/core_catalog/bindings/image.lm2#L10480)

  **Форма вызова [`eglQueryContext`](../../docs/core_catalog/bindings/image.lm2#L10480):**

  ```lm2
  image.gpu\sdl\eglQueryContext(input_dpy input_ctx input_attribute input_value)
  ```

  Источник: [SDL_egl.h:674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-674) · [LMX adapter: image.lm2:10469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10469) · [eglQueryContext.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglQueryContext.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_98f121e519c96138).

  <a id="reading-method-capi_98f121e519c96138"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQueryDebugKHR`](../../docs/core_catalog/bindings/image.lm2#L11960)

  **Форма вызова [`eglQueryDebugKHR`](../../docs/core_catalog/bindings/image.lm2#L11960):**

  ```lm2
  image.gpu\sdl\eglQueryDebugKHR(input_attribute input_value)
  ```

  Источник: [SDL_egl.h:982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-982) · [LMX adapter: image.lm2:11953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11953) · [egl.xml:1634](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1634)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_06f5f8f3304237e8).

  <a id="reading-method-capi_06f5f8f3304237e8"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQueryDeviceAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L10219)

  **Форма вызова [`eglQueryDeviceAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L10219):**

  ```lm2
  image.gpu\sdl\eglQueryDeviceAttribEXT(input_device input_attribute input_value)
  ```

  Источник: [SDL_egl.h:1548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1548) · [LMX adapter: image.lm2:10210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10210) · [egl.xml:1639](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1639)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4f4e8a32203bb723).

  <a id="reading-method-capi_4f4e8a32203bb723"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQueryDeviceBinaryEXT`](../../docs/core_catalog/bindings/image.lm2#L10205)

  **Форма вызова [`eglQueryDeviceBinaryEXT`](../../docs/core_catalog/bindings/image.lm2#L10205):**

  ```lm2
  image.gpu\sdl\eglQueryDeviceBinaryEXT(input_device input_name input_max_size input_value input_size)
  ```

  Источник: [SDL_egl.h:1583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1583) · [LMX adapter: image.lm2:10193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10193) · [egl.xml:2085](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2085)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bc87f8bc8e3115f1).

  <a id="reading-method-capi_bc87f8bc8e3115f1"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQueryDeviceStringEXT`](../../docs/core_catalog/bindings/image.lm2#L10188)

  **Форма вызова [`eglQueryDeviceStringEXT`](../../docs/core_catalog/bindings/image.lm2#L10188):**

  ```lm2
  image.gpu\sdl\eglQueryDeviceStringEXT(input_device input_name)
  ```

  Источник: [SDL_egl.h:1549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1549) · [LMX adapter: image.lm2:10181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10181) · [egl.xml:1645](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1645)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_28d6363a7fee9a95).

  <a id="reading-method-capi_28d6363a7fee9a95"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQueryDevicesEXT`](../../docs/core_catalog/bindings/image.lm2#L11974)

  **Форма вызова [`eglQueryDevicesEXT`](../../docs/core_catalog/bindings/image.lm2#L11974):**

  ```lm2
  image.gpu\sdl\eglQueryDevicesEXT(input_max_devices input_devices input_num_devices)
  ```

  Источник: [SDL_egl.h:1550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1550) · [LMX adapter: image.lm2:11965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11965) · [egl.xml:1650](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1650)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_584dc2cdc15921d2).

  <a id="reading-method-capi_584dc2cdc15921d2"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQueryDisplayAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L11677)

  **Форма вызова [`eglQueryDisplayAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L11677):**

  ```lm2
  image.gpu\sdl\eglQueryDisplayAttribEXT(input_dpy input_attribute input_value)
  ```

  Источник: [SDL_egl.h:1551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1551) · [LMX adapter: image.lm2:11668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11668) · [egl.xml:1656](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1656)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7a9bcc98d12ec94e).

  <a id="reading-method-capi_7a9bcc98d12ec94e"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQueryDisplayAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L11697)

  **Форма вызова [`eglQueryDisplayAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L11697):**

  ```lm2
  image.gpu\sdl\eglQueryDisplayAttribKHR(input_dpy input_name input_value)
  ```

  Источник: [SDL_egl.h:992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-992) · [LMX adapter: image.lm2:11688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11688) · [egl.xml:1663](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1663)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5752b2c7fe9ebaa0).

  <a id="reading-method-capi_5752b2c7fe9ebaa0"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQueryDisplayAttribNV`](../../docs/core_catalog/bindings/image.lm2#L11684)

  **Форма вызова [`eglQueryDisplayAttribNV`](../../docs/core_catalog/bindings/image.lm2#L11684):**

  ```lm2
  image.gpu\sdl\eglQueryDisplayAttribNV(input_dpy input_attribute input_value)
  ```

  Источник: [SDL_egl.h:2183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2183) · [LMX adapter: image.lm2:11668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11668) · [egl.xml:1669](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1669)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bd4ebbb615eafef9).

  <a id="reading-method-capi_bd4ebbb615eafef9"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQueryDmaBufFormatsEXT`](../../docs/core_catalog/bindings/image.lm2#L11712)

  **Форма вызова [`eglQueryDmaBufFormatsEXT`](../../docs/core_catalog/bindings/image.lm2#L11712):**

  ```lm2
  image.gpu\sdl\eglQueryDmaBufFormatsEXT(input_dpy input_max_formats input_formats input_num_formats)
  ```

  Источник: [SDL_egl.h:1677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1677) · [LMX adapter: image.lm2:11702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11702) · [egl.xml:1676](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1676)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d79880b85aa41c4c).

  <a id="reading-method-capi_d79880b85aa41c4c"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQueryDmaBufModifiersEXT`](../../docs/core_catalog/bindings/image.lm2#L11663)

  **Форма вызова [`eglQueryDmaBufModifiersEXT`](../../docs/core_catalog/bindings/image.lm2#L11663):**

  ```lm2
  image.gpu\sdl\eglQueryDmaBufModifiersEXT(input_dpy input_format input_max_modifiers input_modifiers input_external_only input_num_modifiers)
  ```

  Источник: [SDL_egl.h:1678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1678) · [LMX adapter: image.lm2:11649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11649) · [egl.xml:1683](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1683)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c8705e521907f6d3).

  <a id="reading-method-capi_c8705e521907f6d3"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQueryNativeDisplayNV`](../../docs/core_catalog/bindings/image.lm2#L11740)

  **Форма вызова [`eglQueryNativeDisplayNV`](../../docs/core_catalog/bindings/image.lm2#L11740):**

  ```lm2
  image.gpu\sdl\eglQueryNativeDisplayNV(input_dpy input_display_id)
  ```

  Источник: [SDL_egl.h:2049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2049) · [LMX adapter: image.lm2:11733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11733) · [egl.xml:1692](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1692)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6215f27a607ce014).

  <a id="reading-method-capi_6215f27a607ce014"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQueryNativePixmapNV`](../../docs/core_catalog/bindings/image.lm2#L11268)

  **Форма вызова [`eglQueryNativePixmapNV`](../../docs/core_catalog/bindings/image.lm2#L11268):**

  ```lm2
  image.gpu\sdl\eglQueryNativePixmapNV(input_dpy input_surf input_pixmap)
  ```

  Источник: [SDL_egl.h:2051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2051) · [LMX adapter: image.lm2:11259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11259) · [egl.xml:1697](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1697)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_71c8724274c6dd3e).

  <a id="reading-method-capi_71c8724274c6dd3e"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQueryOutputLayerAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L10623)

  **Форма вызова [`eglQueryOutputLayerAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L10623):**

  ```lm2
  image.gpu\sdl\eglQueryOutputLayerAttribEXT(input_dpy input_layer input_attribute input_value)
  ```

  Источник: [SDL_egl.h:1720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1720) · [LMX adapter: image.lm2:10612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10612) · [egl.xml:1709](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1709)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_13614f7fff67564b).

  <a id="reading-method-capi_13614f7fff67564b"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQueryOutputLayerStringEXT`](../../docs/core_catalog/bindings/image.lm2#L10591)

  **Форма вызова [`eglQueryOutputLayerStringEXT`](../../docs/core_catalog/bindings/image.lm2#L10591):**

  ```lm2
  image.gpu\sdl\eglQueryOutputLayerStringEXT(input_dpy input_layer input_name)
  ```

  Источник: [SDL_egl.h:1721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1721) · [LMX adapter: image.lm2:10582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10582) · [egl.xml:1716](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1716)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_225c3c5823455319).

  <a id="reading-method-capi_225c3c5823455319"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQueryOutputPortAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L10669)

  **Форма вызова [`eglQueryOutputPortAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L10669):**

  ```lm2
  image.gpu\sdl\eglQueryOutputPortAttribEXT(input_dpy input_port input_attribute input_value)
  ```

  Источник: [SDL_egl.h:1723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1723) · [LMX adapter: image.lm2:10658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10658) · [egl.xml:1722](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1722)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_42cd17d55b4c5b7a).

  <a id="reading-method-capi_42cd17d55b4c5b7a"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQueryOutputPortStringEXT`](../../docs/core_catalog/bindings/image.lm2#L10637)

  **Форма вызова [`eglQueryOutputPortStringEXT`](../../docs/core_catalog/bindings/image.lm2#L10637):**

  ```lm2
  image.gpu\sdl\eglQueryOutputPortStringEXT(input_dpy input_port input_name)
  ```

  Источник: [SDL_egl.h:1724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1724) · [LMX adapter: image.lm2:10628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10628) · [egl.xml:1729](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1729)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_05c074c60018df34).

  <a id="reading-method-capi_05c074c60018df34"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQueryStreamAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L10852)

  **Форма вызова [`eglQueryStreamAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L10852):**

  ```lm2
  image.gpu\sdl\eglQueryStreamAttribKHR(input_dpy input_stream input_attribute input_value)
  ```

  Источник: [SDL_egl.h:1224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1224) · [LMX adapter: image.lm2:10841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10841) · [egl.xml:1742](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1742)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8c6fea6b29387086).

  <a id="reading-method-capi_8c6fea6b29387086"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQueryStreamConsumerEventNV`](../../docs/core_catalog/bindings/image.lm2#L10784)

  **Форма вызова [`eglQueryStreamConsumerEventNV`](../../docs/core_catalog/bindings/image.lm2#L10784):**

  ```lm2
  image.gpu\sdl\eglQueryStreamConsumerEventNV(input_dpy input_stream input_timeout input_event input_aux)
  ```

  Источник: [SDL_egl.h:2090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2090) · [LMX adapter: image.lm2:10771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10771) · [egl.xml:2063](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2063)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b94d2788741d4a2b).

  <a id="reading-method-capi_b94d2788741d4a2b"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQueryStreamKHR`](../../docs/core_catalog/bindings/image.lm2#L10884)

  **Форма вызова [`eglQueryStreamKHR`](../../docs/core_catalog/bindings/image.lm2#L10884):**

  ```lm2
  image.gpu\sdl\eglQueryStreamKHR(input_dpy input_stream input_attribute input_value)
  ```

  Источник: [SDL_egl.h:1207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1207) · [LMX adapter: image.lm2:10873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10873) · [egl.xml:1735](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1735)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_29d89e5146fe58d7).

  <a id="reading-method-capi_29d89e5146fe58d7"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQueryStreamMetadataNV`](../../docs/core_catalog/bindings/image.lm2#L10836)

  **Форма вызова [`eglQueryStreamMetadataNV`](../../docs/core_catalog/bindings/image.lm2#L10836):**

  ```lm2
  image.gpu\sdl\eglQueryStreamMetadataNV(input_dpy input_stream input_name input_n input_offset input_size input_data)
  ```

  Источник: [SDL_egl.h:2185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2185) · [LMX adapter: image.lm2:10821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10821) · [egl.xml:1749](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1749)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ff61588a7d636219).

  <a id="reading-method-capi_ff61588a7d636219"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQueryStreamTimeKHR`](../../docs/core_catalog/bindings/image.lm2#L10868)

  **Форма вызова [`eglQueryStreamTimeKHR`](../../docs/core_catalog/bindings/image.lm2#L10868):**

  ```lm2
  image.gpu\sdl\eglQueryStreamTimeKHR(input_dpy input_stream input_attribute input_value)
  ```

  Источник: [SDL_egl.h:1269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1269) · [LMX adapter: image.lm2:10857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10857) · [egl.xml:1759](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1759)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7f3d4cb47dd5097d).

  <a id="reading-method-capi_7f3d4cb47dd5097d"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQueryStreamu64KHR`](../../docs/core_catalog/bindings/image.lm2#L10900)

  **Форма вызова [`eglQueryStreamu64KHR`](../../docs/core_catalog/bindings/image.lm2#L10900):**

  ```lm2
  image.gpu\sdl\eglQueryStreamu64KHR(input_dpy input_stream input_attribute input_value)
  ```

  Источник: [SDL_egl.h:1208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1208) · [LMX adapter: image.lm2:10889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10889) · [egl.xml:1766](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1766)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_04b0e0acb9ff515e).

  <a id="reading-method-capi_04b0e0acb9ff515e"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQueryString`](../../docs/core_catalog/bindings/image.lm2#L11644)

  **Форма вызова [`eglQueryString`](../../docs/core_catalog/bindings/image.lm2#L11644):**

  ```lm2
  image.gpu\sdl\eglQueryString(input_dpy input_name)
  ```

  Источник: [SDL_egl.h:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-675) · [LMX adapter: image.lm2:11636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11636) · [eglQueryString.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglQueryString.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ee52b00a4ce4a142).

  <a id="reading-method-capi_ee52b00a4ce4a142"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQuerySupportedCompressionRatesEXT`](../../docs/core_catalog/bindings/image.lm2#L10386)

  **Форма вызова [`eglQuerySupportedCompressionRatesEXT`](../../docs/core_catalog/bindings/image.lm2#L10386):**

  ```lm2
  image.gpu\sdl\eglQuerySupportedCompressionRatesEXT(input_dpy input_config input_attrib_list input_rates input_rate_size input_num_rates)
  ```

  Источник: [SDL_egl.h:1846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1846) · [LMX adapter: image.lm2:10371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10371) · [egl.xml:1778](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1778)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_04ed6e04b8567fcd).

  <a id="reading-method-capi_04ed6e04b8567fcd"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQueryWaylandBufferWL`](../../docs/core_catalog/bindings/image.lm2#L11880)

  **Форма вызова [`eglQueryWaylandBufferWL`](../../docs/core_catalog/bindings/image.lm2#L11880):**

  ```lm2
  image.gpu\sdl\eglQueryWaylandBufferWL(input_dpy input_buffer input_attribute input_value)
  ```

  Источник: [SDL_egl.h:2335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2335) · [LMX adapter: image.lm2:11869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11869) · [egl.xml:2043](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2043)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8791fc6d52033524).

  <a id="reading-method-capi_8791fc6d52033524"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglResetStreamNV`](../../docs/core_catalog/bindings/image.lm2#L10701)

  **Форма вызова [`eglResetStreamNV`](../../docs/core_catalog/bindings/image.lm2#L10701):**

  ```lm2
  image.gpu\sdl\eglResetStreamNV(input_dpy input_stream)
  ```

  Источник: [SDL_egl.h:2222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2222) · [LMX adapter: image.lm2:10688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10688)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3bb42adc307cbad4).

  <a id="reading-method-capi_3bb42adc307cbad4"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglSetBlobCacheFuncsANDROID`](../../docs/core_catalog/bindings/image.lm2#L10683)

  **Форма вызова [`eglSetBlobCacheFuncsANDROID`](../../docs/core_catalog/bindings/image.lm2#L10683):**

  ```lm2
  image.gpu\sdl\eglSetBlobCacheFuncsANDROID(input_dpy input_set input_get)
  ```

  Источник: [SDL_egl.h:1327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1327) · [LMX adapter: image.lm2:10674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10674) · [egl.xml:1822](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1822)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a52b91bb2a20eb56).

  <a id="reading-method-capi_a52b91bb2a20eb56"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglSetDamageRegionKHR`](../../docs/core_catalog/bindings/image.lm2#L11298)

  **Форма вызова [`eglSetDamageRegionKHR`](../../docs/core_catalog/bindings/image.lm2#L11298):**

  ```lm2
  image.gpu\sdl\eglSetDamageRegionKHR(input_dpy input_surface input_rects input_n_rects)
  ```

  Источник: [SDL_egl.h:1135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1135) · [LMX adapter: image.lm2:11287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11287) · [egl.xml:1828](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1828)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0c794fb7758c7ad8).

  <a id="reading-method-capi_0c794fb7758c7ad8"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglSetStreamAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L10800)

  **Форма вызова [`eglSetStreamAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L10800):**

  ```lm2
  image.gpu\sdl\eglSetStreamAttribKHR(input_dpy input_stream input_attribute input_value)
  ```

  Источник: [SDL_egl.h:1223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1223) · [LMX adapter: image.lm2:10789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10789) · [egl.xml:1835](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1835)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_46eb99aacb8c6adc).

  <a id="reading-method-capi_46eb99aacb8c6adc"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglSetStreamMetadataNV`](../../docs/core_catalog/bindings/image.lm2#L10934)

  **Форма вызова [`eglSetStreamMetadataNV`](../../docs/core_catalog/bindings/image.lm2#L10934):**

  ```lm2
  image.gpu\sdl\eglSetStreamMetadataNV(input_dpy input_stream input_n input_offset input_size input_data)
  ```

  Источник: [SDL_egl.h:2184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2184) · [LMX adapter: image.lm2:10921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10921) · [egl.xml:1842](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1842)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e5decf05daf5e8cc).

  <a id="reading-method-capi_e5decf05daf5e8cc"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglSignalSyncKHR`](../../docs/core_catalog/bindings/image.lm2#L11414)

  **Форма вызова [`eglSignalSyncKHR`](../../docs/core_catalog/bindings/image.lm2#L11414):**

  ```lm2
  image.gpu\sdl\eglSignalSyncKHR(input_dpy input_sync input_mode)
  ```

  Источник: [SDL_egl.h:1175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1175) · [LMX adapter: image.lm2:11405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11405) · [egl.xml:1851](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1851)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a4ef8b4a12aaf0dc).

  <a id="reading-method-capi_a4ef8b4a12aaf0dc"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglSignalSyncNV`](../../docs/core_catalog/bindings/image.lm2#L11892)

  **Форма вызова [`eglSignalSyncNV`](../../docs/core_catalog/bindings/image.lm2#L11892):**

  ```lm2
  image.gpu\sdl\eglSignalSyncNV(input_sync input_mode)
  ```

  Источник: [SDL_egl.h:2281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2281) · [LMX adapter: image.lm2:11885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11885) · [egl.xml:1857](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1857)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_390c0be95c56aff9).

  <a id="reading-method-capi_390c0be95c56aff9"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglStreamAcquireImageNV`](../../docs/core_catalog/bindings/image.lm2#L10968)

  **Форма вызова [`eglStreamAcquireImageNV`](../../docs/core_catalog/bindings/image.lm2#L10968):**

  ```lm2
  image.gpu\sdl\eglStreamAcquireImageNV(input_dpy input_stream input_pImage input_sync)
  ```

  Источник: [SDL_egl.h:2091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2091) · [LMX adapter: image.lm2:10957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10957)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2b219ae3fbf269aa).

  <a id="reading-method-capi_2b219ae3fbf269aa"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglStreamAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L10816)

  **Форма вызова [`eglStreamAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L10816):**

  ```lm2
  image.gpu\sdl\eglStreamAttribKHR(input_dpy input_stream input_attribute input_value)
  ```

  Источник: [SDL_egl.h:1206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1206) · [LMX adapter: image.lm2:10805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10805) · [egl.xml:1862](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1862)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6f6aa49eb42bf131).

  <a id="reading-method-capi_6f6aa49eb42bf131"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglStreamConsumerAcquireAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L10982)

  **Форма вызова [`eglStreamConsumerAcquireAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L10982):**

  ```lm2
  image.gpu\sdl\eglStreamConsumerAcquireAttribKHR(input_dpy input_stream input_attrib_list)
  ```

  Источник: [SDL_egl.h:1225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1225) · [LMX adapter: image.lm2:10973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10973)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_855233d3db5f5daf).

  <a id="reading-method-capi_855233d3db5f5daf"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglStreamConsumerAcquireKHR`](../../docs/core_catalog/bindings/image.lm2#L10707)

  **Форма вызова [`eglStreamConsumerAcquireKHR`](../../docs/core_catalog/bindings/image.lm2#L10707):**

  ```lm2
  image.gpu\sdl\eglStreamConsumerAcquireKHR(input_dpy input_stream)
  ```

  Источник: [SDL_egl.h:1240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1240) · [LMX adapter: image.lm2:10688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10688)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_67d99719f59b49b6).

  <a id="reading-method-capi_67d99719f59b49b6"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglStreamConsumerGLTextureExternalAttribsNV`](../../docs/core_catalog/bindings/image.lm2#L10989)

  **Форма вызова [`eglStreamConsumerGLTextureExternalAttribsNV`](../../docs/core_catalog/bindings/image.lm2#L10989):**

  ```lm2
  image.gpu\sdl\eglStreamConsumerGLTextureExternalAttribsNV(input_dpy input_stream input_attrib_list)
  ```

  Источник: [SDL_egl.h:2103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2103) · [LMX adapter: image.lm2:10973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10973)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_47baf6dd795c2636).

  <a id="reading-method-capi_47baf6dd795c2636"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglStreamConsumerGLTextureExternalKHR`](../../docs/core_catalog/bindings/image.lm2#L10713)

  **Форма вызова [`eglStreamConsumerGLTextureExternalKHR`](../../docs/core_catalog/bindings/image.lm2#L10713):**

  ```lm2
  image.gpu\sdl\eglStreamConsumerGLTextureExternalKHR(input_dpy input_stream)
  ```

  Источник: [SDL_egl.h:1239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1239) · [LMX adapter: image.lm2:10688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10688)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e8afed72a0428db1).

  <a id="reading-method-capi_e8afed72a0428db1"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglStreamConsumerOutputEXT`](../../docs/core_catalog/bindings/image.lm2#L10766)

  **Форма вызова [`eglStreamConsumerOutputEXT`](../../docs/core_catalog/bindings/image.lm2#L10766):**

  ```lm2
  image.gpu\sdl\eglStreamConsumerOutputEXT(input_dpy input_stream input_layer)
  ```

  Источник: [SDL_egl.h:1800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1800) · [LMX adapter: image.lm2:10757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10757) · [egl.xml:1891](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1891)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b94ffe1c6133cb1d).

  <a id="reading-method-capi_b94ffe1c6133cb1d"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglStreamFlushNV`](../../docs/core_catalog/bindings/image.lm2#L10725)

  **Форма вызова [`eglStreamFlushNV`](../../docs/core_catalog/bindings/image.lm2#L10725):**

  ```lm2
  image.gpu\sdl\eglStreamFlushNV(input_dpy input_stream)
  ```

  Источник: [SDL_egl.h:2153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2153) · [LMX adapter: image.lm2:10688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10688)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1d464b27844a3761).

  <a id="reading-method-capi_1d464b27844a3761"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglStreamImageConsumerConnectNV`](../../docs/core_catalog/bindings/image.lm2#L10952)

  **Форма вызова [`eglStreamImageConsumerConnectNV`](../../docs/core_catalog/bindings/image.lm2#L10952):**

  ```lm2
  image.gpu\sdl\eglStreamImageConsumerConnectNV(input_dpy input_stream input_num_modifiers input_modifiers input_attrib_list)
  ```

  Источник: [SDL_egl.h:2089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2089) · [LMX adapter: image.lm2:10939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10939) · [egl.xml:2055](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2055)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3d65b5f934b4b85a).

  <a id="reading-method-capi_3d65b5f934b4b85a"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglTerminate`](../../docs/core_catalog/bindings/image.lm2#L4584)

  **Форма вызова [`eglTerminate`](../../docs/core_catalog/bindings/image.lm2#L4584):**

  ```lm2
  image.gpu\sdl\eglTerminate(input_dpy)
  ```

  Источник: [SDL_egl.h:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-678) · [LMX adapter: image.lm2:4579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4579) · [eglTerminate.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglTerminate.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_633462e1bcea5d1c).

  <a id="reading-method-capi_633462e1bcea5d1c"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglUnbindWaylandDisplayWL`](../../docs/core_catalog/bindings/image.lm2#L11864)

  **Форма вызова [`eglUnbindWaylandDisplayWL`](../../docs/core_catalog/bindings/image.lm2#L11864):**

  ```lm2
  image.gpu\sdl\eglUnbindWaylandDisplayWL(input_dpy input_display)
  ```

  Источник: [SDL_egl.h:2334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2334) · [LMX adapter: image.lm2:11851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11851) · [egl.xml:2038](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2038)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bfba6186f9744452).

  <a id="reading-method-capi_bfba6186f9744452"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglUnsignalSyncEXT`](../../docs/core_catalog/bindings/image.lm2#L11527)

  **Форма вызова [`eglUnsignalSyncEXT`](../../docs/core_catalog/bindings/image.lm2#L11527):**

  ```lm2
  image.gpu\sdl\eglUnsignalSyncEXT(input_dpy input_sync input_attrib_list)
  ```

  Источник: [SDL_egl.h:1862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1862) · [LMX adapter: image.lm2:11511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11511)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4ea7329d53a067c0).

  <a id="reading-method-capi_4ea7329d53a067c0"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglWaitClient`](../../docs/core_catalog/bindings/image.lm2#L45894)

  **Форма вызова [`eglWaitClient`](../../docs/core_catalog/bindings/image.lm2#L45894):**

  ```lm2
  image.gpu\sdl\eglWaitClient()
  ```

  Источник: [SDL_egl.h:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-755) · [LMX adapter: image.lm2:45884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45884)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3205d64c8342ab79).

  <a id="reading-method-capi_3205d64c8342ab79"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglWaitGL`](../../docs/core_catalog/bindings/image.lm2#L45899)

  **Форма вызова [`eglWaitGL`](../../docs/core_catalog/bindings/image.lm2#L45899):**

  ```lm2
  image.gpu\sdl\eglWaitGL()
  ```

  Источник: [SDL_egl.h:679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-679) · [LMX adapter: image.lm2:45884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45884)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e53c107c7874eeaa).

  <a id="reading-method-capi_e53c107c7874eeaa"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglWaitNative`](../../docs/core_catalog/bindings/image.lm2#L4647)

  **Форма вызова [`eglWaitNative`](../../docs/core_catalog/bindings/image.lm2#L4647):**

  ```lm2
  image.gpu\sdl\eglWaitNative(input_engine)
  ```

  Источник: [SDL_egl.h:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-680) · [LMX adapter: image.lm2:4642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4642) · [eglWaitNative.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglWaitNative.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_769e33f6e30797e9).

  <a id="reading-method-capi_769e33f6e30797e9"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglWaitSync`](../../docs/core_catalog/bindings/image.lm2#L11474)

  **Форма вызова [`eglWaitSync`](../../docs/core_catalog/bindings/image.lm2#L11474):**

  ```lm2
  image.gpu\sdl\eglWaitSync(input_dpy input_sync input_flags)
  ```

  Источник: [SDL_egl.h:860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-860) · [LMX adapter: image.lm2:11465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11465) · [egl.xml:1983](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1983)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7357477a05f92287).

  <a id="reading-method-capi_7357477a05f92287"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglWaitSyncKHR`](../../docs/core_catalog/bindings/image.lm2#L11428)

  **Форма вызова [`eglWaitSyncKHR`](../../docs/core_catalog/bindings/image.lm2#L11428):**

  ```lm2
  image.gpu\sdl\eglWaitSyncKHR(input_dpy input_sync input_flags)
  ```

  Источник: [SDL_egl.h:1312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1312) · [LMX adapter: image.lm2:11419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11419) · [egl.xml:1989](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1989)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_69e5607e8ffac7ae).

  <a id="reading-method-capi_69e5607e8ffac7ae"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\sapp_android_get_native_activity`](../../docs/core_catalog/bindings/image.lm2#L55603)

  Android: получить собственный handle активности

  **Форма вызова [`sapp_android_get_native_activity`](../../docs/core_catalog/bindings/image.lm2#L55603):**

  ```lm2
  image.gpu\sokol\sapp_android_get_native_activity()
  ```

  **Реализация в заголовке:** [sokol_app.h:15221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15221) · [LMX adapter: image.lm2:55597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55597)

  Источник: [sokol_app.h:2316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2316) · [LMX adapter: image.lm2:55597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55597) · [sokol_app.h:2317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2317) · [LMX adapter: image.lm2:55597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55597)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_0dc38fbfb164aaeb).

  <a id="reading-method-capi_0dc38fbfb164aaeb"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_bind_mouse_cursor_image`](../../docs/core_catalog/bindings/image.lm2#L55122)

  свяжите собственное изображение курсора мыши с записью перечисления sapp_mouse_cursor

  **Форма вызова [`sapp_bind_mouse_cursor_image`](../../docs/core_catalog/bindings/image.lm2#L55122):**

  ```lm2
  image.gpu\sokol\sapp_bind_mouse_cursor_image(input_cursor input_desc)
  ```

  **Реализация в заголовке:** [sokol_app.h:14823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14823) · [LMX adapter: image.lm2:55114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55114)

  Источник: [sokol_app.h:2243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2243) · [LMX adapter: image.lm2:55114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55114) · [sokol_app.h:2244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2244) · [LMX adapter: image.lm2:55114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55114)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_4280226fe6e1f2d1).

  <a id="reading-method-capi_4280226fe6e1f2d1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_egl_get_context`](../../docs/core_catalog/bindings/image.lm2#L55621)

  EGL: получить object EGLContext

  **Форма вызова [`sapp_egl_get_context`](../../docs/core_catalog/bindings/image.lm2#L55621):**

  ```lm2
  image.gpu\sokol\sapp_egl_get_context()
  ```

  **Реализация в заголовке:** [sokol_app.h:14728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14728) · [LMX adapter: image.lm2:55597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55597)

  Источник: [sokol_app.h:2283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2283) · [LMX adapter: image.lm2:55597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55597) · [sokol_app.h:2284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2284) · [LMX adapter: image.lm2:55597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55597)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_88a795716111079c).

  <a id="reading-method-capi_88a795716111079c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_egl_get_display`](../../docs/core_catalog/bindings/image.lm2#L55627)

  EGL: получить object EGLDisplay

  **Форма вызова [`sapp_egl_get_display`](../../docs/core_catalog/bindings/image.lm2#L55627):**

  ```lm2
  image.gpu\sokol\sapp_egl_get_display()
  ```

  **Реализация в заголовке:** [sokol_app.h:14717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14717) · [LMX adapter: image.lm2:55597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55597)

  Источник: [sokol_app.h:2281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2281) · [LMX adapter: image.lm2:55597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55597) · [sokol_app.h:2282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2282) · [LMX adapter: image.lm2:55597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55597)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_2e1b6fe12d0bd646).

  <a id="reading-method-capi_2e1b6fe12d0bd646"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-context-input"></a>
### Курсор и ввод

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `index` | Индекс касания в текущем событии. |
| `lock` | Блокировка курсора, его видимость и выбранная форма. |
| `request`, `str` | Запрос доступа к перетаскиваемому файлу либо текст буфера обмена. |

- [`image.gpu\sapp_get_clipboard_string`](../../docs/core_catalog/bindings/image.lm2#L55594)

  прочитать string из буфера обмена (обычно во время SAPP_EVENTTYPE_CLIPBOARD_PASTED)

  **Форма вызова [`sapp_get_clipboard_string`](../../docs/core_catalog/bindings/image.lm2#L55594):**

  ```lm2
  image.gpu\sokol\sapp_get_clipboard_string()
  ```

  **Реализация в заголовке:** [sokol_app.h:14914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14914) · [LMX adapter: image.lm2:55588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55588)

  Источник: [sokol_app.h:2267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2267) · [LMX adapter: image.lm2:55588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55588) · [sokol_app.h:2268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2268) · [LMX adapter: image.lm2:55588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55588)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_f719405f94d55f13).

  <a id="reading-method-capi_f719405f94d55f13"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_get_dropped_file_path`](../../docs/core_catalog/bindings/image.lm2#L54604)

  получает пути к удаленным файлам

  **Форма вызова [`sapp_get_dropped_file_path`](../../docs/core_catalog/bindings/image.lm2#L54604):**

  ```lm2
  image.gpu\sokol\sapp_get_dropped_file_path(input_index)
  ```

  **Реализация в заголовке:** [sokol_app.h:14979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14979) · [LMX adapter: image.lm2:54598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54598)

  Источник: [sokol_app.h:2275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2275) · [LMX adapter: image.lm2:54598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54598) · [sokol_app.h:2276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2276) · [LMX adapter: image.lm2:54598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54598)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_f67e8a425105e334).

  <a id="reading-method-capi_f67e8a425105e334"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_get_mouse_cursor`](../../docs/core_catalog/bindings/image.lm2#L55930)

  получить текущий type курсора мыши

  **Форма вызова [`sapp_get_mouse_cursor`](../../docs/core_catalog/bindings/image.lm2#L55930):**

  ```lm2
  image.gpu\sokol\sapp_get_mouse_cursor()
  ```

  **Реализация в заголовке:** [sokol_app.h:14819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14819) · [LMX adapter: image.lm2:55924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55924)

  Источник: [sokol_app.h:2241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2241) · [LMX adapter: image.lm2:55924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55924) · [sokol_app.h:2242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2242) · [LMX adapter: image.lm2:55924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55924)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_37d26a94174446af).

  <a id="reading-method-capi_37d26a94174446af"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_get_num_dropped_files`](../../docs/core_catalog/bindings/image.lm2#L55768)

  получает общее количество удаленных файлов (после события SAPP_EVENTTYPE_FILES_DROPPED)

  **Форма вызова [`sapp_get_num_dropped_files`](../../docs/core_catalog/bindings/image.lm2#L55768):**

  ```lm2
  image.gpu\sokol\sapp_get_num_dropped_files()
  ```

  **Реализация в заголовке:** [sokol_app.h:14972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14972) · [LMX adapter: image.lm2:55762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55762)

  Источник: [sokol_app.h:2273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2273) · [LMX adapter: image.lm2:55762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55762) · [sokol_app.h:2274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2274) · [LMX adapter: image.lm2:55762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55762)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_4a53f0adacf3d09f).

  <a id="reading-method-capi_4a53f0adacf3d09f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_html5_fetch_dropped_file`](../../docs/core_catalog/bindings/image.lm2#L56449)

  HTML5: асинхронно загружать содержимое переброшенного файла.

  **Форма вызова [`sapp_html5_fetch_dropped_file`](../../docs/core_catalog/bindings/image.lm2#L56449):**

  ```lm2
  image.gpu\sokol\sapp_html5_fetch_dropped_file(input_request)
  ```

  **Реализация в заголовке:** [sokol_app.h:15004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15004) · [LMX adapter: image.lm2:56443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56443)

  Источник: [sokol_app.h:2290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2290) · [LMX adapter: image.lm2:56443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56443) · [sokol_app.h:2291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2291) · [LMX adapter: image.lm2:56443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56443)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_f9c702824701754a).

  <a id="reading-method-capi_f9c702824701754a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_html5_get_dropped_file_size`](../../docs/core_catalog/bindings/image.lm2#L54626)

  HTML5: получить размер переброшенного файла в byte.

  **Форма вызова [`sapp_html5_get_dropped_file_size`](../../docs/core_catalog/bindings/image.lm2#L54626):**

  ```lm2
  image.gpu\sokol\sapp_html5_get_dropped_file_size(input_index)
  ```

  <a id="worked-capi_083771a9cc950cc0"></a>
  **Пример на LMX · `sapp_html5_get_dropped_file_size`**

  Сравним результат `sapp_html5_get_dropped_file_size` с порогом 16, включая саму границу.

  ```lm2
  measured :uint32_t image.gpu\sokol\sapp_html5_get_dropped_file_size(index)
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация в заголовке:** [sokol_app.h:14991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14991) · [LMX adapter: image.lm2:54620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54620)

  Источник: [sokol_app.h:2288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2288) · [LMX adapter: image.lm2:54620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54620) · [sokol_app.h:2289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2289) · [LMX adapter: image.lm2:54620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54620)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_083771a9cc950cc0).

  <a id="reading-method-capi_083771a9cc950cc0"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_keyboard_shown`](../../docs/core_catalog/bindings/image.lm2#L55860)

  вернуть true, если в данный момент отображается экранная клавиатура мобильного устройства

  **Форма вызова [`sapp_keyboard_shown`](../../docs/core_catalog/bindings/image.lm2#L55860):**

  ```lm2
  image.gpu\sokol\sapp_keyboard_shown()
  ```

  **Реализация в заголовке:** [sokol_app.h:14749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14749) · [LMX adapter: image.lm2:55830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55830)

  Источник: [sokol_app.h:2225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2225) · [LMX adapter: image.lm2:55830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55830) · [sokol_app.h:2226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2226) · [LMX adapter: image.lm2:55830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55830)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_09b7d6954ccbf63e).

  <a id="reading-method-capi_09b7d6954ccbf63e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_lock_mouse`](../../docs/core_catalog/bindings/image.lm2#L55569)

  включить/выключить режим lock pointer мыши

  **Форма вызова [`sapp_lock_mouse`](../../docs/core_catalog/bindings/image.lm2#L55569):**

  ```lm2
  image.gpu\sokol\sapp_lock_mouse(input_lock)
  ```

  **Реализация в заголовке:** [sokol_app.h:14794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14794) · [LMX adapter: image.lm2:55564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55564)

  Источник: [sokol_app.h:2235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2235) · [LMX adapter: image.lm2:55564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55564) · [sokol_app.h:2236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2236) · [LMX adapter: image.lm2:55564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55564)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_ba882ce11468e55a).

  <a id="reading-method-capi_ba882ce11468e55a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_mouse_locked`](../../docs/core_catalog/bindings/image.lm2#L55866)

  возвращает true, если находится в режиме lock pointer мыши (это может переключиться через несколько frame)

  **Форма вызова [`sapp_mouse_locked`](../../docs/core_catalog/bindings/image.lm2#L55866):**

  ```lm2
  image.gpu\sokol\sapp_mouse_locked()
  ```

  **Реализация в заголовке:** [sokol_app.h:14808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14808) · [LMX adapter: image.lm2:55830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55830)

  Источник: [sokol_app.h:2237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2237) · [LMX adapter: image.lm2:55830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55830) · [sokol_app.h:2238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2238) · [LMX adapter: image.lm2:55830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55830)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_855b2eeaa5fe6064).

  <a id="reading-method-capi_855b2eeaa5fe6064"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_mouse_shown`](../../docs/core_catalog/bindings/image.lm2#L55872)

  показать или скрыть курсор мыши

  **Форма вызова [`sapp_mouse_shown`](../../docs/core_catalog/bindings/image.lm2#L55872):**

  ```lm2
  image.gpu\sokol\sapp_mouse_shown()
  ```

  **Реализация в заголовке:** [sokol_app.h:14790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14790) · [LMX adapter: image.lm2:55830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55830)

  Источник: [sokol_app.h:2233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2233) · [LMX adapter: image.lm2:55830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55830) · [sokol_app.h:2234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2234) · [LMX adapter: image.lm2:55830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55830)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_6c5c5270c1bb6cbc).

  <a id="reading-method-capi_6c5c5270c1bb6cbc"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_set_clipboard_string`](../../docs/core_catalog/bindings/image.lm2#L54121)

  записать string в буфер обмена

  **Форма вызова [`sapp_set_clipboard_string`](../../docs/core_catalog/bindings/image.lm2#L54121):**

  ```lm2
  image.gpu\sokol\sapp_set_clipboard_string(input_str)
  ```

  **Реализация в заголовке:** [sokol_app.h:14895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14895) · [LMX adapter: image.lm2:54116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54116)

  Источник: [sokol_app.h:2265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2265) · [LMX adapter: image.lm2:54116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54116) · [sokol_app.h:2266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2266) · [LMX adapter: image.lm2:54116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54116)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_8876c61ce2715fb6).

  <a id="reading-method-capi_8876c61ce2715fb6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-context-properties"></a>
### Параметры окна и возможности

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `device`, `renderer`, `window` | Устройство, renderer, окно или дисплей, которому принадлежит ресурс. Передавайте ресурс вместе с создавшим его устройством. |
| `desc`, `props` | Настройки приложения/окна, объект свойств и описание значков окна. |
| `format_flags`, `texture`, `name` | Проверяемые форматы GPU, текстура или имя запрашиваемой возможности/драйвера. |

- [`image.gpu\GPUSupportsProperties`](../../docs/core_catalog/bindings/image.lm2#L10057)

  Проверяет поддержку среды выполнения GPU.

  **Результат:** true, если поддерживается, и false в противном случае.

  **Форма вызова [`SDL_GPUSupportsProperties`](../../docs/core_catalog/bindings/image.lm2#L10057):**

  ```lm2
  image.gpu\sdl\GPUSupportsProperties(input_props)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateGPUDeviceWithProperties

  </details>

  **Реализация C:** [SDL_gpu.c:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-685)

  Источник: [SDL_gpu.h:2217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2217) · [LMX adapter: image.lm2:10050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10050) · [SDL_gpu.h:2227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2227) · [LMX adapter: image.lm2:10050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10050)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ad759623fa6b061e).

  <a id="reading-method-capi_ad759623fa6b061e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\GPUSupportsShaderFormats`](../../docs/core_catalog/bindings/image.lm2#L43112)

  Проверяет поддержку среды выполнения GPU.

  **Результат:** true, если поддерживается, и false в противном случае.

  **Форма вызова [`SDL_GPUSupportsShaderFormats`](../../docs/core_catalog/bindings/image.lm2#L43112):**

  ```lm2
  image.gpu\sdl\GPUSupportsShaderFormats(input_format_flags input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateGPUDevice

  </details>

  **Реализация C:** [SDL_gpu.c:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-668)

  Источник: [SDL_gpu.h:2200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2200) · [LMX adapter: image.lm2:43103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43103) · [SDL_gpu.h:2213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2213) · [LMX adapter: image.lm2:43103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43103)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6d2ba5973fde80cd).

  <a id="reading-method-capi_6d2ba5973fde80cd"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\GetGPUDeviceDriver`](../../docs/core_catalog/bindings/image.lm2#L46473)

  Возвращает имя серверной части, использованной для создания context GPU.

  **Результат:** имя драйвера устройства или NULL в случае ошибки.

  **Форма вызова [`SDL_GetGPUDeviceDriver`](../../docs/core_catalog/bindings/image.lm2#L46473):**

  ```lm2
  image.gpu\sdl\GetGPUDeviceDriver(input_device)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gpu.c:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-781)

  Источник: [SDL_gpu.h:2467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2467) · [LMX adapter: image.lm2:46466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46466) · [SDL_gpu.h:2475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2475) · [LMX adapter: image.lm2:46466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46466)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fb87f3ac1dcc4be0).

  <a id="reading-method-capi_fb87f3ac1dcc4be0"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\GetGPUDeviceProperties`](../../docs/core_catalog/bindings/image.lm2#L46462)

  Получите свойства, связанные с устройством GPU.

  **Результат:** допустимое свойство ID в случае успеха или 0 в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetGPUDeviceProperties`](../../docs/core_catalog/bindings/image.lm2#L46462):**

  ```lm2
  image.gpu\sdl\GetGPUDeviceProperties(input_device)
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

  Источник: [SDL_gpu.h:2488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2488) · [LMX adapter: image.lm2:46455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46455) · [SDL_gpu.h:2590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2590) · [LMX adapter: image.lm2:46455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46455)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a88584c9abe50328).

  <a id="reading-method-capi_a88584c9abe50328"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\GetGPURendererDevice`](../../docs/core_catalog/bindings/image.lm2#L46630)

  Верните устройство GPU, используемое средством рендеринга.

  **Результат:** устройство GPU, используемое средством рендеринга, или NULL, если средство рендеринга не является средством рендеринга GPU; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetGPURendererDevice`](../../docs/core_catalog/bindings/image.lm2#L46630):**

  ```lm2
  image.gpu\sdl\GetGPURendererDevice(input_renderer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  с: Эта function доступна с SDL 3.4.0..

  </details>

  **Реализация C:** [SDL_render.c:1306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-1306)

  Источник: [SDL_render.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-389) · [LMX adapter: image.lm2:46622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46622) · [SDL_render.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-400) · [LMX adapter: image.lm2:46622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46622)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_27184c2d7def8607).

  <a id="reading-method-capi_27184c2d7def8607"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\GetRenderer`](../../docs/core_catalog/bindings/image.lm2#L46746)

  Получите средство визуализации, связанное с окном.

  **Результат:** context рендеринга в случае успеха или NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetRenderer`](../../docs/core_catalog/bindings/image.lm2#L46746):**

  ```lm2
  image.gpu\sdl\GetRenderer(input_window)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_render.c:1339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-1339)

  Источник: [SDL_render.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-423) · [LMX adapter: image.lm2:46739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46739) · [SDL_render.h:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-434) · [LMX adapter: image.lm2:46739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46739)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_118141c35c2b3609).

  <a id="reading-method-capi_118141c35c2b3609"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.gpu\GetRendererFromTexture`](../../docs/core_catalog/bindings/image.lm2#L46708)

  Получите средство визуализации, создавшее SDL_Texture.

  **Результат:** pointer на SDL_Renderer, создавший texture, или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetRendererFromTexture`](../../docs/core_catalog/bindings/image.lm2#L46708):**

  ```lm2
  image.gpu\sdl\GetRendererFromTexture(input_texture)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_render.c:1905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-1905)

  Источник: [SDL_render.h:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-966) · [LMX adapter: image.lm2:46700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46700) · [SDL_render.h:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-977) · [LMX adapter: image.lm2:46700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46700)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_63578cd71f6d8a33).

  <a id="reading-method-capi_63578cd71f6d8a33"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.gpu\GetRendererName`](../../docs/core_catalog/bindings/image.lm2#L46559)

  Получите имя рендерера.

  **Результат:** имя выбранного рендерера или NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetRendererName`](../../docs/core_catalog/bindings/image.lm2#L46559):**

  ```lm2
  image.gpu\sdl\GetRendererName(input_renderer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateRenderer
  са: SDL_CreateRendererWithProperties

  </details>

  **Реализация C:** [SDL_render.c:1350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-1350)

  Источник: [SDL_render.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-449) · [LMX adapter: image.lm2:46552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46552) · [SDL_render.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-463) · [LMX adapter: image.lm2:46552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46552)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a3cf8819ad0d6a20).

  <a id="reading-method-capi_a3cf8819ad0d6a20"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.gpu\GetRendererProperties`](../../docs/core_catalog/bindings/image.lm2#L46548)

  Получите свойства, связанные с средством визуализации.

  **Результат:** допустимое свойство ID в случае успеха или 0 в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetRendererProperties`](../../docs/core_catalog/bindings/image.lm2#L46548):**

  ```lm2
  image.gpu\sdl\GetRendererProperties(input_renderer)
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

  Источник: [SDL_render.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-465) · [LMX adapter: image.lm2:46541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46541) · [SDL_render.h:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-551) · [LMX adapter: image.lm2:46541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46541)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9d3c9f24319558dc).

  <a id="reading-method-capi_9d3c9f24319558dc"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.gpu\sapp_cancel_quit`](../../docs/core_catalog/bindings/image.lm2#L56191)

  отменить ожидающий выход (когда получен SAPP_EVENTTYPE_QUIT_REQUESTED)

  **Форма вызова [`sapp_cancel_quit`](../../docs/core_catalog/bindings/image.lm2#L56191):**

  ```lm2
  image.gpu\sokol\sapp_cancel_quit()
  ```

  **Реализация в заголовке:** [sokol_app.h:14882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14882) · [LMX adapter: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

  Источник: [sokol_app.h:2253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2253) · [LMX adapter: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186) · [sokol_app.h:2254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2254) · [LMX adapter: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_20d3718a1efdda46).

  <a id="reading-method-capi_20d3718a1efdda46"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_color_format`](../../docs/core_catalog/bindings/image.lm2#L55939)

  получить format пикселей цветового framebuffer по умолчанию

  **Форма вызова [`sapp_color_format`](../../docs/core_catalog/bindings/image.lm2#L55939):**

  ```lm2
  image.gpu\sokol\sapp_color_format()
  ```

  **Реализация в заголовке:** [sokol_app.h:14632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14632) · [LMX adapter: image.lm2:55933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55933)

  Источник: [sokol_app.h:2213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2213) · [LMX adapter: image.lm2:55933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55933) · [sokol_app.h:2214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2214) · [LMX adapter: image.lm2:55933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55933)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_c82c74ae38032841).

  <a id="reading-method-capi_c82c74ae38032841"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_depth_format`](../../docs/core_catalog/bindings/image.lm2#L55945)

  получить format пикселей глубины framebuffer по умолчанию

  **Форма вызова [`sapp_depth_format`](../../docs/core_catalog/bindings/image.lm2#L55945):**

  ```lm2
  image.gpu\sokol\sapp_depth_format()
  ```

  **Реализация в заголовке:** [sokol_app.h:14701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14701) · [LMX adapter: image.lm2:55933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55933)

  Источник: [sokol_app.h:2215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2215) · [LMX adapter: image.lm2:55933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55933) · [sokol_app.h:2216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2216) · [LMX adapter: image.lm2:55933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55933)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_fa045acd9bd93e4f).

  <a id="reading-method-capi_fa045acd9bd93e4f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_dpi_scale`](../../docs/core_catalog/bindings/image.lm2#L55747)

  возвращает коэффициент масштабирования dpi (пиксели окна в пиксели framebuffer)

  **Форма вызова [`sapp_dpi_scale`](../../docs/core_catalog/bindings/image.lm2#L55747):**

  ```lm2
  image.gpu\sokol\sapp_dpi_scale()
  ```

  **Реализация в заголовке:** [sokol_app.h:14713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14713) · [LMX adapter: image.lm2:55741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55741)

  Источник: [sokol_app.h:2221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2221) · [LMX adapter: image.lm2:55741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55741) · [sokol_app.h:2222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2222) · [LMX adapter: image.lm2:55741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55741)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_9080c6cabed50b03).

  <a id="reading-method-capi_9080c6cabed50b03"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_get_environment`](../../docs/core_catalog/bindings/image.lm2#L55921)

  получить информацию о среде выполнения

  **Форма вызова [`sapp_get_environment`](../../docs/core_catalog/bindings/image.lm2#L55921):**

  ```lm2
  image.gpu\sokol\sapp_get_environment()
  ```

  **Реализация в заголовке:** [sokol_app.h:15040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15040) · [LMX adapter: image.lm2:55915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55915)

  Источник: [sokol_app.h:2198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2198) · [LMX adapter: image.lm2:55915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55915) · [sokol_app.h:2199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2199) · [LMX adapter: image.lm2:55915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55915)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_7fd7ba67608b0f7f).

  <a id="reading-method-capi_7fd7ba67608b0f7f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_gl_get_major_version`](../../docs/core_catalog/bindings/image.lm2#L55774)

  GL: получить основную версию

  **Форма вызова [`sapp_gl_get_major_version`](../../docs/core_catalog/bindings/image.lm2#L55774):**

  ```lm2
  image.gpu\sokol\sapp_gl_get_major_version()
  ```

  **Реализация в заголовке:** [sokol_app.h:15179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15179) · [LMX adapter: image.lm2:55762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55762)

  Источник: [sokol_app.h:2304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2304) · [LMX adapter: image.lm2:55762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55762) · [sokol_app.h:2305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2305) · [LMX adapter: image.lm2:55762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55762)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_c4b7cf648a223473).

  <a id="reading-method-capi_c4b7cf648a223473"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_gl_get_minor_version`](../../docs/core_catalog/bindings/image.lm2#L55780)

  GL: получить минорную версию

  **Форма вызова [`sapp_gl_get_minor_version`](../../docs/core_catalog/bindings/image.lm2#L55780):**

  ```lm2
  image.gpu\sokol\sapp_gl_get_minor_version()
  ```

  **Реализация в заголовке:** [sokol_app.h:15188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15188) · [LMX adapter: image.lm2:55762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55762)

  Источник: [sokol_app.h:2306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2306) · [LMX adapter: image.lm2:55762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55762) · [sokol_app.h:2307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2307) · [LMX adapter: image.lm2:55762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55762)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_5f5665eced2a0e2a).

  <a id="reading-method-capi_5f5665eced2a0e2a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_height`](../../docs/core_catalog/bindings/image.lm2#L55786)

  возвращает текущую высоту фреймбуфера в пикселях

  **Форма вызова [`sapp_height`](../../docs/core_catalog/bindings/image.lm2#L55786):**

  ```lm2
  image.gpu\sokol\sapp_height()
  ```

  **Реализация в заголовке:** [sokol_app.h:14624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14624) · [LMX adapter: image.lm2:55762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55762)

  Источник: [sokol_app.h:2209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2209) · [LMX adapter: image.lm2:55762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55762) · [sokol_app.h:2210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2210) · [LMX adapter: image.lm2:55762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55762)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_49df59d9cce996ad).

  <a id="reading-method-capi_49df59d9cce996ad"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_heightf`](../../docs/core_catalog/bindings/image.lm2#L55753)

  то же, что sapp_height(), но возвращает float

  **Форма вызова [`sapp_heightf`](../../docs/core_catalog/bindings/image.lm2#L55753):**

  ```lm2
  image.gpu\sokol\sapp_heightf()
  ```

  <a id="worked-capi_92c9b5f64733519e"></a>
  **Пример на LMX · `sapp_heightf`**

  Разделим экран горизонтально между двумя игроками.

  ```lm2
  float: height := image.gpu\sokol\sapp_heightf(), halfHeight := height / 2.0
  ```

  При высоте 1080 пикселей каждый вид получит по 540.

  **Реализация в заголовке:** [sokol_app.h:14628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14628) · [LMX adapter: image.lm2:55741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55741)

  Источник: [sokol_app.h:2211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2211) · [LMX adapter: image.lm2:55741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55741) · [sokol_app.h:2212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2212) · [LMX adapter: image.lm2:55741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55741)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_92c9b5f64733519e).

  <a id="reading-method-capi_92c9b5f64733519e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_high_dpi`](../../docs/core_catalog/bindings/image.lm2#L55842)

  возвращает true, когда high_dpi был запрошен и фактически выполняется в сценарии с высоким разрешением

  **Форма вызова [`sapp_high_dpi`](../../docs/core_catalog/bindings/image.lm2#L55842):**

  ```lm2
  image.gpu\sokol\sapp_high_dpi()
  ```

  **Реализация в заголовке:** [sokol_app.h:14709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14709) · [LMX adapter: image.lm2:55830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55830)

  Источник: [sokol_app.h:2219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2219) · [LMX adapter: image.lm2:55830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55830) · [sokol_app.h:2220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2220) · [LMX adapter: image.lm2:55830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55830)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_61014fbc9ed4db07).

  <a id="reading-method-capi_61014fbc9ed4db07"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_isvalid`](../../docs/core_catalog/bindings/image.lm2#L55854)

  возвращает true после инициализации приложения sokol

  **Форма вызова [`sapp_isvalid`](../../docs/core_catalog/bindings/image.lm2#L55854):**

  ```lm2
  image.gpu\sokol\sapp_isvalid()
  ```

  **Реализация в заголовке:** [sokol_app.h:14579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14579) · [LMX adapter: image.lm2:55830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55830)

  Источник: [sokol_app.h:2203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2203) · [LMX adapter: image.lm2:55830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55830) · [sokol_app.h:2204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2204) · [LMX adapter: image.lm2:55830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55830)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_8258145ffae37235).

  <a id="reading-method-capi_8258145ffae37235"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_query_desc`](../../docs/core_catalog/bindings/image.lm2#L55912)

  вернуть копию structure sapp_desc

  **Форма вызова [`sapp_query_desc`](../../docs/core_catalog/bindings/image.lm2#L55912):**

  ```lm2
  image.gpu\sokol\sapp_query_desc()
  ```

  **Реализация в заголовке:** [sokol_app.h:14587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14587) · [LMX adapter: image.lm2:55906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55906)

  Источник: [sokol_app.h:2249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2249) · [LMX adapter: image.lm2:55906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55906) · [sokol_app.h:2250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2250) · [LMX adapter: image.lm2:55906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55906)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_8357d0cbe844e672).

  <a id="reading-method-capi_8357d0cbe844e672"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_quit`](../../docs/core_catalog/bindings/image.lm2#L56203)

  инициировать "hard quit" (закрыть приложение без отправки SAPP_EVENTTYPE_QUIT_REQUESTED)

  **Форма вызова [`sapp_quit`](../../docs/core_catalog/bindings/image.lm2#L56203):**

  ```lm2
  image.gpu\sokol\sapp_quit()
  ```

  **Реализация в заголовке:** [sokol_app.h:14886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14886) · [LMX adapter: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

  Источник: [sokol_app.h:2255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2255) · [LMX adapter: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186) · [sokol_app.h:2256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2256) · [LMX adapter: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_490a09576b9fb415).

  <a id="reading-method-capi_490a09576b9fb415"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_request_quit`](../../docs/core_catalog/bindings/image.lm2#L56209)

  инициировать "soft quit" (отправляет SAPP_EVENTTYPE_QUIT_REQUESTED)

  **Форма вызова [`sapp_request_quit`](../../docs/core_catalog/bindings/image.lm2#L56209):**

  ```lm2
  image.gpu\sokol\sapp_request_quit()
  ```

  **Реализация в заголовке:** [sokol_app.h:14878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14878) · [LMX adapter: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

  Источник: [sokol_app.h:2251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2251) · [LMX adapter: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186) · [sokol_app.h:2252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2252) · [LMX adapter: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_da473aa61e98e4e4).

  <a id="reading-method-capi_da473aa61e98e4e4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_run`](../../docs/core_catalog/bindings/image.lm2#L56438)

  специальная function запуска для SOKOL_NO_ENTRY (в стандартном режиме это пустая заглушка)

  **Форма вызова [`sapp_run`](../../docs/core_catalog/bindings/image.lm2#L56438):**

  ```lm2
  image.gpu\sokol\sapp_run(input_desc)
  ```

  **Реализация в заголовке — варианты исходников:** [sokol_app.h:14548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14548) · [LMX adapter: image.lm2:56433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56433) · [sokol_app.h:14574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14574) · [LMX adapter: image.lm2:56433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56433)

  Источник: [sokol_app.h:2278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2278) · [LMX adapter: image.lm2:56433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56433) · [sokol_app.h:2279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2279) · [LMX adapter: image.lm2:56433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56433)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_235e5a78a9c0715a).

  <a id="reading-method-capi_235e5a78a9c0715a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_sample_count`](../../docs/core_catalog/bindings/image.lm2#L55792)

  получить количество выборок framebuffer по умолчанию

  **Форма вызова [`sapp_sample_count`](../../docs/core_catalog/bindings/image.lm2#L55792):**

  ```lm2
  image.gpu\sokol\sapp_sample_count()
  ```

  **Реализация в заголовке:** [sokol_app.h:14705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14705) · [LMX adapter: image.lm2:55762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55762)

  Источник: [sokol_app.h:2217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2217) · [LMX adapter: image.lm2:55762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55762) · [sokol_app.h:2218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2218) · [LMX adapter: image.lm2:55762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55762)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_0d9435c8130395e8).

  <a id="reading-method-capi_0d9435c8130395e8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-context-events"></a>
### События и время кадра

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `ask` | Признак запроса подтверждения перед закрытием вкладки/окна приложения. |

- [`image.gpu\sapp_consume_event`](../../docs/core_catalog/bindings/image.lm2#L56197)

  вызвать callback внутреннего события, чтобы использовать текущее событие (не пересылать на платформу)

  **Форма вызова [`sapp_consume_event`](../../docs/core_catalog/bindings/image.lm2#L56197):**

  ```lm2
  image.gpu\sokol\sapp_consume_event()
  ```

  **Реализация в заголовке:** [sokol_app.h:14890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14890) · [LMX adapter: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

  Источник: [sokol_app.h:2257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2257) · [LMX adapter: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186) · [sokol_app.h:2258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2258) · [LMX adapter: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_80674dcc4a1400e8).

  <a id="reading-method-capi_80674dcc4a1400e8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_frame_count`](../../docs/core_catalog/bindings/image.lm2#L56178)

  получить текущий счетчик frame (для сравнения с sapp_event.frame_count)

  **Форма вызова [`sapp_frame_count`](../../docs/core_catalog/bindings/image.lm2#L56178):**

  ```lm2
  image.gpu\sokol\sapp_frame_count()
  ```

  **Реализация в заголовке:** [sokol_app.h:14591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14591) · [LMX adapter: image.lm2:56172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56172)

  Источник: [sokol_app.h:2259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2259) · [LMX adapter: image.lm2:56172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56172) · [sokol_app.h:2260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2260) · [LMX adapter: image.lm2:56172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56172)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_8f6d09523ef35872).

  <a id="reading-method-capi_8f6d09523ef35872"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_frame_duration`](../../docs/core_catalog/bindings/image.lm2#L55732)

  получить усредненную/сглаженную длительность frame в секундах

  **Форма вызова [`sapp_frame_duration`](../../docs/core_catalog/bindings/image.lm2#L55732):**

  ```lm2
  image.gpu\sokol\sapp_frame_duration()
  ```

  <a id="worked-capi_a6411ebad487be8d"></a>
  **Пример на LMX · `sapp_frame_duration`**

  Переведём среднюю длительность кадра из секунд в миллисекунды.

  ```lm2
  double: seconds := image.gpu\sokol\sapp_frame_duration(), milliseconds := seconds * 1000.0
  ```

  При частоте 60 кадров в секунду кадр длится около 16,67 мс.

  **Реализация в заголовке:** [sokol_app.h:14595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14595) · [LMX adapter: image.lm2:55726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55726)

  Источник: [sokol_app.h:2261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2261) · [LMX adapter: image.lm2:55726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55726) · [sokol_app.h:2262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2262) · [LMX adapter: image.lm2:55726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55726)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_a6411ebad487be8d).

  <a id="reading-method-capi_a6411ebad487be8d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_frame_duration_unfiltered`](../../docs/core_catalog/bindings/image.lm2#L55738)

  получить 'raw' длительность нефильтрованного frame в секундах

  **Форма вызова [`sapp_frame_duration_unfiltered`](../../docs/core_catalog/bindings/image.lm2#L55738):**

  ```lm2
  image.gpu\sokol\sapp_frame_duration_unfiltered()
  ```

  **Реализация в заголовке:** [sokol_app.h:14612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14612) · [LMX adapter: image.lm2:55726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55726)

  Источник: [sokol_app.h:2263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2263) · [LMX adapter: image.lm2:55726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55726) · [sokol_app.h:2264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2264) · [LMX adapter: image.lm2:55726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55726)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_27d99a95fa7349c7).

  <a id="reading-method-capi_27d99a95fa7349c7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_html5_ask_leave_site`](../../docs/core_catalog/bindings/image.lm2#L55560)

  HTML5: включить или отключить аппаратное диалоговое окно "Leave Site?".

  **Форма вызова [`sapp_html5_ask_leave_site`](../../docs/core_catalog/bindings/image.lm2#L55560):**

  ```lm2
  image.gpu\sokol\sapp_html5_ask_leave_site(input_ask)
  ```

  **Реализация в заголовке:** [sokol_app.h:15239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15239) · [LMX adapter: image.lm2:55555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55555)

  Источник: [sokol_app.h:2286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2286) · [LMX adapter: image.lm2:55555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55555) · [sokol_app.h:2287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2287) · [LMX adapter: image.lm2:55555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55555)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_115d6c5f6c6f923e).

  <a id="reading-method-capi_115d6c5f6c6f923e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-context-environment"></a>
### Backend и окружение приложения

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `pname`, `params` | Селектор и данные расширения igloo; формат params задаётся выбранным pname. |

- [`image.gpu\glIglooInterfaceSGIX`](../../docs/core_catalog/bindings/image.lm2#L24417)

  **Форма вызова [`glIglooInterfaceSGIX`](../../docs/core_catalog/bindings/image.lm2#L24417):**

  ```lm2
  image.gpu\sdl\glIglooInterfaceSGIX(input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12740) · [LMX adapter: image.lm2:24409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24409) · [gl.xml:16598](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16598)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e5016b781c111bbe).

  <a id="reading-method-capi_e5016b781c111bbe"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\lmx_sokol_compiled_backend`](../../docs/core_catalog/bindings/image.lm2#L56029)

  Скомпилированный API, доступный для запроса до того, как хост создаст context/устройство. Вместо этого восходящий sg_query_backend() описывает инициализированное состояние sg_setup.

  **Форма вызова [`lmx_sokol_compiled_backend`](../../docs/core_catalog/bindings/image.lm2#L56029):**

  ```lm2
  image.gpu\sokol\lmx_sokol_compiled_backend()
  ```

  **Реализация C:** [sokol_renderer.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fgraphics%2Fsrc%2Fsokol_renderer.c&lang=ru#line-9)

  Источник: [lmx_sokol_backend.h:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fgraphics%2Finclude%2Flmx_sokol_backend.h&lang=ru#line-7) · [LMX adapter: image.lm2:56022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56022) · [lmx_sokol_backend.h:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fgraphics%2Finclude%2Flmx_sokol_backend.h&lang=ru#line-9) · [LMX adapter: image.lm2:56022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56022)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_d8a3397a06caea26).

  <a id="reading-method-capi_d8a3397a06caea26"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_gl_is_gles`](../../docs/core_catalog/bindings/image.lm2#L55836)

  GL: возвращает true, если context GLES.

  **Форма вызова [`sapp_gl_is_gles`](../../docs/core_catalog/bindings/image.lm2#L55836):**

  ```lm2
  image.gpu\sokol\sapp_gl_is_gles()
  ```

  <a id="worked-capi_e07b2847eda459da"></a>
  **Пример на LMX · `sapp_gl_is_gles`**

  Сохраним ответ `sapp_gl_is_gles` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool image.gpu\sokol\sapp_gl_is_gles()
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация в заголовке:** [sokol_app.h:15197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15197) · [LMX adapter: image.lm2:55830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55830)

  Источник: [sokol_app.h:2308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2308) · [LMX adapter: image.lm2:55830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55830) · [sokol_app.h:2309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2309) · [LMX adapter: image.lm2:55830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55830)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_e07b2847eda459da).

  <a id="reading-method-capi_e07b2847eda459da"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
