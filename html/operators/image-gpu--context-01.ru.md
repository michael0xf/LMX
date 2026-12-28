# Устройства, контексты и поверхности — 1

Устройства, контексты и поверхности — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `image.gpu`.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L54035) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2584) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`image.gpu\CreateGPUDevice`](../../docs/core_catalog/bindings/image.lm2#L43127)

  Создает context GPU.

  **Результат:** context GPU в случае успеха или NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_CreateGPUDevice`](../../docs/core_catalog/bindings/image.lm2#L43127):**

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

  Источник: [SDL_gpu.h:2230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2230) · [LMX adapter: image.lm2:43116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43116) · [SDL_gpu.h:2256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2256) · [LMX adapter: image.lm2:43116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43116)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_26204e4daf4a2afc).

  <a id="reading-method-capi_26204e4daf4a2afc"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\CreateGPUDeviceWithProperties`](../../docs/core_catalog/bindings/image.lm2#L10067)

  Создает context GPU.

  **Результат:** context GPU в случае успеха или NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_CreateGPUDeviceWithProperties`](../../docs/core_catalog/bindings/image.lm2#L10067):**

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

  Источник: [SDL_gpu.h:2261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2261) · [LMX adapter: image.lm2:10060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10060) · [SDL_gpu.h:2373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2373) · [LMX adapter: image.lm2:10060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10060)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5faf67029ae8d9a9).

  <a id="reading-method-capi_5faf67029ae8d9a9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\CreateRenderer`](../../docs/core_catalog/bindings/image.lm2#L45660)

  Создайте context 2D-рендеринга для окна.

  **Результат:** действительный context рендеринга или NULL, если произошла ошибка; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_CreateRenderer`](../../docs/core_catalog/bindings/image.lm2#L45660):**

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

  Источник: [SDL_render.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-240) · [LMX adapter: image.lm2:45651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45651) · [SDL_render.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-273) · [LMX adapter: image.lm2:45651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45651)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9f59d28df6c71de3).

  <a id="reading-method-capi_9f59d28df6c71de3"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.gpu\CreateRendererWithProperties`](../../docs/core_catalog/bindings/image.lm2#L10078)

  Создайте context 2D-рендеринга для окна с указанными свойствами.

  **Результат:** действительный context рендеринга или NULL, если произошла ошибка; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_CreateRendererWithProperties`](../../docs/core_catalog/bindings/image.lm2#L10078):**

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

  Источник: [SDL_render.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-275) · [LMX adapter: image.lm2:10071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10071) · [SDL_render.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-337) · [LMX adapter: image.lm2:10071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10071)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a20834f9274d360e).

  <a id="reading-method-capi_a20834f9274d360e"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.gpu\CreateWindowAndRenderer`](../../docs/core_catalog/bindings/image.lm2#L43195)

  Создайте окно и средство рендеринга по умолчанию.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_CreateWindowAndRenderer`](../../docs/core_catalog/bindings/image.lm2#L43195):**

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

  Источник: [SDL_render.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-218) · [LMX adapter: image.lm2:43179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43179) · [SDL_render.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-238) · [LMX adapter: image.lm2:43179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43179)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a18861130f24a825).

  <a id="reading-method-capi_a18861130f24a825"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.gpu\DestroyGPUDevice`](../../docs/core_catalog/bindings/image.lm2#L46503)

  Уничтожает context GPU, ранее возвращенный SDL_CreateGPUDevice.

  **Форма вызова [`SDL_DestroyGPUDevice`](../../docs/core_catalog/bindings/image.lm2#L46503):**

  ```lm2
  image.gpu\sdl\DestroyGPUDevice(input_device)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateGPUDevice

  </details>

  **Реализация C:** [SDL_gpu.c:753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-753)

  Источник: [SDL_gpu.h:2426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2426) · [LMX adapter: image.lm2:46498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46498) · [SDL_gpu.h:2435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2435) · [LMX adapter: image.lm2:46498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46498)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9e655f4dfc3367e3).

  <a id="reading-method-capi_9e655f4dfc3367e3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\DestroyRenderer`](../../docs/core_catalog/bindings/image.lm2#L46660)

  Уничтожьте context рендеринга окна и освободите все связанные texture.

  **Форма вызова [`SDL_DestroyRenderer`](../../docs/core_catalog/bindings/image.lm2#L46660):**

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

  Источник: [SDL_render.h:2640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2640) · [LMX adapter: image.lm2:46655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46655) · [SDL_render.h:2654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2654) · [LMX adapter: image.lm2:46655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46655)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c282c5e4470067c5).

  <a id="reading-method-capi_c282c5e4470067c5"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.gpu\Metal_CreateView`](../../docs/core_catalog/bindings/image.lm2#L46734)

  Создайте NSView/UIView на базе CAMetalLayer и прикрепите его к указанному окну.

  **Результат:** обрабатывать NSView или UIView.

  **Форма вызова [`SDL_Metal_CreateView`](../../docs/core_catalog/bindings/image.lm2#L46734):**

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

  Источник: [SDL_metal.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_metal.h&lang=ru#line-55) · [LMX adapter: image.lm2:46727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46727) · [SDL_metal.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_metal.h&lang=ru#line-75) · [LMX adapter: image.lm2:46727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46727)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1989e42c9a3e9c9c).

  <a id="reading-method-capi_1989e42c9a3e9c9c"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\Metal_DestroyView`](../../docs/core_catalog/bindings/image.lm2#L10031)

  Уничтожьте существующий object SDL_MetalView.

  **Форма вызова [`SDL_Metal_DestroyView`](../../docs/core_catalog/bindings/image.lm2#L10031):**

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

  Источник: [SDL_metal.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_metal.h&lang=ru#line-77) · [LMX adapter: image.lm2:10026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10026) · [SDL_metal.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_metal.h&lang=ru#line-91) · [LMX adapter: image.lm2:10026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10026)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dff96527f562768d).

  <a id="reading-method-capi_dff96527f562768d"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\ReleaseWindowFromGPUDevice`](../../docs/core_catalog/bindings/image.lm2#L44051)

  Отменяет права окна, разрушая его structure цепочки обмена.

  **Форма вызова [`SDL_ReleaseWindowFromGPUDevice`](../../docs/core_catalog/bindings/image.lm2#L44051):**

  ```lm2
  image.gpu\sdl\ReleaseWindowFromGPUDevice(input_device input_window)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_ClaimWindowForGPUDevice

  </details>

  **Реализация C:** [SDL_gpu.c:3254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-3254)

  Источник: [SDL_gpu.h:4155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4155) · [LMX adapter: image.lm2:44044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44044) · [SDL_gpu.h:4165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4165) · [LMX adapter: image.lm2:44044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44044)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bf6f75dfeeb34f46).

  <a id="reading-method-capi_bf6f75dfeeb34f46"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\Vulkan_CreateSurface`](../../docs/core_catalog/bindings/image.lm2#L45646)

  Создайте поверхность рендеринга Vulkan для окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_Vulkan_CreateSurface`](../../docs/core_catalog/bindings/image.lm2#L45646):**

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

  Источник: [SDL_vulkan.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_vulkan.h&lang=ru#line-202) · [LMX adapter: image.lm2:45632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45632) · [SDL_vulkan.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_vulkan.h&lang=ru#line-226) · [LMX adapter: image.lm2:45632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45632)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b96da2ef43159a23).

  <a id="reading-method-capi_b96da2ef43159a23"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\Vulkan_DestroySurface`](../../docs/core_catalog/bindings/image.lm2#L43174)

  Уничтожить поверхность рендеринга Vulkan окна.

  **Форма вызова [`SDL_Vulkan_DestroySurface`](../../docs/core_catalog/bindings/image.lm2#L43174):**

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

  Источник: [SDL_vulkan.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_vulkan.h&lang=ru#line-231) · [LMX adapter: image.lm2:43164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43164) · [SDL_vulkan.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_vulkan.h&lang=ru#line-254) · [LMX adapter: image.lm2:43164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43164)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_16b282c6567d0369).

  <a id="reading-method-capi_16b282c6567d0369"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\eglCreateContext`](../../docs/core_catalog/bindings/image.lm2#L10237)

  **Форма вызова [`eglCreateContext`](../../docs/core_catalog/bindings/image.lm2#L10237):**

  ```lm2
  image.gpu\sdl\eglCreateContext(input_dpy input_config input_share_context input_attrib_list)
  ```

  Источник: [SDL_egl.h:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-659) · [LMX adapter: image.lm2:10223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10223) · [eglCreateContext.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglCreateContext.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_38f1afe03ba3ee35).

  <a id="reading-method-capi_38f1afe03ba3ee35"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCreateDRMImageMESA`](../../docs/core_catalog/bindings/image.lm2#L11812)

  **Форма вызова [`eglCreateDRMImageMESA`](../../docs/core_catalog/bindings/image.lm2#L11812):**

  ```lm2
  image.gpu\sdl\eglCreateDRMImageMESA(input_dpy input_attrib_list)
  ```

  Источник: [SDL_egl.h:1945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1945) · [LMX adapter: image.lm2:11805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11805)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_edd6adb4012d2b5a).

  <a id="reading-method-capi_edd6adb4012d2b5a"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCreateFenceSyncNV`](../../docs/core_catalog/bindings/image.lm2#L11605)

  **Форма вызова [`eglCreateFenceSyncNV`](../../docs/core_catalog/bindings/image.lm2#L11605):**

  ```lm2
  image.gpu\sdl\eglCreateFenceSyncNV(input_dpy input_condition input_attrib_list)
  ```

  Источник: [SDL_egl.h:2277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2277) · [LMX adapter: image.lm2:11596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11596) · [egl.xml:1206](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1206)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9bb02722c026a8d2).

  <a id="reading-method-capi_9bb02722c026a8d2"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCreateImage`](../../docs/core_catalog/bindings/image.lm2#L10445)

  **Форма вызова [`eglCreateImage`](../../docs/core_catalog/bindings/image.lm2#L10445):**

  ```lm2
  image.gpu\sdl\eglCreateImage(input_dpy input_ctx input_target input_buffer input_attrib_list)
  ```

  Источник: [SDL_egl.h:855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-855) · [LMX adapter: image.lm2:10432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10432) · [egl.xml:1212](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1212)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c22d1c1827bd2c98).

  <a id="reading-method-capi_c22d1c1827bd2c98"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCreateImageKHR`](../../docs/core_catalog/bindings/image.lm2#L10463)

  **Форма вызова [`eglCreateImageKHR`](../../docs/core_catalog/bindings/image.lm2#L10463):**

  ```lm2
  image.gpu\sdl\eglCreateImageKHR(input_dpy input_ctx input_target input_buffer input_attrib_list)
  ```

  Источник: [SDL_egl.h:1062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1062) · [LMX adapter: image.lm2:10450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10450) · [egl.xml:1220](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1220)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a8bdced82d567450).

  <a id="reading-method-capi_a8bdced82d567450"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCreateNativeClientBufferANDROID`](../../docs/core_catalog/bindings/image.lm2#L46768)

  **Форма вызова [`eglCreateNativeClientBufferANDROID`](../../docs/core_catalog/bindings/image.lm2#L46768):**

  ```lm2
  image.gpu\sdl\eglCreateNativeClientBufferANDROID(input_attrib_list)
  ```

  Источник: [SDL_egl.h:1339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1339) · [LMX adapter: image.lm2:46763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46763)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_55db9b9fe25014fe).

  <a id="reading-method-capi_55db9b9fe25014fe"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCreatePbufferFromClientBuffer`](../../docs/core_catalog/bindings/image.lm2#L11547)

  **Форма вызова [`eglCreatePbufferFromClientBuffer`](../../docs/core_catalog/bindings/image.lm2#L11547):**

  ```lm2
  image.gpu\sdl\eglCreatePbufferFromClientBuffer(input_dpy input_buftype input_buffer input_config input_attrib_list)
  ```

  Источник: [SDL_egl.h:753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-753) · [LMX adapter: image.lm2:11531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11531) · [eglCreatePbufferFromClientBuffer.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglCreatePbufferFromClientBuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9171566abef70749).

  <a id="reading-method-capi_9171566abef70749"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCreatePbufferSurface`](../../docs/core_catalog/bindings/image.lm2#L10401)

  **Форма вызова [`eglCreatePbufferSurface`](../../docs/core_catalog/bindings/image.lm2#L10401):**

  ```lm2
  image.gpu\sdl\eglCreatePbufferSurface(input_dpy input_config input_attrib_list)
  ```

  Источник: [SDL_egl.h:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-660) · [LMX adapter: image.lm2:10390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10390) · [eglCreatePbufferSurface.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglCreatePbufferSurface.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_982c62c8700db0d4).

  <a id="reading-method-capi_982c62c8700db0d4"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCreatePixmapSurface`](../../docs/core_catalog/bindings/image.lm2#L10253)

  **Форма вызова [`eglCreatePixmapSurface`](../../docs/core_catalog/bindings/image.lm2#L10253):**

  ```lm2
  image.gpu\sdl\eglCreatePixmapSurface(input_dpy input_config input_pixmap input_attrib_list)
  ```

  Источник: [SDL_egl.h:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-661) · [LMX adapter: image.lm2:10242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10242) · [egl.xml:1246](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1246)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b5e8d23736f7b828).

  <a id="reading-method-capi_b5e8d23736f7b828"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCreatePixmapSurfaceHI`](../../docs/core_catalog/bindings/image.lm2#L10415)

  **Форма вызова [`eglCreatePixmapSurfaceHI`](../../docs/core_catalog/bindings/image.lm2#L10415):**

  ```lm2
  image.gpu\sdl\eglCreatePixmapSurfaceHI(input_dpy input_config input_pixmap)
  ```

  Источник: [SDL_egl.h:1906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1906) · [LMX adapter: image.lm2:10406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10406) · [egl.xml:1253](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1253)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_565790107e0894d2).

  <a id="reading-method-capi_565790107e0894d2"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCreatePlatformPixmapSurface`](../../docs/core_catalog/bindings/image.lm2#L10317)

  **Форма вызова [`eglCreatePlatformPixmapSurface`](../../docs/core_catalog/bindings/image.lm2#L10317):**

  ```lm2
  image.gpu\sdl\eglCreatePlatformPixmapSurface(input_dpy input_config input_native_pixmap input_attrib_list)
  ```

  Источник: [SDL_egl.h:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-859) · [LMX adapter: image.lm2:10306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10306) · [egl.xml:1259](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1259)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2bfd70533e5b6f87).

  <a id="reading-method-capi_2bfd70533e5b6f87"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCreatePlatformPixmapSurfaceEXT`](../../docs/core_catalog/bindings/image.lm2#L10350)

  **Форма вызова [`eglCreatePlatformPixmapSurfaceEXT`](../../docs/core_catalog/bindings/image.lm2#L10350):**

  ```lm2
  image.gpu\sdl\eglCreatePlatformPixmapSurfaceEXT(input_dpy input_config input_native_pixmap input_attrib_list)
  ```

  Источник: [SDL_egl.h:1756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1756) · [LMX adapter: image.lm2:10339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10339) · [egl.xml:1266](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1266)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7d8843da2e358674).

  <a id="reading-method-capi_7d8843da2e358674"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCreatePlatformWindowSurface`](../../docs/core_catalog/bindings/image.lm2#L10334)

  **Форма вызова [`eglCreatePlatformWindowSurface`](../../docs/core_catalog/bindings/image.lm2#L10334):**

  ```lm2
  image.gpu\sdl\eglCreatePlatformWindowSurface(input_dpy input_config input_native_window input_attrib_list)
  ```

  Источник: [SDL_egl.h:858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-858) · [LMX adapter: image.lm2:10321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10321) · [eglCreatePlatformWindowSurface.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglCreatePlatformWindowSurface.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_371fb568ecc4b1a6).

  <a id="reading-method-capi_371fb568ecc4b1a6"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCreatePlatformWindowSurfaceEXT`](../../docs/core_catalog/bindings/image.lm2#L10365)

  **Форма вызова [`eglCreatePlatformWindowSurfaceEXT`](../../docs/core_catalog/bindings/image.lm2#L10365):**

  ```lm2
  image.gpu\sdl\eglCreatePlatformWindowSurfaceEXT(input_dpy input_config input_native_window input_attrib_list)
  ```

  Источник: [SDL_egl.h:1755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1755) · [LMX adapter: image.lm2:10354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10354) · [egl.xml:1280](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1280)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a1936c364cfdda89).

  <a id="reading-method-capi_a1936c364cfdda89"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCreateStreamAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L11764)

  **Форма вызова [`eglCreateStreamAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L11764):**

  ```lm2
  image.gpu\sdl\eglCreateStreamAttribKHR(input_dpy input_attrib_list)
  ```

  Источник: [SDL_egl.h:1222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1222) · [LMX adapter: image.lm2:11757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11757)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_09ae6b1d0cd8b210).

  <a id="reading-method-capi_09ae6b1d0cd8b210"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCreateStreamFromFileDescriptorKHR`](../../docs/core_catalog/bindings/image.lm2#L10576)

  **Форма вызова [`eglCreateStreamFromFileDescriptorKHR`](../../docs/core_catalog/bindings/image.lm2#L10576):**

  ```lm2
  image.gpu\sdl\eglCreateStreamFromFileDescriptorKHR(input_dpy input_file_descriptor)
  ```

  Источник: [SDL_egl.h:1255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1255) · [LMX adapter: image.lm2:10569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10569) · [egl.xml:1287](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1287)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7c511b3722d6a48f).

  <a id="reading-method-capi_7c511b3722d6a48f"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCreateStreamKHR`](../../docs/core_catalog/bindings/image.lm2#L11823)

  **Форма вызова [`eglCreateStreamKHR`](../../docs/core_catalog/bindings/image.lm2#L11823):**

  ```lm2
  image.gpu\sdl\eglCreateStreamKHR(input_dpy input_attrib_list)
  ```

  Источник: [SDL_egl.h:1204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1204) · [LMX adapter: image.lm2:11816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11816)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_aa4d0fab086dd3fd).

  <a id="reading-method-capi_aa4d0fab086dd3fd"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCreateStreamProducerSurfaceKHR`](../../docs/core_catalog/bindings/image.lm2#L10285)

  **Форма вызова [`eglCreateStreamProducerSurfaceKHR`](../../docs/core_catalog/bindings/image.lm2#L10285):**

  ```lm2
  image.gpu\sdl\eglCreateStreamProducerSurfaceKHR(input_dpy input_config input_stream input_attrib_list)
  ```

  Источник: [SDL_egl.h:1286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1286) · [LMX adapter: image.lm2:10274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10274)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_54b527e282a85df0).

  <a id="reading-method-capi_54b527e282a85df0"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCreateStreamSyncNV`](../../docs/core_catalog/bindings/image.lm2#L10915)

  **Форма вызова [`eglCreateStreamSyncNV`](../../docs/core_catalog/bindings/image.lm2#L10915):**

  ```lm2
  image.gpu\sdl\eglCreateStreamSyncNV(input_dpy input_stream input_type input_attrib_list)
  ```

  Источник: [SDL_egl.h:2248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2248) · [LMX adapter: image.lm2:10904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10904) · [egl.xml:1309](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1309)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a24634ec9f080f46).

  <a id="reading-method-capi_a24634ec9f080f46"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCreateSync`](../../docs/core_catalog/bindings/image.lm2#L11577)

  **Форма вызова [`eglCreateSync`](../../docs/core_catalog/bindings/image.lm2#L11577):**

  ```lm2
  image.gpu\sdl\eglCreateSync(input_dpy input_type input_attrib_list)
  ```

  Источник: [SDL_egl.h:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-851) · [LMX adapter: image.lm2:11568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11568) · [egl.xml:1316](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1316)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5175e6615f3c64d9).

  <a id="reading-method-capi_5175e6615f3c64d9"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCreateSync64KHR`](../../docs/core_catalog/bindings/image.lm2#L11591)

  **Форма вызова [`eglCreateSync64KHR`](../../docs/core_catalog/bindings/image.lm2#L11591):**

  ```lm2
  image.gpu\sdl\eglCreateSync64KHR(input_dpy input_type input_attrib_list)
  ```

  Источник: [SDL_egl.h:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-916) · [LMX adapter: image.lm2:11582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11582) · [egl.xml:1328](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1328)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8f8f2ce21d31bf72).

  <a id="reading-method-capi_8f8f2ce21d31bf72"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCreateSyncKHR`](../../docs/core_catalog/bindings/image.lm2#L11618)

  **Форма вызова [`eglCreateSyncKHR`](../../docs/core_catalog/bindings/image.lm2#L11618):**

  ```lm2
  image.gpu\sdl\eglCreateSyncKHR(input_dpy input_type input_attrib_list)
  ```

  Источник: [SDL_egl.h:1008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1008) · [LMX adapter: image.lm2:11609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11609) · [egl.xml:1322](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1322)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ad9b89ee930bd333).

  <a id="reading-method-capi_ad9b89ee930bd333"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCreateWaylandBufferFromImageWL`](../../docs/core_catalog/bindings/image.lm2#L10514)

  **Форма вызова [`eglCreateWaylandBufferFromImageWL`](../../docs/core_catalog/bindings/image.lm2#L10514):**

  ```lm2
  image.gpu\sdl\eglCreateWaylandBufferFromImageWL(input_dpy input_image)
  ```

  Источник: [SDL_egl.h:2345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2345) · [LMX adapter: image.lm2:10507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10507)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c62e5603addd6902).

  <a id="reading-method-capi_c62e5603addd6902"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCreateWindowSurface`](../../docs/core_catalog/bindings/image.lm2#L10269)

  **Форма вызова [`eglCreateWindowSurface`](../../docs/core_catalog/bindings/image.lm2#L10269):**

  ```lm2
  image.gpu\sdl\eglCreateWindowSurface(input_dpy input_config input_win input_attrib_list)
  ```

  Источник: [SDL_egl.h:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-662) · [LMX adapter: image.lm2:10258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10258) · [egl.xml:1335](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1335)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e79ffc8635e69698).

  <a id="reading-method-capi_e79ffc8635e69698"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglDestroyContext`](../../docs/core_catalog/bindings/image.lm2#L10427)

  **Форма вызова [`eglDestroyContext`](../../docs/core_catalog/bindings/image.lm2#L10427):**

  ```lm2
  image.gpu\sdl\eglDestroyContext(input_dpy input_ctx)
  ```

  Источник: [SDL_egl.h:663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-663) · [LMX adapter: image.lm2:10420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10420) · [eglDestroyContext.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglDestroyContext.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_30e318bf6ae61d77).

  <a id="reading-method-capi_30e318bf6ae61d77"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglDestroyImage`](../../docs/core_catalog/bindings/image.lm2#L10491)

  **Форма вызова [`eglDestroyImage`](../../docs/core_catalog/bindings/image.lm2#L10491):**

  ```lm2
  image.gpu\sdl\eglDestroyImage(input_dpy input_image)
  ```

  Источник: [SDL_egl.h:856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-856) · [LMX adapter: image.lm2:10484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10484)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1d759ff97f806896).

  <a id="reading-method-capi_1d759ff97f806896"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglDestroyImageKHR`](../../docs/core_catalog/bindings/image.lm2#L10503)

  **Форма вызова [`eglDestroyImageKHR`](../../docs/core_catalog/bindings/image.lm2#L10503):**

  ```lm2
  image.gpu\sdl\eglDestroyImageKHR(input_dpy input_image)
  ```

  Источник: [SDL_egl.h:1063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1063) · [LMX adapter: image.lm2:10496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10496)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f0fdb3d25d35cd8d).

  <a id="reading-method-capi_f0fdb3d25d35cd8d"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglDestroyStreamKHR`](../../docs/core_catalog/bindings/image.lm2#L10694)

  **Форма вызова [`eglDestroyStreamKHR`](../../docs/core_catalog/bindings/image.lm2#L10694):**

  ```lm2
  image.gpu\sdl\eglDestroyStreamKHR(input_dpy input_stream)
  ```

  Источник: [SDL_egl.h:1205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1205) · [LMX adapter: image.lm2:10687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10687)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_936de90d0a0a858f).

  <a id="reading-method-capi_936de90d0a0a858f"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglDestroySurface`](../../docs/core_catalog/bindings/image.lm2#L11007)

  **Форма вызова [`eglDestroySurface`](../../docs/core_catalog/bindings/image.lm2#L11007):**

  ```lm2
  image.gpu\sdl\eglDestroySurface(input_dpy input_surface)
  ```

  Источник: [SDL_egl.h:664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-664) · [LMX adapter: image.lm2:11000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11000) · [eglDestroySurface.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglDestroySurface.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5ef122713e1d8dd7).

  <a id="reading-method-capi_5ef122713e1d8dd7"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglDestroySync`](../../docs/core_catalog/bindings/image.lm2#L11376)

  **Форма вызова [`eglDestroySync`](../../docs/core_catalog/bindings/image.lm2#L11376):**

  ```lm2
  image.gpu\sdl\eglDestroySync(input_dpy input_sync)
  ```

  Источник: [SDL_egl.h:852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-852) · [LMX adapter: image.lm2:11369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11369)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5d3e04820bde60d5).

  <a id="reading-method-capi_5d3e04820bde60d5"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglDestroySyncKHR`](../../docs/core_catalog/bindings/image.lm2#L11388)

  **Форма вызова [`eglDestroySyncKHR`](../../docs/core_catalog/bindings/image.lm2#L11388):**

  ```lm2
  image.gpu\sdl\eglDestroySyncKHR(input_dpy input_sync)
  ```

  Источник: [SDL_egl.h:1009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1009) · [LMX adapter: image.lm2:11381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11381)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f1001a3a41255367).

  <a id="reading-method-capi_f1001a3a41255367"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglDestroySyncNV`](../../docs/core_catalog/bindings/image.lm2#L4621)

  **Форма вызова [`eglDestroySyncNV`](../../docs/core_catalog/bindings/image.lm2#L4621):**

  ```lm2
  image.gpu\sdl\eglDestroySyncNV(input_sync)
  ```

  Источник: [SDL_egl.h:2278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2278) · [LMX adapter: image.lm2:4616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4616)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1b56682725dfa050).

  <a id="reading-method-capi_1b56682725dfa050"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglInitialize`](../../docs/core_catalog/bindings/image.lm2#L11752)

  **Форма вызова [`eglInitialize`](../../docs/core_catalog/bindings/image.lm2#L11752):**

  ```lm2
  image.gpu\sdl\eglInitialize(input_dpy input_major input_minor)
  ```

  Источник: [SDL_egl.h:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-672) · [LMX adapter: image.lm2:11744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11744) · [eglInitialize.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglInitialize.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7181ea6ed18121a6).

  <a id="reading-method-capi_7181ea6ed18121a6"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglReleaseTexImage`](../../docs/core_catalog/bindings/image.lm2#L11069)

  **Форма вызова [`eglReleaseTexImage`](../../docs/core_catalog/bindings/image.lm2#L11069):**

  ```lm2
  image.gpu\sdl\eglReleaseTexImage(input_dpy input_surface input_buffer)
  ```

  Источник: [SDL_egl.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-706) · [LMX adapter: image.lm2:11053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11053) · [eglReleaseTexImage.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglReleaseTexImage.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f8f35d4abaf1e1b0).

  <a id="reading-method-capi_f8f35d4abaf1e1b0"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglReleaseThread`](../../docs/core_catalog/bindings/image.lm2#L45888)

  **Форма вызова [`eglReleaseThread`](../../docs/core_catalog/bindings/image.lm2#L45888):**

  ```lm2
  image.gpu\sdl\eglReleaseThread()
  ```

  Источник: [SDL_egl.h:754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-754) · [LMX adapter: image.lm2:45883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45883)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2f120cba710f7b22).

  <a id="reading-method-capi_2f120cba710f7b22"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglStreamConsumerReleaseAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L10995)

  **Форма вызова [`eglStreamConsumerReleaseAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L10995):**

  ```lm2
  image.gpu\sdl\eglStreamConsumerReleaseAttribKHR(input_dpy input_stream input_attrib_list)
  ```

  Источник: [SDL_egl.h:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1226) · [LMX adapter: image.lm2:10972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10972)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c019dadbd54661eb).

  <a id="reading-method-capi_c019dadbd54661eb"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglStreamConsumerReleaseKHR`](../../docs/core_catalog/bindings/image.lm2#L10718)

  **Форма вызова [`eglStreamConsumerReleaseKHR`](../../docs/core_catalog/bindings/image.lm2#L10718):**

  ```lm2
  image.gpu\sdl\eglStreamConsumerReleaseKHR(input_dpy input_stream)
  ```

  Источник: [SDL_egl.h:1241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1241) · [LMX adapter: image.lm2:10687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10687)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a5cffa9378635bbc).

  <a id="reading-method-capi_a5cffa9378635bbc"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglStreamReleaseImageNV`](../../docs/core_catalog/bindings/image.lm2#L10751)

  **Форма вызова [`eglStreamReleaseImageNV`](../../docs/core_catalog/bindings/image.lm2#L10751):**

  ```lm2
  image.gpu\sdl\eglStreamReleaseImageNV(input_dpy input_stream input_image input_sync)
  ```

  Источник: [SDL_egl.h:2092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2092) · [LMX adapter: image.lm2:10740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10740)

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

- [`image.gpu\AcquireGPUSwapchainTexture`](../../docs/core_catalog/bindings/image.lm2#L43514)

  Приобретите texture для использования в презентации.

  **Результат:** true в случае успеха, false в случае ошибки; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_AcquireGPUSwapchainTexture`](../../docs/core_catalog/bindings/image.lm2#L43514):**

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

  Источник: [SDL_gpu.h:4242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4242) · [LMX adapter: image.lm2:43500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43500) · [SDL_gpu.h:4290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4290) · [LMX adapter: image.lm2:43500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43500)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_167c46efdcead039).

  <a id="reading-method-capi_167c46efdcead039"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\ClaimWindowForGPUDevice`](../../docs/core_catalog/bindings/image.lm2#L44019)

  Запрашивает окно, создавая для него structure цепочки обмена.

  **Результат:** true в случае успеха или false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_ClaimWindowForGPUDevice`](../../docs/core_catalog/bindings/image.lm2#L44019):**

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

  Источник: [SDL_gpu.h:4124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4124) · [LMX adapter: image.lm2:44010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44010) · [SDL_gpu.h:4151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4151) · [LMX adapter: image.lm2:44010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44010)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b1aaca0286ed11e9).

  <a id="reading-method-capi_b1aaca0286ed11e9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\GetGPUSwapchainTextureFormat`](../../docs/core_catalog/bindings/image.lm2#L44006)

  Получает texture format цепочки обмена для данного окна.

  **Результат:** texture format цепочки обмена.

  **Форма вызова [`SDL_GetGPUSwapchainTextureFormat`](../../docs/core_catalog/bindings/image.lm2#L44006):**

  ```lm2
  image.gpu\sdl\GetGPUSwapchainTextureFormat(input_device input_window)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что этот format может измениться, если изменяются parameter цепочки обмена.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gpu.c:3315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-3315)

  Источник: [SDL_gpu.h:4227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4227) · [LMX adapter: image.lm2:43997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43997) · [SDL_gpu.h:4238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4238) · [LMX adapter: image.lm2:43997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43997)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9de218b180dcd6f5).

  <a id="reading-method-capi_9de218b180dcd6f5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\GetRenderWindow`](../../docs/core_catalog/bindings/image.lm2#L46651)

  Получите окно, связанное с средством рендеринга.

  **Результат:** окно об успехе или NULL при неудаче; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetRenderWindow`](../../docs/core_catalog/bindings/image.lm2#L46651):**

  ```lm2
  image.gpu\sdl\GetRenderWindow(input_renderer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_render.c:1344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-1344)

  Источник: [SDL_render.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-436) · [LMX adapter: image.lm2:46644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46644) · [SDL_render.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-447) · [LMX adapter: image.lm2:46644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46644)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_52c331739395bf1b).

  <a id="reading-method-capi_52c331739395bf1b"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.gpu\RenderCoordinatesFromWindow`](../../docs/core_catalog/bindings/image.lm2#L44669)

  Получите точку в координатах рендеринга, если задана точка в координатах окна.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_RenderCoordinatesFromWindow`](../../docs/core_catalog/bindings/image.lm2#L44669):**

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

  Источник: [SDL_render.h:1628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1628) · [LMX adapter: image.lm2:44656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44656) · [SDL_render.h:1653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1653) · [LMX adapter: image.lm2:44656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44656)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f64398f70dac1b18).

  <a id="reading-method-capi_f64398f70dac1b18"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.gpu\RenderCoordinatesToWindow`](../../docs/core_catalog/bindings/image.lm2#L44686)

  Получите точку в координатах окна, если задана точка в координатах рендеринга.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_RenderCoordinatesToWindow`](../../docs/core_catalog/bindings/image.lm2#L44686):**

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

  Источник: [SDL_render.h:1655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1655) · [LMX adapter: image.lm2:44673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44673) · [SDL_render.h:1683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1683) · [LMX adapter: image.lm2:44673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44673)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1772e3b4e4657f6e).

  <a id="reading-method-capi_1772e3b4e4657f6e"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.gpu\SetGPUSwapchainParameters`](../../docs/core_catalog/bindings/image.lm2#L44101)

  Изменяет parameter цепочки обмена для данного заявленного окна.

  **Результат:** true в случае успеха, false в случае ошибки; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_SetGPUSwapchainParameters`](../../docs/core_catalog/bindings/image.lm2#L44101):**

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

  Источник: [SDL_gpu.h:4169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4169) · [LMX adapter: image.lm2:44088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44088) · [SDL_gpu.h:4192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4192) · [LMX adapter: image.lm2:44088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44088)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_16a4262fd84e55ff).

  <a id="reading-method-capi_16a4262fd84e55ff"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\Vulkan_GetPresentationSupport`](../../docs/core_catalog/bindings/image.lm2#L43159)

  Поддержка запросов для представления через данное физическое устройство и семейство queue.

  **Результат:** true, если поддерживается, false, если не поддерживается или произошла ошибка.

  **Форма вызова [`SDL_Vulkan_GetPresentationSupport`](../../docs/core_catalog/bindings/image.lm2#L43159):**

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

  Источник: [SDL_vulkan.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_vulkan.h&lang=ru#line-258) · [LMX adapter: image.lm2:43148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43148) · [SDL_vulkan.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_vulkan.h&lang=ru#line-275) · [LMX adapter: image.lm2:43148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43148)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c63d4c01fba76858).

  <a id="reading-method-capi_c63d4c01fba76858"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\WaitAndAcquireGPUSwapchainTexture`](../../docs/core_catalog/bindings/image.lm2#L43525)

  Блокирует thread до тех пор, пока не станет доступна texture цепочки обмена, а затем получает ее.

  **Результат:** true в случае успеха, false в случае ошибки; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WaitAndAcquireGPUSwapchainTexture`](../../docs/core_catalog/bindings/image.lm2#L43525):**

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

  Источник: [SDL_gpu.h:4318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4318) · [LMX adapter: image.lm2:43500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43500) · [SDL_gpu.h:4360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4360) · [LMX adapter: image.lm2:43500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43500)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_119c32a498577973).

  <a id="reading-method-capi_119c32a498577973"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\WaitForGPUSwapchain`](../../docs/core_catalog/bindings/image.lm2#L44027)

  Блокирует thread до тех пор, пока не станет доступна texture цепочки обмена.

  **Результат:** true в случае успеха, false в случае неудачи; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_WaitForGPUSwapchain`](../../docs/core_catalog/bindings/image.lm2#L44027):**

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

  Источник: [SDL_gpu.h:4297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4297) · [LMX adapter: image.lm2:44010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44010) · [SDL_gpu.h:4314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4314) · [LMX adapter: image.lm2:44010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44010)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9338b756b647821b).

  <a id="reading-method-capi_9338b756b647821b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\WindowSupportsGPUPresentMode`](../../docs/core_catalog/bindings/image.lm2#L44067)

  Определяет, поддерживается ли окном режим представления.

  **Результат:** true, если поддерживается, false, если не поддерживается.

  **Форма вызова [`SDL_WindowSupportsGPUPresentMode`](../../docs/core_catalog/bindings/image.lm2#L44067):**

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

  Источник: [SDL_gpu.h:4105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4105) · [LMX adapter: image.lm2:44056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44056) · [SDL_gpu.h:4119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4119) · [LMX adapter: image.lm2:44056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44056)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f632a4203167f714).

  <a id="reading-method-capi_f632a4203167f714"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\WindowSupportsGPUSwapchainComposition`](../../docs/core_catalog/bindings/image.lm2#L44083)

  Определяет, поддерживается ли окном композиция цепочки обмена.

  **Результат:** true, если поддерживается, false, если не поддерживается.

  **Форма вызова [`SDL_WindowSupportsGPUSwapchainComposition`](../../docs/core_catalog/bindings/image.lm2#L44083):**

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

  Источник: [SDL_gpu.c:3189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-3189) · [SDL_gpu.h:4086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4086) · [LMX adapter: image.lm2:44072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44072)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4a57a05983b2c1cf).

  <a id="reading-method-capi_4a57a05983b2c1cf"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\eglCompositorBindTexWindowEXT`](../../docs/core_catalog/bindings/image.lm2#L4665)

  **Форма вызова [`eglCompositorBindTexWindowEXT`](../../docs/core_catalog/bindings/image.lm2#L4665):**

  ```lm2
  image.gpu\sdl\eglCompositorBindTexWindowEXT(input_external_win_id)
  ```

  Источник: [SDL_egl.h:1518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1518) · [LMX adapter: image.lm2:4660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4660) · [egl.xml:2018](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2018)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d666df53f68b1961).

  <a id="reading-method-capi_d666df53f68b1961"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCompositorSetWindowAttributesEXT`](../../docs/core_catalog/bindings/image.lm2#L12014)

  **Форма вызова [`eglCompositorSetWindowAttributesEXT`](../../docs/core_catalog/bindings/image.lm2#L12014):**

  ```lm2
  image.gpu\sdl\eglCompositorSetWindowAttributesEXT(input_external_win_id input_window_attributes input_num_entries)
  ```

  Источник: [SDL_egl.h:1517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1517) · [LMX adapter: image.lm2:12005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12005) · [egl.xml:2012](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2012)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6ad8503a390908cf).

  <a id="reading-method-capi_6ad8503a390908cf"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCompositorSetWindowListEXT`](../../docs/core_catalog/bindings/image.lm2#L12001)

  **Форма вызова [`eglCompositorSetWindowListEXT`](../../docs/core_catalog/bindings/image.lm2#L12001):**

  ```lm2
  image.gpu\sdl\eglCompositorSetWindowListEXT(input_external_ref_id input_external_win_ids input_num_entries)
  ```

  Источник: [SDL_egl.h:1516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1516) · [LMX adapter: image.lm2:11992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11992) · [egl.xml:2006](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2006)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_eb4de40e338b1a7c).

  <a id="reading-method-capi_eb4de40e338b1a7c"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCompositorSwapPolicyEXT`](../../docs/core_catalog/bindings/image.lm2#L4656)

  **Форма вызова [`eglCompositorSwapPolicyEXT`](../../docs/core_catalog/bindings/image.lm2#L4656):**

  ```lm2
  image.gpu\sdl\eglCompositorSwapPolicyEXT(input_external_win_id input_policy)
  ```

  Источник: [SDL_egl.h:1520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1520) · [LMX adapter: image.lm2:4650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4650) · [egl.xml:2028](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2028)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_92ee11db2f261533).

  <a id="reading-method-capi_92ee11db2f261533"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglGetCurrentSurface`](../../docs/core_catalog/bindings/image.lm2#L4685)

  **Форма вызова [`eglGetCurrentSurface`](../../docs/core_catalog/bindings/image.lm2#L4685):**

  ```lm2
  image.gpu\sdl\eglGetCurrentSurface(input_readdraw)
  ```

  Источник: [SDL_egl.h:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-668) · [LMX adapter: image.lm2:4680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4680) · [eglGetCurrentSurface.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglGetCurrentSurface.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1c893627e12d17f9).

  <a id="reading-method-capi_1c893627e12d17f9"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglLockSurfaceKHR`](../../docs/core_catalog/bindings/image.lm2#L11340)

  **Форма вызова [`eglLockSurfaceKHR`](../../docs/core_catalog/bindings/image.lm2#L11340):**

  ```lm2
  image.gpu\sdl\eglLockSurfaceKHR(input_dpy input_surface input_attrib_list)
  ```

  Источник: [SDL_egl.h:1102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1102) · [LMX adapter: image.lm2:11331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11331)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cdd85a00799aad41).

  <a id="reading-method-capi_cdd85a00799aad41"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglPresentationTimeANDROID`](../../docs/core_catalog/bindings/image.lm2#L11232)

  **Форма вызова [`eglPresentationTimeANDROID`](../../docs/core_catalog/bindings/image.lm2#L11232):**

  ```lm2
  image.gpu\sdl\eglPresentationTimeANDROID(input_dpy input_surface input_time)
  ```

  Источник: [SDL_egl.h:1415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1415) · [LMX adapter: image.lm2:11223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11223) · [egl.xml:1583](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1583)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ffb58995c2a714f1).

  <a id="reading-method-capi_ffb58995c2a714f1"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQueryNativeWindowNV`](../../docs/core_catalog/bindings/image.lm2#L11281)

  **Форма вызова [`eglQueryNativeWindowNV`](../../docs/core_catalog/bindings/image.lm2#L11281):**

  ```lm2
  image.gpu\sdl\eglQueryNativeWindowNV(input_dpy input_surf input_window)
  ```

  Источник: [SDL_egl.h:2050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2050) · [LMX adapter: image.lm2:11272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11272) · [egl.xml:1703](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1703)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3462df56baf1c063).

  <a id="reading-method-capi_3462df56baf1c063"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQuerySurface`](../../docs/core_catalog/bindings/image.lm2#L11159)

  **Форма вызова [`eglQuerySurface`](../../docs/core_catalog/bindings/image.lm2#L11159):**

  ```lm2
  image.gpu\sdl\eglQuerySurface(input_dpy input_surface input_attribute input_value)
  ```

  Источник: [SDL_egl.h:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-676) · [LMX adapter: image.lm2:11148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11148) · [eglQuerySurface.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglQuerySurface.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ba4094ab34627753).

  <a id="reading-method-capi_ba4094ab34627753"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQuerySurface64KHR`](../../docs/core_catalog/bindings/image.lm2#L11143)

  **Форма вызова [`eglQuerySurface64KHR`](../../docs/core_catalog/bindings/image.lm2#L11143):**

  ```lm2
  image.gpu\sdl\eglQuerySurface64KHR(input_dpy input_surface input_attribute input_value)
  ```

  Источник: [SDL_egl.h:1116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1116) · [LMX adapter: image.lm2:11132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11132) · [egl.xml:1794](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1794)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b78cd51c515e0b62).

  <a id="reading-method-capi_b78cd51c515e0b62"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQuerySurfacePointerANGLE`](../../docs/core_catalog/bindings/image.lm2#L11218)

  **Форма вызова [`eglQuerySurfacePointerANGLE`](../../docs/core_catalog/bindings/image.lm2#L11218):**

  ```lm2
  image.gpu\sdl\eglQuerySurfacePointerANGLE(input_dpy input_surface input_attribute input_value)
  ```

  Источник: [SDL_egl.h:1439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1439) · [LMX adapter: image.lm2:11207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11207) · [egl.xml:1801](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1801)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_70d63d0b9b7ae362).

  <a id="reading-method-capi_70d63d0b9b7ae362"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglSurfaceAttrib`](../../docs/core_catalog/bindings/image.lm2#L11110)

  **Форма вызова [`eglSurfaceAttrib`](../../docs/core_catalog/bindings/image.lm2#L11110):**

  ```lm2
  image.gpu\sdl\eglSurfaceAttrib(input_dpy input_surface input_attribute input_value)
  ```

  Источник: [SDL_egl.h:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-707) · [LMX adapter: image.lm2:11100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11100) · [eglSurfaceAttrib.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglSurfaceAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_160c83c84fac4f5d).

  <a id="reading-method-capi_160c83c84fac4f5d"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglSwapBuffers`](../../docs/core_catalog/bindings/image.lm2#L11013)

  **Форма вызова [`eglSwapBuffers`](../../docs/core_catalog/bindings/image.lm2#L11013):**

  ```lm2
  image.gpu\sdl\eglSwapBuffers(input_dpy input_surface)
  ```

  Источник: [SDL_egl.h:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-677) · [LMX adapter: image.lm2:11000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11000) · [eglSwapBuffers.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglSwapBuffers.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c8747871c1e17ce7).

  <a id="reading-method-capi_c8747871c1e17ce7"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglSwapBuffersRegion2NOK`](../../docs/core_catalog/bindings/image.lm2#L11175)

  **Форма вызова [`eglSwapBuffersRegion2NOK`](../../docs/core_catalog/bindings/image.lm2#L11175):**

  ```lm2
  image.gpu\sdl\eglSwapBuffersRegion2NOK(input_dpy input_surface input_numRects input_rects)
  ```

  Источник: [SDL_egl.h:1992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1992) · [LMX adapter: image.lm2:11164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11164) · [egl.xml:1946](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1946)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0e84e9cad279f4d2).

  <a id="reading-method-capi_0e84e9cad279f4d2"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglSwapBuffersRegionNOK`](../../docs/core_catalog/bindings/image.lm2#L11183)

  **Форма вызова [`eglSwapBuffersRegionNOK`](../../docs/core_catalog/bindings/image.lm2#L11183):**

  ```lm2
  image.gpu\sdl\eglSwapBuffersRegionNOK(input_dpy input_surface input_numRects input_rects)
  ```

  Источник: [SDL_egl.h:1984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1984) · [LMX adapter: image.lm2:11164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11164) · [egl.xml:1939](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1939)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_24692a229e4d3560).

  <a id="reading-method-capi_24692a229e4d3560"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglSwapBuffersWithDamageEXT`](../../docs/core_catalog/bindings/image.lm2#L11356)

  **Форма вызова [`eglSwapBuffersWithDamageEXT`](../../docs/core_catalog/bindings/image.lm2#L11356):**

  ```lm2
  image.gpu\sdl\eglSwapBuffersWithDamageEXT(input_dpy input_surface input_rects input_n_rects)
  ```

  Источник: [SDL_egl.h:1854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1854) · [LMX adapter: image.lm2:11345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11345) · [egl.xml:1925](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1925)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_36eec64f2f201c19).

  <a id="reading-method-capi_36eec64f2f201c19"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglSwapBuffersWithDamageKHR`](../../docs/core_catalog/bindings/image.lm2#L11364)

  **Форма вызова [`eglSwapBuffersWithDamageKHR`](../../docs/core_catalog/bindings/image.lm2#L11364):**

  ```lm2
  image.gpu\sdl\eglSwapBuffersWithDamageKHR(input_dpy input_surface input_rects input_n_rects)
  ```

  Источник: [SDL_egl.h:1299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1299) · [LMX adapter: image.lm2:11345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11345) · [egl.xml:1932](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1932)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f03df279bd2324a8).

  <a id="reading-method-capi_f03df279bd2324a8"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglSwapInterval`](../../docs/core_catalog/bindings/image.lm2#L11631)

  **Форма вызова [`eglSwapInterval`](../../docs/core_catalog/bindings/image.lm2#L11631):**

  ```lm2
  image.gpu\sdl\eglSwapInterval(input_dpy input_interval)
  ```

  Источник: [SDL_egl.h:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-708) · [LMX adapter: image.lm2:11623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11623) · [eglSwapInterval.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglSwapInterval.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dc74160211de13c4).

  <a id="reading-method-capi_dc74160211de13c4"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglUnlockSurfaceKHR`](../../docs/core_catalog/bindings/image.lm2#L11019)

  **Форма вызова [`eglUnlockSurfaceKHR`](../../docs/core_catalog/bindings/image.lm2#L11019):**

  ```lm2
  image.gpu\sdl\eglUnlockSurfaceKHR(input_dpy input_surface)
  ```

  Источник: [SDL_egl.h:1103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1103) · [LMX adapter: image.lm2:11000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11000)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b78e2afabd8ad065).

  <a id="reading-method-capi_b78e2afabd8ad065"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\glWindowPos2d`](../../docs/core_catalog/bindings/image.lm2#L5329)

  **Форма вызова [`glWindowPos2d`](../../docs/core_catalog/bindings/image.lm2#L5329):**

  ```lm2
  image.gpu\sdl\glWindowPos2d(input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-742) · [LMX adapter: image.lm2:5323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5323) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_af9d1d86483c02dd).

  <a id="reading-method-capi_af9d1d86483c02dd"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos2dARB`](../../docs/core_catalog/bindings/image.lm2#L5335)

  **Форма вызова [`glWindowPos2dARB`](../../docs/core_catalog/bindings/image.lm2#L5335):**

  ```lm2
  image.gpu\sdl\glWindowPos2dARB(input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:5218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5218) · [LMX adapter: image.lm2:5323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5323) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0b6bd85ad9357dbd).

  <a id="reading-method-capi_0b6bd85ad9357dbd"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos2dMESA`](../../docs/core_catalog/bindings/image.lm2#L5341)

  **Форма вызова [`glWindowPos2dMESA`](../../docs/core_catalog/bindings/image.lm2#L5341):**

  ```lm2
  image.gpu\sdl\glWindowPos2dMESA(input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:9746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9746) · [LMX adapter: image.lm2:5323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5323) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_db0bca9f7238e68b).

  <a id="reading-method-capi_db0bca9f7238e68b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos2dv`](../../docs/core_catalog/bindings/image.lm2#L47000)

  **Форма вызова [`glWindowPos2dv`](../../docs/core_catalog/bindings/image.lm2#L47000):**

  ```lm2
  image.gpu\sdl\glWindowPos2dv(input_v)
  ```

  Источник: [SDL_opengl_glext.h:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-743) · [LMX adapter: image.lm2:46974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46974) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ace40d6f646bb5bc).

  <a id="reading-method-capi_ace40d6f646bb5bc"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos2dvARB`](../../docs/core_catalog/bindings/image.lm2#L47006)

  **Форма вызова [`glWindowPos2dvARB`](../../docs/core_catalog/bindings/image.lm2#L47006):**

  ```lm2
  image.gpu\sdl\glWindowPos2dvARB(input_v)
  ```

  Источник: [SDL_opengl_glext.h:5219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5219) · [LMX adapter: image.lm2:46974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46974) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f0b0378399ed71b9).

  <a id="reading-method-capi_f0b0378399ed71b9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos2dvMESA`](../../docs/core_catalog/bindings/image.lm2#L47012)

  **Форма вызова [`glWindowPos2dvMESA`](../../docs/core_catalog/bindings/image.lm2#L47012):**

  ```lm2
  image.gpu\sdl\glWindowPos2dvMESA(input_v)
  ```

  Источник: [SDL_opengl_glext.h:9747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9747) · [LMX adapter: image.lm2:46974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46974) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c5460cb40d831be5).

  <a id="reading-method-capi_c5460cb40d831be5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos2f`](../../docs/core_catalog/bindings/image.lm2#L7347)

  **Форма вызова [`glWindowPos2f`](../../docs/core_catalog/bindings/image.lm2#L7347):**

  ```lm2
  image.gpu\sdl\glWindowPos2f(input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-744) · [LMX adapter: image.lm2:7341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7341) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_02952d612169e92e).

  <a id="reading-method-capi_02952d612169e92e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos2fARB`](../../docs/core_catalog/bindings/image.lm2#L7353)

  **Форма вызова [`glWindowPos2fARB`](../../docs/core_catalog/bindings/image.lm2#L7353):**

  ```lm2
  image.gpu\sdl\glWindowPos2fARB(input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:5220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5220) · [LMX adapter: image.lm2:7341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7341) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_846f27cfb95cc6fd).

  <a id="reading-method-capi_846f27cfb95cc6fd"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos2fMESA`](../../docs/core_catalog/bindings/image.lm2#L7359)

  **Форма вызова [`glWindowPos2fMESA`](../../docs/core_catalog/bindings/image.lm2#L7359):**

  ```lm2
  image.gpu\sdl\glWindowPos2fMESA(input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:9748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9748) · [LMX adapter: image.lm2:7341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7341) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f1b2f2faf058d058).

  <a id="reading-method-capi_f1b2f2faf058d058"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos2fv`](../../docs/core_catalog/bindings/image.lm2#L47453)

  **Форма вызова [`glWindowPos2fv`](../../docs/core_catalog/bindings/image.lm2#L47453):**

  ```lm2
  image.gpu\sdl\glWindowPos2fv(input_v)
  ```

  Источник: [SDL_opengl_glext.h:745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-745) · [LMX adapter: image.lm2:47427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47427) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_450e592010a2e50b).

  <a id="reading-method-capi_450e592010a2e50b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos2fvARB`](../../docs/core_catalog/bindings/image.lm2#L47459)

  **Форма вызова [`glWindowPos2fvARB`](../../docs/core_catalog/bindings/image.lm2#L47459):**

  ```lm2
  image.gpu\sdl\glWindowPos2fvARB(input_v)
  ```

  Источник: [SDL_opengl_glext.h:5221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5221) · [LMX adapter: image.lm2:47427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47427) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_039af14ffa71c585).

  <a id="reading-method-capi_039af14ffa71c585"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos2fvMESA`](../../docs/core_catalog/bindings/image.lm2#L47465)

  **Форма вызова [`glWindowPos2fvMESA`](../../docs/core_catalog/bindings/image.lm2#L47465):**

  ```lm2
  image.gpu\sdl\glWindowPos2fvMESA(input_v)
  ```

  Источник: [SDL_opengl_glext.h:9749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9749) · [LMX adapter: image.lm2:47427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47427) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_53165858bc9d64f1).

  <a id="reading-method-capi_53165858bc9d64f1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos2i`](../../docs/core_catalog/bindings/image.lm2#L8000)

  **Форма вызова [`glWindowPos2i`](../../docs/core_catalog/bindings/image.lm2#L8000):**

  ```lm2
  image.gpu\sdl\glWindowPos2i(input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-746) · [LMX adapter: image.lm2:7994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7994) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_902ee04c0b1dda2b).

  <a id="reading-method-capi_902ee04c0b1dda2b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos2iARB`](../../docs/core_catalog/bindings/image.lm2#L8006)

  **Форма вызова [`glWindowPos2iARB`](../../docs/core_catalog/bindings/image.lm2#L8006):**

  ```lm2
  image.gpu\sdl\glWindowPos2iARB(input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:5222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5222) · [LMX adapter: image.lm2:7994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7994) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c3e5b0c5852feeee).

  <a id="reading-method-capi_c3e5b0c5852feeee"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos2iMESA`](../../docs/core_catalog/bindings/image.lm2#L8012)

  **Форма вызова [`glWindowPos2iMESA`](../../docs/core_catalog/bindings/image.lm2#L8012):**

  ```lm2
  image.gpu\sdl\glWindowPos2iMESA(input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:9750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9750) · [LMX adapter: image.lm2:7994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7994) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_345a92efb0811fd0).

  <a id="reading-method-capi_345a92efb0811fd0"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos2iv`](../../docs/core_catalog/bindings/image.lm2#L47708)

  **Форма вызова [`glWindowPos2iv`](../../docs/core_catalog/bindings/image.lm2#L47708):**

  ```lm2
  image.gpu\sdl\glWindowPos2iv(input_v)
  ```

  Источник: [SDL_opengl_glext.h:747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-747) · [LMX adapter: image.lm2:47682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47682) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_558d646701edb072).

  <a id="reading-method-capi_558d646701edb072"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos2ivARB`](../../docs/core_catalog/bindings/image.lm2#L47714)

  **Форма вызова [`glWindowPos2ivARB`](../../docs/core_catalog/bindings/image.lm2#L47714):**

  ```lm2
  image.gpu\sdl\glWindowPos2ivARB(input_v)
  ```

  Источник: [SDL_opengl_glext.h:5223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5223) · [LMX adapter: image.lm2:47682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47682) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fa4a6b779ba58077).

  <a id="reading-method-capi_fa4a6b779ba58077"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos2ivMESA`](../../docs/core_catalog/bindings/image.lm2#L47720)

  **Форма вызова [`glWindowPos2ivMESA`](../../docs/core_catalog/bindings/image.lm2#L47720):**

  ```lm2
  image.gpu\sdl\glWindowPos2ivMESA(input_v)
  ```

  Источник: [SDL_opengl_glext.h:9751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9751) · [LMX adapter: image.lm2:47682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47682) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b4e0e46fe7f09e7c).

  <a id="reading-method-capi_b4e0e46fe7f09e7c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos2s`](../../docs/core_catalog/bindings/image.lm2#L8300)

  **Форма вызова [`glWindowPos2s`](../../docs/core_catalog/bindings/image.lm2#L8300):**

  ```lm2
  image.gpu\sdl\glWindowPos2s(input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-748) · [LMX adapter: image.lm2:8294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8294) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3ba0e9f83c3ac70b).

  <a id="reading-method-capi_3ba0e9f83c3ac70b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos2sARB`](../../docs/core_catalog/bindings/image.lm2#L8306)

  **Форма вызова [`glWindowPos2sARB`](../../docs/core_catalog/bindings/image.lm2#L8306):**

  ```lm2
  image.gpu\sdl\glWindowPos2sARB(input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:5224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5224) · [LMX adapter: image.lm2:8294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8294) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bf6b11f49c18389e).

  <a id="reading-method-capi_bf6b11f49c18389e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos2sMESA`](../../docs/core_catalog/bindings/image.lm2#L8312)

  **Форма вызова [`glWindowPos2sMESA`](../../docs/core_catalog/bindings/image.lm2#L8312):**

  ```lm2
  image.gpu\sdl\glWindowPos2sMESA(input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:9752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9752) · [LMX adapter: image.lm2:8294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8294) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c77f9bebff0c405d).

  <a id="reading-method-capi_c77f9bebff0c405d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos2sv`](../../docs/core_catalog/bindings/image.lm2#L47876)

  **Форма вызова [`glWindowPos2sv`](../../docs/core_catalog/bindings/image.lm2#L47876):**

  ```lm2
  image.gpu\sdl\glWindowPos2sv(input_v)
  ```

  Источник: [SDL_opengl_glext.h:749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-749) · [LMX adapter: image.lm2:47850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47850) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f120445fe018e017).

  <a id="reading-method-capi_f120445fe018e017"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos2svARB`](../../docs/core_catalog/bindings/image.lm2#L47882)

  **Форма вызова [`glWindowPos2svARB`](../../docs/core_catalog/bindings/image.lm2#L47882):**

  ```lm2
  image.gpu\sdl\glWindowPos2svARB(input_v)
  ```

  Источник: [SDL_opengl_glext.h:5225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5225) · [LMX adapter: image.lm2:47850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47850) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c366c909f7046907).

  <a id="reading-method-capi_c366c909f7046907"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos2svMESA`](../../docs/core_catalog/bindings/image.lm2#L47888)

  **Форма вызова [`glWindowPos2svMESA`](../../docs/core_catalog/bindings/image.lm2#L47888):**

  ```lm2
  image.gpu\sdl\glWindowPos2svMESA(input_v)
  ```

  Источник: [SDL_opengl_glext.h:9753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9753) · [LMX adapter: image.lm2:47850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47850) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_70a1ead431ea2bf4).

  <a id="reading-method-capi_70a1ead431ea2bf4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos3d`](../../docs/core_catalog/bindings/image.lm2#L5370)

  **Форма вызова [`glWindowPos3d`](../../docs/core_catalog/bindings/image.lm2#L5370):**

  ```lm2
  image.gpu\sdl\glWindowPos3d(input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-750) · [LMX adapter: image.lm2:5363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5363) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_96e8c778a512b3f5).

  <a id="reading-method-capi_96e8c778a512b3f5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos3dARB`](../../docs/core_catalog/bindings/image.lm2#L5377)

  **Форма вызова [`glWindowPos3dARB`](../../docs/core_catalog/bindings/image.lm2#L5377):**

  ```lm2
  image.gpu\sdl\glWindowPos3dARB(input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:5226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5226) · [LMX adapter: image.lm2:5363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5363) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_97d5e34e34a344f6).

  <a id="reading-method-capi_97d5e34e34a344f6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos3dMESA`](../../docs/core_catalog/bindings/image.lm2#L5384)

  **Форма вызова [`glWindowPos3dMESA`](../../docs/core_catalog/bindings/image.lm2#L5384):**

  ```lm2
  image.gpu\sdl\glWindowPos3dMESA(input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:9754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9754) · [LMX adapter: image.lm2:5363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5363) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e1195c5702351856).

  <a id="reading-method-capi_e1195c5702351856"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos3dv`](../../docs/core_catalog/bindings/image.lm2#L47018)

  **Форма вызова [`glWindowPos3dv`](../../docs/core_catalog/bindings/image.lm2#L47018):**

  ```lm2
  image.gpu\sdl\glWindowPos3dv(input_v)
  ```

  Источник: [SDL_opengl_glext.h:751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-751) · [LMX adapter: image.lm2:46974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46974) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_90160f55433b0666).

  <a id="reading-method-capi_90160f55433b0666"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos3dvARB`](../../docs/core_catalog/bindings/image.lm2#L47024)

  **Форма вызова [`glWindowPos3dvARB`](../../docs/core_catalog/bindings/image.lm2#L47024):**

  ```lm2
  image.gpu\sdl\glWindowPos3dvARB(input_v)
  ```

  Источник: [SDL_opengl_glext.h:5227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5227) · [LMX adapter: image.lm2:46974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46974) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2c3c9c32eab0dd7a).

  <a id="reading-method-capi_2c3c9c32eab0dd7a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos3dvMESA`](../../docs/core_catalog/bindings/image.lm2#L47030)

  **Форма вызова [`glWindowPos3dvMESA`](../../docs/core_catalog/bindings/image.lm2#L47030):**

  ```lm2
  image.gpu\sdl\glWindowPos3dvMESA(input_v)
  ```

  Источник: [SDL_opengl_glext.h:9755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9755) · [LMX adapter: image.lm2:46974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46974) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_70fe03361e5462cf).

  <a id="reading-method-capi_70fe03361e5462cf"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos3f`](../../docs/core_catalog/bindings/image.lm2#L7388)

  **Форма вызова [`glWindowPos3f`](../../docs/core_catalog/bindings/image.lm2#L7388):**

  ```lm2
  image.gpu\sdl\glWindowPos3f(input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-752) · [LMX adapter: image.lm2:7381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7381) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_37a324de5c924af8).

  <a id="reading-method-capi_37a324de5c924af8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos3fARB`](../../docs/core_catalog/bindings/image.lm2#L7395)

  **Форма вызова [`glWindowPos3fARB`](../../docs/core_catalog/bindings/image.lm2#L7395):**

  ```lm2
  image.gpu\sdl\glWindowPos3fARB(input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:5228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5228) · [LMX adapter: image.lm2:7381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7381) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c8b9120b36b66873).

  <a id="reading-method-capi_c8b9120b36b66873"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos3fMESA`](../../docs/core_catalog/bindings/image.lm2#L7402)

  **Форма вызова [`glWindowPos3fMESA`](../../docs/core_catalog/bindings/image.lm2#L7402):**

  ```lm2
  image.gpu\sdl\glWindowPos3fMESA(input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:9756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9756) · [LMX adapter: image.lm2:7381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7381) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_23d5c56b1aad73df).

  <a id="reading-method-capi_23d5c56b1aad73df"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos3fv`](../../docs/core_catalog/bindings/image.lm2#L47471)

  **Форма вызова [`glWindowPos3fv`](../../docs/core_catalog/bindings/image.lm2#L47471):**

  ```lm2
  image.gpu\sdl\glWindowPos3fv(input_v)
  ```

  Источник: [SDL_opengl_glext.h:753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-753) · [LMX adapter: image.lm2:47427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47427) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_44dab9b7eecac233).

  <a id="reading-method-capi_44dab9b7eecac233"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos3fvARB`](../../docs/core_catalog/bindings/image.lm2#L47477)

  **Форма вызова [`glWindowPos3fvARB`](../../docs/core_catalog/bindings/image.lm2#L47477):**

  ```lm2
  image.gpu\sdl\glWindowPos3fvARB(input_v)
  ```

  Источник: [SDL_opengl_glext.h:5229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5229) · [LMX adapter: image.lm2:47427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47427) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bf8b3cabfa664709).

  <a id="reading-method-capi_bf8b3cabfa664709"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos3fvMESA`](../../docs/core_catalog/bindings/image.lm2#L47483)

  **Форма вызова [`glWindowPos3fvMESA`](../../docs/core_catalog/bindings/image.lm2#L47483):**

  ```lm2
  image.gpu\sdl\glWindowPos3fvMESA(input_v)
  ```

  Источник: [SDL_opengl_glext.h:9757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9757) · [LMX adapter: image.lm2:47427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47427) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9f292029fbfdcbd9).

  <a id="reading-method-capi_9f292029fbfdcbd9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos3i`](../../docs/core_catalog/bindings/image.lm2#L8041)

  **Форма вызова [`glWindowPos3i`](../../docs/core_catalog/bindings/image.lm2#L8041):**

  ```lm2
  image.gpu\sdl\glWindowPos3i(input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-754) · [LMX adapter: image.lm2:8034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8034) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7e30bdab71f4ab56).

  <a id="reading-method-capi_7e30bdab71f4ab56"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos3iARB`](../../docs/core_catalog/bindings/image.lm2#L8048)

  **Форма вызова [`glWindowPos3iARB`](../../docs/core_catalog/bindings/image.lm2#L8048):**

  ```lm2
  image.gpu\sdl\glWindowPos3iARB(input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:5230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5230) · [LMX adapter: image.lm2:8034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8034) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1c18f88d098da870).

  <a id="reading-method-capi_1c18f88d098da870"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos3iMESA`](../../docs/core_catalog/bindings/image.lm2#L8055)

  **Форма вызова [`glWindowPos3iMESA`](../../docs/core_catalog/bindings/image.lm2#L8055):**

  ```lm2
  image.gpu\sdl\glWindowPos3iMESA(input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:9758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9758) · [LMX adapter: image.lm2:8034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8034) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3b5a4e69552e366f).

  <a id="reading-method-capi_3b5a4e69552e366f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos3iv`](../../docs/core_catalog/bindings/image.lm2#L47726)

  **Форма вызова [`glWindowPos3iv`](../../docs/core_catalog/bindings/image.lm2#L47726):**

  ```lm2
  image.gpu\sdl\glWindowPos3iv(input_v)
  ```

  Источник: [SDL_opengl_glext.h:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-755) · [LMX adapter: image.lm2:47682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47682) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8654ba83bae63f08).

  <a id="reading-method-capi_8654ba83bae63f08"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos3ivARB`](../../docs/core_catalog/bindings/image.lm2#L47732)

  **Форма вызова [`glWindowPos3ivARB`](../../docs/core_catalog/bindings/image.lm2#L47732):**

  ```lm2
  image.gpu\sdl\glWindowPos3ivARB(input_v)
  ```

  Источник: [SDL_opengl_glext.h:5231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5231) · [LMX adapter: image.lm2:47682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47682) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_efd0bdf137f84726).

  <a id="reading-method-capi_efd0bdf137f84726"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos3ivMESA`](../../docs/core_catalog/bindings/image.lm2#L47738)

  **Форма вызова [`glWindowPos3ivMESA`](../../docs/core_catalog/bindings/image.lm2#L47738):**

  ```lm2
  image.gpu\sdl\glWindowPos3ivMESA(input_v)
  ```

  Источник: [SDL_opengl_glext.h:9759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9759) · [LMX adapter: image.lm2:47682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47682) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a01c5b81a7f8929a).

  <a id="reading-method-capi_a01c5b81a7f8929a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos3s`](../../docs/core_catalog/bindings/image.lm2#L8341)

  **Форма вызова [`glWindowPos3s`](../../docs/core_catalog/bindings/image.lm2#L8341):**

  ```lm2
  image.gpu\sdl\glWindowPos3s(input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-756) · [LMX adapter: image.lm2:8334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8334) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0c72e4ca3a47bd11).

  <a id="reading-method-capi_0c72e4ca3a47bd11"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos3sARB`](../../docs/core_catalog/bindings/image.lm2#L8348)

  **Форма вызова [`glWindowPos3sARB`](../../docs/core_catalog/bindings/image.lm2#L8348):**

  ```lm2
  image.gpu\sdl\glWindowPos3sARB(input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:5232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5232) · [LMX adapter: image.lm2:8334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8334) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0bf3ad50b0bb4920).

  <a id="reading-method-capi_0bf3ad50b0bb4920"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos3sMESA`](../../docs/core_catalog/bindings/image.lm2#L8355)

  **Форма вызова [`glWindowPos3sMESA`](../../docs/core_catalog/bindings/image.lm2#L8355):**

  ```lm2
  image.gpu\sdl\glWindowPos3sMESA(input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:9760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9760) · [LMX adapter: image.lm2:8334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8334) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fe64270083d72eac).

  <a id="reading-method-capi_fe64270083d72eac"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos3sv`](../../docs/core_catalog/bindings/image.lm2#L47894)

  **Форма вызова [`glWindowPos3sv`](../../docs/core_catalog/bindings/image.lm2#L47894):**

  ```lm2
  image.gpu\sdl\glWindowPos3sv(input_v)
  ```

  Источник: [SDL_opengl_glext.h:757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-757) · [LMX adapter: image.lm2:47850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47850) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d153fb7dbacfa8bd).

  <a id="reading-method-capi_d153fb7dbacfa8bd"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos3svARB`](../../docs/core_catalog/bindings/image.lm2#L47900)

  **Форма вызова [`glWindowPos3svARB`](../../docs/core_catalog/bindings/image.lm2#L47900):**

  ```lm2
  image.gpu\sdl\glWindowPos3svARB(input_v)
  ```

  Источник: [SDL_opengl_glext.h:5233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5233) · [LMX adapter: image.lm2:47850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47850) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_64eea527d6605257).

  <a id="reading-method-capi_64eea527d6605257"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos3svMESA`](../../docs/core_catalog/bindings/image.lm2#L47906)

  **Форма вызова [`glWindowPos3svMESA`](../../docs/core_catalog/bindings/image.lm2#L47906):**

  ```lm2
  image.gpu\sdl\glWindowPos3svMESA(input_v)
  ```

  Источник: [SDL_opengl_glext.h:9761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9761) · [LMX adapter: image.lm2:47850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47850) · [glWindowPos.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glWindowPos.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d74f39cca44b5ff6).

  <a id="reading-method-capi_d74f39cca44b5ff6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos4dMESA`](../../docs/core_catalog/bindings/image.lm2#L5431)

  **Форма вызова [`glWindowPos4dMESA`](../../docs/core_catalog/bindings/image.lm2#L5431):**

  ```lm2
  image.gpu\sdl\glWindowPos4dMESA(input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:9762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9762) · [LMX adapter: image.lm2:5423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5423) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d9c0b7a10c4c8f89).

  <a id="reading-method-capi_d9c0b7a10c4c8f89"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos4dvMESA`](../../docs/core_catalog/bindings/image.lm2#L47035)

  **Форма вызова [`glWindowPos4dvMESA`](../../docs/core_catalog/bindings/image.lm2#L47035):**

  ```lm2
  image.gpu\sdl\glWindowPos4dvMESA(input_v)
  ```

  Источник: [SDL_opengl_glext.h:9763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9763) · [LMX adapter: image.lm2:46974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46974) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_eeaef94130e75ac6).

  <a id="reading-method-capi_eeaef94130e75ac6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos4fMESA`](../../docs/core_catalog/bindings/image.lm2#L7449)

  **Форма вызова [`glWindowPos4fMESA`](../../docs/core_catalog/bindings/image.lm2#L7449):**

  ```lm2
  image.gpu\sdl\glWindowPos4fMESA(input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:9764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9764) · [LMX adapter: image.lm2:7441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7441) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_38273e95e9c9e1c8).

  <a id="reading-method-capi_38273e95e9c9e1c8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos4fvMESA`](../../docs/core_catalog/bindings/image.lm2#L47488)

  **Форма вызова [`glWindowPos4fvMESA`](../../docs/core_catalog/bindings/image.lm2#L47488):**

  ```lm2
  image.gpu\sdl\glWindowPos4fvMESA(input_v)
  ```

  Источник: [SDL_opengl_glext.h:9765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9765) · [LMX adapter: image.lm2:47427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47427) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_17b0ca8b39600851).

  <a id="reading-method-capi_17b0ca8b39600851"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos4iMESA`](../../docs/core_catalog/bindings/image.lm2#L8088)

  **Форма вызова [`glWindowPos4iMESA`](../../docs/core_catalog/bindings/image.lm2#L8088):**

  ```lm2
  image.gpu\sdl\glWindowPos4iMESA(input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:9766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9766) · [LMX adapter: image.lm2:8080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8080) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5e3f3e435c0e1d3f).

  <a id="reading-method-capi_5e3f3e435c0e1d3f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos4ivMESA`](../../docs/core_catalog/bindings/image.lm2#L47743)

  **Форма вызова [`glWindowPos4ivMESA`](../../docs/core_catalog/bindings/image.lm2#L47743):**

  ```lm2
  image.gpu\sdl\glWindowPos4ivMESA(input_v)
  ```

  Источник: [SDL_opengl_glext.h:9767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9767) · [LMX adapter: image.lm2:47682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47682) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d482c19d1246cde4).

  <a id="reading-method-capi_d482c19d1246cde4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos4sMESA`](../../docs/core_catalog/bindings/image.lm2#L8388)

  **Форма вызова [`glWindowPos4sMESA`](../../docs/core_catalog/bindings/image.lm2#L8388):**

  ```lm2
  image.gpu\sdl\glWindowPos4sMESA(input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:9768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9768) · [LMX adapter: image.lm2:8380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8380) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4ee7731d9b195fc8).

  <a id="reading-method-capi_4ee7731d9b195fc8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowPos4svMESA`](../../docs/core_catalog/bindings/image.lm2#L47911)

  **Форма вызова [`glWindowPos4svMESA`](../../docs/core_catalog/bindings/image.lm2#L47911):**

  ```lm2
  image.gpu\sdl\glWindowPos4svMESA(input_v)
  ```

  Источник: [SDL_opengl_glext.h:9769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9769) · [LMX adapter: image.lm2:47850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47850) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2fce9def3eb6e48e).

  <a id="reading-method-capi_2fce9def3eb6e48e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glWindowRectanglesEXT`](../../docs/core_catalog/bindings/image.lm2#L21933)

  **Форма вызова [`glWindowRectanglesEXT`](../../docs/core_catalog/bindings/image.lm2#L21933):**

  ```lm2
  image.gpu\sdl\glWindowRectanglesEXT(input_mode input_count input_box)
  ```

  Источник: [SDL_opengl_glext.h:9375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9375) · [LMX adapter: image.lm2:21924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21924) · [gl.xml:29681](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29681)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_374453245da453b6).

  <a id="reading-method-capi_374453245da453b6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_acquire_swapchain`](../../docs/core_catalog/bindings/image.lm2#L55953)

  получить информацию о цепочке обмена для следующего прохода рендеринга цепочки обмена, вызывать ровно один раз за frame

  **Форма вызова [`sapp_acquire_swapchain`](../../docs/core_catalog/bindings/image.lm2#L55953):**

  ```lm2
  image.gpu\sokol\sapp_acquire_swapchain()
  ```

  **Реализация в заголовке:** [sokol_app.h:15066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15066) · [LMX adapter: image.lm2:55947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55947)

  Источник: [sokol_app.h:2200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2200) · [LMX adapter: image.lm2:55947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55947) · [sokol_app.h:2201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2201) · [LMX adapter: image.lm2:55947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55947)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_ea5fcb05c0ab645d).

  <a id="reading-method-capi_ea5fcb05c0ab645d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_android_get_native_window`](../../docs/core_catalog/bindings/image.lm2#L55608)

  Android: получить собственный window handle

  **Форма вызова [`sapp_android_get_native_window`](../../docs/core_catalog/bindings/image.lm2#L55608):**

  ```lm2
  image.gpu\sokol\sapp_android_get_native_window()
  ```

  **Реализация в заголовке:** [sokol_app.h:15231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15231) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55596)

  Источник: [sokol_app.h:2318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2318) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55596) · [sokol_app.h:2319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2319) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55596)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_1caa34253c77e7de).

  <a id="reading-method-capi_1caa34253c77e7de"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_d3d11_get_swap_chain`](../../docs/core_catalog/bindings/image.lm2#L55614)

  D3D11: получить pointer на object IDXGISwapChain.

  **Форма вызова [`sapp_d3d11_get_swap_chain`](../../docs/core_catalog/bindings/image.lm2#L55614):**

  ```lm2
  image.gpu\sokol\sapp_d3d11_get_swap_chain()
  ```

  **Реализация в заголовке:** [sokol_app.h:15161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15161) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55596)

  Источник: [sokol_app.h:2298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2298) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55596) · [sokol_app.h:2299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2299) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55596)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_56db0f47188acfa0).

  <a id="reading-method-capi_56db0f47188acfa0"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_ios_get_window`](../../docs/core_catalog/bindings/image.lm2#L55632)

  iOS: получить мостовой pointer на iOS UIWindow.

  **Форма вызова [`sapp_ios_get_window`](../../docs/core_catalog/bindings/image.lm2#L55632):**

  ```lm2
  image.gpu\sokol\sapp_ios_get_window()
  ```

  **Реализация в заголовке:** [sokol_app.h:15151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15151) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55596)

  Источник: [sokol_app.h:2295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2295) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55596) · [sokol_app.h:2296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2296) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55596)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_c6812a963cca1085).

  <a id="reading-method-capi_c6812a963cca1085"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_is_fullscreen`](../../docs/core_catalog/bindings/image.lm2#L55847)

  запросить полноэкранный режим

  **Форма вызова [`sapp_is_fullscreen`](../../docs/core_catalog/bindings/image.lm2#L55847):**

  ```lm2
  image.gpu\sokol\sapp_is_fullscreen()
  ```

  **Реализация в заголовке:** [sokol_app.h:14753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14753) · [LMX adapter: image.lm2:55829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55829)

  Источник: [sokol_app.h:2227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2227) · [LMX adapter: image.lm2:55829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55829) · [sokol_app.h:2228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2228) · [LMX adapter: image.lm2:55829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55829)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_a8952dcd462fe061).

  <a id="reading-method-capi_a8952dcd462fe061"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_macos_get_window`](../../docs/core_catalog/bindings/image.lm2#L55638)

  macOS: получить мостовой pointer на macOS NSWindow.

  **Форма вызова [`sapp_macos_get_window`](../../docs/core_catalog/bindings/image.lm2#L55638):**

  ```lm2
  image.gpu\sokol\sapp_macos_get_window()
  ```

  **Реализация в заголовке:** [sokol_app.h:15141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15141) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55596)

  Источник: [sokol_app.h:2293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2293) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55596) · [sokol_app.h:2294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2294) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55596)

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

- [`image.gpu\AddVulkanRenderSemaphores`](../../docs/core_catalog/bindings/image.lm2#L44539)

  Добавьте набор semaphore синхронизации для текущего frame.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_AddVulkanRenderSemaphores`](../../docs/core_catalog/bindings/image.lm2#L44539):**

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

  Источник: [SDL_render.h:2731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2731) · [LMX adapter: image.lm2:44526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44526) · [SDL_render.h:2759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2759) · [LMX adapter: image.lm2:44526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44526)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ff85759048bc7c25).

  <a id="reading-method-capi_ff85759048bc7c25"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.gpu\GetRenderMetalCommandEncoder`](../../docs/core_catalog/bindings/image.lm2#L46610)

  Получите кодировщик команды Metal для текущего frame.

  **Результат:** `id<MTLRenderCommandEncoder>` в случае успеха или NULL, если средство рендеринга не является средством рендеринга металла или произошла ошибка.

  **Форма вызова [`SDL_GetRenderMetalCommandEncoder`](../../docs/core_catalog/bindings/image.lm2#L46610):**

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

  Источник: [SDL_render.h:2707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2707) · [LMX adapter: image.lm2:46602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46602) · [SDL_render.h:2728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2728) · [LMX adapter: image.lm2:46602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46602)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e31d5e05cd17a2fc).

  <a id="reading-method-capi_e31d5e05cd17a2fc"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.gpu\GetRenderMetalLayer`](../../docs/core_catalog/bindings/image.lm2#L46617)

  Получите CAMetalLayer, связанный с данным средством визуализации металла.

  **Результат:** `CAMetalLayer *` в случае успеха или NULL, если средство рендеринга не является средством рендеринга металла.

  **Форма вызова [`SDL_GetRenderMetalLayer`](../../docs/core_catalog/bindings/image.lm2#L46617):**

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

  Источник: [SDL_render.h:2689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2689) · [LMX adapter: image.lm2:46602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46602) · [SDL_render.h:2705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2705) · [LMX adapter: image.lm2:46602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46602)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_69a13b30f640408d).

  <a id="reading-method-capi_69a13b30f640408d"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.gpu\Metal_GetLayer`](../../docs/core_catalog/bindings/image.lm2#L10022)

  Получите pointer на резервный CAMetalLayer для данного представления.

  **Результат:** pointer.

  **Форма вызова [`SDL_Metal_GetLayer`](../../docs/core_catalog/bindings/image.lm2#L10022):**

  ```lm2
  image.gpu\sdl\Metal_GetLayer(input_view)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_video.c:6443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_video.c&lang=ru#line-6443)

  Источник: [SDL_metal.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_metal.h&lang=ru#line-93) · [LMX adapter: image.lm2:10015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10015) · [SDL_metal.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_metal.h&lang=ru#line-103) · [LMX adapter: image.lm2:10015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10015)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8ff9d1a675b80aa5).

  <a id="reading-method-capi_8ff9d1a675b80aa5"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\Vulkan_GetInstanceExtensions`](../../docs/core_catalog/bindings/image.lm2#L46758)

  Получите расширения instance Vulkan, необходимые для vkCreateInstance.

  **Результат:** array string имен расширений в случае успеха, NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_Vulkan_GetInstanceExtensions`](../../docs/core_catalog/bindings/image.lm2#L46758):**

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

  Источник: [SDL_vulkan.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_vulkan.h&lang=ru#line-178) · [LMX adapter: image.lm2:46750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46750) · [SDL_vulkan.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_vulkan.h&lang=ru#line-200) · [LMX adapter: image.lm2:46750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46750)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_da331fce399f40c0).

  <a id="reading-method-capi_da331fce399f40c0"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\Vulkan_GetVkGetInstanceProcAddr`](../../docs/core_catalog/bindings/image.lm2#L46287)

  Получите адрес function `vkGetInstanceProcAddr`.

  **Результат:** pointer function для `vkGetInstanceProcAddr` или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_Vulkan_GetVkGetInstanceProcAddr`](../../docs/core_catalog/bindings/image.lm2#L46287):**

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

  Источник: [SDL_vulkan.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_vulkan.h&lang=ru#line-135) · [LMX adapter: image.lm2:46279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46279) · [SDL_vulkan.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_vulkan.h&lang=ru#line-154) · [LMX adapter: image.lm2:46279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46279)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c5feaaa2a1cf5798).

  <a id="reading-method-capi_c5feaaa2a1cf5798"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\Vulkan_LoadLibrary`](../../docs/core_catalog/bindings/image.lm2#L10124)

  Динамически загружайте библиотеку loader Vulkan.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_Vulkan_LoadLibrary`](../../docs/core_catalog/bindings/image.lm2#L10124):**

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

  Источник: [SDL_vulkan.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_vulkan.h&lang=ru#line-83) · [LMX adapter: image.lm2:10117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10117) · [SDL_vulkan.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_vulkan.h&lang=ru#line-133) · [LMX adapter: image.lm2:10117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10117)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_13a030c667f565b5).

  <a id="reading-method-capi_13a030c667f565b5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\Vulkan_UnloadLibrary`](../../docs/core_catalog/bindings/image.lm2#L46312)

  Выгрузите библиотеку Vulkan, ранее загруженную SDL_Vulkan_LoadLibrary().

  **Форма вызова [`SDL_Vulkan_UnloadLibrary`](../../docs/core_catalog/bindings/image.lm2#L46312):**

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

  Источник: [SDL_vulkan.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_vulkan.h&lang=ru#line-156) · [LMX adapter: image.lm2:46307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46307) · [SDL_vulkan.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_vulkan.h&lang=ru#line-176) · [LMX adapter: image.lm2:46307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46307)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c06199c5d4f35b81).

  <a id="reading-method-capi_c06199c5d4f35b81"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\eglBindAPI`](../../docs/core_catalog/bindings/image.lm2#L4636)

  **Форма вызова [`eglBindAPI`](../../docs/core_catalog/bindings/image.lm2#L4636):**

  ```lm2
  image.gpu\sdl\eglBindAPI(input_api)
  ```

  Источник: [SDL_egl.h:751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-751) · [LMX adapter: image.lm2:4631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4631) · [eglBindAPI.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglBindAPI.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_02ff8a4d25b10983).

  <a id="reading-method-capi_02ff8a4d25b10983"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglBindTexImage`](../../docs/core_catalog/bindings/image.lm2#L11062)

  **Форма вызова [`eglBindTexImage`](../../docs/core_catalog/bindings/image.lm2#L11062):**

  ```lm2
  image.gpu\sdl\eglBindTexImage(input_dpy input_surface input_buffer)
  ```

  Источник: [SDL_egl.h:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-705) · [LMX adapter: image.lm2:11053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11053) · [eglBindTexImage.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglBindTexImage.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_acdd6a7035213800).

  <a id="reading-method-capi_acdd6a7035213800"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglBindWaylandDisplayWL`](../../docs/core_catalog/bindings/image.lm2#L11857)

  **Форма вызова [`eglBindWaylandDisplayWL`](../../docs/core_catalog/bindings/image.lm2#L11857):**

  ```lm2
  image.gpu\sdl\eglBindWaylandDisplayWL(input_dpy input_display)
  ```

  Источник: [SDL_egl.h:2333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2333) · [LMX adapter: image.lm2:11850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11850) · [egl.xml:2033](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2033)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_28e82c32f1599d79).

  <a id="reading-method-capi_28e82c32f1599d79"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglChooseConfig`](../../docs/core_catalog/bindings/image.lm2#L11845)

  **Форма вызова [`eglChooseConfig`](../../docs/core_catalog/bindings/image.lm2#L11845):**

  ```lm2
  image.gpu\sdl\eglChooseConfig(input_dpy input_attrib_list input_configs input_config_size input_num_config)
  ```

  Источник: [SDL_egl.h:657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-657) · [LMX adapter: image.lm2:11828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11828) · [eglChooseConfig.xml:55](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglChooseConfig.xml#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8b67e40ca8786a7b).

  <a id="reading-method-capi_8b67e40ca8786a7b"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglClientSignalSyncEXT`](../../docs/core_catalog/bindings/image.lm2#L11519)

  **Форма вызова [`eglClientSignalSyncEXT`](../../docs/core_catalog/bindings/image.lm2#L11519):**

  ```lm2
  image.gpu\sdl\eglClientSignalSyncEXT(input_dpy input_sync input_attrib_list)
  ```

  Источник: [SDL_egl.h:1496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1496) · [LMX adapter: image.lm2:11510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11510)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9cf1637caff23144).

  <a id="reading-method-capi_9cf1637caff23144"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglClientWaitSync`](../../docs/core_catalog/bindings/image.lm2#L11489)

  **Форма вызова [`eglClientWaitSync`](../../docs/core_catalog/bindings/image.lm2#L11489):**

  ```lm2
  image.gpu\sdl\eglClientWaitSync(input_dpy input_sync input_flags input_timeout)
  ```

  Источник: [SDL_egl.h:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-853) · [LMX adapter: image.lm2:11478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11478) · [egl.xml:1167](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1167)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_99d9b2d8d7cf793d).

  <a id="reading-method-capi_99d9b2d8d7cf793d"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglClientWaitSyncKHR`](../../docs/core_catalog/bindings/image.lm2#L11443)

  **Форма вызова [`eglClientWaitSyncKHR`](../../docs/core_catalog/bindings/image.lm2#L11443):**

  ```lm2
  image.gpu\sdl\eglClientWaitSyncKHR(input_dpy input_sync input_flags input_timeout)
  ```

  Источник: [SDL_egl.h:1010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1010) · [LMX adapter: image.lm2:11432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11432) · [egl.xml:1174](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1174)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_73e4648a7988e49d).

  <a id="reading-method-capi_73e4648a7988e49d"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglClientWaitSyncNV`](../../docs/core_catalog/bindings/image.lm2#L11905)

  **Форма вызова [`eglClientWaitSyncNV`](../../docs/core_catalog/bindings/image.lm2#L11905):**

  ```lm2
  image.gpu\sdl\eglClientWaitSyncNV(input_sync input_flags input_timeout)
  ```

  Источник: [SDL_egl.h:2280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2280) · [LMX adapter: image.lm2:11896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11896) · [egl.xml:1182](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1182)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d3640ea2667cd59d).

  <a id="reading-method-capi_d3640ea2667cd59d"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCompositorSetContextAttributesEXT`](../../docs/core_catalog/bindings/image.lm2#L11988)

  **Форма вызова [`eglCompositorSetContextAttributesEXT`](../../docs/core_catalog/bindings/image.lm2#L11988):**

  ```lm2
  image.gpu\sdl\eglCompositorSetContextAttributesEXT(input_external_ref_id input_context_attributes input_num_entries)
  ```

  Источник: [SDL_egl.h:1515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1515) · [LMX adapter: image.lm2:11978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11978) · [egl.xml:2000](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2000)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e66565d37613f046).

  <a id="reading-method-capi_e66565d37613f046"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCompositorSetContextListEXT`](../../docs/core_catalog/bindings/image.lm2#L45672)

  **Форма вызова [`eglCompositorSetContextListEXT`](../../docs/core_catalog/bindings/image.lm2#L45672):**

  ```lm2
  image.gpu\sdl\eglCompositorSetContextListEXT(input_external_ref_ids input_num_entries)
  ```

  Источник: [SDL_egl.h:1514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1514) · [LMX adapter: image.lm2:45665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45665) · [egl.xml:1995](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1995)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2cfdd9b639b12574).

  <a id="reading-method-capi_2cfdd9b639b12574"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCompositorSetSizeEXT`](../../docs/core_catalog/bindings/image.lm2#L4676)

  **Форма вызова [`eglCompositorSetSizeEXT`](../../docs/core_catalog/bindings/image.lm2#L4676):**

  ```lm2
  image.gpu\sdl\eglCompositorSetSizeEXT(input_external_win_id input_width input_height)
  ```

  Источник: [SDL_egl.h:1519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1519) · [LMX adapter: image.lm2:4669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4669) · [egl.xml:2022](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2022)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_24b4406c7edf4399).

  <a id="reading-method-capi_24b4406c7edf4399"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglCopyBuffers`](../../docs/core_catalog/bindings/image.lm2#L11033)

  **Форма вызова [`eglCopyBuffers`](../../docs/core_catalog/bindings/image.lm2#L11033):**

  ```lm2
  image.gpu\sdl\eglCopyBuffers(input_dpy input_surface input_target)
  ```

  Источник: [SDL_egl.h:658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-658) · [LMX adapter: image.lm2:11024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11024)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c37e95e2b34b0d90).

  <a id="reading-method-capi_c37e95e2b34b0d90"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglDebugMessageControlKHR`](../../docs/core_catalog/bindings/image.lm2#L10175)

  **Форма вызова [`eglDebugMessageControlKHR`](../../docs/core_catalog/bindings/image.lm2#L10175):**

  ```lm2
  image.gpu\sdl\eglDebugMessageControlKHR(input_callback input_attrib_list)
  ```

  Источник: [SDL_egl.h:981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-981) · [LMX adapter: image.lm2:10168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10168) · [egl.xml:1342](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1342)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_98571b849c3c91b5).

  <a id="reading-method-capi_98571b849c3c91b5"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglDupNativeFenceFDANDROID`](../../docs/core_catalog/bindings/image.lm2#L11399)

  **Форма вызова [`eglDupNativeFenceFDANDROID`](../../docs/core_catalog/bindings/image.lm2#L11399):**

  ```lm2
  image.gpu\sdl\eglDupNativeFenceFDANDROID(input_dpy input_sync)
  ```

  Источник: [SDL_egl.h:1407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1407) · [LMX adapter: image.lm2:11392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11392)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5f7cd0661362d713).

  <a id="reading-method-capi_5f7cd0661362d713"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglExportDMABUFImageMESA`](../../docs/core_catalog/bindings/image.lm2#L10547)

  **Форма вызова [`eglExportDMABUFImageMESA`](../../docs/core_catalog/bindings/image.lm2#L10547):**

  ```lm2
  image.gpu\sdl\eglExportDMABUFImageMESA(input_dpy input_image input_fds input_strides input_offsets)
  ```

  Источник: [SDL_egl.h:1956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1956) · [LMX adapter: image.lm2:10535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10535) · [egl.xml:1393](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1393)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_352ca68283566aa5).

  <a id="reading-method-capi_352ca68283566aa5"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglExportDMABUFImageQueryMESA`](../../docs/core_catalog/bindings/image.lm2#L10564)

  **Форма вызова [`eglExportDMABUFImageQueryMESA`](../../docs/core_catalog/bindings/image.lm2#L10564):**

  ```lm2
  image.gpu\sdl\eglExportDMABUFImageQueryMESA(input_dpy input_image input_fourcc input_num_planes input_modifiers)
  ```

  Источник: [SDL_egl.h:1955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1955) · [LMX adapter: image.lm2:10552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10552) · [egl.xml:1401](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1401)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3de6e5d21d1d9b4b).

  <a id="reading-method-capi_3de6e5d21d1d9b4b"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglExportDRMImageMESA`](../../docs/core_catalog/bindings/image.lm2#L10530)

  **Форма вызова [`eglExportDRMImageMESA`](../../docs/core_catalog/bindings/image.lm2#L10530):**

  ```lm2
  image.gpu\sdl\eglExportDRMImageMESA(input_dpy input_image input_name input_handle input_stride)
  ```

  Источник: [SDL_egl.h:1946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1946) · [LMX adapter: image.lm2:10519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10519) · [egl.xml:1409](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1409)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bc99abc5b933bb6d).

  <a id="reading-method-capi_bc99abc5b933bb6d"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglFenceNV`](../../docs/core_catalog/bindings/image.lm2#L4626)

  **Форма вызова [`eglFenceNV`](../../docs/core_catalog/bindings/image.lm2#L4626):**

  ```lm2
  image.gpu\sdl\eglFenceNV(input_sync)
  ```

  Источник: [SDL_egl.h:2279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2279) · [LMX adapter: image.lm2:4616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4616)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1e8d2965dcf8c0be).

  <a id="reading-method-capi_1e8d2965dcf8c0be"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglGetCompositorTimingANDROID`](../../docs/core_catalog/bindings/image.lm2#L11202)

  **Форма вызова [`eglGetCompositorTimingANDROID`](../../docs/core_catalog/bindings/image.lm2#L11202):**

  ```lm2
  image.gpu\sdl\eglGetCompositorTimingANDROID(input_dpy input_surface input_numTimestamps input_names input_values)
  ```

  Источник: [SDL_egl.h:1378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1378) · [LMX adapter: image.lm2:11188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11188) · [egl.xml:1595](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1595)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_094b715e8147cc7c).

  <a id="reading-method-capi_094b715e8147cc7c"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglGetCompositorTimingSupportedANDROID`](../../docs/core_catalog/bindings/image.lm2#L11082)

  **Форма вызова [`eglGetCompositorTimingSupportedANDROID`](../../docs/core_catalog/bindings/image.lm2#L11082):**

  ```lm2
  image.gpu\sdl\eglGetCompositorTimingSupportedANDROID(input_dpy input_surface input_name)
  ```

  Источник: [SDL_egl.h:1377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1377) · [LMX adapter: image.lm2:11073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11073) · [egl.xml:1589](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1589)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_463b11863bb588ba).

  <a id="reading-method-capi_463b11863bb588ba"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglGetConfigAttrib`](../../docs/core_catalog/bindings/image.lm2#L10301)

  **Форма вызова [`eglGetConfigAttrib`](../../docs/core_catalog/bindings/image.lm2#L10301):**

  ```lm2
  image.gpu\sdl\eglGetConfigAttrib(input_dpy input_config input_attribute input_value)
  ```

  Источник: [SDL_egl.h:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-665) · [LMX adapter: image.lm2:10290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10290) · [eglGetConfigAttrib.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglGetConfigAttrib.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4c8d39630269c996).

  <a id="reading-method-capi_4c8d39630269c996"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglGetConfigs`](../../docs/core_catalog/bindings/image.lm2#L11727)

  **Форма вызова [`eglGetConfigs`](../../docs/core_catalog/bindings/image.lm2#L11727):**

  ```lm2
  image.gpu\sdl\eglGetConfigs(input_dpy input_configs input_config_size input_num_config)
  ```

  Источник: [SDL_egl.h:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-666) · [LMX adapter: image.lm2:11716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11716) · [eglGetConfigs.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglGetConfigs.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7adc493f897365f7).

  <a id="reading-method-capi_7adc493f897365f7"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglGetCurrentContext`](../../docs/core_catalog/bindings/image.lm2#L45906)

  **Форма вызова [`eglGetCurrentContext`](../../docs/core_catalog/bindings/image.lm2#L45906):**

  ```lm2
  image.gpu\sdl\eglGetCurrentContext()
  ```

  Источник: [SDL_egl.h:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-787) · [LMX adapter: image.lm2:45901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45901)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ab5a3a363a74aa45).

  <a id="reading-method-capi_ab5a3a363a74aa45"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglGetCurrentDisplay`](../../docs/core_catalog/bindings/image.lm2#L45914)

  **Форма вызова [`eglGetCurrentDisplay`](../../docs/core_catalog/bindings/image.lm2#L45914):**

  ```lm2
  image.gpu\sdl\eglGetCurrentDisplay()
  ```

  Источник: [SDL_egl.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-667) · [LMX adapter: image.lm2:45909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45909)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_54ee7147a83a1121).

  <a id="reading-method-capi_54ee7147a83a1121"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglGetDisplay`](../../docs/core_catalog/bindings/image.lm2#L4611)

  **Форма вызова [`eglGetDisplay`](../../docs/core_catalog/bindings/image.lm2#L4611):**

  ```lm2
  image.gpu\sdl\eglGetDisplay(input_display_id)
  ```

  Источник: [SDL_egl.h:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-669) · [LMX adapter: image.lm2:4606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4606) · [egl.xml:1445](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1445)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9e3275b578cadc97).

  <a id="reading-method-capi_9e3275b578cadc97"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglGetDisplayDriverConfig`](../../docs/core_catalog/bindings/image.lm2#L4592)

  **Форма вызова [`eglGetDisplayDriverConfig`](../../docs/core_catalog/bindings/image.lm2#L4592):**

  ```lm2
  image.gpu\sdl\eglGetDisplayDriverConfig(input_dpy)
  ```

  Источник: [SDL_egl.h:1975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1975) · [LMX adapter: image.lm2:4587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4587)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_42c148a00f9aca83).

  <a id="reading-method-capi_42c148a00f9aca83"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglGetDisplayDriverName`](../../docs/core_catalog/bindings/image.lm2#L4601)

  **Форма вызова [`eglGetDisplayDriverName`](../../docs/core_catalog/bindings/image.lm2#L4601):**

  ```lm2
  image.gpu\sdl\eglGetDisplayDriverName(input_dpy)
  ```

  Источник: [SDL_egl.h:1976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1976) · [LMX adapter: image.lm2:4596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4596)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_91854af948eca44e).

  <a id="reading-method-capi_91854af948eca44e"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglGetError`](../../docs/core_catalog/bindings/image.lm2#L45930)

  **Форма вызова [`eglGetError`](../../docs/core_catalog/bindings/image.lm2#L45930):**

  ```lm2
  image.gpu\sdl\eglGetError()
  ```

  Источник: [SDL_egl.h:670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-670) · [LMX adapter: image.lm2:45925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45925)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e85821253b9e5969).

  <a id="reading-method-capi_e85821253b9e5969"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglGetFrameTimestampSupportedANDROID`](../../docs/core_catalog/bindings/image.lm2#L11095)

  **Форма вызова [`eglGetFrameTimestampSupportedANDROID`](../../docs/core_catalog/bindings/image.lm2#L11095):**

  ```lm2
  image.gpu\sdl\eglGetFrameTimestampSupportedANDROID(input_dpy input_surface input_timestamp)
  ```

  Источник: [SDL_egl.h:1380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1380) · [LMX adapter: image.lm2:11086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11086) · [egl.xml:1609](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1609)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5197d802c32c6150).

  <a id="reading-method-capi_5197d802c32c6150"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglGetFrameTimestampsANDROID`](../../docs/core_catalog/bindings/image.lm2#L11253)

  **Форма вызова [`eglGetFrameTimestampsANDROID`](../../docs/core_catalog/bindings/image.lm2#L11253):**

  ```lm2
  image.gpu\sdl\eglGetFrameTimestampsANDROID(input_dpy input_surface input_frameId input_numTimestamps input_timestamps input_values)
  ```

  Источник: [SDL_egl.h:1381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1381) · [LMX adapter: image.lm2:11237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11237) · [egl.xml:1615](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1615)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d5aa11ab7f5dd62c).

  <a id="reading-method-capi_d5aa11ab7f5dd62c"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglGetMscRateANGLE`](../../docs/core_catalog/bindings/image.lm2#L11312)

  **Форма вызова [`eglGetMscRateANGLE`](../../docs/core_catalog/bindings/image.lm2#L11312):**

  ```lm2
  image.gpu\sdl\eglGetMscRateANGLE(input_dpy input_surface input_numerator input_denominator)
  ```

  Источник: [SDL_egl.h:1451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1451) · [LMX adapter: image.lm2:11302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11302) · [egl.xml:1460](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1460)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a59b65810a58003f).

  <a id="reading-method-capi_a59b65810a58003f"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglGetNativeClientBufferANDROID`](../../docs/core_catalog/bindings/image.lm2#L48144)

  **Форма вызова [`eglGetNativeClientBufferANDROID`](../../docs/core_catalog/bindings/image.lm2#L48144):**

  ```lm2
  image.gpu\sdl\eglGetNativeClientBufferANDROID(input_buffer)
  ```

  Источник: [SDL_egl.h:1390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1390) · [LMX adapter: image.lm2:48139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48139) · [egl.xml:1467](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1467)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5c5d4deb6204f75b).

  <a id="reading-method-capi_5c5d4deb6204f75b"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglGetNextFrameIdANDROID`](../../docs/core_catalog/bindings/image.lm2#L11326)

  **Форма вызова [`eglGetNextFrameIdANDROID`](../../docs/core_catalog/bindings/image.lm2#L11326):**

  ```lm2
  image.gpu\sdl\eglGetNextFrameIdANDROID(input_dpy input_surface input_frameId)
  ```

  Источник: [SDL_egl.h:1379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1379) · [LMX adapter: image.lm2:11317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11317) · [egl.xml:1603](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1603)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6b4f8eb1a017d47a).

  <a id="reading-method-capi_6b4f8eb1a017d47a"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglGetOutputLayersEXT`](../../docs/core_catalog/bindings/image.lm2#L11782)

  **Форма вызова [`eglGetOutputLayersEXT`](../../docs/core_catalog/bindings/image.lm2#L11782):**

  ```lm2
  image.gpu\sdl\eglGetOutputLayersEXT(input_dpy input_attrib_list input_layers input_max_layers input_num_layers)
  ```

  Источник: [SDL_egl.h:1717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1717) · [LMX adapter: image.lm2:11769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11769) · [egl.xml:1471](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1471)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dfa941e5d1410ce4).

  <a id="reading-method-capi_dfa941e5d1410ce4"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglGetOutputPortsEXT`](../../docs/core_catalog/bindings/image.lm2#L11800)

  **Форма вызова [`eglGetOutputPortsEXT`](../../docs/core_catalog/bindings/image.lm2#L11800):**

  ```lm2
  image.gpu\sdl\eglGetOutputPortsEXT(input_dpy input_attrib_list input_ports input_max_ports input_num_ports)
  ```

  Источник: [SDL_egl.h:1718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1718) · [LMX adapter: image.lm2:11787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11787) · [egl.xml:1479](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1479)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_64c68904a6b7749e).

  <a id="reading-method-capi_64c68904a6b7749e"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglGetPlatformDisplay`](../../docs/core_catalog/bindings/image.lm2#L11933)

  **Форма вызова [`eglGetPlatformDisplay`](../../docs/core_catalog/bindings/image.lm2#L11933):**

  ```lm2
  image.gpu\sdl\eglGetPlatformDisplay(input_platform input_native_display input_attrib_list)
  ```

  Источник: [SDL_egl.h:857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-857) · [LMX adapter: image.lm2:11924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11924) · [eglGetPlatformDisplay.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglGetPlatformDisplay.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9432aca6bfeb9bbd).

  <a id="reading-method-capi_9432aca6bfeb9bbd"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglGetPlatformDisplayEXT`](../../docs/core_catalog/bindings/image.lm2#L11947)

  **Форма вызова [`eglGetPlatformDisplayEXT`](../../docs/core_catalog/bindings/image.lm2#L11947):**

  ```lm2
  image.gpu\sdl\eglGetPlatformDisplayEXT(input_platform input_native_display input_attrib_list)
  ```

  Источник: [SDL_egl.h:1754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1754) · [LMX adapter: image.lm2:11938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11938) · [egl.xml:1493](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1493)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_21909c6637748dac).

  <a id="reading-method-capi_21909c6637748dac"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglGetProcAddress`](../../docs/core_catalog/bindings/image.lm2#L10133)

  **Форма вызова [`eglGetProcAddress`](../../docs/core_catalog/bindings/image.lm2#L10133):**

  ```lm2
  image.gpu\sdl\eglGetProcAddress(input_procname)
  ```

  Источник: [SDL_egl.h:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-671) · [LMX adapter: image.lm2:10128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10128) · [egl.xml:1499](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1499)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_52d0bdfee9a587d9).

  <a id="reading-method-capi_52d0bdfee9a587d9"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglGetStreamFileDescriptorKHR`](../../docs/core_catalog/bindings/image.lm2#L10735)

  **Форма вызова [`eglGetStreamFileDescriptorKHR`](../../docs/core_catalog/bindings/image.lm2#L10735):**

  ```lm2
  image.gpu\sdl\eglGetStreamFileDescriptorKHR(input_dpy input_stream)
  ```

  Источник: [SDL_egl.h:1254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1254) · [LMX adapter: image.lm2:10728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10728)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5d67df6de337c54e).

  <a id="reading-method-capi_5d67df6de337c54e"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglGetSyncAttrib`](../../docs/core_catalog/bindings/image.lm2#L11505)

  **Форма вызова [`eglGetSyncAttrib`](../../docs/core_catalog/bindings/image.lm2#L11505):**

  ```lm2
  image.gpu\sdl\eglGetSyncAttrib(input_dpy input_sync input_attribute input_value)
  ```

  Источник: [SDL_egl.h:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-854) · [LMX adapter: image.lm2:11494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11494) · [egl.xml:1508](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1508)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6410fe2e956a774a).

  <a id="reading-method-capi_6410fe2e956a774a"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglGetSyncAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L11459)

  **Форма вызова [`eglGetSyncAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L11459):**

  ```lm2
  image.gpu\sdl\eglGetSyncAttribKHR(input_dpy input_sync input_attribute input_value)
  ```

  Источник: [SDL_egl.h:1011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1011) · [LMX adapter: image.lm2:11448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11448) · [egl.xml:1515](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1515)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_724b889b7a70ce6d).

  <a id="reading-method-capi_724b889b7a70ce6d"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglGetSyncAttribNV`](../../docs/core_catalog/bindings/image.lm2#L11919)

  **Форма вызова [`eglGetSyncAttribNV`](../../docs/core_catalog/bindings/image.lm2#L11919):**

  ```lm2
  image.gpu\sdl\eglGetSyncAttribNV(input_sync input_attribute input_value)
  ```

  Источник: [SDL_egl.h:2282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2282) · [LMX adapter: image.lm2:11910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11910) · [egl.xml:1522](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1522)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cc6045eb88ee89cb).

  <a id="reading-method-capi_cc6045eb88ee89cb"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglGetSystemTimeFrequencyNV`](../../docs/core_catalog/bindings/image.lm2#L45938)

  **Форма вызова [`eglGetSystemTimeFrequencyNV`](../../docs/core_catalog/bindings/image.lm2#L45938):**

  ```lm2
  image.gpu\sdl\eglGetSystemTimeFrequencyNV()
  ```

  Источник: [SDL_egl.h:2294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2294) · [LMX adapter: image.lm2:45933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45933)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5844014b1a6080c8).

  <a id="reading-method-capi_5844014b1a6080c8"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglGetSystemTimeNV`](../../docs/core_catalog/bindings/image.lm2#L45943)

  **Форма вызова [`eglGetSystemTimeNV`](../../docs/core_catalog/bindings/image.lm2#L45943):**

  ```lm2
  image.gpu\sdl\eglGetSystemTimeNV()
  ```

  Источник: [SDL_egl.h:2295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2295) · [LMX adapter: image.lm2:45933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45933)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_31568d14dd3f5e8c).

  <a id="reading-method-capi_31568d14dd3f5e8c"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglLabelObjectKHR`](../../docs/core_catalog/bindings/image.lm2#L11563)

  **Форма вызова [`eglLabelObjectKHR`](../../docs/core_catalog/bindings/image.lm2#L11563):**

  ```lm2
  image.gpu\sdl\eglLabelObjectKHR(input_display input_objectType input_object input_label)
  ```

  Источник: [SDL_egl.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-983) · [LMX adapter: image.lm2:11552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11552) · [egl.xml:1540](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1540)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8b1c41703cb9110d).

  <a id="reading-method-capi_8b1c41703cb9110d"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglMakeCurrent`](../../docs/core_catalog/bindings/image.lm2#L11048)

  **Форма вызова [`eglMakeCurrent`](../../docs/core_catalog/bindings/image.lm2#L11048):**

  ```lm2
  image.gpu\sdl\eglMakeCurrent(input_dpy input_draw input_read input_ctx)
  ```

  Источник: [SDL_egl.h:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-673) · [LMX adapter: image.lm2:11038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11038) · [eglMakeCurrent.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglMakeCurrent.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_774ae5dfcc26c862).

  <a id="reading-method-capi_774ae5dfcc26c862"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglOutputLayerAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L10606)

  **Форма вызова [`eglOutputLayerAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L10606):**

  ```lm2
  image.gpu\sdl\eglOutputLayerAttribEXT(input_dpy input_layer input_attribute input_value)
  ```

  Источник: [SDL_egl.h:1719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1719) · [LMX adapter: image.lm2:10595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10595) · [egl.xml:1560](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1560)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ca433c8c33a43473).

  <a id="reading-method-capi_ca433c8c33a43473"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglOutputPortAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L10652)

  **Форма вызова [`eglOutputPortAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L10652):**

  ```lm2
  image.gpu\sdl\eglOutputPortAttribEXT(input_dpy input_port input_attribute input_value)
  ```

  Источник: [SDL_egl.h:1722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1722) · [LMX adapter: image.lm2:10641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10641) · [egl.xml:1567](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1567)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4430342bed1c90ff).

  <a id="reading-method-capi_4430342bed1c90ff"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglPostSubBufferNV`](../../docs/core_catalog/bindings/image.lm2#L11127)

  **Форма вызова [`eglPostSubBufferNV`](../../docs/core_catalog/bindings/image.lm2#L11127):**

  ```lm2
  image.gpu\sdl\eglPostSubBufferNV(input_dpy input_surface input_x input_y input_width input_height)
  ```

  Источник: [SDL_egl.h:2064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2064) · [LMX adapter: image.lm2:11115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11115) · [egl.xml:1574](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1574)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_37d04b1e6e173cc4).

  <a id="reading-method-capi_37d04b1e6e173cc4"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQueryAPI`](../../docs/core_catalog/bindings/image.lm2#L45922)

  **Форма вызова [`eglQueryAPI`](../../docs/core_catalog/bindings/image.lm2#L45922):**

  ```lm2
  image.gpu\sdl\eglQueryAPI()
  ```

  Источник: [SDL_egl.h:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-752) · [LMX adapter: image.lm2:45917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45917)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8ed0edb11bff6bbe).

  <a id="reading-method-capi_8ed0edb11bff6bbe"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQueryContext`](../../docs/core_catalog/bindings/image.lm2#L10479)

  **Форма вызова [`eglQueryContext`](../../docs/core_catalog/bindings/image.lm2#L10479):**

  ```lm2
  image.gpu\sdl\eglQueryContext(input_dpy input_ctx input_attribute input_value)
  ```

  Источник: [SDL_egl.h:674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-674) · [LMX adapter: image.lm2:10468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10468) · [eglQueryContext.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglQueryContext.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_98f121e519c96138).

  <a id="reading-method-capi_98f121e519c96138"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQueryDebugKHR`](../../docs/core_catalog/bindings/image.lm2#L11959)

  **Форма вызова [`eglQueryDebugKHR`](../../docs/core_catalog/bindings/image.lm2#L11959):**

  ```lm2
  image.gpu\sdl\eglQueryDebugKHR(input_attribute input_value)
  ```

  Источник: [SDL_egl.h:982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-982) · [LMX adapter: image.lm2:11952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11952) · [egl.xml:1634](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1634)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_06f5f8f3304237e8).

  <a id="reading-method-capi_06f5f8f3304237e8"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQueryDeviceAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L10218)

  **Форма вызова [`eglQueryDeviceAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L10218):**

  ```lm2
  image.gpu\sdl\eglQueryDeviceAttribEXT(input_device input_attribute input_value)
  ```

  Источник: [SDL_egl.h:1548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1548) · [LMX adapter: image.lm2:10209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10209) · [egl.xml:1639](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1639)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4f4e8a32203bb723).

  <a id="reading-method-capi_4f4e8a32203bb723"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQueryDeviceBinaryEXT`](../../docs/core_catalog/bindings/image.lm2#L10204)

  **Форма вызова [`eglQueryDeviceBinaryEXT`](../../docs/core_catalog/bindings/image.lm2#L10204):**

  ```lm2
  image.gpu\sdl\eglQueryDeviceBinaryEXT(input_device input_name input_max_size input_value input_size)
  ```

  Источник: [SDL_egl.h:1583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1583) · [LMX adapter: image.lm2:10192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10192) · [egl.xml:2085](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2085)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bc87f8bc8e3115f1).

  <a id="reading-method-capi_bc87f8bc8e3115f1"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQueryDeviceStringEXT`](../../docs/core_catalog/bindings/image.lm2#L10187)

  **Форма вызова [`eglQueryDeviceStringEXT`](../../docs/core_catalog/bindings/image.lm2#L10187):**

  ```lm2
  image.gpu\sdl\eglQueryDeviceStringEXT(input_device input_name)
  ```

  Источник: [SDL_egl.h:1549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1549) · [LMX adapter: image.lm2:10180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10180) · [egl.xml:1645](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1645)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_28d6363a7fee9a95).

  <a id="reading-method-capi_28d6363a7fee9a95"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQueryDevicesEXT`](../../docs/core_catalog/bindings/image.lm2#L11973)

  **Форма вызова [`eglQueryDevicesEXT`](../../docs/core_catalog/bindings/image.lm2#L11973):**

  ```lm2
  image.gpu\sdl\eglQueryDevicesEXT(input_max_devices input_devices input_num_devices)
  ```

  Источник: [SDL_egl.h:1550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1550) · [LMX adapter: image.lm2:11964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11964) · [egl.xml:1650](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1650)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_584dc2cdc15921d2).

  <a id="reading-method-capi_584dc2cdc15921d2"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQueryDisplayAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L11676)

  **Форма вызова [`eglQueryDisplayAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L11676):**

  ```lm2
  image.gpu\sdl\eglQueryDisplayAttribEXT(input_dpy input_attribute input_value)
  ```

  Источник: [SDL_egl.h:1551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1551) · [LMX adapter: image.lm2:11667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11667) · [egl.xml:1656](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1656)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7a9bcc98d12ec94e).

  <a id="reading-method-capi_7a9bcc98d12ec94e"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQueryDisplayAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L11696)

  **Форма вызова [`eglQueryDisplayAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L11696):**

  ```lm2
  image.gpu\sdl\eglQueryDisplayAttribKHR(input_dpy input_name input_value)
  ```

  Источник: [SDL_egl.h:992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-992) · [LMX adapter: image.lm2:11687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11687) · [egl.xml:1663](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1663)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5752b2c7fe9ebaa0).

  <a id="reading-method-capi_5752b2c7fe9ebaa0"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQueryDisplayAttribNV`](../../docs/core_catalog/bindings/image.lm2#L11683)

  **Форма вызова [`eglQueryDisplayAttribNV`](../../docs/core_catalog/bindings/image.lm2#L11683):**

  ```lm2
  image.gpu\sdl\eglQueryDisplayAttribNV(input_dpy input_attribute input_value)
  ```

  Источник: [SDL_egl.h:2183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2183) · [LMX adapter: image.lm2:11667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11667) · [egl.xml:1669](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1669)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bd4ebbb615eafef9).

  <a id="reading-method-capi_bd4ebbb615eafef9"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQueryDmaBufFormatsEXT`](../../docs/core_catalog/bindings/image.lm2#L11711)

  **Форма вызова [`eglQueryDmaBufFormatsEXT`](../../docs/core_catalog/bindings/image.lm2#L11711):**

  ```lm2
  image.gpu\sdl\eglQueryDmaBufFormatsEXT(input_dpy input_max_formats input_formats input_num_formats)
  ```

  Источник: [SDL_egl.h:1677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1677) · [LMX adapter: image.lm2:11701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11701) · [egl.xml:1676](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1676)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d79880b85aa41c4c).

  <a id="reading-method-capi_d79880b85aa41c4c"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQueryDmaBufModifiersEXT`](../../docs/core_catalog/bindings/image.lm2#L11662)

  **Форма вызова [`eglQueryDmaBufModifiersEXT`](../../docs/core_catalog/bindings/image.lm2#L11662):**

  ```lm2
  image.gpu\sdl\eglQueryDmaBufModifiersEXT(input_dpy input_format input_max_modifiers input_modifiers input_external_only input_num_modifiers)
  ```

  Источник: [SDL_egl.h:1678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1678) · [LMX adapter: image.lm2:11648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11648) · [egl.xml:1683](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1683)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c8705e521907f6d3).

  <a id="reading-method-capi_c8705e521907f6d3"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQueryNativeDisplayNV`](../../docs/core_catalog/bindings/image.lm2#L11739)

  **Форма вызова [`eglQueryNativeDisplayNV`](../../docs/core_catalog/bindings/image.lm2#L11739):**

  ```lm2
  image.gpu\sdl\eglQueryNativeDisplayNV(input_dpy input_display_id)
  ```

  Источник: [SDL_egl.h:2049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2049) · [LMX adapter: image.lm2:11732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11732) · [egl.xml:1692](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1692)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6215f27a607ce014).

  <a id="reading-method-capi_6215f27a607ce014"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQueryNativePixmapNV`](../../docs/core_catalog/bindings/image.lm2#L11267)

  **Форма вызова [`eglQueryNativePixmapNV`](../../docs/core_catalog/bindings/image.lm2#L11267):**

  ```lm2
  image.gpu\sdl\eglQueryNativePixmapNV(input_dpy input_surf input_pixmap)
  ```

  Источник: [SDL_egl.h:2051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2051) · [LMX adapter: image.lm2:11258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11258) · [egl.xml:1697](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1697)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_71c8724274c6dd3e).

  <a id="reading-method-capi_71c8724274c6dd3e"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQueryOutputLayerAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L10622)

  **Форма вызова [`eglQueryOutputLayerAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L10622):**

  ```lm2
  image.gpu\sdl\eglQueryOutputLayerAttribEXT(input_dpy input_layer input_attribute input_value)
  ```

  Источник: [SDL_egl.h:1720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1720) · [LMX adapter: image.lm2:10611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10611) · [egl.xml:1709](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1709)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_13614f7fff67564b).

  <a id="reading-method-capi_13614f7fff67564b"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQueryOutputLayerStringEXT`](../../docs/core_catalog/bindings/image.lm2#L10590)

  **Форма вызова [`eglQueryOutputLayerStringEXT`](../../docs/core_catalog/bindings/image.lm2#L10590):**

  ```lm2
  image.gpu\sdl\eglQueryOutputLayerStringEXT(input_dpy input_layer input_name)
  ```

  Источник: [SDL_egl.h:1721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1721) · [LMX adapter: image.lm2:10581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10581) · [egl.xml:1716](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1716)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_225c3c5823455319).

  <a id="reading-method-capi_225c3c5823455319"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQueryOutputPortAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L10668)

  **Форма вызова [`eglQueryOutputPortAttribEXT`](../../docs/core_catalog/bindings/image.lm2#L10668):**

  ```lm2
  image.gpu\sdl\eglQueryOutputPortAttribEXT(input_dpy input_port input_attribute input_value)
  ```

  Источник: [SDL_egl.h:1723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1723) · [LMX adapter: image.lm2:10657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10657) · [egl.xml:1722](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1722)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_42cd17d55b4c5b7a).

  <a id="reading-method-capi_42cd17d55b4c5b7a"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQueryOutputPortStringEXT`](../../docs/core_catalog/bindings/image.lm2#L10636)

  **Форма вызова [`eglQueryOutputPortStringEXT`](../../docs/core_catalog/bindings/image.lm2#L10636):**

  ```lm2
  image.gpu\sdl\eglQueryOutputPortStringEXT(input_dpy input_port input_name)
  ```

  Источник: [SDL_egl.h:1724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1724) · [LMX adapter: image.lm2:10627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10627) · [egl.xml:1729](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1729)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_05c074c60018df34).

  <a id="reading-method-capi_05c074c60018df34"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQueryStreamAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L10851)

  **Форма вызова [`eglQueryStreamAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L10851):**

  ```lm2
  image.gpu\sdl\eglQueryStreamAttribKHR(input_dpy input_stream input_attribute input_value)
  ```

  Источник: [SDL_egl.h:1224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1224) · [LMX adapter: image.lm2:10840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10840) · [egl.xml:1742](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1742)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8c6fea6b29387086).

  <a id="reading-method-capi_8c6fea6b29387086"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQueryStreamConsumerEventNV`](../../docs/core_catalog/bindings/image.lm2#L10783)

  **Форма вызова [`eglQueryStreamConsumerEventNV`](../../docs/core_catalog/bindings/image.lm2#L10783):**

  ```lm2
  image.gpu\sdl\eglQueryStreamConsumerEventNV(input_dpy input_stream input_timeout input_event input_aux)
  ```

  Источник: [SDL_egl.h:2090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2090) · [LMX adapter: image.lm2:10770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10770) · [egl.xml:2063](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2063)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b94d2788741d4a2b).

  <a id="reading-method-capi_b94d2788741d4a2b"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQueryStreamKHR`](../../docs/core_catalog/bindings/image.lm2#L10883)

  **Форма вызова [`eglQueryStreamKHR`](../../docs/core_catalog/bindings/image.lm2#L10883):**

  ```lm2
  image.gpu\sdl\eglQueryStreamKHR(input_dpy input_stream input_attribute input_value)
  ```

  Источник: [SDL_egl.h:1207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1207) · [LMX adapter: image.lm2:10872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10872) · [egl.xml:1735](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1735)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_29d89e5146fe58d7).

  <a id="reading-method-capi_29d89e5146fe58d7"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQueryStreamMetadataNV`](../../docs/core_catalog/bindings/image.lm2#L10835)

  **Форма вызова [`eglQueryStreamMetadataNV`](../../docs/core_catalog/bindings/image.lm2#L10835):**

  ```lm2
  image.gpu\sdl\eglQueryStreamMetadataNV(input_dpy input_stream input_name input_n input_offset input_size input_data)
  ```

  Источник: [SDL_egl.h:2185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2185) · [LMX adapter: image.lm2:10820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10820) · [egl.xml:1749](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1749)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ff61588a7d636219).

  <a id="reading-method-capi_ff61588a7d636219"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQueryStreamTimeKHR`](../../docs/core_catalog/bindings/image.lm2#L10867)

  **Форма вызова [`eglQueryStreamTimeKHR`](../../docs/core_catalog/bindings/image.lm2#L10867):**

  ```lm2
  image.gpu\sdl\eglQueryStreamTimeKHR(input_dpy input_stream input_attribute input_value)
  ```

  Источник: [SDL_egl.h:1269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1269) · [LMX adapter: image.lm2:10856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10856) · [egl.xml:1759](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1759)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7f3d4cb47dd5097d).

  <a id="reading-method-capi_7f3d4cb47dd5097d"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQueryStreamu64KHR`](../../docs/core_catalog/bindings/image.lm2#L10899)

  **Форма вызова [`eglQueryStreamu64KHR`](../../docs/core_catalog/bindings/image.lm2#L10899):**

  ```lm2
  image.gpu\sdl\eglQueryStreamu64KHR(input_dpy input_stream input_attribute input_value)
  ```

  Источник: [SDL_egl.h:1208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1208) · [LMX adapter: image.lm2:10888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10888) · [egl.xml:1766](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1766)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_04b0e0acb9ff515e).

  <a id="reading-method-capi_04b0e0acb9ff515e"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQueryString`](../../docs/core_catalog/bindings/image.lm2#L11643)

  **Форма вызова [`eglQueryString`](../../docs/core_catalog/bindings/image.lm2#L11643):**

  ```lm2
  image.gpu\sdl\eglQueryString(input_dpy input_name)
  ```

  Источник: [SDL_egl.h:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-675) · [LMX adapter: image.lm2:11635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11635) · [eglQueryString.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglQueryString.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ee52b00a4ce4a142).

  <a id="reading-method-capi_ee52b00a4ce4a142"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQuerySupportedCompressionRatesEXT`](../../docs/core_catalog/bindings/image.lm2#L10385)

  **Форма вызова [`eglQuerySupportedCompressionRatesEXT`](../../docs/core_catalog/bindings/image.lm2#L10385):**

  ```lm2
  image.gpu\sdl\eglQuerySupportedCompressionRatesEXT(input_dpy input_config input_attrib_list input_rates input_rate_size input_num_rates)
  ```

  Источник: [SDL_egl.h:1846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1846) · [LMX adapter: image.lm2:10370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10370) · [egl.xml:1778](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1778)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_04ed6e04b8567fcd).

  <a id="reading-method-capi_04ed6e04b8567fcd"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglQueryWaylandBufferWL`](../../docs/core_catalog/bindings/image.lm2#L11879)

  **Форма вызова [`eglQueryWaylandBufferWL`](../../docs/core_catalog/bindings/image.lm2#L11879):**

  ```lm2
  image.gpu\sdl\eglQueryWaylandBufferWL(input_dpy input_buffer input_attribute input_value)
  ```

  Источник: [SDL_egl.h:2335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2335) · [LMX adapter: image.lm2:11868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11868) · [egl.xml:2043](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2043)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8791fc6d52033524).

  <a id="reading-method-capi_8791fc6d52033524"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglResetStreamNV`](../../docs/core_catalog/bindings/image.lm2#L10700)

  **Форма вызова [`eglResetStreamNV`](../../docs/core_catalog/bindings/image.lm2#L10700):**

  ```lm2
  image.gpu\sdl\eglResetStreamNV(input_dpy input_stream)
  ```

  Источник: [SDL_egl.h:2222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2222) · [LMX adapter: image.lm2:10687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10687)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3bb42adc307cbad4).

  <a id="reading-method-capi_3bb42adc307cbad4"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglSetBlobCacheFuncsANDROID`](../../docs/core_catalog/bindings/image.lm2#L10682)

  **Форма вызова [`eglSetBlobCacheFuncsANDROID`](../../docs/core_catalog/bindings/image.lm2#L10682):**

  ```lm2
  image.gpu\sdl\eglSetBlobCacheFuncsANDROID(input_dpy input_set input_get)
  ```

  Источник: [SDL_egl.h:1327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1327) · [LMX adapter: image.lm2:10673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10673) · [egl.xml:1822](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1822)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a52b91bb2a20eb56).

  <a id="reading-method-capi_a52b91bb2a20eb56"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglSetDamageRegionKHR`](../../docs/core_catalog/bindings/image.lm2#L11297)

  **Форма вызова [`eglSetDamageRegionKHR`](../../docs/core_catalog/bindings/image.lm2#L11297):**

  ```lm2
  image.gpu\sdl\eglSetDamageRegionKHR(input_dpy input_surface input_rects input_n_rects)
  ```

  Источник: [SDL_egl.h:1135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1135) · [LMX adapter: image.lm2:11286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11286) · [egl.xml:1828](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1828)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0c794fb7758c7ad8).

  <a id="reading-method-capi_0c794fb7758c7ad8"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglSetStreamAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L10799)

  **Форма вызова [`eglSetStreamAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L10799):**

  ```lm2
  image.gpu\sdl\eglSetStreamAttribKHR(input_dpy input_stream input_attribute input_value)
  ```

  Источник: [SDL_egl.h:1223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1223) · [LMX adapter: image.lm2:10788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10788) · [egl.xml:1835](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1835)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_46eb99aacb8c6adc).

  <a id="reading-method-capi_46eb99aacb8c6adc"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglSetStreamMetadataNV`](../../docs/core_catalog/bindings/image.lm2#L10933)

  **Форма вызова [`eglSetStreamMetadataNV`](../../docs/core_catalog/bindings/image.lm2#L10933):**

  ```lm2
  image.gpu\sdl\eglSetStreamMetadataNV(input_dpy input_stream input_n input_offset input_size input_data)
  ```

  Источник: [SDL_egl.h:2184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2184) · [LMX adapter: image.lm2:10920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10920) · [egl.xml:1842](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1842)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e5decf05daf5e8cc).

  <a id="reading-method-capi_e5decf05daf5e8cc"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglSignalSyncKHR`](../../docs/core_catalog/bindings/image.lm2#L11413)

  **Форма вызова [`eglSignalSyncKHR`](../../docs/core_catalog/bindings/image.lm2#L11413):**

  ```lm2
  image.gpu\sdl\eglSignalSyncKHR(input_dpy input_sync input_mode)
  ```

  Источник: [SDL_egl.h:1175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1175) · [LMX adapter: image.lm2:11404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11404) · [egl.xml:1851](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1851)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a4ef8b4a12aaf0dc).

  <a id="reading-method-capi_a4ef8b4a12aaf0dc"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglSignalSyncNV`](../../docs/core_catalog/bindings/image.lm2#L11891)

  **Форма вызова [`eglSignalSyncNV`](../../docs/core_catalog/bindings/image.lm2#L11891):**

  ```lm2
  image.gpu\sdl\eglSignalSyncNV(input_sync input_mode)
  ```

  Источник: [SDL_egl.h:2281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2281) · [LMX adapter: image.lm2:11884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11884) · [egl.xml:1857](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1857)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_390c0be95c56aff9).

  <a id="reading-method-capi_390c0be95c56aff9"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglStreamAcquireImageNV`](../../docs/core_catalog/bindings/image.lm2#L10967)

  **Форма вызова [`eglStreamAcquireImageNV`](../../docs/core_catalog/bindings/image.lm2#L10967):**

  ```lm2
  image.gpu\sdl\eglStreamAcquireImageNV(input_dpy input_stream input_pImage input_sync)
  ```

  Источник: [SDL_egl.h:2091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2091) · [LMX adapter: image.lm2:10956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10956)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2b219ae3fbf269aa).

  <a id="reading-method-capi_2b219ae3fbf269aa"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglStreamAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L10815)

  **Форма вызова [`eglStreamAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L10815):**

  ```lm2
  image.gpu\sdl\eglStreamAttribKHR(input_dpy input_stream input_attribute input_value)
  ```

  Источник: [SDL_egl.h:1206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1206) · [LMX adapter: image.lm2:10804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10804) · [egl.xml:1862](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1862)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6f6aa49eb42bf131).

  <a id="reading-method-capi_6f6aa49eb42bf131"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglStreamConsumerAcquireAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L10981)

  **Форма вызова [`eglStreamConsumerAcquireAttribKHR`](../../docs/core_catalog/bindings/image.lm2#L10981):**

  ```lm2
  image.gpu\sdl\eglStreamConsumerAcquireAttribKHR(input_dpy input_stream input_attrib_list)
  ```

  Источник: [SDL_egl.h:1225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1225) · [LMX adapter: image.lm2:10972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10972)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_855233d3db5f5daf).

  <a id="reading-method-capi_855233d3db5f5daf"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglStreamConsumerAcquireKHR`](../../docs/core_catalog/bindings/image.lm2#L10706)

  **Форма вызова [`eglStreamConsumerAcquireKHR`](../../docs/core_catalog/bindings/image.lm2#L10706):**

  ```lm2
  image.gpu\sdl\eglStreamConsumerAcquireKHR(input_dpy input_stream)
  ```

  Источник: [SDL_egl.h:1240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1240) · [LMX adapter: image.lm2:10687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10687)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_67d99719f59b49b6).

  <a id="reading-method-capi_67d99719f59b49b6"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglStreamConsumerGLTextureExternalAttribsNV`](../../docs/core_catalog/bindings/image.lm2#L10988)

  **Форма вызова [`eglStreamConsumerGLTextureExternalAttribsNV`](../../docs/core_catalog/bindings/image.lm2#L10988):**

  ```lm2
  image.gpu\sdl\eglStreamConsumerGLTextureExternalAttribsNV(input_dpy input_stream input_attrib_list)
  ```

  Источник: [SDL_egl.h:2103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2103) · [LMX adapter: image.lm2:10972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10972)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_47baf6dd795c2636).

  <a id="reading-method-capi_47baf6dd795c2636"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglStreamConsumerGLTextureExternalKHR`](../../docs/core_catalog/bindings/image.lm2#L10712)

  **Форма вызова [`eglStreamConsumerGLTextureExternalKHR`](../../docs/core_catalog/bindings/image.lm2#L10712):**

  ```lm2
  image.gpu\sdl\eglStreamConsumerGLTextureExternalKHR(input_dpy input_stream)
  ```

  Источник: [SDL_egl.h:1239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1239) · [LMX adapter: image.lm2:10687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10687)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e8afed72a0428db1).

  <a id="reading-method-capi_e8afed72a0428db1"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglStreamConsumerOutputEXT`](../../docs/core_catalog/bindings/image.lm2#L10765)

  **Форма вызова [`eglStreamConsumerOutputEXT`](../../docs/core_catalog/bindings/image.lm2#L10765):**

  ```lm2
  image.gpu\sdl\eglStreamConsumerOutputEXT(input_dpy input_stream input_layer)
  ```

  Источник: [SDL_egl.h:1800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1800) · [LMX adapter: image.lm2:10756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10756) · [egl.xml:1891](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1891)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b94ffe1c6133cb1d).

  <a id="reading-method-capi_b94ffe1c6133cb1d"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglStreamFlushNV`](../../docs/core_catalog/bindings/image.lm2#L10724)

  **Форма вызова [`eglStreamFlushNV`](../../docs/core_catalog/bindings/image.lm2#L10724):**

  ```lm2
  image.gpu\sdl\eglStreamFlushNV(input_dpy input_stream)
  ```

  Источник: [SDL_egl.h:2153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2153) · [LMX adapter: image.lm2:10687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10687)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1d464b27844a3761).

  <a id="reading-method-capi_1d464b27844a3761"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglStreamImageConsumerConnectNV`](../../docs/core_catalog/bindings/image.lm2#L10951)

  **Форма вызова [`eglStreamImageConsumerConnectNV`](../../docs/core_catalog/bindings/image.lm2#L10951):**

  ```lm2
  image.gpu\sdl\eglStreamImageConsumerConnectNV(input_dpy input_stream input_num_modifiers input_modifiers input_attrib_list)
  ```

  Источник: [SDL_egl.h:2089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2089) · [LMX adapter: image.lm2:10938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10938) · [egl.xml:2055](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2055)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3d65b5f934b4b85a).

  <a id="reading-method-capi_3d65b5f934b4b85a"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglTerminate`](../../docs/core_catalog/bindings/image.lm2#L4583)

  **Форма вызова [`eglTerminate`](../../docs/core_catalog/bindings/image.lm2#L4583):**

  ```lm2
  image.gpu\sdl\eglTerminate(input_dpy)
  ```

  Источник: [SDL_egl.h:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-678) · [LMX adapter: image.lm2:4578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4578) · [eglTerminate.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglTerminate.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_633462e1bcea5d1c).

  <a id="reading-method-capi_633462e1bcea5d1c"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglUnbindWaylandDisplayWL`](../../docs/core_catalog/bindings/image.lm2#L11863)

  **Форма вызова [`eglUnbindWaylandDisplayWL`](../../docs/core_catalog/bindings/image.lm2#L11863):**

  ```lm2
  image.gpu\sdl\eglUnbindWaylandDisplayWL(input_dpy input_display)
  ```

  Источник: [SDL_egl.h:2334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-2334) · [LMX adapter: image.lm2:11850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11850) · [egl.xml:2038](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L2038)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bfba6186f9744452).

  <a id="reading-method-capi_bfba6186f9744452"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglUnsignalSyncEXT`](../../docs/core_catalog/bindings/image.lm2#L11526)

  **Форма вызова [`eglUnsignalSyncEXT`](../../docs/core_catalog/bindings/image.lm2#L11526):**

  ```lm2
  image.gpu\sdl\eglUnsignalSyncEXT(input_dpy input_sync input_attrib_list)
  ```

  Источник: [SDL_egl.h:1862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1862) · [LMX adapter: image.lm2:11510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11510)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4ea7329d53a067c0).

  <a id="reading-method-capi_4ea7329d53a067c0"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglWaitClient`](../../docs/core_catalog/bindings/image.lm2#L45893)

  **Форма вызова [`eglWaitClient`](../../docs/core_catalog/bindings/image.lm2#L45893):**

  ```lm2
  image.gpu\sdl\eglWaitClient()
  ```

  Источник: [SDL_egl.h:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-755) · [LMX adapter: image.lm2:45883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45883)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3205d64c8342ab79).

  <a id="reading-method-capi_3205d64c8342ab79"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglWaitGL`](../../docs/core_catalog/bindings/image.lm2#L45898)

  **Форма вызова [`eglWaitGL`](../../docs/core_catalog/bindings/image.lm2#L45898):**

  ```lm2
  image.gpu\sdl\eglWaitGL()
  ```

  Источник: [SDL_egl.h:679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-679) · [LMX adapter: image.lm2:45883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45883)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e53c107c7874eeaa).

  <a id="reading-method-capi_e53c107c7874eeaa"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglWaitNative`](../../docs/core_catalog/bindings/image.lm2#L4646)

  **Форма вызова [`eglWaitNative`](../../docs/core_catalog/bindings/image.lm2#L4646):**

  ```lm2
  image.gpu\sdl\eglWaitNative(input_engine)
  ```

  Источник: [SDL_egl.h:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-680) · [LMX adapter: image.lm2:4641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4641) · [eglWaitNative.xml:1](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/sdk/docs/man/eglWaitNative.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_769e33f6e30797e9).

  <a id="reading-method-capi_769e33f6e30797e9"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglWaitSync`](../../docs/core_catalog/bindings/image.lm2#L11473)

  **Форма вызова [`eglWaitSync`](../../docs/core_catalog/bindings/image.lm2#L11473):**

  ```lm2
  image.gpu\sdl\eglWaitSync(input_dpy input_sync input_flags)
  ```

  Источник: [SDL_egl.h:860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-860) · [LMX adapter: image.lm2:11464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11464) · [egl.xml:1983](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1983)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7357477a05f92287).

  <a id="reading-method-capi_7357477a05f92287"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\eglWaitSyncKHR`](../../docs/core_catalog/bindings/image.lm2#L11427)

  **Форма вызова [`eglWaitSyncKHR`](../../docs/core_catalog/bindings/image.lm2#L11427):**

  ```lm2
  image.gpu\sdl\eglWaitSyncKHR(input_dpy input_sync input_flags)
  ```

  Источник: [SDL_egl.h:1312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_egl.h&lang=ru#line-1312) · [LMX adapter: image.lm2:11418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-11418) · [egl.xml:1989](https://github.com/KhronosGroup/EGL-Registry/blob/aa39a34729e6d20b0b982e279c351976a5c91075/api/egl.xml#L1989)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_69e5607e8ffac7ae).

  <a id="reading-method-capi_69e5607e8ffac7ae"></a>

  [По теме: Как GUI, controls и устройства ввода связывают человека с программой](../read.html?doc=html/reading/gui.ru.md&lang=ru)

- [`image.gpu\sapp_android_get_native_activity`](../../docs/core_catalog/bindings/image.lm2#L55602)

  Android: получить собственный handle активности

  **Форма вызова [`sapp_android_get_native_activity`](../../docs/core_catalog/bindings/image.lm2#L55602):**

  ```lm2
  image.gpu\sokol\sapp_android_get_native_activity()
  ```

  **Реализация в заголовке:** [sokol_app.h:15221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15221) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55596)

  Источник: [sokol_app.h:2316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2316) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55596) · [sokol_app.h:2317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2317) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55596)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_0dc38fbfb164aaeb).

  <a id="reading-method-capi_0dc38fbfb164aaeb"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_bind_mouse_cursor_image`](../../docs/core_catalog/bindings/image.lm2#L55121)

  свяжите собственное изображение курсора мыши с записью перечисления sapp_mouse_cursor

  **Форма вызова [`sapp_bind_mouse_cursor_image`](../../docs/core_catalog/bindings/image.lm2#L55121):**

  ```lm2
  image.gpu\sokol\sapp_bind_mouse_cursor_image(input_cursor input_desc)
  ```

  **Реализация в заголовке:** [sokol_app.h:14823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14823) · [LMX adapter: image.lm2:55113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55113)

  Источник: [sokol_app.h:2243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2243) · [LMX adapter: image.lm2:55113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55113) · [sokol_app.h:2244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2244) · [LMX adapter: image.lm2:55113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55113)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_4280226fe6e1f2d1).

  <a id="reading-method-capi_4280226fe6e1f2d1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_egl_get_context`](../../docs/core_catalog/bindings/image.lm2#L55620)

  EGL: получить object EGLContext

  **Форма вызова [`sapp_egl_get_context`](../../docs/core_catalog/bindings/image.lm2#L55620):**

  ```lm2
  image.gpu\sokol\sapp_egl_get_context()
  ```

  **Реализация в заголовке:** [sokol_app.h:14728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14728) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55596)

  Источник: [sokol_app.h:2283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2283) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55596) · [sokol_app.h:2284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2284) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55596)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_88a795716111079c).

  <a id="reading-method-capi_88a795716111079c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_egl_get_display`](../../docs/core_catalog/bindings/image.lm2#L55626)

  EGL: получить object EGLDisplay

  **Форма вызова [`sapp_egl_get_display`](../../docs/core_catalog/bindings/image.lm2#L55626):**

  ```lm2
  image.gpu\sokol\sapp_egl_get_display()
  ```

  **Реализация в заголовке:** [sokol_app.h:14717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14717) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55596)

  Источник: [sokol_app.h:2281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2281) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55596) · [sokol_app.h:2282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2282) · [LMX adapter: image.lm2:55596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55596)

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

- [`image.gpu\sapp_get_clipboard_string`](../../docs/core_catalog/bindings/image.lm2#L55593)

  прочитать string из буфера обмена (обычно во время SAPP_EVENTTYPE_CLIPBOARD_PASTED)

  **Форма вызова [`sapp_get_clipboard_string`](../../docs/core_catalog/bindings/image.lm2#L55593):**

  ```lm2
  image.gpu\sokol\sapp_get_clipboard_string()
  ```

  **Реализация в заголовке:** [sokol_app.h:14914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14914) · [LMX adapter: image.lm2:55587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55587)

  Источник: [sokol_app.h:2267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2267) · [LMX adapter: image.lm2:55587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55587) · [sokol_app.h:2268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2268) · [LMX adapter: image.lm2:55587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55587)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_f719405f94d55f13).

  <a id="reading-method-capi_f719405f94d55f13"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_get_dropped_file_path`](../../docs/core_catalog/bindings/image.lm2#L54603)

  получает пути к удаленным файлам

  **Форма вызова [`sapp_get_dropped_file_path`](../../docs/core_catalog/bindings/image.lm2#L54603):**

  ```lm2
  image.gpu\sokol\sapp_get_dropped_file_path(input_index)
  ```

  **Реализация в заголовке:** [sokol_app.h:14979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14979) · [LMX adapter: image.lm2:54597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54597)

  Источник: [sokol_app.h:2275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2275) · [LMX adapter: image.lm2:54597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54597) · [sokol_app.h:2276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2276) · [LMX adapter: image.lm2:54597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54597)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_f67e8a425105e334).

  <a id="reading-method-capi_f67e8a425105e334"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_get_mouse_cursor`](../../docs/core_catalog/bindings/image.lm2#L55929)

  получить текущий type курсора мыши

  **Форма вызова [`sapp_get_mouse_cursor`](../../docs/core_catalog/bindings/image.lm2#L55929):**

  ```lm2
  image.gpu\sokol\sapp_get_mouse_cursor()
  ```

  **Реализация в заголовке:** [sokol_app.h:14819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14819) · [LMX adapter: image.lm2:55923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55923)

  Источник: [sokol_app.h:2241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2241) · [LMX adapter: image.lm2:55923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55923) · [sokol_app.h:2242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2242) · [LMX adapter: image.lm2:55923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55923)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_37d26a94174446af).

  <a id="reading-method-capi_37d26a94174446af"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_get_num_dropped_files`](../../docs/core_catalog/bindings/image.lm2#L55767)

  получает общее количество удаленных файлов (после события SAPP_EVENTTYPE_FILES_DROPPED)

  **Форма вызова [`sapp_get_num_dropped_files`](../../docs/core_catalog/bindings/image.lm2#L55767):**

  ```lm2
  image.gpu\sokol\sapp_get_num_dropped_files()
  ```

  **Реализация в заголовке:** [sokol_app.h:14972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14972) · [LMX adapter: image.lm2:55761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55761)

  Источник: [sokol_app.h:2273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2273) · [LMX adapter: image.lm2:55761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55761) · [sokol_app.h:2274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2274) · [LMX adapter: image.lm2:55761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55761)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_4a53f0adacf3d09f).

  <a id="reading-method-capi_4a53f0adacf3d09f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_html5_fetch_dropped_file`](../../docs/core_catalog/bindings/image.lm2#L56448)

  HTML5: асинхронно загружать содержимое переброшенного файла.

  **Форма вызова [`sapp_html5_fetch_dropped_file`](../../docs/core_catalog/bindings/image.lm2#L56448):**

  ```lm2
  image.gpu\sokol\sapp_html5_fetch_dropped_file(input_request)
  ```

  **Реализация в заголовке:** [sokol_app.h:15004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15004) · [LMX adapter: image.lm2:56442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56442)

  Источник: [sokol_app.h:2290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2290) · [LMX adapter: image.lm2:56442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56442) · [sokol_app.h:2291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2291) · [LMX adapter: image.lm2:56442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56442)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_f9c702824701754a).

  <a id="reading-method-capi_f9c702824701754a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_html5_get_dropped_file_size`](../../docs/core_catalog/bindings/image.lm2#L54625)

  HTML5: получить размер переброшенного файла в byte.

  **Форма вызова [`sapp_html5_get_dropped_file_size`](../../docs/core_catalog/bindings/image.lm2#L54625):**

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

  **Реализация в заголовке:** [sokol_app.h:14991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14991) · [LMX adapter: image.lm2:54619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54619)

  Источник: [sokol_app.h:2288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2288) · [LMX adapter: image.lm2:54619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54619) · [sokol_app.h:2289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2289) · [LMX adapter: image.lm2:54619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54619)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_083771a9cc950cc0).

  <a id="reading-method-capi_083771a9cc950cc0"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_keyboard_shown`](../../docs/core_catalog/bindings/image.lm2#L55859)

  вернуть true, если в данный момент отображается экранная клавиатура мобильного устройства

  **Форма вызова [`sapp_keyboard_shown`](../../docs/core_catalog/bindings/image.lm2#L55859):**

  ```lm2
  image.gpu\sokol\sapp_keyboard_shown()
  ```

  **Реализация в заголовке:** [sokol_app.h:14749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14749) · [LMX adapter: image.lm2:55829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55829)

  Источник: [sokol_app.h:2225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2225) · [LMX adapter: image.lm2:55829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55829) · [sokol_app.h:2226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2226) · [LMX adapter: image.lm2:55829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55829)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_09b7d6954ccbf63e).

  <a id="reading-method-capi_09b7d6954ccbf63e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_lock_mouse`](../../docs/core_catalog/bindings/image.lm2#L55568)

  включить/выключить режим lock pointer мыши

  **Форма вызова [`sapp_lock_mouse`](../../docs/core_catalog/bindings/image.lm2#L55568):**

  ```lm2
  image.gpu\sokol\sapp_lock_mouse(input_lock)
  ```

  **Реализация в заголовке:** [sokol_app.h:14794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14794) · [LMX adapter: image.lm2:55563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55563)

  Источник: [sokol_app.h:2235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2235) · [LMX adapter: image.lm2:55563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55563) · [sokol_app.h:2236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2236) · [LMX adapter: image.lm2:55563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55563)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_ba882ce11468e55a).

  <a id="reading-method-capi_ba882ce11468e55a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_mouse_locked`](../../docs/core_catalog/bindings/image.lm2#L55865)

  возвращает true, если находится в режиме lock pointer мыши (это может переключиться через несколько frame)

  **Форма вызова [`sapp_mouse_locked`](../../docs/core_catalog/bindings/image.lm2#L55865):**

  ```lm2
  image.gpu\sokol\sapp_mouse_locked()
  ```

  **Реализация в заголовке:** [sokol_app.h:14808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14808) · [LMX adapter: image.lm2:55829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55829)

  Источник: [sokol_app.h:2237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2237) · [LMX adapter: image.lm2:55829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55829) · [sokol_app.h:2238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2238) · [LMX adapter: image.lm2:55829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55829)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_855b2eeaa5fe6064).

  <a id="reading-method-capi_855b2eeaa5fe6064"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_mouse_shown`](../../docs/core_catalog/bindings/image.lm2#L55871)

  показать или скрыть курсор мыши

  **Форма вызова [`sapp_mouse_shown`](../../docs/core_catalog/bindings/image.lm2#L55871):**

  ```lm2
  image.gpu\sokol\sapp_mouse_shown()
  ```

  **Реализация в заголовке:** [sokol_app.h:14790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14790) · [LMX adapter: image.lm2:55829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55829)

  Источник: [sokol_app.h:2233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2233) · [LMX adapter: image.lm2:55829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55829) · [sokol_app.h:2234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2234) · [LMX adapter: image.lm2:55829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55829)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_6c5c5270c1bb6cbc).

  <a id="reading-method-capi_6c5c5270c1bb6cbc"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_set_clipboard_string`](../../docs/core_catalog/bindings/image.lm2#L54120)

  записать string в буфер обмена

  **Форма вызова [`sapp_set_clipboard_string`](../../docs/core_catalog/bindings/image.lm2#L54120):**

  ```lm2
  image.gpu\sokol\sapp_set_clipboard_string(input_str)
  ```

  **Реализация в заголовке:** [sokol_app.h:14895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14895) · [LMX adapter: image.lm2:54115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54115)

  Источник: [sokol_app.h:2265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2265) · [LMX adapter: image.lm2:54115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54115) · [sokol_app.h:2266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2266) · [LMX adapter: image.lm2:54115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-54115)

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

- [`image.gpu\GPUSupportsProperties`](../../docs/core_catalog/bindings/image.lm2#L10056)

  Проверяет поддержку среды выполнения GPU.

  **Результат:** true, если поддерживается, и false в противном случае.

  **Форма вызова [`SDL_GPUSupportsProperties`](../../docs/core_catalog/bindings/image.lm2#L10056):**

  ```lm2
  image.gpu\sdl\GPUSupportsProperties(input_props)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateGPUDeviceWithProperties

  </details>

  **Реализация C:** [SDL_gpu.c:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-685)

  Источник: [SDL_gpu.h:2217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2217) · [LMX adapter: image.lm2:10049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10049) · [SDL_gpu.h:2227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2227) · [LMX adapter: image.lm2:10049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10049)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ad759623fa6b061e).

  <a id="reading-method-capi_ad759623fa6b061e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\GPUSupportsShaderFormats`](../../docs/core_catalog/bindings/image.lm2#L43111)

  Проверяет поддержку среды выполнения GPU.

  **Результат:** true, если поддерживается, и false в противном случае.

  **Форма вызова [`SDL_GPUSupportsShaderFormats`](../../docs/core_catalog/bindings/image.lm2#L43111):**

  ```lm2
  image.gpu\sdl\GPUSupportsShaderFormats(input_format_flags input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateGPUDevice

  </details>

  **Реализация C:** [SDL_gpu.c:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-668)

  Источник: [SDL_gpu.h:2200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2200) · [LMX adapter: image.lm2:43102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43102) · [SDL_gpu.h:2213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2213) · [LMX adapter: image.lm2:43102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43102)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6d2ba5973fde80cd).

  <a id="reading-method-capi_6d2ba5973fde80cd"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\GetGPUDeviceDriver`](../../docs/core_catalog/bindings/image.lm2#L46472)

  Возвращает имя серверной части, использованной для создания context GPU.

  **Результат:** имя драйвера устройства или NULL в случае ошибки.

  **Форма вызова [`SDL_GetGPUDeviceDriver`](../../docs/core_catalog/bindings/image.lm2#L46472):**

  ```lm2
  image.gpu\sdl\GetGPUDeviceDriver(input_device)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gpu.c:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-781)

  Источник: [SDL_gpu.h:2467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2467) · [LMX adapter: image.lm2:46465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46465) · [SDL_gpu.h:2475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2475) · [LMX adapter: image.lm2:46465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46465)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fb87f3ac1dcc4be0).

  <a id="reading-method-capi_fb87f3ac1dcc4be0"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\GetGPUDeviceProperties`](../../docs/core_catalog/bindings/image.lm2#L46461)

  Получите свойства, связанные с устройством GPU.

  **Результат:** допустимое свойство ID в случае успеха или 0 в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetGPUDeviceProperties`](../../docs/core_catalog/bindings/image.lm2#L46461):**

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

  Источник: [SDL_gpu.h:2488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2488) · [LMX adapter: image.lm2:46454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46454) · [SDL_gpu.h:2590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2590) · [LMX adapter: image.lm2:46454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46454)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a88584c9abe50328).

  <a id="reading-method-capi_a88584c9abe50328"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\GetGPURendererDevice`](../../docs/core_catalog/bindings/image.lm2#L46629)

  Верните устройство GPU, используемое средством рендеринга.

  **Результат:** устройство GPU, используемое средством рендеринга, или NULL, если средство рендеринга не является средством рендеринга GPU; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetGPURendererDevice`](../../docs/core_catalog/bindings/image.lm2#L46629):**

  ```lm2
  image.gpu\sdl\GetGPURendererDevice(input_renderer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  с: Эта function доступна с SDL 3.4.0..

  </details>

  **Реализация C:** [SDL_render.c:1306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-1306)

  Источник: [SDL_render.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-389) · [LMX adapter: image.lm2:46621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46621) · [SDL_render.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-400) · [LMX adapter: image.lm2:46621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46621)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_27184c2d7def8607).

  <a id="reading-method-capi_27184c2d7def8607"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\GetRenderer`](../../docs/core_catalog/bindings/image.lm2#L46745)

  Получите средство визуализации, связанное с окном.

  **Результат:** context рендеринга в случае успеха или NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetRenderer`](../../docs/core_catalog/bindings/image.lm2#L46745):**

  ```lm2
  image.gpu\sdl\GetRenderer(input_window)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_render.c:1339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-1339)

  Источник: [SDL_render.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-423) · [LMX adapter: image.lm2:46738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46738) · [SDL_render.h:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-434) · [LMX adapter: image.lm2:46738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46738)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_118141c35c2b3609).

  <a id="reading-method-capi_118141c35c2b3609"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.gpu\GetRendererFromTexture`](../../docs/core_catalog/bindings/image.lm2#L46707)

  Получите средство визуализации, создавшее SDL_Texture.

  **Результат:** pointer на SDL_Renderer, создавший texture, или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetRendererFromTexture`](../../docs/core_catalog/bindings/image.lm2#L46707):**

  ```lm2
  image.gpu\sdl\GetRendererFromTexture(input_texture)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_render.c:1905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-1905)

  Источник: [SDL_render.h:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-966) · [LMX adapter: image.lm2:46699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46699) · [SDL_render.h:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-977) · [LMX adapter: image.lm2:46699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46699)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_63578cd71f6d8a33).

  <a id="reading-method-capi_63578cd71f6d8a33"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.gpu\GetRendererName`](../../docs/core_catalog/bindings/image.lm2#L46558)

  Получите имя рендерера.

  **Результат:** имя выбранного рендерера или NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetRendererName`](../../docs/core_catalog/bindings/image.lm2#L46558):**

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

  Источник: [SDL_render.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-449) · [LMX adapter: image.lm2:46551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46551) · [SDL_render.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-463) · [LMX adapter: image.lm2:46551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46551)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a3cf8819ad0d6a20).

  <a id="reading-method-capi_a3cf8819ad0d6a20"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.gpu\GetRendererProperties`](../../docs/core_catalog/bindings/image.lm2#L46547)

  Получите свойства, связанные с средством визуализации.

  **Результат:** допустимое свойство ID в случае успеха или 0 в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetRendererProperties`](../../docs/core_catalog/bindings/image.lm2#L46547):**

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

  Источник: [SDL_render.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-465) · [LMX adapter: image.lm2:46540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46540) · [SDL_render.h:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-551) · [LMX adapter: image.lm2:46540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46540)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9d3c9f24319558dc).

  <a id="reading-method-capi_9d3c9f24319558dc"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.gpu\sapp_cancel_quit`](../../docs/core_catalog/bindings/image.lm2#L56190)

  отменить ожидающий выход (когда получен SAPP_EVENTTYPE_QUIT_REQUESTED)

  **Форма вызова [`sapp_cancel_quit`](../../docs/core_catalog/bindings/image.lm2#L56190):**

  ```lm2
  image.gpu\sokol\sapp_cancel_quit()
  ```

  **Реализация в заголовке:** [sokol_app.h:14882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14882) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56185)

  Источник: [sokol_app.h:2253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2253) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56185) · [sokol_app.h:2254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2254) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56185)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_20d3718a1efdda46).

  <a id="reading-method-capi_20d3718a1efdda46"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_color_format`](../../docs/core_catalog/bindings/image.lm2#L55938)

  получить format пикселей цветового framebuffer по умолчанию

  **Форма вызова [`sapp_color_format`](../../docs/core_catalog/bindings/image.lm2#L55938):**

  ```lm2
  image.gpu\sokol\sapp_color_format()
  ```

  **Реализация в заголовке:** [sokol_app.h:14632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14632) · [LMX adapter: image.lm2:55932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55932)

  Источник: [sokol_app.h:2213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2213) · [LMX adapter: image.lm2:55932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55932) · [sokol_app.h:2214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2214) · [LMX adapter: image.lm2:55932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55932)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_c82c74ae38032841).

  <a id="reading-method-capi_c82c74ae38032841"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_depth_format`](../../docs/core_catalog/bindings/image.lm2#L55944)

  получить format пикселей глубины framebuffer по умолчанию

  **Форма вызова [`sapp_depth_format`](../../docs/core_catalog/bindings/image.lm2#L55944):**

  ```lm2
  image.gpu\sokol\sapp_depth_format()
  ```

  **Реализация в заголовке:** [sokol_app.h:14701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14701) · [LMX adapter: image.lm2:55932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55932)

  Источник: [sokol_app.h:2215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2215) · [LMX adapter: image.lm2:55932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55932) · [sokol_app.h:2216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2216) · [LMX adapter: image.lm2:55932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55932)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_fa045acd9bd93e4f).

  <a id="reading-method-capi_fa045acd9bd93e4f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_dpi_scale`](../../docs/core_catalog/bindings/image.lm2#L55746)

  возвращает коэффициент масштабирования dpi (пиксели окна в пиксели framebuffer)

  **Форма вызова [`sapp_dpi_scale`](../../docs/core_catalog/bindings/image.lm2#L55746):**

  ```lm2
  image.gpu\sokol\sapp_dpi_scale()
  ```

  **Реализация в заголовке:** [sokol_app.h:14713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14713) · [LMX adapter: image.lm2:55740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55740)

  Источник: [sokol_app.h:2221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2221) · [LMX adapter: image.lm2:55740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55740) · [sokol_app.h:2222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2222) · [LMX adapter: image.lm2:55740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55740)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_9080c6cabed50b03).

  <a id="reading-method-capi_9080c6cabed50b03"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_get_environment`](../../docs/core_catalog/bindings/image.lm2#L55920)

  получить информацию о среде выполнения

  **Форма вызова [`sapp_get_environment`](../../docs/core_catalog/bindings/image.lm2#L55920):**

  ```lm2
  image.gpu\sokol\sapp_get_environment()
  ```

  **Реализация в заголовке:** [sokol_app.h:15040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15040) · [LMX adapter: image.lm2:55914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55914)

  Источник: [sokol_app.h:2198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2198) · [LMX adapter: image.lm2:55914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55914) · [sokol_app.h:2199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2199) · [LMX adapter: image.lm2:55914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55914)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_7fd7ba67608b0f7f).

  <a id="reading-method-capi_7fd7ba67608b0f7f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_gl_get_major_version`](../../docs/core_catalog/bindings/image.lm2#L55773)

  GL: получить основную версию

  **Форма вызова [`sapp_gl_get_major_version`](../../docs/core_catalog/bindings/image.lm2#L55773):**

  ```lm2
  image.gpu\sokol\sapp_gl_get_major_version()
  ```

  **Реализация в заголовке:** [sokol_app.h:15179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15179) · [LMX adapter: image.lm2:55761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55761)

  Источник: [sokol_app.h:2304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2304) · [LMX adapter: image.lm2:55761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55761) · [sokol_app.h:2305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2305) · [LMX adapter: image.lm2:55761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55761)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_c4b7cf648a223473).

  <a id="reading-method-capi_c4b7cf648a223473"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_gl_get_minor_version`](../../docs/core_catalog/bindings/image.lm2#L55779)

  GL: получить минорную версию

  **Форма вызова [`sapp_gl_get_minor_version`](../../docs/core_catalog/bindings/image.lm2#L55779):**

  ```lm2
  image.gpu\sokol\sapp_gl_get_minor_version()
  ```

  **Реализация в заголовке:** [sokol_app.h:15188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15188) · [LMX adapter: image.lm2:55761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55761)

  Источник: [sokol_app.h:2306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2306) · [LMX adapter: image.lm2:55761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55761) · [sokol_app.h:2307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2307) · [LMX adapter: image.lm2:55761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55761)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_5f5665eced2a0e2a).

  <a id="reading-method-capi_5f5665eced2a0e2a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_height`](../../docs/core_catalog/bindings/image.lm2#L55785)

  возвращает текущую высоту фреймбуфера в пикселях

  **Форма вызова [`sapp_height`](../../docs/core_catalog/bindings/image.lm2#L55785):**

  ```lm2
  image.gpu\sokol\sapp_height()
  ```

  **Реализация в заголовке:** [sokol_app.h:14624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14624) · [LMX adapter: image.lm2:55761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55761)

  Источник: [sokol_app.h:2209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2209) · [LMX adapter: image.lm2:55761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55761) · [sokol_app.h:2210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2210) · [LMX adapter: image.lm2:55761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55761)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_49df59d9cce996ad).

  <a id="reading-method-capi_49df59d9cce996ad"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_heightf`](../../docs/core_catalog/bindings/image.lm2#L55752)

  то же, что sapp_height(), но возвращает float

  **Форма вызова [`sapp_heightf`](../../docs/core_catalog/bindings/image.lm2#L55752):**

  ```lm2
  image.gpu\sokol\sapp_heightf()
  ```

  <a id="worked-capi_92c9b5f64733519e"></a>
  **Пример на LMX · `sapp_heightf`**

  Разделим экран горизонтально между двумя игроками.

  ```lm2
  float:
      height := image.gpu\sokol\sapp_heightf(), halfHeight := height / 2.0
  ```

  При высоте 1080 пикселей каждый вид получит по 540.

  **Реализация в заголовке:** [sokol_app.h:14628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14628) · [LMX adapter: image.lm2:55740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55740)

  Источник: [sokol_app.h:2211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2211) · [LMX adapter: image.lm2:55740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55740) · [sokol_app.h:2212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2212) · [LMX adapter: image.lm2:55740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55740)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_92c9b5f64733519e).

  <a id="reading-method-capi_92c9b5f64733519e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_high_dpi`](../../docs/core_catalog/bindings/image.lm2#L55841)

  возвращает true, когда high_dpi был запрошен и фактически выполняется в сценарии с высоким разрешением

  **Форма вызова [`sapp_high_dpi`](../../docs/core_catalog/bindings/image.lm2#L55841):**

  ```lm2
  image.gpu\sokol\sapp_high_dpi()
  ```

  **Реализация в заголовке:** [sokol_app.h:14709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14709) · [LMX adapter: image.lm2:55829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55829)

  Источник: [sokol_app.h:2219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2219) · [LMX adapter: image.lm2:55829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55829) · [sokol_app.h:2220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2220) · [LMX adapter: image.lm2:55829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55829)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_61014fbc9ed4db07).

  <a id="reading-method-capi_61014fbc9ed4db07"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_isvalid`](../../docs/core_catalog/bindings/image.lm2#L55853)

  возвращает true после инициализации приложения sokol

  **Форма вызова [`sapp_isvalid`](../../docs/core_catalog/bindings/image.lm2#L55853):**

  ```lm2
  image.gpu\sokol\sapp_isvalid()
  ```

  **Реализация в заголовке:** [sokol_app.h:14579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14579) · [LMX adapter: image.lm2:55829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55829)

  Источник: [sokol_app.h:2203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2203) · [LMX adapter: image.lm2:55829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55829) · [sokol_app.h:2204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2204) · [LMX adapter: image.lm2:55829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55829)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_8258145ffae37235).

  <a id="reading-method-capi_8258145ffae37235"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_query_desc`](../../docs/core_catalog/bindings/image.lm2#L55911)

  вернуть копию structure sapp_desc

  **Форма вызова [`sapp_query_desc`](../../docs/core_catalog/bindings/image.lm2#L55911):**

  ```lm2
  image.gpu\sokol\sapp_query_desc()
  ```

  **Реализация в заголовке:** [sokol_app.h:14587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14587) · [LMX adapter: image.lm2:55905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55905)

  Источник: [sokol_app.h:2249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2249) · [LMX adapter: image.lm2:55905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55905) · [sokol_app.h:2250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2250) · [LMX adapter: image.lm2:55905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55905)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_8357d0cbe844e672).

  <a id="reading-method-capi_8357d0cbe844e672"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_quit`](../../docs/core_catalog/bindings/image.lm2#L56202)

  инициировать "hard quit" (закрыть приложение без отправки SAPP_EVENTTYPE_QUIT_REQUESTED)

  **Форма вызова [`sapp_quit`](../../docs/core_catalog/bindings/image.lm2#L56202):**

  ```lm2
  image.gpu\sokol\sapp_quit()
  ```

  **Реализация в заголовке:** [sokol_app.h:14886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14886) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56185)

  Источник: [sokol_app.h:2255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2255) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56185) · [sokol_app.h:2256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2256) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56185)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_490a09576b9fb415).

  <a id="reading-method-capi_490a09576b9fb415"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_request_quit`](../../docs/core_catalog/bindings/image.lm2#L56208)

  инициировать "soft quit" (отправляет SAPP_EVENTTYPE_QUIT_REQUESTED)

  **Форма вызова [`sapp_request_quit`](../../docs/core_catalog/bindings/image.lm2#L56208):**

  ```lm2
  image.gpu\sokol\sapp_request_quit()
  ```

  **Реализация в заголовке:** [sokol_app.h:14878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14878) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56185)

  Источник: [sokol_app.h:2251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2251) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56185) · [sokol_app.h:2252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2252) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56185)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_da473aa61e98e4e4).

  <a id="reading-method-capi_da473aa61e98e4e4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_run`](../../docs/core_catalog/bindings/image.lm2#L56437)

  специальная function запуска для SOKOL_NO_ENTRY (в стандартном режиме это пустая заглушка)

  **Форма вызова [`sapp_run`](../../docs/core_catalog/bindings/image.lm2#L56437):**

  ```lm2
  image.gpu\sokol\sapp_run(input_desc)
  ```

  **Реализация в заголовке — варианты исходников:** [sokol_app.h:14548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14548) · [LMX adapter: image.lm2:56432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56432) · [sokol_app.h:14574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14574) · [LMX adapter: image.lm2:56432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56432)

  Источник: [sokol_app.h:2278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2278) · [LMX adapter: image.lm2:56432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56432) · [sokol_app.h:2279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2279) · [LMX adapter: image.lm2:56432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56432)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_235e5a78a9c0715a).

  <a id="reading-method-capi_235e5a78a9c0715a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_sample_count`](../../docs/core_catalog/bindings/image.lm2#L55791)

  получить количество выборок framebuffer по умолчанию

  **Форма вызова [`sapp_sample_count`](../../docs/core_catalog/bindings/image.lm2#L55791):**

  ```lm2
  image.gpu\sokol\sapp_sample_count()
  ```

  **Реализация в заголовке:** [sokol_app.h:14705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14705) · [LMX adapter: image.lm2:55761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55761)

  Источник: [sokol_app.h:2217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2217) · [LMX adapter: image.lm2:55761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55761) · [sokol_app.h:2218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2218) · [LMX adapter: image.lm2:55761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55761)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_0d9435c8130395e8).

  <a id="reading-method-capi_0d9435c8130395e8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-context-events"></a>
### События и время кадра

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `ask` | Признак запроса подтверждения перед закрытием вкладки/окна приложения. |

- [`image.gpu\sapp_consume_event`](../../docs/core_catalog/bindings/image.lm2#L56196)

  вызвать callback внутреннего события, чтобы использовать текущее событие (не пересылать на платформу)

  **Форма вызова [`sapp_consume_event`](../../docs/core_catalog/bindings/image.lm2#L56196):**

  ```lm2
  image.gpu\sokol\sapp_consume_event()
  ```

  **Реализация в заголовке:** [sokol_app.h:14890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14890) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56185)

  Источник: [sokol_app.h:2257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2257) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56185) · [sokol_app.h:2258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2258) · [LMX adapter: image.lm2:56185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56185)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_80674dcc4a1400e8).

  <a id="reading-method-capi_80674dcc4a1400e8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_frame_count`](../../docs/core_catalog/bindings/image.lm2#L56177)

  получить текущий счетчик frame (для сравнения с sapp_event.frame_count)

  **Форма вызова [`sapp_frame_count`](../../docs/core_catalog/bindings/image.lm2#L56177):**

  ```lm2
  image.gpu\sokol\sapp_frame_count()
  ```

  **Реализация в заголовке:** [sokol_app.h:14591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14591) · [LMX adapter: image.lm2:56171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56171)

  Источник: [sokol_app.h:2259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2259) · [LMX adapter: image.lm2:56171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56171) · [sokol_app.h:2260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2260) · [LMX adapter: image.lm2:56171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56171)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_8f6d09523ef35872).

  <a id="reading-method-capi_8f6d09523ef35872"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_frame_duration`](../../docs/core_catalog/bindings/image.lm2#L55731)

  получить усредненную/сглаженную длительность frame в секундах

  **Форма вызова [`sapp_frame_duration`](../../docs/core_catalog/bindings/image.lm2#L55731):**

  ```lm2
  image.gpu\sokol\sapp_frame_duration()
  ```

  <a id="worked-capi_a6411ebad487be8d"></a>
  **Пример на LMX · `sapp_frame_duration`**

  Переведём среднюю длительность кадра из секунд в миллисекунды.

  ```lm2
  double:
      seconds := image.gpu\sokol\sapp_frame_duration(), milliseconds := seconds * 1000.0
  ```

  При частоте 60 кадров в секунду кадр длится около 16,67 мс.

  **Реализация в заголовке:** [sokol_app.h:14595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14595) · [LMX adapter: image.lm2:55725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55725)

  Источник: [sokol_app.h:2261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2261) · [LMX adapter: image.lm2:55725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55725) · [sokol_app.h:2262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2262) · [LMX adapter: image.lm2:55725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55725)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_a6411ebad487be8d).

  <a id="reading-method-capi_a6411ebad487be8d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_frame_duration_unfiltered`](../../docs/core_catalog/bindings/image.lm2#L55737)

  получить 'raw' длительность нефильтрованного frame в секундах

  **Форма вызова [`sapp_frame_duration_unfiltered`](../../docs/core_catalog/bindings/image.lm2#L55737):**

  ```lm2
  image.gpu\sokol\sapp_frame_duration_unfiltered()
  ```

  **Реализация в заголовке:** [sokol_app.h:14612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-14612) · [LMX adapter: image.lm2:55725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55725)

  Источник: [sokol_app.h:2263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2263) · [LMX adapter: image.lm2:55725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55725) · [sokol_app.h:2264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2264) · [LMX adapter: image.lm2:55725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55725)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_27d99a95fa7349c7).

  <a id="reading-method-capi_27d99a95fa7349c7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_html5_ask_leave_site`](../../docs/core_catalog/bindings/image.lm2#L55559)

  HTML5: включить или отключить аппаратное диалоговое окно "Leave Site?".

  **Форма вызова [`sapp_html5_ask_leave_site`](../../docs/core_catalog/bindings/image.lm2#L55559):**

  ```lm2
  image.gpu\sokol\sapp_html5_ask_leave_site(input_ask)
  ```

  **Реализация в заголовке:** [sokol_app.h:15239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15239) · [LMX adapter: image.lm2:55554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55554)

  Источник: [sokol_app.h:2286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2286) · [LMX adapter: image.lm2:55554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55554) · [sokol_app.h:2287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2287) · [LMX adapter: image.lm2:55554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55554)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_115d6c5f6c6f923e).

  <a id="reading-method-capi_115d6c5f6c6f923e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-context-environment"></a>
### Backend и окружение приложения

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `pname`, `params` | Селектор и данные расширения igloo; формат params задаётся выбранным pname. |

- [`image.gpu\glIglooInterfaceSGIX`](../../docs/core_catalog/bindings/image.lm2#L24416)

  **Форма вызова [`glIglooInterfaceSGIX`](../../docs/core_catalog/bindings/image.lm2#L24416):**

  ```lm2
  image.gpu\sdl\glIglooInterfaceSGIX(input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12740) · [LMX adapter: image.lm2:24408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24408) · [gl.xml:16598](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16598)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e5016b781c111bbe).

  <a id="reading-method-capi_e5016b781c111bbe"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\lmx_sokol_compiled_backend`](../../docs/core_catalog/bindings/image.lm2#L56028)

  Скомпилированный API, доступный для запроса до того, как хост создаст context/устройство. Вместо этого восходящий sg_query_backend() описывает инициализированное состояние sg_setup.

  **Форма вызова [`lmx_sokol_compiled_backend`](../../docs/core_catalog/bindings/image.lm2#L56028):**

  ```lm2
  image.gpu\sokol\lmx_sokol_compiled_backend()
  ```

  **Реализация C:** [sokol_renderer.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fgraphics%2Fsrc%2Fsokol_renderer.c&lang=ru#line-9)

  Источник: [lmx_sokol_backend.h:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fgraphics%2Finclude%2Flmx_sokol_backend.h&lang=ru#line-7) · [LMX adapter: image.lm2:56021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56021) · [lmx_sokol_backend.h:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fgraphics%2Finclude%2Flmx_sokol_backend.h&lang=ru#line-9) · [LMX adapter: image.lm2:56021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56021)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_d8a3397a06caea26).

  <a id="reading-method-capi_d8a3397a06caea26"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sapp_gl_is_gles`](../../docs/core_catalog/bindings/image.lm2#L55835)

  GL: возвращает true, если context GLES.

  **Форма вызова [`sapp_gl_is_gles`](../../docs/core_catalog/bindings/image.lm2#L55835):**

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

  **Реализация в заголовке:** [sokol_app.h:15197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-15197) · [LMX adapter: image.lm2:55829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55829)

  Источник: [sokol_app.h:2308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2308) · [LMX adapter: image.lm2:55829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55829) · [sokol_app.h:2309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_app.h&lang=ru#line-2309) · [LMX adapter: image.lm2:55829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55829)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_e07b2847eda459da).

  <a id="reading-method-capi_e07b2847eda459da"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
