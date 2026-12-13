# Текстуры, изображения и sampler — 1

Текстуры, изображения и sampler — библиотека SDL 3.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L2633) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-textures"></a>
## Текстуры, изображения и sampler

Текстура задаёт размеры и формат изображения, sampler — правила чтения, фильтрации и обработки границ. После выделения хранилища загрузите пиксели, настройте нужные уровни детализации и подключите ресурс к использующей его стадии.

Данные строки текстуры из двух RGBA8-пикселей. Размеры и формат передаются вместе с этими байтами при загрузке изображения.

```lmx
TextureRow:
    size_t: width 2
    size_t: height 1
    [2][4]u8: pixel [[255 0 0 255] [0 0 255 255]]
```

<a id="family-textures-lifetime"></a>
### Создание, размеры и хранилище

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `device`, `renderer` | Устройство, renderer, окно или дисплей, которому принадлежит ресурс. Передавайте ресурс вместе с создавшим его устройством. |
| `texture`, `textures`, `texunit`, `unit`, `sampler`, `samplers`, `target` | Текстура, sampler или их массив; unit/texunit выбирает текстурный слот, first — первый слот при подключении нескольких объектов. |
| `width`, `height`, `depth_or_layer_count`, `sample_count` | Размеры текстуры, слои и mip-уровни. level/lod выбирает уровень; samples задаёт число отсчётов multisampling, fixedSampleLocations — фиксированность их расположения. В SDL depth_or_layer_count означает глубину 3D или число слоёв массива. |
| `format`, `type` | Формат хранения и тип передаваемых компонентов. internalformat определяет хранение на GPU; format/type — представление данных при передаче. |
| `createinfo`, `props`, `attrib_list`, `usage`, `access` | Описание текстуры/sampler, назначение хранения и разрешённый доступ. |
| `offset`, `vkImage`, `image`, `surface` | Объект внешней памяти со смещением в байтах либо существующее нативное изображение/поверхность. |
| `command_buffer`, `compute_pass`, `render_pass`, `storage_textures`, `num_bindings`, `first_slot`, `count`, `n` | Проход и массив storage-текстур с первым слотом и количеством; n также задаёт количество создаваемых объектов. |
| `coord`, `texCoordSet`, `params`, `pname`, `value`, `values` | Генерация координат или выбранное свойство текстуры: набор/компоненты, коэффициенты и значение. |
| `s0`, `t0`, `s1`, `t1`, `x0`, `y0`, `x1`, `y1`, `z`, `w`, `h` | Границы текстурной и экранной областей либо объект, подготовленный для управления изображением. |

- [`image\gpu\BindGPUComputeStorageTextures`](../../docs/core_catalog/bindings/image.lm2#L45733)

  Привязывает texture storage как доступные только для чтения для использования в вычислительном конвейере.

  **Форма вызова [`SDL_BindGPUComputeStorageTextures`](../../docs/core_catalog/bindings/image.lm2#L45733):**

  ```lm2
  image\gpu\sdl\BindGPUComputeStorageTextures(input_compute_pass input_first_slot input_storage_textures input_num_bindings)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эти texture должны быть созданы с помощью SDL_GPU_TEXTUREUSAGE_COMPUTE_STORAGE_READ.

  Привязываемые texture должны иметь соответствующий type, объявленный в shader (2D, 3D, 2DMS и т. д.).

  Убедитесь, что ваш shader настроен в соответствии с требованиями, описанными в SDL_CreateGPUComputePipeline().

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateGPUComputePipeline

  </details>

  **Реализация C:** [SDL_gpu.c:2619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-2619)

  Источник: [SDL_gpu.h:3750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3750) · [Адаптер LMX: image.lm2:45722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45722) · [SDL_gpu.h:3771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3771) · [Адаптер LMX: image.lm2:45722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45722)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0eb0c5c340d72f4f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_BindGPUComputeStorageTextures](https://wiki.libsdl.org/SDL3/SDL_BindGPUComputeStorageTextures) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\BindGPUFragmentStorageTextures`](../../docs/core_catalog/bindings/image.lm2#L46405)

  Связывает texture storage для использования во фрагментном shader.

  **Форма вызова [`SDL_BindGPUFragmentStorageTextures`](../../docs/core_catalog/bindings/image.lm2#L46405):**

  ```lm2
  image\gpu\sdl\BindGPUFragmentStorageTextures(input_render_pass input_first_slot input_storage_textures input_num_bindings)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эти texture должны быть созданы с помощью SDL_GPU_TEXTUREUSAGE_GRAPHICS_STORAGE_READ.

  Привязываемые texture должны иметь соответствующий type, объявленный в shader (2D, 3D, 2DMS и т. д.).

  Убедитесь, что ваш shader настроен в соответствии с требованиями, описанными в SDL_CreateGPUShader().

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateGPUShader

  </details>

  **Реализация C:** [SDL_gpu.c:2254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-2254)

  Источник: [SDL_gpu.h:3496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3496) · [Адаптер LMX: image.lm2:46394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46394) · [SDL_gpu.h:3517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3517) · [Адаптер LMX: image.lm2:46394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46394)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c305879950c51cd0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_BindGPUFragmentStorageTextures](https://wiki.libsdl.org/SDL3/SDL_BindGPUFragmentStorageTextures) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\BindGPUVertexStorageTextures`](../../docs/core_catalog/bindings/image.lm2#L46414)

  Связывает texture storage для использования в вершинном shader.

  **Форма вызова [`SDL_BindGPUVertexStorageTextures`](../../docs/core_catalog/bindings/image.lm2#L46414):**

  ```lm2
  image\gpu\sdl\BindGPUVertexStorageTextures(input_render_pass input_first_slot input_storage_textures input_num_bindings)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эти texture должны быть созданы с помощью SDL_GPU_TEXTUREUSAGE_GRAPHICS_STORAGE_READ.

  Привязываемые texture должны иметь соответствующий type, объявленный в shader (2D, 3D, 2DMS и т. д.).

  Убедитесь, что ваш shader настроен в соответствии с требованиями, описанными в SDL_CreateGPUShader().

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateGPUShader

  </details>

  **Реализация C:** [SDL_gpu.c:2135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-2135)

  Источник: [SDL_gpu.h:3417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3417) · [Адаптер LMX: image.lm2:46394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46394) · [SDL_gpu.h:3438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3438) · [Адаптер LMX: image.lm2:46394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46394)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2137fa44c235cf0d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_BindGPUVertexStorageTextures](https://wiki.libsdl.org/SDL3/SDL_BindGPUVertexStorageTextures) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\CalculateGPUTextureFormatSize`](../../docs/core_catalog/bindings/image.lm2#L45247)

  Рассчитайте размер в byte texture format с размерами.

  **Результат:** размер texture с этим format и размерами.

  **Форма вызова [`SDL_CalculateGPUTextureFormatSize`](../../docs/core_catalog/bindings/image.lm2#L45247):**

  ```lm2
  image\gpu\sdl\CalculateGPUTextureFormatSize(input_format input_width input_height input_depth_or_layer_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gpu.c:3561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-3561)

  Источник: [SDL_gpu.h:4558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4558) · [Адаптер LMX: image.lm2:45234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45234) · [SDL_gpu.h:4569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4569) · [Адаптер LMX: image.lm2:45234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45234)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cf52f593d6091eb0).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_CalculateGPUTextureFormatSize](https://wiki.libsdl.org/SDL3/SDL_CalculateGPUTextureFormatSize) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\CreateGPUSampler`](../../docs/core_catalog/bindings/image.lm2#L46271)

  Создает object сэмплера, который будет использоваться при binding texture в рабочем процессе графики.

  **Результат:** object сэмплера в случае успеха или NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_CreateGPUSampler`](../../docs/core_catalog/bindings/image.lm2#L46271):**

  ```lm2
  image\gpu\sdl\CreateGPUSampler(input_device input_createinfo)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Существуют дополнительные свойства, которые можно предоставить через `props`. Вот поддерживаемые свойства:

  - `SDL_PROP_GPU_SAMPLER_CREATE_NAME_STRING`: имя, которое может отображаться в инструментах отладки.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_BindGPUVertexSamplers
  са: SDL_BindGPUFragmentSamplers
  са: SDL_ReleaseGPUSampler

  </details>

  **Реализация C:** [SDL_gpu.c:1166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-1166)

  Источник: [SDL_gpu.h:2678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2678) · [Адаптер LMX: image.lm2:46262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46262) · [SDL_gpu.h:2699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2699) · [Адаптер LMX: image.lm2:46262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46262)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_70b1df156e2973e2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_CreateGPUSampler](https://wiki.libsdl.org/SDL3/SDL_CreateGPUSampler) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\CreateGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L46299)

  Создает object texture для использования в графических или вычислительных рабочих процессах.

  **Результат:** object texture в случае успеха или NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_CreateGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L46299):**

  ```lm2
  image\gpu\sdl\CreateGPUTexture(input_device input_createinfo)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Содержимое этой texture не определено до тех пор, пока в texture не будут записаны данные либо через SDL_UploadToGPUTexture, либо путем выполнения прохода рендеринга или вычисления с этой texture в качестве цели.

  Обратите внимание, что некоторые комбинации flag использования недействительны. Например, texture не может иметь одновременно flag SAMPLER и GRAPHICS_STORAGE_READ.

  Если вы запрашиваете количество образцов, превышающее поддерживаемое аппаратным обеспечением, реализация автоматически вернется к максимальному доступному количеству образцов.

  Существуют дополнительные свойства, которые можно предоставить с помощью SDL_GPUTextureCreateInfo `props`. Вот поддерживаемые свойства:

  - `SDL_PROP_GPU_TEXTURE_CREATE_D3D12_CLEAR_R_FLOAT`: (только Direct3D 12), если используется texture SDL_GPU_TEXTUREUSAGE_COLOR_TARGET, очистите texture до цвета с этой красной интенсивностью. По умолчанию равно нулю.
  - `SDL_PROP_GPU_TEXTURE_CREATE_D3D12_CLEAR_G_FLOAT`: (только Direct3D 12), если используется texture SDL_GPU_TEXTUREUSAGE_COLOR_TARGET, очистите texture до цвета с этой зеленой интенсивностью. По умолчанию равно нулю.
  - `SDL_PROP_GPU_TEXTURE_CREATE_D3D12_CLEAR_B_FLOAT`: (только Direct3D 12), если используется texture SDL_GPU_TEXTUREUSAGE_COLOR_TARGET, очистите texture до цвета с этой интенсивностью синего цвета. По умолчанию равно нулю.
  - `SDL_PROP_GPU_TEXTURE_CREATE_D3D12_CLEAR_A_FLOAT`: (только Direct3D 12), если используется texture SDL_GPU_TEXTUREUSAGE_COLOR_TARGET, очистите texture до цвета с этой интенсивностью альфа-канала. По умолчанию равно нулю.
  - `SDL_PROP_GPU_TEXTURE_CREATE_D3D12_CLEAR_DEPTH_FLOAT`: (только Direct3D 12), если используется texture SDL_GPU_TEXTUREUSAGE_DEPTH_STENCIL_TARGET, очистите texture до глубины этого значения. По умолчанию равно нулю.
  - `SDL_PROP_GPU_TEXTURE_CREATE_D3D12_CLEAR_STENCIL_NUMBER`: (только Direct3D 12), если используется texture SDL_GPU_TEXTUREUSAGE_DEPTH_STENCIL_TARGET, очистите texture до трафарета с этим значением Uint8. По умолчанию равно нулю.
  - `SDL_PROP_GPU_TEXTURE_CREATE_NAME_STRING`: имя, которое может отображаться в инструментах отладки.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_UploadToGPUTexture
  са: SDL_DownloadFromGPUTexture
  са: SDL_BeginGPURenderPass
  са: SDL_BeginGPUComputePass
  са: SDL_BindGPUVertexSamplers
  са: SDL_BindGPUVertexStorageTextures
  са: SDL_BindGPUFragmentSamplers
  са: SDL_BindGPUFragmentStorageTextures
  са: SDL_BindGPUComputeStorageTextures
  са: SDL_BlitGPUTexture
  са: SDL_ReleaseGPUTexture
  са: SDL_GPUTextureSupportsFormat

  </details>

  **Реализация C:** [SDL_gpu.c:1237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-1237)

  Источник: [SDL_gpu.h:2784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2784) · [Адаптер LMX: image.lm2:46290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46290) · [SDL_gpu.h:2842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2842) · [Адаптер LMX: image.lm2:46290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46290)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a7389b27eed36f6b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_CreateGPUTexture](https://wiki.libsdl.org/SDL3/SDL_CreateGPUTexture) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\CreateTexture`](../../docs/core_catalog/bindings/image.lm2#L46595)

  Создайте texture для context рендеринга.

  **Результат:** созданная texture или NULL при сбое; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_CreateTexture`](../../docs/core_catalog/bindings/image.lm2#L46595):**

  ```lm2
  image\gpu\sdl\CreateTexture(input_renderer input_format input_access input_w input_h)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Содержимое texture при ее первом создании не определено.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateTextureFromSurface
  са: SDL_CreateTextureWithProperties
  са: SDL_DestroyTexture
  са: SDL_GetTextureSize
  са: SDL_UpdateTexture

  </details>

  **Реализация C:** [SDL_render.c:1680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-1680)

  Источник: [SDL_render.h:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-625) · [Адаптер LMX: image.lm2:46580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46580) · [SDL_render.h:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-648) · [Адаптер LMX: image.lm2:46580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46580)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fc04cca72ce38824).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CreateTexture](https://wiki.libsdl.org/SDL3/SDL_CreateTexture) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\CreateTextureFromSurface`](../../docs/core_catalog/bindings/image.lm2#L46972)

  Создайте texture из существующей поверхности.

  **Результат:** созданная texture или NULL при сбое; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_CreateTextureFromSurface`](../../docs/core_catalog/bindings/image.lm2#L46972):**

  ```lm2
  image\gpu\sdl\CreateTextureFromSurface(input_renderer input_surface)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function не изменяет и не освобождает поверхность.

  Подсказка SDL_TextureAccess для созданной texture — `SDL_TEXTUREACCESS_STATIC`.

  format пикселей созданной texture может отличаться от format пикселей поверхности, и его можно запросить с помощью свойства SDL_PROP_TEXTURE_FORMAT_NUMBER.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateTexture
  са: SDL_CreateTextureWithProperties
  са: SDL_DestroyTexture

  </details>

  **Реализация C:** [SDL_render.c:1769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-1769)

  Источник: [SDL_render.h:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-650) · [Адаптер LMX: image.lm2:46963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46963) · [SDL_render.h:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-676) · [Адаптер LMX: image.lm2:46963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46963)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f49952e9350e19c1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CreateTextureFromSurface](https://wiki.libsdl.org/SDL3/SDL_CreateTextureFromSurface) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\CreateTextureWithProperties`](../../docs/core_catalog/bindings/image.lm2#L46609)

  Создайте texture для context рендеринга с указанными свойствами.

  **Результат:** созданная texture или NULL при сбое; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_CreateTextureWithProperties`](../../docs/core_catalog/bindings/image.lm2#L46609):**

  ```lm2
  image\gpu\sdl\CreateTextureWithProperties(input_renderer input_props)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вот поддерживаемые свойства:

  - `SDL_PROP_TEXTURE_CREATE_COLORSPACE_NUMBER`: значение SDL_Colorspace, описывающее цветовое пространство texture, по умолчанию SDL_COLORSPACE_SRGB_LINEAR для texture с плавающей запятой, SDL_COLORSPACE_HDR10 для битовых texture 10, SDL_COLORSPACE_SRGB для других texture RGB и SDL_COLORSPACE_JPEG для texture YUV.
  - `SDL_PROP_TEXTURE_CREATE_FORMAT_NUMBER`: одно из перечисленных значений в SDL_PixelFormat, по умолчанию используется лучший format RGBA для средства визуализации.
  - `SDL_PROP_TEXTURE_CREATE_ACCESS_NUMBER`: одно из перечисленных значений в SDL_TextureAccess, по умолчанию SDL_TEXTUREACCESS_STATIC
  - `SDL_PROP_TEXTURE_CREATE_WIDTH_NUMBER`: , ширина texture в пикселях обязательна.
  - `SDL_PROP_TEXTURE_CREATE_HEIGHT_NUMBER`: необходимая высота texture в пикселях
  - `SDL_PROP_TEXTURE_CREATE_PALETTE_POINTER`: SDL_Palette для использования с texture format с палитрой. Это можно установить позже с помощью SDL_SetTexturePalette()
  - `SDL_PROP_TEXTURE_CREATE_SDR_WHITE_POINT_FLOAT`:  для HDR10 и texture с плавающей запятой. Это определяет значение 100% диффузного белого цвета, при этом более высокие значения отображаются в запасе расширенного динамического диапазона. По умолчанию это 100 для texture HDR10 и 1.0 для texture с плавающей запятой.
  - `SDL_PROP_TEXTURE_CREATE_HDR_HEADROOM_FLOAT`: для HDR10 и texture с плавающей запятой определяет максимальный динамический диапазон, используемый содержимым, с точки зрения точки белого SDR. Это будет эквивалентно maxCLL / SDL_PROP_TEXTURE_CREATE_SDR_WHITE_POINT_FLOAT  для содержимого HDR10.
  Если это определено, любые значения за пределами диапазона, поддерживаемого дисплеем, будут масштабироваться до доступного запаса HDR, в противном случае они обрезаются.

  С рендерером direct3d11:

  - `SDL_PROP_TEXTURE_CREATE_D3D11_TEXTURE_POINTER`: ID3D11Texture2D, связанный с texture, если вы хотите обернуть существующую texture.
  - `SDL_PROP_TEXTURE_CREATE_D3D11_TEXTURE_U_POINTER`: ID3D11Texture2D, связанный с плоскостью U texture YUV, если вы хотите обернуть существующую texture.
  - `SDL_PROP_TEXTURE_CREATE_D3D11_TEXTURE_V_POINTER`: ID3D11Texture2D, связанный с плоскостью V texture YUV, если вы хотите обернуть существующую texture.

  С рендерером direct3d12:

  - `SDL_PROP_TEXTURE_CREATE_D3D12_TEXTURE_POINTER`: ID3D12Resource, связанный с texture, если вы хотите обернуть существующую texture.
  - `SDL_PROP_TEXTURE_CREATE_D3D12_TEXTURE_U_POINTER`: ID3D12Resource, связанный с плоскостью U texture YUV, если вы хотите обернуть существующую texture.
  - `SDL_PROP_TEXTURE_CREATE_D3D12_TEXTURE_V_POINTER`: ID3D12Resource, связанный с плоскостью V texture YUV, если вы хотите обернуть существующую texture.

  С металлическим рендерером:

  - `SDL_PROP_TEXTURE_CREATE_METAL_PIXELBUFFER_POINTER`: CVPixelBufferRef, связанный с texture, если вы хотите создать texture из существующего buffer пикселей.

  С рендерером opengl:

  - `SDL_PROP_TEXTURE_CREATE_OPENGL_TEXTURE_NUMBER`: texture GLuint, связанная с texture, если вы хотите обернуть существующую texture.
  - `SDL_PROP_TEXTURE_CREATE_OPENGL_TEXTURE_UV_NUMBER`: texture GLuint, связанная с плоскостью UV texture NV12, если вы хотите обернуть существующую texture.
  - `SDL_PROP_TEXTURE_CREATE_OPENGL_TEXTURE_U_NUMBER`: texture GLuint, связанная с плоскостью U texture YUV, если вы хотите обернуть существующую texture.
  - `SDL_PROP_TEXTURE_CREATE_OPENGL_TEXTURE_V_NUMBER`: texture GLuint, связанная с плоскостью V texture YUV, если вы хотите обернуть существующую texture.

  С рендерером opengles2:

  - `SDL_PROP_TEXTURE_CREATE_OPENGLES2_TEXTURE_NUMBER`: texture GLuint, связанная с texture, если вы хотите обернуть существующую texture.
  - `SDL_PROP_TEXTURE_CREATE_OPENGLES2_TEXTURE_UV_NUMBER`: texture GLuint, связанная с плоскостью UV texture NV12, если вы хотите обернуть существующую texture.
  - `SDL_PROP_TEXTURE_CREATE_OPENGLES2_TEXTURE_U_NUMBER`: texture GLuint, связанная с плоскостью U texture YUV, если вы хотите обернуть существующую texture.
  - `SDL_PROP_TEXTURE_CREATE_OPENGLES2_TEXTURE_V_NUMBER`: texture GLuint, связанная с плоскостью V texture YUV, если вы хотите обернуть существующую texture.

  С помощью рендерера Vulkan:

  - `SDL_PROP_TEXTURE_CREATE_VULKAN_TEXTURE_NUMBER`: VkImage, связанный с texture, если вы хотите обернуть существующую texture.
  - `SDL_PROP_TEXTURE_CREATE_VULKAN_LAYOUT_NUMBER`: VkImageLayout для VkImage, по умолчанию — VK_IMAGE_LAYOUT_SHADER_READ_ONLY_OPTIMAL.

  С рендерером GPU:

  - `SDL_PROP_TEXTURE_CREATE_GPU_TEXTURE_POINTER`: SDL_GPUTexture, связанный с texture, если вы хотите обернуть существующую texture.
  - `SDL_PROP_TEXTURE_CREATE_GPU_TEXTURE_UV_NUMBER`: SDL_GPUTexture
  связанный с плоскостью UV texture NV12, если вы хотите обернуть существующую texture.
  - `SDL_PROP_TEXTURE_CREATE_GPU_TEXTURE_U_NUMBER`: SDL_GPUTexture, связанный с плоскостью U texture YUV, если вы хотите обернуть существующую texture.
  - `SDL_PROP_TEXTURE_CREATE_GPU_TEXTURE_V_NUMBER`: SDL_GPUTexture, связанный с плоскостью V texture YUV, если вы хотите обернуть существующую texture.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateProperties
  са: SDL_CreateTexture
  са: SDL_CreateTextureFromSurface
  са: SDL_DestroyTexture
  са: SDL_GetTextureSize
  са: SDL_UpdateTexture

  </details>

  **Реализация C:** [SDL_render.c:1493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-1493)

  Источник: [SDL_render.h:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-678) · [Адаптер LMX: image.lm2:46600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46600) · [SDL_render.h:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-804) · [Адаптер LMX: image.lm2:46600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46600)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a2aff21b5209ff48).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CreateTextureWithProperties](https://wiki.libsdl.org/SDL3/SDL_CreateTextureWithProperties) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\DestroyTexture`](../../docs/core_catalog/bindings/image.lm2#L48898)

  Уничтожить указанную texture.

  **Форма вызова [`SDL_DestroyTexture`](../../docs/core_catalog/bindings/image.lm2#L48898):**

  ```lm2
  image\gpu\sdl\DestroyTexture(input_texture)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При передаче NULL или иной недопустимой texture для сообщения об ошибке SDL будет установлено значение "Invalid texture".

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateTexture
  са: SDL_CreateTextureFromSurface

  </details>

  **Реализация C:** [SDL_render.c:5605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-5605)

  Источник: [SDL_render.h:2623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2623) · [Адаптер LMX: image.lm2:48893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48893) · [SDL_render.h:2638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2638) · [Адаптер LMX: image.lm2:48893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48893)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4713026c2896f336).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_DestroyTexture](https://wiki.libsdl.org/SDL3/SDL_DestroyTexture) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GPUTextureFormatTexelBlockSize`](../../docs/core_catalog/bindings/image.lm2#L10189)

  Получает размер блока текселей для texture format.

  **Результат:** размер блока текселей texture format.

  **Форма вызова [`SDL_GPUTextureFormatTexelBlockSize`](../../docs/core_catalog/bindings/image.lm2#L10189):**

  ```lm2
  image\gpu\sdl\GPUTextureFormatTexelBlockSize(input_format)
  ```

  <a id="worked-capi_01dc87e22e99ad90"></a>
  **Пример на LMX · `SDL_GPUTextureFormatTexelBlockSize`**

  Соберём входные данные для `GPUTextureFormatTexelBlockSize` в одном описании метода.

  ```lm2
  ReadGPUTextureFormatTexelBlockSize:
      image\gpu\sdl\SDL_GPUTextureFormat: format
      return: image\gpu\sdl\Uint32
      run:
          return: image\gpu\sdl\GPUTextureFormatTexelBlockSize(format)
  ```

  При вызове `run` получим значение типа `Uint32`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_UploadToGPUTexture

  </details>

  **Реализация C:** [SDL_gpu.c:799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-799)

  Источник: [SDL_gpu.h:4512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4512) · [Адаптер LMX: image.lm2:10182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10182) · [SDL_gpu.h:4522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4522) · [Адаптер LMX: image.lm2:10182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10182)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_01dc87e22e99ad90).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_GPUTextureFormatTexelBlockSize](https://wiki.libsdl.org/SDL3/SDL_GPUTextureFormatTexelBlockSize) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GPUTextureSupportsFormat`](../../docs/core_catalog/bindings/image.lm2#L45911)

  Определяет, поддерживается ли texture format для данного type и использования.

  **Результат:** поддерживается ли texture format для этого type и использования.

  **Форма вызова [`SDL_GPUTextureSupportsFormat`](../../docs/core_catalog/bindings/image.lm2#L45911):**

  ```lm2
  image\gpu\sdl\GPUTextureSupportsFormat(input_device input_format input_type input_usage)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gpu.c:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-922)

  Источник: [SDL_gpu.h:4525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4525) · [Адаптер LMX: image.lm2:45898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45898) · [SDL_gpu.h:4537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4537) · [Адаптер LMX: image.lm2:45898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45898)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a71501990d815d40).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_GPUTextureSupportsFormat](https://wiki.libsdl.org/SDL3/SDL_GPUTextureSupportsFormat) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GPUTextureSupportsSampleCount`](../../docs/core_catalog/bindings/image.lm2#L45893)

  Определяет, поддерживается ли количество выборок для texture format.

  **Результат:** поддерживается ли счетчик выборок для этого texture format.

  **Форма вызова [`SDL_GPUTextureSupportsSampleCount`](../../docs/core_catalog/bindings/image.lm2#L45893):**

  ```lm2
  image\gpu\sdl\GPUTextureSupportsSampleCount(input_device input_format input_sample_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gpu.c:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-948)

  Источник: [SDL_gpu.h:4543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4543) · [Адаптер LMX: image.lm2:45882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45882) · [SDL_gpu.h:4553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4553) · [Адаптер LMX: image.lm2:45882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45882)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_248aadf46fd133fa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_GPUTextureSupportsSampleCount](https://wiki.libsdl.org/SDL3/SDL_GPUTextureSupportsSampleCount) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GenerateMipmapsForGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L45600)

  Генерирует MIP-карты для данной texture.

  **Форма вызова [`SDL_GenerateMipmapsForGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L45600):**

  ```lm2
  image\gpu\sdl\GenerateMipmapsForGPUTexture(input_command_buffer input_texture)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эту function нельзя вызывать внутри любого прохода.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gpu.c:3086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-3086)

  Источник: [SDL_gpu.h:4056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4056) · [Адаптер LMX: image.lm2:45593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45593) · [SDL_gpu.h:4066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4066) · [Адаптер LMX: image.lm2:45593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45593)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1575e2d5a6e96417).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_GenerateMipmapsForGPUTexture](https://wiki.libsdl.org/SDL3/SDL_GenerateMipmapsForGPUTexture) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetGPUTextureFormatFromPixelFormat`](../../docs/core_catalog/bindings/image.lm2#L10373)

  Получите texture format GPU, соответствующий format пикселей SDL.

  **Результат:** соответствующий texture format GPU или SDL_GPU_TEXTUREFORMAT_INVALID, если соответствующий texture format GPU отсутствует.

  **Форма вызова [`SDL_GetGPUTextureFormatFromPixelFormat`](../../docs/core_catalog/bindings/image.lm2#L10373):**

  ```lm2
  image\gpu\sdl\GetGPUTextureFormatFromPixelFormat(input_format)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: Эта function доступна с SDL 3.4.0..

  </details>

  **Реализация C:** [SDL_gpu.c:3610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-3610)

  Источник: [SDL_gpu.h:4586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4586) · [Адаптер LMX: image.lm2:10365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10365) · [SDL_gpu.h:4596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4596) · [Адаптер LMX: image.lm2:10365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10365)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_09d6249f337e0be2).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_GetGPUTextureFormatFromPixelFormat](https://wiki.libsdl.org/SDL3/SDL_GetGPUTextureFormatFromPixelFormat) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetPixelFormatFromGPUTextureFormat`](../../docs/core_catalog/bindings/image.lm2#L10178)

  Получите format пикселей SDL, соответствующий texture format GPU.

  **Результат:** соответствующий format пикселей или SDL_PIXELFORMAT_UNKNOWN, если соответствующий format пикселей отсутствует.

  **Форма вызова [`SDL_GetPixelFormatFromGPUTextureFormat`](../../docs/core_catalog/bindings/image.lm2#L10178):**

  ```lm2
  image\gpu\sdl\GetPixelFormatFromGPUTextureFormat(input_format)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: Эта function доступна с SDL 3.4.0..

  </details>

  **Реализация C:** [SDL_gpu.c:3574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-3574)

  Источник: [SDL_gpu.h:4575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4575) · [Адаптер LMX: image.lm2:10171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10171) · [SDL_gpu.h:4584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4584) · [Адаптер LMX: image.lm2:10171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-10171)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4e43c289f2ddb18f).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_GetPixelFormatFromGPUTextureFormat](https://wiki.libsdl.org/SDL3/SDL_GetPixelFormatFromGPUTextureFormat) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetTextureSize`](../../docs/core_catalog/bindings/image.lm2#L47780)

  Получите размер texture в виде значений с плавающей запятой.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetTextureSize`](../../docs/core_catalog/bindings/image.lm2#L47780):**

  ```lm2
  image\gpu\sdl\GetTextureSize(input_texture input_w input_h)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_render.c:1922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-1922)

  Источник: [SDL_render.h:979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-979) · [Адаптер LMX: image.lm2:47767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47767) · [SDL_render.h:994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-994) · [Адаптер LMX: image.lm2:47767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47767)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e4c6156440a42007).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetTextureSize](https://wiki.libsdl.org/SDL3/SDL_GetTextureSize) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\ReleaseGPUSampler`](../../docs/core_catalog/bindings/image.lm2#L46030)

  Освобождает данный сэмплер, как только это становится безопасным.

  **Форма вызова [`SDL_ReleaseGPUSampler`](../../docs/core_catalog/bindings/image.lm2#L46030):**

  ```lm2
  image\gpu\sdl\ReleaseGPUSampler(input_device input_sampler)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вы не должны ссылаться на сэмплер после вызова этой function.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gpu.c:1552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-1552)

  Источник: [SDL_gpu.h:3067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3067) · [Адаптер LMX: image.lm2:46023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46023) · [SDL_gpu.h:3077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3077) · [Адаптер LMX: image.lm2:46023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46023)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_894a9c3a42e2e806).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_ReleaseGPUSampler](https://wiki.libsdl.org/SDL3/SDL_ReleaseGPUSampler) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\ReleaseGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L46054)

  Освобождает данную texture, как только это становится безопасным.

  **Форма вызова [`SDL_ReleaseGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L46054):**

  ```lm2
  image\gpu\sdl\ReleaseGPUTexture(input_device input_texture)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вы не должны ссылаться на texture после вызова этой function.

  Утилизация

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gpu.c:1537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-1537)

  Источник: [SDL_gpu.c:1535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-1535) · [SDL_gpu.h:3053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3053) · [Адаптер LMX: image.lm2:46047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46047)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c44d4ade1fc15cd6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_ReleaseGPUTexture](https://wiki.libsdl.org/SDL3/SDL_ReleaseGPUTexture) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindTexGenParameterEXT`](../../docs/core_catalog/bindings/image.lm2#L5515)

  **Форма вызова [`glBindTexGenParameterEXT`](../../docs/core_catalog/bindings/image.lm2#L5515):**

  ```lm2
  image\gpu\sdl\glBindTexGenParameterEXT(input_unit input_coord input_value)
  ```

  Источник: [SDL_opengl_glext.h:9313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9313) · [Адаптер LMX: image.lm2:5506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5506) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0be2b8d81640ba4b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClearPixelLocalStorageuiEXT`](../../docs/core_catalog/bindings/image.lm2#L30125)

  **Форма вызова [`glClearPixelLocalStorageuiEXT`](../../docs/core_catalog/bindings/image.lm2#L30125):**

  ```lm2
  image\gpu\sdl\glClearPixelLocalStorageuiEXT(input_offset input_n input_values)
  ```

  Источник: [SDL_opengles2_gl2ext.h:2000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-2000) · [Адаптер LMX: image.lm2:30116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30116) · [gl.xml:8644](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L8644)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_67b2f3c39170e374).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCreateSamplers`](../../docs/core_catalog/bindings/image.lm2#L30524)

  **Форма вызова [`glCreateSamplers`](../../docs/core_catalog/bindings/image.lm2#L30524):**

  ```lm2
  image\gpu\sdl\glCreateSamplers(input_n input_samplers)
  ```

  Источник: [SDL_opengl_glext.h:3108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3108) · [Адаптер LMX: image.lm2:30517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30517) · [glCreateSamplers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCreateSamplers.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_07cdab6bb5fdb56f).

  **По теме:** [DevDocs: glCreateSamplers](https://devdocs.io/opengl~4/glcreatesamplers.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCreateTextures`](../../docs/core_catalog/bindings/image.lm2#L23049)

  **Форма вызова [`glCreateTextures`](../../docs/core_catalog/bindings/image.lm2#L23049):**

  ```lm2
  image\gpu\sdl\glCreateTextures(input_target input_n input_textures)
  ```

  Источник: [SDL_opengl_glext.h:3061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3061) · [Адаптер LMX: image.lm2:23040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23040) · [glCreateTextures.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCreateTextures.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_98bf89c91abc3c3a).

  **По теме:** [DevDocs: glCreateTextures](https://devdocs.io/opengl~4/glcreatetextures.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteSamplers`](../../docs/core_catalog/bindings/image.lm2#L30728)

  **Форма вызова [`glDeleteSamplers`](../../docs/core_catalog/bindings/image.lm2#L30728):**

  ```lm2
  image\gpu\sdl\glDeleteSamplers(input_count input_samplers)
  ```

  Источник: [SDL_opengl_glext.h:1871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1871) · [Адаптер LMX: image.lm2:30721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30721) · [glDeleteSamplers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteSamplers.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6d81cb6cf729cb57).

  **По теме:** [DevDocs: glDeleteSamplers](https://devdocs.io/opengl~4/gldeletesamplers.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteTextures`](../../docs/core_catalog/bindings/image.lm2#L30984)

  **Форма вызова [`glDeleteTextures`](../../docs/core_catalog/bindings/image.lm2#L30984):**

  ```lm2
  image\gpu\sdl\glDeleteTextures(input_n input_textures)
  ```

  Источник: [SDL_opengl.h:1348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1348) · [Адаптер LMX: image.lm2:30977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30977) · [glDeleteTextures.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteTextures.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fefc43f93a8f3915).

  **По теме:** [DevDocs: glDeleteTextures](https://devdocs.io/opengl~4/gldeletetextures.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteTexturesEXT`](../../docs/core_catalog/bindings/image.lm2#L30973)

  **Форма вызова [`glDeleteTexturesEXT`](../../docs/core_catalog/bindings/image.lm2#L30973):**

  ```lm2
  image\gpu\sdl\glDeleteTexturesEXT(input_n input_textures)
  ```

  Источник: [SDL_opengl_glext.h:8862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8862) · [Адаптер LMX: image.lm2:30966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30966) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6105a148717ae962).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawVkImageNV`](../../docs/core_catalog/bindings/image.lm2#L31409)

  **Форма вызова [`glDrawVkImageNV`](../../docs/core_catalog/bindings/image.lm2#L31409):**

  ```lm2
  image\gpu\sdl\glDrawVkImageNV(input_vkImage input_sampler input_x0 input_y0 input_x1 input_y1 input_z input_s0 input_t0 input_s1 input_t1)
  ```

  Источник: [SDL_opengl_glext.h:10181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10181) · [Адаптер LMX: image.lm2:31384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31384) · [gl.xml:29696](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29696)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0fb31627569a842d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEGLImageTargetTexStorageEXT`](../../docs/core_catalog/bindings/image.lm2#L13383)

  **Форма вызова [`glEGLImageTargetTexStorageEXT`](../../docs/core_catalog/bindings/image.lm2#L13383):**

  ```lm2
  image\gpu\sdl\glEGLImageTargetTexStorageEXT(input_target input_image input_attrib_list)
  ```

  Источник: [SDL_opengl_glext.h:6781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6781) · [Адаптер LMX: image.lm2:13374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13374) · [gl.xml:11712](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11712)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7435980c456266c3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEGLImageTargetTextureStorageEXT`](../../docs/core_catalog/bindings/image.lm2#L31888)

  **Форма вызова [`glEGLImageTargetTextureStorageEXT`](../../docs/core_catalog/bindings/image.lm2#L31888):**

  ```lm2
  image\gpu\sdl\glEGLImageTargetTextureStorageEXT(input_texture input_image input_attrib_list)
  ```

  Источник: [SDL_opengl_glext.h:6782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6782) · [Адаптер LMX: image.lm2:31879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31879) · [gl.xml:11723](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11723)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c5e962da3be223c1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenSamplers`](../../docs/core_catalog/bindings/image.lm2#L30257)

  **Форма вызова [`glGenSamplers`](../../docs/core_catalog/bindings/image.lm2#L30257):**

  ```lm2
  image\gpu\sdl\glGenSamplers(input_count input_samplers)
  ```

  Источник: [SDL_opengl_glext.h:1870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1870) · [Адаптер LMX: image.lm2:30250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30250) · [glGenSamplers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenSamplers.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_71be12a55a61694d).

  **По теме:** [DevDocs: glGenSamplers](https://devdocs.io/opengl~4/glgensamplers.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenTextures`](../../docs/core_catalog/bindings/image.lm2#L30575)

  1.1 function

  **Форма вызова [`glGenTextures`](../../docs/core_catalog/bindings/image.lm2#L30575):**

  ```lm2
  image\gpu\sdl\glGenTextures(input_n input_textures)
  ```

  Источник: [SDL_opengl.h:1344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1344) · [Адаптер LMX: image.lm2:30567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30567) · [SDL_opengl.h:1346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1346) · [Адаптер LMX: image.lm2:30567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30567)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_71256dd0536e17be).

  **По теме:** [DevDocs: glGenTextures](https://devdocs.io/opengl~4/glgentextures.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenTexturesEXT`](../../docs/core_catalog/bindings/image.lm2#L30563)

  **Форма вызова [`glGenTexturesEXT`](../../docs/core_catalog/bindings/image.lm2#L30563):**

  ```lm2
  image\gpu\sdl\glGenTexturesEXT(input_n input_textures)
  ```

  Источник: [SDL_opengl_glext.h:8863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8863) · [Адаптер LMX: image.lm2:30556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30556) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7506c53cad75054a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenerateMipmap`](../../docs/core_catalog/bindings/image.lm2#L5392)

  **Форма вызова [`glGenerateMipmap`](../../docs/core_catalog/bindings/image.lm2#L5392):**

  ```lm2
  image\gpu\sdl\glGenerateMipmap(input_target)
  ```

  Источник: [SDL_opengl_glext.h:1576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1576) · [Адаптер LMX: image.lm2:5363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5363) · [glGenerateMipmap.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenerateMipmap.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_afc4ce44b5c17e05).

  **По теме:** [DevDocs: glGenerateMipmap](https://devdocs.io/opengl~4/glgeneratemipmap.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenerateMipmapEXT`](../../docs/core_catalog/bindings/image.lm2#L5399)

  **Форма вызова [`glGenerateMipmapEXT`](../../docs/core_catalog/bindings/image.lm2#L5399):**

  ```lm2
  image\gpu\sdl\glGenerateMipmapEXT(input_target)
  ```

  Источник: [SDL_opengl_glext.h:7792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7792) · [Адаптер LMX: image.lm2:5363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5363) · [glGenerateMipmap.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenerateMipmap.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_254c25d22e1a671c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenerateMultiTexMipmapEXT`](../../docs/core_catalog/bindings/image.lm2#L5492)

  **Форма вызова [`glGenerateMultiTexMipmapEXT`](../../docs/core_catalog/bindings/image.lm2#L5492):**

  ```lm2
  image\gpu\sdl\glGenerateMultiTexMipmapEXT(input_texunit input_target)
  ```

  Источник: [SDL_opengl_glext.h:7541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7541) · [Адаптер LMX: image.lm2:5485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5485) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_62bc04440816d153).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenerateTextureMipmap`](../../docs/core_catalog/bindings/image.lm2#L9429)

  **Форма вызова [`glGenerateTextureMipmap`](../../docs/core_catalog/bindings/image.lm2#L9429):**

  ```lm2
  image\gpu\sdl\glGenerateTextureMipmap(input_texture)
  ```

  Источник: [SDL_opengl_glext.h:3084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3084) · [Адаптер LMX: image.lm2:9419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9419) · [glGenerateMipmap.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenerateMipmap.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1df3c1fa8dd104e3).

  **По теме:** [DevDocs: glGenerateTextureMipmap](https://devdocs.io/opengl~4/glgeneratemipmap.xhtml#glGenerateTextureMipmap) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenerateTextureMipmapEXT`](../../docs/core_catalog/bindings/image.lm2#L32182)

  **Форма вызова [`glGenerateTextureMipmapEXT`](../../docs/core_catalog/bindings/image.lm2#L32182):**

  ```lm2
  image\gpu\sdl\glGenerateTextureMipmapEXT(input_texture input_target)
  ```

  Источник: [SDL_opengl_glext.h:7540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7540) · [Адаптер LMX: image.lm2:32175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32175) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fe0c3580b50b3b01).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMultiTexGendvEXT`](../../docs/core_catalog/bindings/image.lm2#L14088)

  **Форма вызова [`glGetMultiTexGendvEXT`](../../docs/core_catalog/bindings/image.lm2#L14088):**

  ```lm2
  image\gpu\sdl\glGetMultiTexGendvEXT(input_texunit input_coord input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7406) · [Адаптер LMX: image.lm2:14077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14077) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4aa965bb5679018c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMultiTexGenfvEXT`](../../docs/core_catalog/bindings/image.lm2#L14119)

  **Форма вызова [`glGetMultiTexGenfvEXT`](../../docs/core_catalog/bindings/image.lm2#L14119):**

  ```lm2
  image\gpu\sdl\glGetMultiTexGenfvEXT(input_texunit input_coord input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7407) · [Адаптер LMX: image.lm2:14108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14108) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e89ca5431150506e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMultiTexGenivEXT`](../../docs/core_catalog/bindings/image.lm2#L14198)

  **Форма вызова [`glGetMultiTexGenivEXT`](../../docs/core_catalog/bindings/image.lm2#L14198):**

  ```lm2
  image\gpu\sdl\glGetMultiTexGenivEXT(input_texunit input_coord input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7408) · [Адаптер LMX: image.lm2:14187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14187) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9e912576c7aa01d9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetPathTexGenfvNV`](../../docs/core_catalog/bindings/image.lm2#L17216)

  **Форма вызова [`glGetPathTexGenfvNV`](../../docs/core_catalog/bindings/image.lm2#L17216):**

  ```lm2
  image\gpu\sdl\glGetPathTexGenfvNV(input_texCoordSet input_pname input_value)
  ```

  Источник: [SDL_opengl_glext.h:11109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11109) · [Адаптер LMX: image.lm2:17207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17207) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_40b0c33d9d66ffcf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetPathTexGenivNV`](../../docs/core_catalog/bindings/image.lm2#L17641)

  **Форма вызова [`glGetPathTexGenivNV`](../../docs/core_catalog/bindings/image.lm2#L17641):**

  ```lm2
  image\gpu\sdl\glGetPathTexGenivNV(input_texCoordSet input_pname input_value)
  ```

  Источник: [SDL_opengl_glext.h:11108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11108) · [Адаптер LMX: image.lm2:17632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17632) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f051677cdda246e7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetPixelTexGenParameterfvSGIS`](../../docs/core_catalog/bindings/image.lm2#L26060)

  **Форма вызова [`glGetPixelTexGenParameterfvSGIS`](../../docs/core_catalog/bindings/image.lm2#L26060):**

  ```lm2
  image\gpu\sdl\glGetPixelTexGenParameterfvSGIS(input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12442) · [Адаптер LMX: image.lm2:26047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26047)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_35d20f6557d55b92).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetPixelTexGenParameterivSGIS`](../../docs/core_catalog/bindings/image.lm2#L26112)

  **Форма вызова [`glGetPixelTexGenParameterivSGIS`](../../docs/core_catalog/bindings/image.lm2#L26112):**

  ```lm2
  image\gpu\sdl\glGetPixelTexGenParameterivSGIS(input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12441) · [Адаптер LMX: image.lm2:26105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26105)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ce1f2b14eaf4785e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTexGendv`](../../docs/core_catalog/bindings/image.lm2#L16827)

  **Форма вызова [`glGetTexGendv`](../../docs/core_catalog/bindings/image.lm2#L16827):**

  ```lm2
  image\gpu\sdl\glGetTexGendv(input_coord input_pname input_params)
  ```

  Источник: [SDL_opengl.h:1293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1293) · [Адаптер LMX: image.lm2:16817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16817) · [glGetTexGen.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetTexGen.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9b42acc54db967f2).

  **По теме:** [DevDocs: glGetTexGendv](https://devdocs.io/opengl~2.1/glgettexgen.xml#glGetTexGendv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTexGenfv`](../../docs/core_catalog/bindings/image.lm2#L16960)

  **Форма вызова [`glGetTexGenfv`](../../docs/core_catalog/bindings/image.lm2#L16960):**

  ```lm2
  image\gpu\sdl\glGetTexGenfv(input_coord input_pname input_params)
  ```

  Источник: [SDL_opengl.h:1294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1294) · [Адаптер LMX: image.lm2:16950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16950) · [glGetTexGen.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetTexGen.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2086f44c05f5e607).

  **По теме:** [DevDocs: glGetTexGenfv](https://devdocs.io/opengl~2.1/glgettexgen.xml#glGetTexGenfv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTexGeniv`](../../docs/core_catalog/bindings/image.lm2#L17270)

  **Форма вызова [`glGetTexGeniv`](../../docs/core_catalog/bindings/image.lm2#L17270):**

  ```lm2
  image\gpu\sdl\glGetTexGeniv(input_coord input_pname input_params)
  ```

  Источник: [SDL_opengl.h:1295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1295) · [Адаптер LMX: image.lm2:17260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17260) · [glGetTexGen.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetTexGen.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1f946666538de0df).

  **По теме:** [DevDocs: glGetTexGeniv](https://devdocs.io/opengl~2.1/glgettexgen.xml#glGetTexGeniv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTexGenxvOES`](../../docs/core_catalog/bindings/image.lm2#L16859)

  **Форма вызова [`glGetTexGenxvOES`](../../docs/core_catalog/bindings/image.lm2#L16859):**

  ```lm2
  image\gpu\sdl\glGetTexGenxvOES(input_coord input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:5580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5580) · [Адаптер LMX: image.lm2:16850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16850) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6121fc50f25cd006).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-textures-pixels"></a>
### Передача и чтение пикселей

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `renderer` | Устройство, renderer, окно или дисплей, которому принадлежит ресурс. Передавайте ресурс вместе с создавшим его устройством. |
| `texture`, `textures`, `texunit`, `unit`, `first`, `sampler`, `img`, `target` | Текстура, sampler или их массив; unit/texunit выбирает текстурный слот, first — первый слот при подключении нескольких объектов. |
| `x`, `y`, `xoffset`, `yoffset`, `zoffset`, `dstX`, `dstY`, `dstZ`, `srcX`, `srcY`, `srcZ`, `srxY`, `width`, `height`, `depth`, `srcWidth`, `srcHeight`, `srcDepth`, `w`, `h` | Начало и размеры области в пикселях или текселях. src/dst относятся к исходному и целевому изображению; для 3D задаётся также глубина. |
| `format`, `internalformat`, `type` | Формат хранения и тип передаваемых компонентов. internalformat определяет хранение на GPU; format/type — представление данных при передаче. |
| `pixels`, `data`, `texels`, `image` | Пиксельная память: вход для Upload/Image/SubImage, выход для Get/Read. При подключённом pixel-buffer объекте адрес может задавать смещение в этом буфере. |
| `bufSize`, `imageSize`, `border` | Ёмкость readback-буфера в байтах, размер сжатого изображения, четвёртая размерность/смещение и border соответствующей операции. |
| `level`, `dstLevel`, `srcLevel`, `sourceBaseLevel`, `sourceLevelCount`, `lod`, `layer`, `layered`, `face` | Mip-уровень, слой или грань кубической текстуры; sourceBaseLevel/sourceLevelCount задают диапазон уровней. |
| `copy_pass`, `command_buffer`, `source`, `destination`, `sourceTexture`, `destinationTexture`, `srcName`, `dstName`, `srcTarget`, `dstTarget`, `sourceGpu`, `destinationGpuMask` | Проход копирования и исходное/целевое изображение либо описания областей; для нескольких GPU отдельно выбираются источник и маска назначения. |
| `cycle` | Разрешение SDL сменить занятое хранилище назначения при записи. |
| `filter`, `scaleMode`, `scale_mode` | Число и расположение отсчётов multisampling либо фильтр масштабирования при копировании. |
| `pname`, `param`, `params`, `info`, `index`, `count`, `numTextures`, `maxTextures`, `handle` | Селектор и значение свойства, индекс записи, количество объектов и ёмкость массива; handle — bindless-идентификатор. |
| `r`, `g`, `b`, `alpha`, `blendMode`, `u_mode`, `v_mode`, `weights`, `points`, `d`, `bits`, `access` | Цветовая модуляция, смешивание и адресация текстуры либо параметры фильтра/доступа выбранного метода. |

- [`image\gpu\BlitGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L45643)

  Переносится из исходной области texture в целевую область texture.

  **Форма вызова [`SDL_BlitGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L45643):**

  ```lm2
  image\gpu\sdl\BlitGPUTexture(input_command_buffer input_info)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эту function нельзя вызывать внутри любого прохода.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gpu.c:3128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-3128)

  Источник: [SDL_gpu.h:4070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4070) · [Адаптер LMX: image.lm2:45636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45636) · [SDL_gpu.h:4080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4080) · [Адаптер LMX: image.lm2:45636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45636)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b54b4462628a1d9d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_BlitGPUTexture](https://wiki.libsdl.org/SDL3/SDL_BlitGPUTexture) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\CopyGPUTextureToTexture`](../../docs/core_catalog/bindings/image.lm2#L45830)

  Выполняет копирование texture в texture.

  **Форма вызова [`SDL_CopyGPUTextureToTexture`](../../docs/core_catalog/bindings/image.lm2#L45830):**

  ```lm2
  image\gpu\sdl\CopyGPUTextureToTexture(input_copy_pass input_source input_destination input_w input_h input_d input_cycle)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта копия находится на временной шкале GPU. Вы можете предположить, что копирование завершилось в последующих командах.

  Эта function не поддерживает копирование между texture глубины и цвета.
  Для этого скопируйте texture в buffer, а затем в texture назначения.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gpu.c:2903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-2903)

  Источник: [SDL_gpu.h:3959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3959) · [Адаптер LMX: image.lm2:45812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45812) · [SDL_gpu.h:3980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3980) · [Адаптер LMX: image.lm2:45812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45812)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7042fc52024bb75d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_CopyGPUTextureToTexture](https://wiki.libsdl.org/SDL3/SDL_CopyGPUTextureToTexture) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\DownloadFromGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L45845)

  Копирует данные из texture в buffer передачи на временной шкале GPU.

  **Форма вызова [`SDL_DownloadFromGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L45845):**

  ```lm2
  image\gpu\sdl\DownloadFromGPUTexture(input_copy_pass input_source input_destination)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Копирование этих данных не гарантируется до тех пор, пока не будет получен сигнал об ограничении command buffer.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gpu.c:2994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-2994)

  Источник: [SDL_gpu.h:4011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4011) · [Адаптер LMX: image.lm2:45835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45835) · [SDL_gpu.h:4024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4024) · [Адаптер LMX: image.lm2:45835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45835)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_81af38891150bbb7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_DownloadFromGPUTexture](https://wiki.libsdl.org/SDL3/SDL_DownloadFromGPUTexture) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetDefaultTextureScaleMode`](../../docs/core_catalog/bindings/image.lm2#L46958)

  Получить режим масштабирования texture по умолчанию для данного средства визуализации.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetDefaultTextureScaleMode`](../../docs/core_catalog/bindings/image.lm2#L46958):**

  ```lm2
  image\gpu\sdl\GetDefaultTextureScaleMode(input_renderer input_scale_mode)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  с: Эта function доступна с SDL 3.4.0.

  sa: SDL_SetDefaultTextureScaleMode

  </details>

  **Реализация C:** [SDL_render.c:6074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-6074)

  Источник: [SDL_render.h:2904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2904) · [Адаптер LMX: image.lm2:46948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46948) · [SDL_render.h:2920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2920) · [Адаптер LMX: image.lm2:46948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46948)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_652ce6d64235ab13).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetDefaultTextureScaleMode](https://wiki.libsdl.org/SDL3/SDL_GetDefaultTextureScaleMode) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetRenderTextureAddressMode`](../../docs/core_catalog/bindings/image.lm2#L47005)

  Получите режим адресации texture, используемый в SDL_RenderGeometry().

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetRenderTextureAddressMode`](../../docs/core_catalog/bindings/image.lm2#L47005):**

  ```lm2
  image\gpu\sdl\GetRenderTextureAddressMode(input_renderer input_u_mode input_v_mode)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  с: Эта function доступна с SDL 3.4.0.

  sa: SDL_SetRenderTextureAddressMode

  </details>

  **Реализация C:** [SDL_render.c:5391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-5391)

  Источник: [SDL_render.h:2526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2526) · [Адаптер LMX: image.lm2:46992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46992) · [SDL_render.h:2545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2545) · [Адаптер LMX: image.lm2:46992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46992)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7c5d9e188dfb5b65).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetRenderTextureAddressMode](https://wiki.libsdl.org/SDL3/SDL_GetRenderTextureAddressMode) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetTextureAlphaMod`](../../docs/core_catalog/bindings/image.lm2#L47622)

  Получите дополнительное значение альфа, умноженное на операции копирования рендеринга.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetTextureAlphaMod`](../../docs/core_catalog/bindings/image.lm2#L47622):**

  ```lm2
  image\gpu\sdl\GetTextureAlphaMod(input_texture input_alpha)
  ```

  <a id="worked-capi_98c0bf7c4533597b"></a>
  **Пример на LMX · `SDL_GetTextureAlphaMod`**

  Сохраним ответ `GetTextureAlphaMod` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := image\gpu\sdl\GetTextureAlphaMod(texture alpha)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetTextureAlphaModFloat
  са: SDL_GetTextureColorMod
  са: SDL_SetTextureAlphaMod

  </details>

  **Реализация C:** [SDL_render.c:2120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-2120)

  Источник: [SDL_render.h:1185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1185) · [Адаптер LMX: image.lm2:47613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47613) · [SDL_render.h:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1201) · [Адаптер LMX: image.lm2:47613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47613)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_98c0bf7c4533597b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetTextureAlphaMod](https://wiki.libsdl.org/SDL3/SDL_GetTextureAlphaMod) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetTextureAlphaModFloat`](../../docs/core_catalog/bindings/image.lm2#L47762)

  Получите дополнительное значение альфа, умноженное на операции копирования рендеринга.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetTextureAlphaModFloat`](../../docs/core_catalog/bindings/image.lm2#L47762):**

  ```lm2
  image\gpu\sdl\GetTextureAlphaModFloat(input_texture input_alpha)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetTextureAlphaMod
  са: SDL_GetTextureColorModFloat
  са: SDL_SetTextureAlphaModFloat

  </details>

  **Реализация C:** [SDL_render.c:2137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-2137)

  Источник: [SDL_render.h:1203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1203) · [Адаптер LMX: image.lm2:47753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47753) · [SDL_render.h:1219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1219) · [Адаптер LMX: image.lm2:47753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47753)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_812f48d69ec9958a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetTextureAlphaModFloat](https://wiki.libsdl.org/SDL3/SDL_GetTextureAlphaModFloat) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetTextureBlendMode`](../../docs/core_catalog/bindings/image.lm2#L47580)

  Получите режим наложения, используемый для операций копирования texture.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetTextureBlendMode`](../../docs/core_catalog/bindings/image.lm2#L47580):**

  ```lm2
  image\gpu\sdl\GetTextureBlendMode(input_texture input_blendMode)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetTextureBlendMode

  </details>

  **Реализация C:** [SDL_render.c:2172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-2172)

  Источник: [SDL_render.h:1243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1243) · [Адаптер LMX: image.lm2:47571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47571) · [SDL_render.h:1257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1257) · [Адаптер LMX: image.lm2:47571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47571)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_80cce0bf8fd2aaad).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetTextureBlendMode](https://wiki.libsdl.org/SDL3/SDL_GetTextureBlendMode) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetTextureColorMod`](../../docs/core_catalog/bindings/image.lm2#L47640)

  Получите дополнительное значение цвета, умноженное на операции рендеринга копирования.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetTextureColorMod`](../../docs/core_catalog/bindings/image.lm2#L47640):**

  ```lm2
  image\gpu\sdl\GetTextureColorMod(input_texture input_r input_g input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetTextureAlphaMod
  са: SDL_GetTextureColorModFloat
  са: SDL_SetTextureColorMod

  </details>

  **Реализация C:** [SDL_render.c:2043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-2043)

  Источник: [SDL_render.h:1093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1093) · [Адаптер LMX: image.lm2:47627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47627) · [SDL_render.h:1111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1111) · [Адаптер LMX: image.lm2:47627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47627)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3f4aae4003108740).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetTextureColorMod](https://wiki.libsdl.org/SDL3/SDL_GetTextureColorMod) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetTextureColorModFloat`](../../docs/core_catalog/bindings/image.lm2#L47798)

  Получите дополнительное значение цвета, умноженное на операции рендеринга копирования.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetTextureColorModFloat`](../../docs/core_catalog/bindings/image.lm2#L47798):**

  ```lm2
  image\gpu\sdl\GetTextureColorModFloat(input_texture input_r input_g input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetTextureAlphaModFloat
  са: SDL_GetTextureColorMod
  са: SDL_SetTextureColorModFloat

  </details>

  **Реализация C:** [SDL_render.c:2072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-2072)

  Источник: [SDL_render.h:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1113) · [Адаптер LMX: image.lm2:47785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47785) · [SDL_render.h:1131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1131) · [Адаптер LMX: image.lm2:47785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47785)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e40ea4faa37a08ed).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetTextureColorModFloat](https://wiki.libsdl.org/SDL3/SDL_GetTextureColorModFloat) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetTexturePalette`](../../docs/core_catalog/bindings/image.lm2#L48877)

  Получите палитру, используемую texture.

  **Результат:** pointer на палитру, используемую texture, или NULL, если палитра не используется.

  **Форма вызова [`SDL_GetTexturePalette`](../../docs/core_catalog/bindings/image.lm2#L48877):**

  ```lm2
  image\gpu\sdl\GetTexturePalette(input_texture)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  с: Эта function доступна с SDL 3.4.0.

  sa: SDL_SetTexturePalette

  </details>

  **Реализация C:** [SDL_render.c:2014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-2014)

  Источник: [SDL_render.h:1018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1018) · [Адаптер LMX: image.lm2:48870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48870) · [SDL_render.h:1031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1031) · [Адаптер LMX: image.lm2:48870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48870)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a439a9148fc6b385).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetTexturePalette](https://wiki.libsdl.org/SDL3/SDL_GetTexturePalette) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetTextureProperties`](../../docs/core_catalog/bindings/image.lm2#L48866)

  Получите свойства, связанные с texture.

  **Результат:** допустимое свойство ID в случае успеха или 0 в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_GetTextureProperties`](../../docs/core_catalog/bindings/image.lm2#L48866):**

  ```lm2
  image\gpu\sdl\GetTextureProperties(input_texture)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Следующие свойства, доступные read-only, предоставляются значением SDL:

  - `SDL_PROP_TEXTURE_COLORSPACE_NUMBER`: an SDL_Colorspace, описывающим цветовое пространство texture.
  - `SDL_PROP_TEXTURE_FORMAT_NUMBER`: одно из перечисляемых значений в SDL_PixelFormat.
  - `SDL_PROP_TEXTURE_ACCESS_NUMBER`: она перечисляемых значений в SDL_TextureAccess.
  - `SDL_PROP_TEXTURE_WIDTH_NUMBER`:  — ширина texture в пикселях.
  - `SDL_PROP_TEXTURE_HEIGHT_NUMBER`: высота texture в пикселях.
  - `SDL_PROP_TEXTURE_SDR_WHITE_POINT_FLOAT`: для HDR10 и texture с плавающей запятой это определяет значение диффузного белого 100%, причем более высокие значения отображаются в запасе расширенного динамического диапазона. По умолчанию это 100 для texture HDR10 и 1.0 для других texture.
  - `SDL_PROP_TEXTURE_HDR_HEADROOM_FLOAT`: для HDR10 и texture с плавающей запятой определяет максимальный динамический диапазон, используемый содержимым, с точки зрения точки белого SDR. Если это определено, любые значения вне диапазона, поддерживаемого дисплеем, будут масштабироваться до доступного запаса HDR, в противном случае они обрезаются. По умолчанию это 1.0 для texture SDR, 4.0 для texture HDR10 и не используется по умолчанию для texture с плавающей запятой.

  С рендерером direct3d11:

  - `SDL_PROP_TEXTURE_D3D11_TEXTURE_POINTER`: ID3D11Texture2D, связанный с texture.
  - `SDL_PROP_TEXTURE_D3D11_TEXTURE_U_POINTER`: ID3D11Texture2D, связанный с плоскостью U texture YUV.
  - `SDL_PROP_TEXTURE_D3D11_TEXTURE_V_POINTER`: ID3D11Texture2D, связанный с плоскостью V texture YUV.

  С рендерером direct3d12:

  - `SDL_PROP_TEXTURE_D3D12_TEXTURE_POINTER`: ID3D12Resource, связанный с texture.
  - `SDL_PROP_TEXTURE_D3D12_TEXTURE_U_POINTER`: ID3D12Resource, связанный с плоскостью U texture YUV.
  - `SDL_PROP_TEXTURE_D3D12_TEXTURE_V_POINTER`: ID3D12Resource, связанный с плоскостью V texture YUV.

  С помощью рендерера Vulkan:

  - `SDL_PROP_TEXTURE_VULKAN_TEXTURE_NUMBER`: VkImage, связанный с texture.

  С рендерером opengl:

  - `SDL_PROP_TEXTURE_OPENGL_TEXTURE_NUMBER`: texture GLuint, связанная с texture.
  - `SDL_PROP_TEXTURE_OPENGL_TEXTURE_UV_NUMBER`: texture GLuint, связанная с плоскостью UV texture NV12.
  - `SDL_PROP_TEXTURE_OPENGL_TEXTURE_U_NUMBER`: связанная texture GLuint.
  с плоскостью U texture YUV
  - `SDL_PROP_TEXTURE_OPENGL_TEXTURE_V_NUMBER`: texture GLuint, связанная с плоскостью V texture YUV.
  - `SDL_PROP_TEXTURE_OPENGL_TEXTURE_TARGET_NUMBER`: GLenum для целевой texture (`GL_TEXTURE_2D`, `GL_TEXTURE_RECTANGLE_ARB`, etc)
  - `SDL_PROP_TEXTURE_OPENGL_TEX_W_FLOAT`: ширина координат texture (0.0 - 1.0)
  - `SDL_PROP_TEXTURE_OPENGL_TEX_H_FLOAT`:  высота координат texture (0.0 - 1.0)

  ) с рендерером opengles2:

  - `SDL_PROP_TEXTURE_OPENGLES2_TEXTURE_NUMBER`: texture GLuint, связанная с texture.
  - `SDL_PROP_TEXTURE_OPENGLES2_TEXTURE_UV_NUMBER`: texture GLuint, связанная с плоскостью UV texture NV12.
  - `SDL_PROP_TEXTURE_OPENGLES2_TEXTURE_U_NUMBER`: texture GLuint, связанная с плоскостью U texture YUV.
  - `SDL_PROP_TEXTURE_OPENGLES2_TEXTURE_V_NUMBER`: texture GLuint, связанная с плоскостью V texture YUV.
  - `SDL_PROP_TEXTURE_OPENGLES2_TEXTURE_TARGET_NUMBER`: GLenum для целевой texture (`GL_TEXTURE_2D`, `GL_TEXTURE_EXTERNAL_OES`, etc)

  С рендерером графического процессора:

  - `SDL_PROP_TEXTURE_GPU_TEXTURE_POINTER`: SDL_GPUTexture, связанный с texture.
  - `SDL_PROP_TEXTURE_GPU_TEXTURE_UV_POINTER`: SDL_GPUTexture, связанный с плоскостью UV texture NV12.
  - `SDL_PROP_TEXTURE_GPU_TEXTURE_U_POINTER`: SDL_GPUTexture, связанный с плоскостью U texture YUV.
  - `SDL_PROP_TEXTURE_GPU_TEXTURE_V_POINTER`: SDL_GPUTexture, связанный с плоскостью V texture YUV.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_render.c:1912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-1912)

  Источник: [SDL_render.h:836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-836) · [Адаптер LMX: image.lm2:48859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48859) · [SDL_render.h:933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-933) · [Адаптер LMX: image.lm2:48859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48859)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ecdd5b4ae56f88b8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetTextureProperties](https://wiki.libsdl.org/SDL3/SDL_GetTextureProperties) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetTextureScaleMode`](../../docs/core_catalog/bindings/image.lm2#L47608)

  Получите режим масштабирования, используемый для операций масштабирования texture.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetTextureScaleMode`](../../docs/core_catalog/bindings/image.lm2#L47608):**

  ```lm2
  image\gpu\sdl\GetTextureScaleMode(input_texture input_scaleMode)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetTextureScaleMode

  </details>

  **Реализация C:** [SDL_render.c:2207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-2207)

  Источник: [SDL_render.h:1279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1279) · [Адаптер LMX: image.lm2:47599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47599) · [SDL_render.h:1293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1293) · [Адаптер LMX: image.lm2:47599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47599)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fc39c16d53c3edb6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetTextureScaleMode](https://wiki.libsdl.org/SDL3/SDL_GetTextureScaleMode) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\UploadToGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L45861)

  Загружает данные из buffer передачи в texture.

  **Форма вызова [`SDL_UploadToGPUTexture`](../../docs/core_catalog/bindings/image.lm2#L45861):**

  ```lm2
  image\gpu\sdl\UploadToGPUTexture(input_copy_pass input_source input_destination input_cycle)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Загрузка происходит на временной шкале GPU. Вы можете предположить, что загрузка завершилась в последующих командах.

  Вы должны выровнять данные в buffer передачи по размеру, кратному размеру текселя texture format.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gpu.c:2827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-2827)

  Источник: [SDL_gpu.h:3916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3916) · [Адаптер LMX: image.lm2:45850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45850) · [SDL_gpu.h:3933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3933) · [Адаптер LMX: image.lm2:45850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45850)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_55a61be157015760).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_UploadToGPUTexture](https://wiki.libsdl.org/SDL3/SDL_UploadToGPUTexture) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindImageTexture`](../../docs/core_catalog/bindings/image.lm2#L42944)

  **Форма вызова [`glBindImageTexture`](../../docs/core_catalog/bindings/image.lm2#L42944):**

  ```lm2
  image\gpu\sdl\glBindImageTexture(input_unit input_texture input_level input_layered input_layer input_access input_format)
  ```

  Источник: [SDL_opengl_glext.h:2453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2453) · [Адаптер LMX: image.lm2:42925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42925) · [glBindImageTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindImageTexture.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_85fe91ecfddc87e3).

  **По теме:** [DevDocs: glBindImageTexture](https://devdocs.io/opengl~4/glbindimagetexture.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindImageTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L42966)

  **Форма вызова [`glBindImageTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L42966):**

  ```lm2
  image\gpu\sdl\glBindImageTextureEXT(input_index input_texture input_level input_layered input_layer input_access input_format)
  ```

  Источник: [SDL_opengl_glext.h:8523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8523) · [Адаптер LMX: image.lm2:42949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42949) · [gl.xml:7675](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7675)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4719584af04766c2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindImageTextures`](../../docs/core_catalog/bindings/image.lm2#L41841)

  **Форма вызова [`glBindImageTextures`](../../docs/core_catalog/bindings/image.lm2#L41841):**

  ```lm2
  image\gpu\sdl\glBindImageTextures(input_first input_count input_textures)
  ```

  Источник: [SDL_opengl_glext.h:2853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2853) · [Адаптер LMX: image.lm2:41832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41832) · [glBindImageTextures.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindImageTextures.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1474f9d4903d93d0).

  **По теме:** [DevDocs: glBindImageTextures](https://devdocs.io/opengl~4/glbindimagetextures.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClearTexImage`](../../docs/core_catalog/bindings/image.lm2#L37539)

  **Форма вызова [`glClearTexImage`](../../docs/core_catalog/bindings/image.lm2#L37539):**

  ```lm2
  image\gpu\sdl\glClearTexImage(input_texture input_level input_format input_type input_data)
  ```

  Источник: [SDL_opengl_glext.h:2847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2847) · [Адаптер LMX: image.lm2:37526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37526) · [glClearTexImage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClearTexImage.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d3f2217b7ba3f7d5).

  **По теме:** [DevDocs: glClearTexImage](https://devdocs.io/opengl~4/glclearteximage.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClearTexImageEXT`](../../docs/core_catalog/bindings/image.lm2#L37556)

  **Форма вызова [`glClearTexImageEXT`](../../docs/core_catalog/bindings/image.lm2#L37556):**

  ```lm2
  image\gpu\sdl\glClearTexImageEXT(input_texture input_level input_format input_type input_data)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1169) · [Адаптер LMX: image.lm2:37543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37543) · [glClearTexImage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClearTexImage.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2ffe1e6f75e50130).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClearTexSubImage`](../../docs/core_catalog/bindings/image.lm2#L38363)

  **Форма вызова [`glClearTexSubImage`](../../docs/core_catalog/bindings/image.lm2#L38363):**

  ```lm2
  image\gpu\sdl\glClearTexSubImage(input_texture input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_format input_type input_data)
  ```

  Источник: [SDL_opengl_glext.h:2848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2848) · [Адаптер LMX: image.lm2:38338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38338) · [glClearTexSubImage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClearTexSubImage.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_43814936dc29e2c5).

  **По теме:** [DevDocs: glClearTexSubImage](https://devdocs.io/opengl~4/glcleartexsubimage.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClearTexSubImageEXT`](../../docs/core_catalog/bindings/image.lm2#L38392)

  **Форма вызова [`glClearTexSubImageEXT`](../../docs/core_catalog/bindings/image.lm2#L38392):**

  ```lm2
  image\gpu\sdl\glClearTexSubImageEXT(input_texture input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_format input_type input_data)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1170) · [Адаптер LMX: image.lm2:38367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38367) · [glClearTexSubImage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClearTexSubImage.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3429cfc1575437d2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompressedMultiTexImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L14998)

  **Форма вызова [`glCompressedMultiTexImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L14998):**

  ```lm2
  image\gpu\sdl\glCompressedMultiTexImage1DEXT(input_texunit input_target input_level input_internalformat input_width input_border input_imageSize input_bits)
  ```

  Источник: [SDL_opengl_glext.h:7448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7448) · [Адаптер LMX: image.lm2:14979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14979) · [gl.xml:9406](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9406)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_21fa645140d2e17b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompressedMultiTexImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L15024)

  **Форма вызова [`glCompressedMultiTexImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L15024):**

  ```lm2
  image\gpu\sdl\glCompressedMultiTexImage2DEXT(input_texunit input_target input_level input_internalformat input_width input_height input_border input_imageSize input_bits)
  ```

  Источник: [SDL_opengl_glext.h:7447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7447) · [Адаптер LMX: image.lm2:15003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15003) · [gl.xml:9417](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9417)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b75ecff983b9d2f8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompressedMultiTexImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L15052)

  **Форма вызова [`glCompressedMultiTexImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L15052):**

  ```lm2
  image\gpu\sdl\glCompressedMultiTexImage3DEXT(input_texunit input_target input_level input_internalformat input_width input_height input_depth input_border input_imageSize input_bits)
  ```

  Источник: [SDL_opengl_glext.h:7446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7446) · [Адаптер LMX: image.lm2:15029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15029) · [gl.xml:9429](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9429)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_59d3ff58a836314e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompressedMultiTexSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L15415)

  **Форма вызова [`glCompressedMultiTexSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L15415):**

  ```lm2
  image\gpu\sdl\glCompressedMultiTexSubImage1DEXT(input_texunit input_target input_level input_xoffset input_width input_format input_imageSize input_bits)
  ```

  Источник: [SDL_opengl_glext.h:7451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7451) · [Адаптер LMX: image.lm2:15396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15396) · [gl.xml:9442](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9442)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c4f6cc3a617a56ed).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompressedMultiTexSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L15284)

  **Форма вызова [`glCompressedMultiTexSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L15284):**

  ```lm2
  image\gpu\sdl\glCompressedMultiTexSubImage2DEXT(input_texunit input_target input_level input_xoffset input_yoffset input_width input_height input_format input_imageSize input_bits)
  ```

  Источник: [SDL_opengl_glext.h:7450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7450) · [Адаптер LMX: image.lm2:15261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15261) · [gl.xml:9453](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9453)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2423f69a70eb7c15).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompressedMultiTexSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L15196)

  **Форма вызова [`glCompressedMultiTexSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L15196):**

  ```lm2
  image\gpu\sdl\glCompressedMultiTexSubImage3DEXT(input_texunit input_target input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_format input_imageSize input_bits)
  ```

  Источник: [SDL_opengl_glext.h:7449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7449) · [Адаптер LMX: image.lm2:15169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15169) · [gl.xml:9466](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9466)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2600a762dfdee569).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompressedTexImage1D`](../../docs/core_catalog/bindings/image.lm2#L19589)

  **Форма вызова [`glCompressedTexImage1D`](../../docs/core_catalog/bindings/image.lm2#L19589):**

  ```lm2
  image\gpu\sdl\glCompressedTexImage1D(input_target input_level input_internalformat input_width input_border input_imageSize input_data)
  ```

  Источник: [SDL_opengl.h:2713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2713) · [Адаптер LMX: image.lm2:19569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19569) · [glCompressedTexImage1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCompressedTexImage1D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f4c4c5a651c0f65c).

  **По теме:** [DevDocs: glCompressedTexImage1D](https://devdocs.io/opengl~4/glcompressedteximage1d.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompressedTexImage1DARB`](../../docs/core_catalog/bindings/image.lm2#L19564)

  **Форма вызова [`glCompressedTexImage1DARB`](../../docs/core_catalog/bindings/image.lm2#L19564):**

  ```lm2
  image\gpu\sdl\glCompressedTexImage1DARB(input_target input_level input_internalformat input_width input_border input_imageSize input_data)
  ```

  Источник: [SDL_opengl_glext.h:4676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4676) · [Адаптер LMX: image.lm2:19544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19544) · [glCompressedTexImage1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCompressedTexImage1D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_96a576f90067d50a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompressedTexImage2D`](../../docs/core_catalog/bindings/image.lm2#L19651)

  **Форма вызова [`glCompressedTexImage2D`](../../docs/core_catalog/bindings/image.lm2#L19651):**

  ```lm2
  image\gpu\sdl\glCompressedTexImage2D(input_target input_level input_internalformat input_width input_height input_border input_imageSize input_data)
  ```

  Источник: [SDL_opengl.h:2715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2715) · [Адаптер LMX: image.lm2:19625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19625) · [glCompressedTexImage2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCompressedTexImage2D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ab415e112e6e50ed).

  **По теме:** [DevDocs: glCompressedTexImage2D](https://devdocs.io/opengl~4/glcompressedteximage2d.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompressedTexImage2DARB`](../../docs/core_catalog/bindings/image.lm2#L19620)

  **Форма вызова [`glCompressedTexImage2DARB`](../../docs/core_catalog/bindings/image.lm2#L19620):**

  ```lm2
  image\gpu\sdl\glCompressedTexImage2DARB(input_target input_level input_internalformat input_width input_height input_border input_imageSize input_data)
  ```

  Источник: [SDL_opengl_glext.h:4675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4675) · [Адаптер LMX: image.lm2:19594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19594) · [glCompressedTexImage2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCompressedTexImage2D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f04f405c0088a5a1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompressedTexImage3D`](../../docs/core_catalog/bindings/image.lm2#L19795)

  **Форма вызова [`glCompressedTexImage3D`](../../docs/core_catalog/bindings/image.lm2#L19795):**

  ```lm2
  image\gpu\sdl\glCompressedTexImage3D(input_target input_level input_internalformat input_width input_height input_depth input_border input_imageSize input_data)
  ```

  Источник: [SDL_opengl.h:2717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2717) · [Адаптер LMX: image.lm2:19768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19768) · [glCompressedTexImage3D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCompressedTexImage3D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_269758f93def4816).

  **По теме:** [DevDocs: glCompressedTexImage3D](https://devdocs.io/opengl~4/glcompressedteximage3d.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompressedTexImage3DARB`](../../docs/core_catalog/bindings/image.lm2#L19763)

  **Форма вызова [`glCompressedTexImage3DARB`](../../docs/core_catalog/bindings/image.lm2#L19763):**

  ```lm2
  image\gpu\sdl\glCompressedTexImage3DARB(input_target input_level input_internalformat input_width input_height input_depth input_border input_imageSize input_data)
  ```

  Источник: [SDL_opengl_glext.h:4674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4674) · [Адаптер LMX: image.lm2:19736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19736) · [glCompressedTexImage3D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCompressedTexImage3D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_aa1eab38a3e444af).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompressedTexImage3DOES`](../../docs/core_catalog/bindings/image.lm2#L19732)

  **Форма вызова [`glCompressedTexImage3DOES`](../../docs/core_catalog/bindings/image.lm2#L19732):**

  ```lm2
  image\gpu\sdl\glCompressedTexImage3DOES(input_target input_level input_internalformat input_width input_height input_depth input_border input_imageSize input_data)
  ```

  Источник: [SDL_opengles2_gl2ext.h:591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-591) · [Адаптер LMX: image.lm2:19711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19711) · [gl.xml:9559](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9559)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_44043b24cb500df9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompressedTexSubImage1D`](../../docs/core_catalog/bindings/image.lm2#L20922)

  **Форма вызова [`glCompressedTexSubImage1D`](../../docs/core_catalog/bindings/image.lm2#L20922):**

  ```lm2
  image\gpu\sdl\glCompressedTexSubImage1D(input_target input_level input_xoffset input_width input_format input_imageSize input_data)
  ```

  Источник: [SDL_opengl.h:2719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2719) · [Адаптер LMX: image.lm2:20902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20902) · [glCompressedTexSubImage1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCompressedTexSubImage1D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ecdbc9dcb63e2097).

  **По теме:** [DevDocs: glCompressedTexSubImage1D](https://devdocs.io/opengl~4/glcompressedtexsubimage1d.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompressedTexSubImage1DARB`](../../docs/core_catalog/bindings/image.lm2#L20897)

  **Форма вызова [`glCompressedTexSubImage1DARB`](../../docs/core_catalog/bindings/image.lm2#L20897):**

  ```lm2
  image\gpu\sdl\glCompressedTexSubImage1DARB(input_target input_level input_xoffset input_width input_format input_imageSize input_data)
  ```

  Источник: [SDL_opengl_glext.h:4679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4679) · [Адаптер LMX: image.lm2:20877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20877) · [glCompressedTexSubImage1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCompressedTexSubImage1D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5fd868e7caa3f177).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompressedTexSubImage2D`](../../docs/core_catalog/bindings/image.lm2#L20812)

  **Форма вызова [`glCompressedTexSubImage2D`](../../docs/core_catalog/bindings/image.lm2#L20812):**

  ```lm2
  image\gpu\sdl\glCompressedTexSubImage2D(input_target input_level input_xoffset input_yoffset input_width input_height input_format input_imageSize input_data)
  ```

  Источник: [SDL_opengl.h:2721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2721) · [Адаптер LMX: image.lm2:20786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20786) · [glCompressedTexSubImage2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCompressedTexSubImage2D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_894b4a228cb3debc).

  **По теме:** [DevDocs: glCompressedTexSubImage2D](https://devdocs.io/opengl~4/glcompressedtexsubimage2d.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompressedTexSubImage2DARB`](../../docs/core_catalog/bindings/image.lm2#L20781)

  **Форма вызова [`glCompressedTexSubImage2DARB`](../../docs/core_catalog/bindings/image.lm2#L20781):**

  ```lm2
  image\gpu\sdl\glCompressedTexSubImage2DARB(input_target input_level input_xoffset input_yoffset input_width input_height input_format input_imageSize input_data)
  ```

  Источник: [SDL_opengl_glext.h:4678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4678) · [Адаптер LMX: image.lm2:20755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20755) · [glCompressedTexSubImage2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCompressedTexSubImage2D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_941c9094b9bddcff).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompressedTexSubImage3D`](../../docs/core_catalog/bindings/image.lm2#L20586)

  **Форма вызова [`glCompressedTexSubImage3D`](../../docs/core_catalog/bindings/image.lm2#L20586):**

  ```lm2
  image\gpu\sdl\glCompressedTexSubImage3D(input_target input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_format input_imageSize input_data)
  ```

  Источник: [SDL_opengl.h:2723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2723) · [Адаптер LMX: image.lm2:20558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20558) · [glCompressedTexSubImage3D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCompressedTexSubImage3D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_60c9a0abc6316cea).

  **По теме:** [DevDocs: glCompressedTexSubImage3D](https://devdocs.io/opengl~4/glcompressedtexsubimage3d.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompressedTexSubImage3DARB`](../../docs/core_catalog/bindings/image.lm2#L20649)

  **Форма вызова [`glCompressedTexSubImage3DARB`](../../docs/core_catalog/bindings/image.lm2#L20649):**

  ```lm2
  image\gpu\sdl\glCompressedTexSubImage3DARB(input_target input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_format input_imageSize input_data)
  ```

  Источник: [SDL_opengl_glext.h:4677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4677) · [Адаптер LMX: image.lm2:20621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20621) · [glCompressedTexSubImage3D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCompressedTexSubImage3D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4326c9f127aae82e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompressedTexSubImage3DOES`](../../docs/core_catalog/bindings/image.lm2#L20678)

  **Форма вызова [`glCompressedTexSubImage3DOES`](../../docs/core_catalog/bindings/image.lm2#L20678):**

  ```lm2
  image\gpu\sdl\glCompressedTexSubImage3DOES(input_target input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_format input_imageSize input_data)
  ```

  Источник: [SDL_opengles2_gl2ext.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-592) · [Адаптер LMX: image.lm2:20653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20653) · [gl.xml:9655](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9655)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0f77b6ee534fe3af).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompressedTextureImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L33235)

  **Форма вызова [`glCompressedTextureImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L33235):**

  ```lm2
  image\gpu\sdl\glCompressedTextureImage1DEXT(input_texture input_target input_level input_internalformat input_width input_border input_imageSize input_bits)
  ```

  Источник: [SDL_opengl_glext.h:7441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7441) · [Адаптер LMX: image.lm2:33216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33216) · [gl.xml:9669](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9669)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9b2479304940fe20).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompressedTextureImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L33261)

  **Форма вызова [`glCompressedTextureImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L33261):**

  ```lm2
  image\gpu\sdl\glCompressedTextureImage2DEXT(input_texture input_target input_level input_internalformat input_width input_height input_border input_imageSize input_bits)
  ```

  Источник: [SDL_opengl_glext.h:7440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7440) · [Адаптер LMX: image.lm2:33240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33240) · [gl.xml:9680](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9680)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2837a95e5353d80d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompressedTextureImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L33289)

  **Форма вызова [`glCompressedTextureImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L33289):**

  ```lm2
  image\gpu\sdl\glCompressedTextureImage3DEXT(input_texture input_target input_level input_internalformat input_width input_height input_depth input_border input_imageSize input_bits)
  ```

  Источник: [SDL_opengl_glext.h:7439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7439) · [Адаптер LMX: image.lm2:33266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33266) · [gl.xml:9692](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9692)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_666070788b003fb9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompressedTextureSubImage1D`](../../docs/core_catalog/bindings/image.lm2#L38652)

  **Форма вызова [`glCompressedTextureSubImage1D`](../../docs/core_catalog/bindings/image.lm2#L38652):**

  ```lm2
  image\gpu\sdl\glCompressedTextureSubImage1D(input_texture input_level input_xoffset input_width input_format input_imageSize input_data)
  ```

  Источник: [SDL_opengl_glext.h:3072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3072) · [Адаптер LMX: image.lm2:38633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38633) · [glCompressedTexSubImage1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCompressedTexSubImage1D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0afd3293abe03481).

  **По теме:** [DevDocs: glCompressedTextureSubImage1D](https://devdocs.io/opengl~4/glcompressedtexsubimage1d.xhtml#glCompressedTextureSubImage1D) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompressedTextureSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L33735)

  **Форма вызова [`glCompressedTextureSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L33735):**

  ```lm2
  image\gpu\sdl\glCompressedTextureSubImage1DEXT(input_texture input_target input_level input_xoffset input_width input_format input_imageSize input_bits)
  ```

  Источник: [SDL_opengl_glext.h:7444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7444) · [Адаптер LMX: image.lm2:33716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33716) · [gl.xml:9715](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9715)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b1811d26bb35f83b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompressedTextureSubImage2D`](../../docs/core_catalog/bindings/image.lm2#L38598)

  **Форма вызова [`glCompressedTextureSubImage2D`](../../docs/core_catalog/bindings/image.lm2#L38598):**

  ```lm2
  image\gpu\sdl\glCompressedTextureSubImage2D(input_texture input_level input_xoffset input_yoffset input_width input_height input_format input_imageSize input_data)
  ```

  Источник: [SDL_opengl_glext.h:3073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3073) · [Адаптер LMX: image.lm2:38575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38575) · [glCompressedTexSubImage2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCompressedTexSubImage2D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dc27f0454ad562ef).

  **По теме:** [DevDocs: glCompressedTextureSubImage2D](https://devdocs.io/opengl~4/glcompressedtexsubimage2d.xhtml#glCompressedTextureSubImage2D) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompressedTextureSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L33687)

  **Форма вызова [`glCompressedTextureSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L33687):**

  ```lm2
  image\gpu\sdl\glCompressedTextureSubImage2DEXT(input_texture input_target input_level input_xoffset input_yoffset input_width input_height input_format input_imageSize input_bits)
  ```

  Источник: [SDL_opengl_glext.h:7443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7443) · [Адаптер LMX: image.lm2:33664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33664) · [gl.xml:9738](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9738)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d8606f3df95ee99b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompressedTextureSubImage3D`](../../docs/core_catalog/bindings/image.lm2#L38502)

  **Форма вызова [`glCompressedTextureSubImage3D`](../../docs/core_catalog/bindings/image.lm2#L38502):**

  ```lm2
  image\gpu\sdl\glCompressedTextureSubImage3D(input_texture input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_format input_imageSize input_data)
  ```

  Источник: [SDL_opengl_glext.h:3074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3074) · [Адаптер LMX: image.lm2:38475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38475) · [glCompressedTexSubImage3D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCompressedTexSubImage3D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_19ba1a3576606587).

  **По теме:** [DevDocs: glCompressedTextureSubImage3D](https://devdocs.io/opengl~4/glcompressedtexsubimage3d.xhtml#glCompressedTextureSubImage3D) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompressedTextureSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L33468)

  **Форма вызова [`glCompressedTextureSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L33468):**

  ```lm2
  image\gpu\sdl\glCompressedTextureSubImage3DEXT(input_texture input_target input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_format input_imageSize input_bits)
  ```

  Источник: [SDL_opengl_glext.h:7442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7442) · [Адаптер LMX: image.lm2:33441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33441) · [gl.xml:9765](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9765)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c25954c80f64ec6a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyImageSubData`](../../docs/core_catalog/bindings/image.lm2#L33594)

  **Форма вызова [`glCopyImageSubData`](../../docs/core_catalog/bindings/image.lm2#L33594):**

  ```lm2
  image\gpu\sdl\glCopyImageSubData(input_srcName input_srcTarget input_srcLevel input_srcX input_srcY input_srcZ input_dstName input_dstTarget input_dstLevel input_dstX input_dstY input_dstZ input_srcWidth input_srcHeight input_srcDepth)
  ```

  Источник: [SDL_opengl_glext.h:2773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2773) · [Адаптер LMX: image.lm2:33561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33561) · [gl.xml:10003](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10003)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a59c15e7b8094972).

  **По теме:** [DevDocs: glCopyImageSubData](https://devdocs.io/opengl~4/glcopyimagesubdata.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyImageSubDataEXT`](../../docs/core_catalog/bindings/image.lm2#L33538)

  **Форма вызова [`glCopyImageSubDataEXT`](../../docs/core_catalog/bindings/image.lm2#L33538):**

  ```lm2
  image\gpu\sdl\glCopyImageSubDataEXT(input_srcName input_srcTarget input_srcLevel input_srcX input_srcY input_srcZ input_dstName input_dstTarget input_dstLevel input_dstX input_dstY input_dstZ input_srcWidth input_srcHeight input_srcDepth)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1225) · [Адаптер LMX: image.lm2:33505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33505) · [gl.xml:10021](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10021)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a556290f12d52baa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyImageSubDataNV`](../../docs/core_catalog/bindings/image.lm2#L33631)

  **Форма вызова [`glCopyImageSubDataNV`](../../docs/core_catalog/bindings/image.lm2#L33631):**

  ```lm2
  image\gpu\sdl\glCopyImageSubDataNV(input_srcName input_srcTarget input_srcLevel input_srcX input_srcY input_srcZ input_dstName input_dstTarget input_dstLevel input_dstX input_dstY input_dstZ input_width input_height input_depth)
  ```

  Источник: [SDL_opengl_glext.h:10133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10133) · [Адаптер LMX: image.lm2:33598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33598) · [gl.xml:10040](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10040)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_704be78c571010c6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyImageSubDataOES`](../../docs/core_catalog/bindings/image.lm2#L33557)

  **Форма вызова [`glCopyImageSubDataOES`](../../docs/core_catalog/bindings/image.lm2#L33557):**

  ```lm2
  image\gpu\sdl\glCopyImageSubDataOES(input_srcName input_srcTarget input_srcLevel input_srcX input_srcY input_srcZ input_dstName input_dstTarget input_dstLevel input_dstX input_dstY input_dstZ input_srcWidth input_srcHeight input_srcDepth)
  ```

  Источник: [SDL_opengles2_gl2ext.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-287) · [Адаптер LMX: image.lm2:33505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33505) · [gl.xml:10059](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10059)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_23caf3cb8c9680ab).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyMultiTexImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L14948)

  **Форма вызова [`glCopyMultiTexImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L14948):**

  ```lm2
  image\gpu\sdl\glCopyMultiTexImage1DEXT(input_texunit input_target input_level input_internalformat input_x input_y input_width input_border)
  ```

  Источник: [SDL_opengl_glext.h:7417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7417) · [Адаптер LMX: image.lm2:14929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14929) · [gl.xml:10078](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10078)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_feb5959378ce68d5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyMultiTexImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L14974)

  **Форма вызова [`glCopyMultiTexImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L14974):**

  ```lm2
  image\gpu\sdl\glCopyMultiTexImage2DEXT(input_texunit input_target input_level input_internalformat input_x input_y input_width input_height input_border)
  ```

  Источник: [SDL_opengl_glext.h:7418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7418) · [Адаптер LMX: image.lm2:14953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14953) · [gl.xml:10089](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10089)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7ad5bcc49a2448c7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyMultiTexSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L15164)

  **Форма вызова [`glCopyMultiTexSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L15164):**

  ```lm2
  image\gpu\sdl\glCopyMultiTexSubImage1DEXT(input_texunit input_target input_level input_xoffset input_x input_y input_width)
  ```

  Источник: [SDL_opengl_glext.h:7419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7419) · [Адаптер LMX: image.lm2:15147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15147) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2f0c1bf9fec1105d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyMultiTexSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L15142)

  **Форма вызова [`glCopyMultiTexSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L15142):**

  ```lm2
  image\gpu\sdl\glCopyMultiTexSubImage2DEXT(input_texunit input_target input_level input_xoffset input_yoffset input_x input_y input_width input_height)
  ```

  Источник: [SDL_opengl_glext.h:7420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7420) · [Адаптер LMX: image.lm2:15121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15121) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ada8c6d069cb1053).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyMultiTexSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L15116)

  **Форма вызова [`glCopyMultiTexSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L15116):**

  ```lm2
  image\gpu\sdl\glCopyMultiTexSubImage3DEXT(input_texunit input_target input_level input_xoffset input_yoffset input_zoffset input_x input_y input_width input_height)
  ```

  Источник: [SDL_opengl_glext.h:7428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7428) · [Адаптер LMX: image.lm2:15093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15093) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dc7d91b0a011fb19).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyTexImage1D`](../../docs/core_catalog/bindings/image.lm2#L19472)

  **Форма вызова [`glCopyTexImage1D`](../../docs/core_catalog/bindings/image.lm2#L19472):**

  ```lm2
  image\gpu\sdl\glCopyTexImage1D(input_target input_level input_internalformat input_x input_y input_width input_border)
  ```

  Источник: [SDL_opengl.h:1376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1376) · [Адаптер LMX: image.lm2:19449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19449) · [glCopyTexImage1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCopyTexImage1D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a1c020da1ad1d0ad).

  **По теме:** [DevDocs: glCopyTexImage1D](https://devdocs.io/opengl~4/glcopyteximage1d.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyTexImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L19445)

  **Форма вызова [`glCopyTexImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L19445):**

  ```lm2
  image\gpu\sdl\glCopyTexImage1DEXT(input_target input_level input_internalformat input_x input_y input_width input_border)
  ```

  Источник: [SDL_opengl_glext.h:7035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7035) · [Адаптер LMX: image.lm2:19422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19422) · [glCopyTexImage1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCopyTexImage1D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b758f426711a0819).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyTexImage2D`](../../docs/core_catalog/bindings/image.lm2#L19539)

  **Форма вызова [`glCopyTexImage2D`](../../docs/core_catalog/bindings/image.lm2#L19539):**

  ```lm2
  image\gpu\sdl\glCopyTexImage2D(input_target input_level input_internalformat input_x input_y input_width input_height input_border)
  ```

  Источник: [SDL_opengl.h:1382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1382) · [Адаптер LMX: image.lm2:19510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19510) · [glCopyTexImage2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCopyTexImage2D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bf8c263b9b08140a).

  **По теме:** [DevDocs: glCopyTexImage2D](https://devdocs.io/opengl~4/glcopyteximage2d.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyTexImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L19506)

  **Форма вызова [`glCopyTexImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L19506):**

  ```lm2
  image\gpu\sdl\glCopyTexImage2DEXT(input_target input_level input_internalformat input_x input_y input_width input_height input_border)
  ```

  Источник: [SDL_opengl_glext.h:7036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7036) · [Адаптер LMX: image.lm2:19477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19477) · [glCopyTexImage2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCopyTexImage2D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ba801cca02a7d6c8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyTexSubImage1D`](../../docs/core_catalog/bindings/image.lm2#L20397)

  **Форма вызова [`glCopyTexSubImage1D`](../../docs/core_catalog/bindings/image.lm2#L20397):**

  ```lm2
  image\gpu\sdl\glCopyTexSubImage1D(input_target input_level input_xoffset input_x input_y input_width)
  ```

  Источник: [SDL_opengl.h:1389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1389) · [Адаптер LMX: image.lm2:20380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20380) · [glCopyTexSubImage1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCopyTexSubImage1D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6cc37fd6cc2e5d91).

  **По теме:** [DevDocs: glCopyTexSubImage1D](https://devdocs.io/opengl~4/glcopytexsubimage1d.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyTexSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L20376)

  **Форма вызова [`glCopyTexSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L20376):**

  ```lm2
  image\gpu\sdl\glCopyTexSubImage1DEXT(input_target input_level input_xoffset input_x input_y input_width)
  ```

  Источник: [SDL_opengl_glext.h:7037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7037) · [Адаптер LMX: image.lm2:20359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20359) · [glCopyTexSubImage1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCopyTexSubImage1D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7125bc3f673443d5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyTexSubImage2D`](../../docs/core_catalog/bindings/image.lm2#L20288)

  **Форма вызова [`glCopyTexSubImage2D`](../../docs/core_catalog/bindings/image.lm2#L20288):**

  ```lm2
  image\gpu\sdl\glCopyTexSubImage2D(input_target input_level input_xoffset input_yoffset input_x input_y input_width input_height)
  ```

  Источник: [SDL_opengl.h:1394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1394) · [Адаптер LMX: image.lm2:20263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20263) · [glCopyTexSubImage2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCopyTexSubImage2D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a3c9cb8e83f474fb).

  **По теме:** [DevDocs: glCopyTexSubImage2D](https://devdocs.io/opengl~4/glcopytexsubimage2d.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyTexSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L20259)

  **Форма вызова [`glCopyTexSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L20259):**

  ```lm2
  image\gpu\sdl\glCopyTexSubImage2DEXT(input_target input_level input_xoffset input_yoffset input_x input_y input_width input_height)
  ```

  Источник: [SDL_opengl_glext.h:7038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7038) · [Адаптер LMX: image.lm2:20234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20234) · [glCopyTexSubImage2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCopyTexSubImage2D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cb41454e119efb9c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyTexSubImage3D`](../../docs/core_catalog/bindings/image.lm2#L20204)

  **Форма вызова [`glCopyTexSubImage3D`](../../docs/core_catalog/bindings/image.lm2#L20204):**

  ```lm2
  image\gpu\sdl\glCopyTexSubImage3D(input_target input_level input_xoffset input_yoffset input_zoffset input_x input_y input_width input_height)
  ```

  Источник: [SDL_opengl.h:2251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2251) · [Адаптер LMX: image.lm2:20179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20179) · [glCopyTexSubImage3D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCopyTexSubImage3D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_64a72e6f14b1f8a6).

  **По теме:** [DevDocs: glCopyTexSubImage3D](https://devdocs.io/opengl~4/glcopytexsubimage3d.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyTexSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L20175)

  **Форма вызова [`glCopyTexSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L20175):**

  ```lm2
  image\gpu\sdl\glCopyTexSubImage3DEXT(input_target input_level input_xoffset input_yoffset input_zoffset input_x input_y input_width input_height)
  ```

  Источник: [SDL_opengl_glext.h:7039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7039) · [Адаптер LMX: image.lm2:20150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20150) · [glCopyTexSubImage3D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCopyTexSubImage3D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bd7cc8849b29bfa3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyTexSubImage3DOES`](../../docs/core_catalog/bindings/image.lm2#L20229)

  **Форма вызова [`glCopyTexSubImage3DOES`](../../docs/core_catalog/bindings/image.lm2#L20229):**

  ```lm2
  image\gpu\sdl\glCopyTexSubImage3DOES(input_target input_level input_xoffset input_yoffset input_zoffset input_x input_y input_width input_height)
  ```

  Источник: [SDL_opengles2_gl2ext.h:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-590) · [Адаптер LMX: image.lm2:20208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20208)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a5a83cb64e0bf989).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyTextureImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L33185)

  **Форма вызова [`glCopyTextureImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L33185):**

  ```lm2
  image\gpu\sdl\glCopyTextureImage1DEXT(input_texture input_target input_level input_internalformat input_x input_y input_width input_border)
  ```

  Источник: [SDL_opengl_glext.h:7380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7380) · [Адаптер LMX: image.lm2:33166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33166) · [gl.xml:10291](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10291)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_04f56b594e951239).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyTextureImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L33211)

  **Форма вызова [`glCopyTextureImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L33211):**

  ```lm2
  image\gpu\sdl\glCopyTextureImage2DEXT(input_texture input_target input_level input_internalformat input_x input_y input_width input_height input_border)
  ```

  Источник: [SDL_opengl_glext.h:7381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7381) · [Адаптер LMX: image.lm2:33190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33190) · [gl.xml:10302](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10302)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_69fe1b13c02b3655).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyTextureLevelsAPPLE`](../../docs/core_catalog/bindings/image.lm2#L43181)

  **Форма вызова [`glCopyTextureLevelsAPPLE`](../../docs/core_catalog/bindings/image.lm2#L43181):**

  ```lm2
  image\gpu\sdl\glCopyTextureLevelsAPPLE(input_destinationTexture input_sourceTexture input_sourceBaseLevel input_sourceLevelCount)
  ```

  Источник: [SDL_opengles2_gl2ext.h:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-957) · [Адаптер LMX: image.lm2:43170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43170) · [gl.xml:10314](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10314)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ae4e6e15975c7258).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyTextureSubImage1D`](../../docs/core_catalog/bindings/image.lm2#L38283)

  **Форма вызова [`glCopyTextureSubImage1D`](../../docs/core_catalog/bindings/image.lm2#L38283):**

  ```lm2
  image\gpu\sdl\glCopyTextureSubImage1D(input_texture input_level input_xoffset input_x input_y input_width)
  ```

  Источник: [SDL_opengl_glext.h:3075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3075) · [Адаптер LMX: image.lm2:38267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38267) · [glCopyTexSubImage1D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCopyTexSubImage1D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ef62f702b8b56f5b).

  **По теме:** [DevDocs: glCopyTextureSubImage1D](https://devdocs.io/opengl~4/glcopytexsubimage1d.xhtml#glCopyTextureSubImage1D) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyTextureSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L33436)

  **Форма вызова [`glCopyTextureSubImage1DEXT`](../../docs/core_catalog/bindings/image.lm2#L33436):**

  ```lm2
  image\gpu\sdl\glCopyTextureSubImage1DEXT(input_texture input_target input_level input_xoffset input_x input_y input_width)
  ```

  Источник: [SDL_opengl_glext.h:7382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7382) · [Адаптер LMX: image.lm2:33419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33419) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4a7445ae904a6f95).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyTextureSubImage2D`](../../docs/core_catalog/bindings/image.lm2#L38230)

  **Форма вызова [`glCopyTextureSubImage2D`](../../docs/core_catalog/bindings/image.lm2#L38230):**

  ```lm2
  image\gpu\sdl\glCopyTextureSubImage2D(input_texture input_level input_xoffset input_yoffset input_x input_y input_width input_height)
  ```

  Источник: [SDL_opengl_glext.h:3076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3076) · [Адаптер LMX: image.lm2:38208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38208) · [glCopyTexSubImage2D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCopyTexSubImage2D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_99bd81b6fbc1aee4).

  **По теме:** [DevDocs: glCopyTextureSubImage2D](https://devdocs.io/opengl~4/glcopytexsubimage2d.xhtml#glCopyTextureSubImage2D) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyTextureSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L33414)

  **Форма вызова [`glCopyTextureSubImage2DEXT`](../../docs/core_catalog/bindings/image.lm2#L33414):**

  ```lm2
  image\gpu\sdl\glCopyTextureSubImage2DEXT(input_texture input_target input_level input_xoffset input_yoffset input_x input_y input_width input_height)
  ```

  Источник: [SDL_opengl_glext.h:7383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7383) · [Адаптер LMX: image.lm2:33393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33393) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8cf1d46a9f254d31).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyTextureSubImage3D`](../../docs/core_catalog/bindings/image.lm2#L38203)

  **Форма вызова [`glCopyTextureSubImage3D`](../../docs/core_catalog/bindings/image.lm2#L38203):**

  ```lm2
  image\gpu\sdl\glCopyTextureSubImage3D(input_texture input_level input_xoffset input_yoffset input_zoffset input_x input_y input_width input_height)
  ```

  Источник: [SDL_opengl_glext.h:3077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3077) · [Адаптер LMX: image.lm2:38179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38179) · [glCopyTexSubImage3D.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCopyTexSubImage3D.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5749f43f4ebbd7e5).

  **По теме:** [DevDocs: glCopyTextureSubImage3D](https://devdocs.io/opengl~4/glcopytexsubimage3d.xhtml#glCopyTextureSubImage3D) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCopyTextureSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L33388)

  **Форма вызова [`glCopyTextureSubImage3DEXT`](../../docs/core_catalog/bindings/image.lm2#L33388):**

  ```lm2
  image\gpu\sdl\glCopyTextureSubImage3DEXT(input_texture input_target input_level input_xoffset input_yoffset input_zoffset input_x input_y input_width input_height)
  ```

  Источник: [SDL_opengl_glext.h:7391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7391) · [Адаптер LMX: image.lm2:33365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33365) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7c14ea1223d58a56).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEGLImageTargetTexture2DOES`](../../docs/core_catalog/bindings/image.lm2#L13369)

  **Форма вызова [`glEGLImageTargetTexture2DOES`](../../docs/core_catalog/bindings/image.lm2#L13369):**

  ```lm2
  image\gpu\sdl\glEGLImageTargetTexture2DOES(input_target input_image)
  ```

  Источник: [SDL_opengles2_gl2ext.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-243) · [Адаптер LMX: image.lm2:13356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13356) · [gl.xml:11718](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11718)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d9b8b3dd06b3b20d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glExtGetTexLevelParameterivQCOM`](../../docs/core_catalog/bindings/image.lm2#L33325)

  **Форма вызова [`glExtGetTexLevelParameterivQCOM`](../../docs/core_catalog/bindings/image.lm2#L33325):**

  ```lm2
  image\gpu\sdl\glExtGetTexLevelParameterivQCOM(input_texture input_face input_level input_pname input_params)
  ```

  Источник: [SDL_opengles2_gl2ext.h:3862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3862) · [Адаптер LMX: image.lm2:33312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33312) · [gl.xml:12075](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12075)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2f9d1761c0907179).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glExtGetTexSubImageQCOM`](../../docs/core_catalog/bindings/image.lm2#L20616)

  **Форма вызова [`glExtGetTexSubImageQCOM`](../../docs/core_catalog/bindings/image.lm2#L20616):**

  ```lm2
  image\gpu\sdl\glExtGetTexSubImageQCOM(input_target input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_format input_type input_texels)
  ```

  Источник: [SDL_opengles2_gl2ext.h:3864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3864) · [Адаптер LMX: image.lm2:20591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20591) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ec2b1633d0ba1890).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glExtGetTexturesQCOM`](../../docs/core_catalog/bindings/image.lm2#L45531)

  **Форма вызова [`glExtGetTexturesQCOM`](../../docs/core_catalog/bindings/image.lm2#L45531):**

  ```lm2
  image\gpu\sdl\glExtGetTexturesQCOM(input_textures input_maxTextures input_numTextures)
  ```

  Источник: [SDL_opengles2_gl2ext.h:3858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3858) · [Адаптер LMX: image.lm2:45522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45522) · [gl.xml:12097](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12097)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b51349d9d14b4b29).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetCompressedMultiTexImageEXT`](../../docs/core_catalog/bindings/image.lm2#L15601)

  **Форма вызова [`glGetCompressedMultiTexImageEXT`](../../docs/core_catalog/bindings/image.lm2#L15601):**

  ```lm2
  image\gpu\sdl\glGetCompressedMultiTexImageEXT(input_texunit input_target input_lod input_img)
  ```

  Источник: [SDL_opengl_glext.h:7452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7452) · [Адаптер LMX: image.lm2:15590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15590) · [gl.xml:13420](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13420)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_575db8714f13482d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetCompressedTexImage`](../../docs/core_catalog/bindings/image.lm2#L21399)

  **Форма вызова [`glGetCompressedTexImage`](../../docs/core_catalog/bindings/image.lm2#L21399):**

  ```lm2
  image\gpu\sdl\glGetCompressedTexImage(input_target input_lod input_img)
  ```

  Источник: [SDL_opengl.h:2725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2725) · [Адаптер LMX: image.lm2:21385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21385) · [glGetCompressedTexImage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetCompressedTexImage.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_89065a9af16b915b).

  **По теме:** [DevDocs: glGetCompressedTexImage](https://devdocs.io/opengl~4/glgetcompressedteximage.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetCompressedTexImageARB`](../../docs/core_catalog/bindings/image.lm2#L21349)

  **Форма вызова [`glGetCompressedTexImageARB`](../../docs/core_catalog/bindings/image.lm2#L21349):**

  ```lm2
  image\gpu\sdl\glGetCompressedTexImageARB(input_target input_level input_img)
  ```

  Источник: [SDL_opengl_glext.h:4680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4680) · [Адаптер LMX: image.lm2:21335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21335) · [glGetCompressedTexImage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetCompressedTexImage.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_896a46bc335dd529).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetCompressedTextureImage`](../../docs/core_catalog/bindings/image.lm2#L39110)

  **Форма вызова [`glGetCompressedTextureImage`](../../docs/core_catalog/bindings/image.lm2#L39110):**

  ```lm2
  image\gpu\sdl\glGetCompressedTextureImage(input_texture input_level input_bufSize input_pixels)
  ```

  Источник: [SDL_opengl_glext.h:3087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3087) · [Адаптер LMX: image.lm2:39097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39097) · [glGetCompressedTexImage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetCompressedTexImage.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_77f8dc3ed971ac6e).

  **По теме:** [DevDocs: glGetCompressedTextureImage](https://devdocs.io/opengl~4/glgetcompressedteximage.xhtml#glGetCompressedTextureImage) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetCompressedTextureImageEXT`](../../docs/core_catalog/bindings/image.lm2#L33853)

  **Форма вызова [`glGetCompressedTextureImageEXT`](../../docs/core_catalog/bindings/image.lm2#L33853):**

  ```lm2
  image\gpu\sdl\glGetCompressedTextureImageEXT(input_texture input_target input_lod input_img)
  ```

  Источник: [SDL_opengl_glext.h:7445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7445) · [Адаптер LMX: image.lm2:33842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33842) · [gl.xml:13450](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13450)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_851a74cbec4ef628).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetCompressedTextureSubImage`](../../docs/core_catalog/bindings/image.lm2#L38536)

  **Форма вызова [`glGetCompressedTextureSubImage`](../../docs/core_catalog/bindings/image.lm2#L38536):**

  ```lm2
  image\gpu\sdl\glGetCompressedTextureSubImage(input_texture input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_bufSize input_pixels)
  ```

  Источник: [SDL_opengl_glext.h:3117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3117) · [Адаптер LMX: image.lm2:38507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38507) · [glGetCompressedTextureSubImage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetCompressedTextureSubImage.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_460f408d319c72f6).

  **По теме:** [DevDocs: glGetCompressedTextureSubImage](https://devdocs.io/opengl~4/glgetcompressedtexturesubimage.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetDetailTexFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L26083)

  **Форма вызова [`glGetDetailTexFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L26083):**

  ```lm2
  image\gpu\sdl\glGetDetailTexFuncSGIS(input_target input_points)
  ```

  Источник: [SDL_opengl_glext.h:12375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12375) · [Адаптер LMX: image.lm2:26076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26076) · [gl.xml:13571](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13571)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_aa4274070022c4c7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetImageHandleARB`](../../docs/core_catalog/bindings/image.lm2#L37239)

  **Форма вызова [`glGetImageHandleARB`](../../docs/core_catalog/bindings/image.lm2#L37239):**

  ```lm2
  image\gpu\sdl\glGetImageHandleARB(input_texture input_level input_layered input_layer input_format)
  ```

  Источник: [SDL_opengl_glext.h:3234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3234) · [Адаптер LMX: image.lm2:37226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37226) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_76772b5304a4ee29).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetImageHandleNV`](../../docs/core_catalog/bindings/image.lm2#L37248)

  **Форма вызова [`glGetImageHandleNV`](../../docs/core_catalog/bindings/image.lm2#L37248):**

  ```lm2
  image\gpu\sdl\glGetImageHandleNV(input_texture input_level input_layered input_layer input_format)
  ```

  Источник: [SDL_opengl_glext.h:9902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9902) · [Адаптер LMX: image.lm2:37226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37226) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8acdd5c9f1b9c8c6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetImageTransformParameterfvHP`](../../docs/core_catalog/bindings/image.lm2#L17090)

  **Форма вызова [`glGetImageTransformParameterfvHP`](../../docs/core_catalog/bindings/image.lm2#L17090):**

  ```lm2
  image\gpu\sdl\glGetImageTransformParameterfvHP(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:9441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9441) · [Адаптер LMX: image.lm2:17048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17048)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3a421750c24ae08c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetImageTransformParameterivHP`](../../docs/core_catalog/bindings/image.lm2#L17405)

  **Форма вызова [`glGetImageTransformParameterivHP`](../../docs/core_catalog/bindings/image.lm2#L17405):**

  ```lm2
  image\gpu\sdl\glGetImageTransformParameterivHP(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:9440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9440) · [Адаптер LMX: image.lm2:17332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17332)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4e6f5336c28b006d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMultiTexEnvfvEXT`](../../docs/core_catalog/bindings/image.lm2#L14134)

  **Форма вызова [`glGetMultiTexEnvfvEXT`](../../docs/core_catalog/bindings/image.lm2#L14134):**

  ```lm2
  image\gpu\sdl\glGetMultiTexEnvfvEXT(input_texunit input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7404) · [Адаптер LMX: image.lm2:14123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14123) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1d4ac6decd0a3af6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMultiTexEnvivEXT`](../../docs/core_catalog/bindings/image.lm2#L14213)

  **Форма вызова [`glGetMultiTexEnvivEXT`](../../docs/core_catalog/bindings/image.lm2#L14213):**

  ```lm2
  image\gpu\sdl\glGetMultiTexEnvivEXT(input_texunit input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7405) · [Адаптер LMX: image.lm2:14202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14202) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c1fb7294b67a7ec8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMultiTexImageEXT`](../../docs/core_catalog/bindings/image.lm2#L14924)

  **Форма вызова [`glGetMultiTexImageEXT`](../../docs/core_catalog/bindings/image.lm2#L14924):**

  ```lm2
  image\gpu\sdl\glGetMultiTexImageEXT(input_texunit input_target input_level input_format input_type input_pixels)
  ```

  Источник: [SDL_opengl_glext.h:7421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7421) · [Адаптер LMX: image.lm2:14909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14909) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_110cb6f02ad6df9f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMultiTexLevelParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L15070)

  **Форма вызова [`glGetMultiTexLevelParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L15070):**

  ```lm2
  image\gpu\sdl\glGetMultiTexLevelParameterfvEXT(input_texunit input_target input_level input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7424) · [Адаптер LMX: image.lm2:15057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15057) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_08c6491daece8a35).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMultiTexLevelParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L15088)

  **Форма вызова [`glGetMultiTexLevelParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L15088):**

  ```lm2
  image\gpu\sdl\glGetMultiTexLevelParameterivEXT(input_texunit input_target input_level input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7425) · [Адаптер LMX: image.lm2:15075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15075) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7a501aee2a9cd973).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMultiTexParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L14221)

  **Форма вызова [`glGetMultiTexParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L14221):**

  ```lm2
  image\gpu\sdl\glGetMultiTexParameterIivEXT(input_texunit input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7497) · [Адаптер LMX: image.lm2:14202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14202) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_31f43cbb881b6e37).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMultiTexParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L14245)

  **Форма вызова [`glGetMultiTexParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L14245):**

  ```lm2
  image\gpu\sdl\glGetMultiTexParameterIuivEXT(input_texunit input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7498) · [Адаптер LMX: image.lm2:14234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14234) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_27c9e38ce718c9f2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMultiTexParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L14142)

  **Форма вызова [`glGetMultiTexParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L14142):**

  ```lm2
  image\gpu\sdl\glGetMultiTexParameterfvEXT(input_texunit input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7422) · [Адаптер LMX: image.lm2:14123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14123) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_be1f9c24dd38111c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMultiTexParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L14229)

  **Форма вызова [`glGetMultiTexParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L14229):**

  ```lm2
  image\gpu\sdl\glGetMultiTexParameterivEXT(input_texunit input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7423) · [Адаптер LMX: image.lm2:14202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14202) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_947fdf77e387b623).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetSharpenTexFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L26089)

  **Форма вызова [`glGetSharpenTexFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L26089):**

  ```lm2
  image\gpu\sdl\glGetSharpenTexFuncSGIS(input_target input_points)
  ```

  Источник: [SDL_opengl_glext.h:12482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12482) · [Адаптер LMX: image.lm2:26076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26076) · [gl.xml:15349](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15349)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ebcc0cb6417733a3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTexBumpParameterfvATI`](../../docs/core_catalog/bindings/image.lm2#L26043)

  **Форма вызова [`glGetTexBumpParameterfvATI`](../../docs/core_catalog/bindings/image.lm2#L26043):**

  ```lm2
  image\gpu\sdl\glGetTexBumpParameterfvATI(input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:6379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6379) · [Адаптер LMX: image.lm2:26036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26036)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_14304889396efaec).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTexBumpParameterivATI`](../../docs/core_catalog/bindings/image.lm2#L26101)

  **Форма вызова [`glGetTexBumpParameterivATI`](../../docs/core_catalog/bindings/image.lm2#L26101):**

  ```lm2
  image\gpu\sdl\glGetTexBumpParameterivATI(input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:6378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6378) · [Адаптер LMX: image.lm2:26094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26094)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9c0d3158cb3ca8de).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTexEnvfv`](../../docs/core_catalog/bindings/image.lm2#L17167)

  **Форма вызова [`glGetTexEnvfv`](../../docs/core_catalog/bindings/image.lm2#L17167):**

  ```lm2
  image\gpu\sdl\glGetTexEnvfv(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl.h:1304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1304) · [Адаптер LMX: image.lm2:17115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17115) · [glGetTexEnv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetTexEnv.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f34cab23432d4db2).

  **По теме:** [DevDocs: glGetTexEnvfv](https://devdocs.io/opengl~2.1/glgettexenv.xml#glGetTexEnvfv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTexEnviv`](../../docs/core_catalog/bindings/image.lm2#L17561)

  **Форма вызова [`glGetTexEnviv`](../../docs/core_catalog/bindings/image.lm2#L17561):**

  ```lm2
  image\gpu\sdl\glGetTexEnviv(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl.h:1305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1305) · [Адаптер LMX: image.lm2:17509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17509) · [glGetTexEnv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGetTexEnv.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_24dad9d14ab6d72d).

  **По теме:** [DevDocs: glGetTexEnviv](https://devdocs.io/opengl~2.1/glgettexenv.xml#glGetTexEnviv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTexEnvxvOES`](../../docs/core_catalog/bindings/image.lm2#L16899)

  **Форма вызова [`glGetTexEnvxvOES`](../../docs/core_catalog/bindings/image.lm2#L16899):**

  ```lm2
  image\gpu\sdl\glGetTexEnvxvOES(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:5536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5536) · [Адаптер LMX: image.lm2:16876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16876) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f46d9dc955d3e7c3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTexFilterFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L17044)

  **Форма вызова [`glGetTexFilterFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L17044):**

  ```lm2
  image\gpu\sdl\glGetTexFilterFuncSGIS(input_target input_filter input_weights)
  ```

  Источник: [SDL_opengl_glext.h:12532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12532) · [Адаптер LMX: image.lm2:17035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17035) · [gl.xml:15440](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15440)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f185380322ea09bd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTexImage`](../../docs/core_catalog/bindings/image.lm2#L19417)

  **Форма вызова [`glGetTexImage`](../../docs/core_catalog/bindings/image.lm2#L19417):**

  ```lm2
  image\gpu\sdl\glGetTexImage(input_target input_level input_format input_type input_pixels)
  ```

  Источник: [SDL_opengl.h:1339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1339) · [Адаптер LMX: image.lm2:19390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19390) · [glGetTexImage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTexImage.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_056c89d16ffeea10).

  **По теме:** [DevDocs: glGetTexImage](https://devdocs.io/opengl~4/glgetteximage.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTexLevelParameterfv`](../../docs/core_catalog/bindings/image.lm2#L19907)

  **Форма вызова [`glGetTexLevelParameterfv`](../../docs/core_catalog/bindings/image.lm2#L19907):**

  ```lm2
  image\gpu\sdl\glGetTexLevelParameterfv(input_target input_level input_pname input_params)
  ```

  Источник: [SDL_opengl.h:1321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1321) · [Адаптер LMX: image.lm2:19884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19884) · [glGetTexLevelParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTexLevelParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_42e78ec2568a0183).

  **По теме:** [DevDocs: glGetTexLevelParameterfv](https://devdocs.io/opengl~4/glgettexlevelparameter.xhtml#glGetTexLevelParameterfv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTexLevelParameteriv`](../../docs/core_catalog/bindings/image.lm2#L19935)

  **Форма вызова [`glGetTexLevelParameteriv`](../../docs/core_catalog/bindings/image.lm2#L19935):**

  ```lm2
  image\gpu\sdl\glGetTexLevelParameteriv(input_target input_level input_pname input_params)
  ```

  Источник: [SDL_opengl.h:1323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1323) · [Адаптер LMX: image.lm2:19912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19912) · [glGetTexLevelParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTexLevelParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_595b5711bf9959a0).

  **По теме:** [DevDocs: glGetTexLevelParameteriv](https://devdocs.io/opengl~4/glgettexlevelparameter.xhtml#glGetTexLevelParameteriv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTexLevelParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L19879)

  **Форма вызова [`glGetTexLevelParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L19879):**

  ```lm2
  image\gpu\sdl\glGetTexLevelParameterxvOES(input_target input_level input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:5581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5581) · [Адаптер LMX: image.lm2:19868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19868) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fcd96bcbfae06fec).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTexParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L17487)

  **Форма вызова [`glGetTexParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L17487):**

  ```lm2
  image\gpu\sdl\glGetTexParameterIiv(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:1553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1553) · [Адаптер LMX: image.lm2:17332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17332) · [glGetTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTexParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3da97aba84a458de).

  **По теме:** [DevDocs: glGetTexParameterIiv](https://devdocs.io/opengl~4/glgettexparameter.xhtml#glGetTexParameterIiv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTexParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L17505)

  **Форма вызова [`glGetTexParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L17505):**

  ```lm2
  image\gpu\sdl\glGetTexParameterIivEXT(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:8825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8825) · [Адаптер LMX: image.lm2:17332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17332) · [glGetTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTexParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0449ac105254fe61).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTexParameterIivOES`](../../docs/core_catalog/bindings/image.lm2#L17610)

  **Форма вызова [`glGetTexParameterIivOES`](../../docs/core_catalog/bindings/image.lm2#L17610):**

  ```lm2
  image\gpu\sdl\glGetTexParameterIivOES(input_target input_pname input_params)
  ```

  Источник: [SDL_opengles2_gl2ext.h:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-612) · [Адаптер LMX: image.lm2:17583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17583) · [glGetTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTexParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3cfc5ba18da63bfe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTexParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L17713)

  **Форма вызова [`glGetTexParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L17713):**

  ```lm2
  image\gpu\sdl\glGetTexParameterIuiv(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:1554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1554) · [Адаптер LMX: image.lm2:17693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17693) · [glGetTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTexParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_baec9f44de5d811c).

  **По теме:** [DevDocs: glGetTexParameterIuiv](https://devdocs.io/opengl~4/glgettexparameter.xhtml#glGetTexParameterIuiv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTexParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L17731)

  **Форма вызова [`glGetTexParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L17731):**

  ```lm2
  image\gpu\sdl\glGetTexParameterIuivEXT(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:8826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8826) · [Адаптер LMX: image.lm2:17693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17693) · [glGetTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTexParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4ba580f95132759c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTexParameterIuivOES`](../../docs/core_catalog/bindings/image.lm2#L17755)

  **Форма вызова [`glGetTexParameterIuivOES`](../../docs/core_catalog/bindings/image.lm2#L17755):**

  ```lm2
  image\gpu\sdl\glGetTexParameterIuivOES(input_target input_pname input_params)
  ```

  Источник: [SDL_opengles2_gl2ext.h:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-613) · [Адаптер LMX: image.lm2:17735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17735) · [glGetTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTexParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f334e911897cc240).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTexParameterPointervAPPLE`](../../docs/core_catalog/bindings/image.lm2#L18396)

  **Форма вызова [`glGetTexParameterPointervAPPLE`](../../docs/core_catalog/bindings/image.lm2#L18396):**

  ```lm2
  image\gpu\sdl\glGetTexParameterPointervAPPLE(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:6245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6245) · [Адаптер LMX: image.lm2:18371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18371)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2faaacb1a9f299b6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTexParameterfv`](../../docs/core_catalog/bindings/image.lm2#L17185)

  **Форма вызова [`glGetTexParameterfv`](../../docs/core_catalog/bindings/image.lm2#L17185):**

  ```lm2
  image\gpu\sdl\glGetTexParameterfv(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl.h:1316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1316) · [Адаптер LMX: image.lm2:17115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17115) · [glGetTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTexParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7f3f1892fbedee16).

  **По теме:** [DevDocs: glGetTexParameterfv](https://devdocs.io/opengl~4/glgettexparameter.xhtml#glGetTexParameterfv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTexParameteriv`](../../docs/core_catalog/bindings/image.lm2#L17579)

  **Форма вызова [`glGetTexParameteriv`](../../docs/core_catalog/bindings/image.lm2#L17579):**

  ```lm2
  image\gpu\sdl\glGetTexParameteriv(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl.h:1318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1318) · [Адаптер LMX: image.lm2:17509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17509) · [glGetTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTexParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_20989085f3f3afd4).

  **По теме:** [DevDocs: glGetTexParameteriv](https://devdocs.io/opengl~4/glgettexparameter.xhtml#glGetTexParameteriv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTexParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L16906)

  **Форма вызова [`glGetTexParameterxvOES`](../../docs/core_catalog/bindings/image.lm2#L16906):**

  ```lm2
  image\gpu\sdl\glGetTexParameterxvOES(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:5537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5537) · [Адаптер LMX: image.lm2:16876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16876) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_86a8250c9383644b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTextureHandleARB`](../../docs/core_catalog/bindings/image.lm2#L9410)

  **Форма вызова [`glGetTextureHandleARB`](../../docs/core_catalog/bindings/image.lm2#L9410):**

  ```lm2
  image\gpu\sdl\glGetTextureHandleARB(input_texture)
  ```

  Источник: [SDL_opengl_glext.h:3230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3230) · [Адаптер LMX: image.lm2:9405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9405) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a61881f9d762ea25).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTextureHandleIMG`](../../docs/core_catalog/bindings/image.lm2#L9443)

  **Форма вызова [`glGetTextureHandleIMG`](../../docs/core_catalog/bindings/image.lm2#L9443):**

  ```lm2
  image\gpu\sdl\glGetTextureHandleIMG(input_texture)
  ```

  Источник: [SDL_opengles2_gl2ext.h:2387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-2387) · [Адаптер LMX: image.lm2:9438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9438) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_44a7b9a71825f93f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTextureHandleNV`](../../docs/core_catalog/bindings/image.lm2#L9415)

  **Форма вызова [`glGetTextureHandleNV`](../../docs/core_catalog/bindings/image.lm2#L9415):**

  ```lm2
  image\gpu\sdl\glGetTextureHandleNV(input_texture)
  ```

  Источник: [SDL_opengl_glext.h:9898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9898) · [Адаптер LMX: image.lm2:9405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9405) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1a3aa0d682ece619).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTextureImage`](../../docs/core_catalog/bindings/image.lm2#L37521)

  **Форма вызова [`glGetTextureImage`](../../docs/core_catalog/bindings/image.lm2#L37521):**

  ```lm2
  image\gpu\sdl\glGetTextureImage(input_texture input_level input_format input_type input_bufSize input_pixels)
  ```

  Источник: [SDL_opengl_glext.h:3086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3086) · [Адаптер LMX: image.lm2:37496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37496) · [glGetTexImage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTexImage.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_eb1c55506629b066).

  **По теме:** [DevDocs: glGetTextureImage](https://devdocs.io/opengl~4/glgetteximage.xhtml#glGetTextureImage) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTextureImageEXT`](../../docs/core_catalog/bindings/image.lm2#L33161)

  **Форма вызова [`glGetTextureImageEXT`](../../docs/core_catalog/bindings/image.lm2#L33161):**

  ```lm2
  image\gpu\sdl\glGetTextureImageEXT(input_texture input_target input_level input_format input_type input_pixels)
  ```

  Источник: [SDL_opengl_glext.h:7384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7384) · [Адаптер LMX: image.lm2:33146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33146) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f4c5b9e9b5e46618).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTextureLevelParameterfv`](../../docs/core_catalog/bindings/image.lm2#L37744)

  **Форма вызова [`glGetTextureLevelParameterfv`](../../docs/core_catalog/bindings/image.lm2#L37744):**

  ```lm2
  image\gpu\sdl\glGetTextureLevelParameterfv(input_texture input_level input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:3088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3088) · [Адаптер LMX: image.lm2:37728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37728) · [glGetTexLevelParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTexLevelParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_62eb6275bb3c66f3).

  **По теме:** [DevDocs: glGetTextureLevelParameterfv](https://devdocs.io/opengl~4/glgettexlevelparameter.xhtml#glGetTextureLevelParameterfv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTextureLevelParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L33307)

  **Форма вызова [`glGetTextureLevelParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L33307):**

  ```lm2
  image\gpu\sdl\glGetTextureLevelParameterfvEXT(input_texture input_target input_level input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7387) · [Адаптер LMX: image.lm2:33294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33294) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4cb7e33709a26a84).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTextureLevelParameteriv`](../../docs/core_catalog/bindings/image.lm2#L37765)

  **Форма вызова [`glGetTextureLevelParameteriv`](../../docs/core_catalog/bindings/image.lm2#L37765):**

  ```lm2
  image\gpu\sdl\glGetTextureLevelParameteriv(input_texture input_level input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:3089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3089) · [Адаптер LMX: image.lm2:37749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37749) · [glGetTexLevelParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTexLevelParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0171bd0eb41d5805).

  **По теме:** [DevDocs: glGetTextureLevelParameteriv](https://devdocs.io/opengl~4/glgettexlevelparameter.xhtml#glGetTextureLevelParameteriv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTextureLevelParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L33342)

  **Форма вызова [`glGetTextureLevelParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L33342):**

  ```lm2
  image\gpu\sdl\glGetTextureLevelParameterivEXT(input_texture input_target input_level input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7388) · [Адаптер LMX: image.lm2:33329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33329) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3d8c61e6d400133b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTextureParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L35795)

  **Форма вызова [`glGetTextureParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L35795):**

  ```lm2
  image\gpu\sdl\glGetTextureParameterIiv(input_texture input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:3091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3091) · [Адаптер LMX: image.lm2:35778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35778) · [glGetTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTexParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3a1312b571813258).

  **По теме:** [DevDocs: glGetTextureParameterIiv](https://devdocs.io/opengl~4/glgettexparameter.xhtml#glGetTextureParameterIiv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTextureParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L32868)

  **Форма вызова [`glGetTextureParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L32868):**

  ```lm2
  image\gpu\sdl\glGetTextureParameterIivEXT(input_texture input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7493) · [Адаптер LMX: image.lm2:32857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32857) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_239130c538cdd3cd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTextureParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L36096)

  **Форма вызова [`glGetTextureParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L36096):**

  ```lm2
  image\gpu\sdl\glGetTextureParameterIuiv(input_texture input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:3092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3092) · [Адаптер LMX: image.lm2:36079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36079) · [glGetTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTexParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cb38ca30bbc162ce).

  **По теме:** [DevDocs: glGetTextureParameterIuiv](https://devdocs.io/opengl~4/glgettexparameter.xhtml#glGetTextureParameterIuiv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTextureParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L32892)

  **Форма вызова [`glGetTextureParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L32892):**

  ```lm2
  image\gpu\sdl\glGetTextureParameterIuivEXT(input_texture input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7494) · [Адаптер LMX: image.lm2:32881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32881) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3b54ff7cf1a1912b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTextureParameterfv`](../../docs/core_catalog/bindings/image.lm2#L35354)

  **Форма вызова [`glGetTextureParameterfv`](../../docs/core_catalog/bindings/image.lm2#L35354):**

  ```lm2
  image\gpu\sdl\glGetTextureParameterfv(input_texture input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:3090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3090) · [Адаптер LMX: image.lm2:35337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35337) · [glGetTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTexParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_497d3ca026a33dce).

  **По теме:** [DevDocs: glGetTextureParameterfv](https://devdocs.io/opengl~4/glgettexparameter.xhtml#glGetTextureParameterfv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTextureParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L32779)

  **Форма вызова [`glGetTextureParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L32779):**

  ```lm2
  image\gpu\sdl\glGetTextureParameterfvEXT(input_texture input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7385) · [Адаптер LMX: image.lm2:32768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32768) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_febb1a5afa9a0c08).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTextureParameteriv`](../../docs/core_catalog/bindings/image.lm2#L35810)

  **Форма вызова [`glGetTextureParameteriv`](../../docs/core_catalog/bindings/image.lm2#L35810):**

  ```lm2
  image\gpu\sdl\glGetTextureParameteriv(input_texture input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:3093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3093) · [Адаптер LMX: image.lm2:35778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35778) · [glGetTexParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTexParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5ba9ba6ac6d68efa).

  **По теме:** [DevDocs: glGetTextureParameteriv](https://devdocs.io/opengl~4/glgettexparameter.xhtml#glGetTextureParameteriv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTextureParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L32876)

  **Форма вызова [`glGetTextureParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L32876):**

  ```lm2
  image\gpu\sdl\glGetTextureParameterivEXT(input_texture input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7386) · [Адаптер LMX: image.lm2:32857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32857) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_30a2a967cd1b7e51).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTextureSamplerHandleARB`](../../docs/core_catalog/bindings/image.lm2#L9366)

  **Форма вызова [`glGetTextureSamplerHandleARB`](../../docs/core_catalog/bindings/image.lm2#L9366):**

  ```lm2
  image\gpu\sdl\glGetTextureSamplerHandleARB(input_texture input_sampler)
  ```

  Источник: [SDL_opengl_glext.h:3231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3231) · [Адаптер LMX: image.lm2:9359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9359) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d8ba007f67ca6cfc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTextureSamplerHandleIMG`](../../docs/core_catalog/bindings/image.lm2#L9383)

  **Форма вызова [`glGetTextureSamplerHandleIMG`](../../docs/core_catalog/bindings/image.lm2#L9383):**

  ```lm2
  image\gpu\sdl\glGetTextureSamplerHandleIMG(input_texture input_sampler)
  ```

  Источник: [SDL_opengles2_gl2ext.h:2388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-2388) · [Адаптер LMX: image.lm2:9376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9376) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_19a00c3d4b9f24a1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTextureSamplerHandleNV`](../../docs/core_catalog/bindings/image.lm2#L9372)

  **Форма вызова [`glGetTextureSamplerHandleNV`](../../docs/core_catalog/bindings/image.lm2#L9372):**

  ```lm2
  image\gpu\sdl\glGetTextureSamplerHandleNV(input_texture input_sampler)
  ```

  Источник: [SDL_opengl_glext.h:9899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9899) · [Адаптер LMX: image.lm2:9359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9359) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_45d14a1de5997357).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetTextureSubImage`](../../docs/core_catalog/bindings/image.lm2#L38470)

  **Форма вызова [`glGetTextureSubImage`](../../docs/core_catalog/bindings/image.lm2#L38470):**

  ```lm2
  image\gpu\sdl\glGetTextureSubImage(input_texture input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth input_format input_type input_bufSize input_pixels)
  ```

  Источник: [SDL_opengl_glext.h:3116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3116) · [Адаптер LMX: image.lm2:38434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38434) · [glGetTextureSubImage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTextureSubImage.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_02ab6b7d5aacc871).

  **По теме:** [DevDocs: glGetTextureSubImage](https://devdocs.io/opengl~4/glgettexturesubimage.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnCompressedTexImage`](../../docs/core_catalog/bindings/image.lm2#L21251)

  **Форма вызова [`glGetnCompressedTexImage`](../../docs/core_catalog/bindings/image.lm2#L21251):**

  ```lm2
  image\gpu\sdl\glGetnCompressedTexImage(input_target input_lod input_bufSize input_pixels)
  ```

  Источник: [SDL_opengl_glext.h:3119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3119) · [Адаптер LMX: image.lm2:21234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21234) · [glGetCompressedTexImage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetCompressedTexImage.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_553e5f44a8f87b0b).

  **По теме:** [DevDocs: glGetnCompressedTexImage](https://devdocs.io/opengl~4/glgetcompressedteximage.xhtml#glGetnCompressedTexImage) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnCompressedTexImageARB`](../../docs/core_catalog/bindings/image.lm2#L21230)

  **Форма вызова [`glGetnCompressedTexImageARB`](../../docs/core_catalog/bindings/image.lm2#L21230):**

  ```lm2
  image\gpu\sdl\glGetnCompressedTexImageARB(input_target input_lod input_bufSize input_img)
  ```

  Источник: [SDL_opengl_glext.h:4262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4262) · [Адаптер LMX: image.lm2:21219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21219) · [gl.xml:16241](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16241)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5fb9ecb011b18950).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnTexImage`](../../docs/core_catalog/bindings/image.lm2#L19385)

  **Форма вызова [`glGetnTexImage`](../../docs/core_catalog/bindings/image.lm2#L19385):**

  ```lm2
  image\gpu\sdl\glGetnTexImage(input_target input_level input_format input_type input_bufSize input_pixels)
  ```

  Источник: [SDL_opengl_glext.h:3120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3120) · [Адаптер LMX: image.lm2:19356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19356) · [glGetTexImage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetTexImage.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8e81548512c2d521).

  **По теме:** [DevDocs: glGetnTexImage](https://devdocs.io/opengl~4/glgetteximage.xhtml#glGetnTexImage) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetnTexImageARB`](../../docs/core_catalog/bindings/image.lm2#L19352)

  **Форма вызова [`glGetnTexImageARB`](../../docs/core_catalog/bindings/image.lm2#L19352):**

  ```lm2
  image\gpu\sdl\glGetnTexImageARB(input_target input_level input_format input_type input_bufSize input_img)
  ```

  Источник: [SDL_opengl_glext.h:4260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4260) · [Адаптер LMX: image.lm2:19337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19337) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_71acd1bd3b71c833).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glImageTransformParameterfHP`](../../docs/core_catalog/bindings/image.lm2#L14629)

  **Форма вызова [`glImageTransformParameterfHP`](../../docs/core_catalog/bindings/image.lm2#L14629):**

  ```lm2
  image\gpu\sdl\glImageTransformParameterfHP(input_target input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:9437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9437) · [Адаптер LMX: image.lm2:14620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14620)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7608c53127c34d26).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glImageTransformParameterfvHP`](../../docs/core_catalog/bindings/image.lm2#L17979)

  **Форма вызова [`glImageTransformParameterfvHP`](../../docs/core_catalog/bindings/image.lm2#L17979):**

  ```lm2
  image\gpu\sdl\glImageTransformParameterfvHP(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:9439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9439) · [Адаптер LMX: image.lm2:17948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17948)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_00afb300ba2c27a1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glImageTransformParameteriHP`](../../docs/core_catalog/bindings/image.lm2#L14814)

  **Форма вызова [`glImageTransformParameteriHP`](../../docs/core_catalog/bindings/image.lm2#L14814):**

  ```lm2
  image\gpu\sdl\glImageTransformParameteriHP(input_target input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:9436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9436) · [Адаптер LMX: image.lm2:14784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14784)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0716ccfe1713fcf4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glImageTransformParameterivHP`](../../docs/core_catalog/bindings/image.lm2#L18157)

  **Форма вызова [`glImageTransformParameterivHP`](../../docs/core_catalog/bindings/image.lm2#L18157):**

  ```lm2
  image\gpu\sdl\glImageTransformParameterivHP(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:9438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9438) · [Адаптер LMX: image.lm2:18126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18126)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a17e5f5ae56c6096).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glInvalidateTexImage`](../../docs/core_catalog/bindings/image.lm2#L37137)

  **Форма вызова [`glInvalidateTexImage`](../../docs/core_catalog/bindings/image.lm2#L37137):**

  ```lm2
  image\gpu\sdl\glInvalidateTexImage(input_texture input_level)
  ```

  Источник: [SDL_opengl_glext.h:2778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2778) · [Адаптер LMX: image.lm2:37130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37130) · [glInvalidateTexImage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glInvalidateTexImage.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_50a6e7d2906242e0).

  **По теме:** [DevDocs: glInvalidateTexImage](https://devdocs.io/opengl~4/glinvalidateteximage.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glInvalidateTexSubImage`](../../docs/core_catalog/bindings/image.lm2#L38307)

  **Форма вызова [`glInvalidateTexSubImage`](../../docs/core_catalog/bindings/image.lm2#L38307):**

  ```lm2
  image\gpu\sdl\glInvalidateTexSubImage(input_texture input_level input_xoffset input_yoffset input_zoffset input_width input_height input_depth)
  ```

  Источник: [SDL_opengl_glext.h:2777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2777) · [Адаптер LMX: image.lm2:38288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38288) · [glInvalidateTexSubImage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glInvalidateTexSubImage.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c53d38f3049b8169).

  **По теме:** [DevDocs: glInvalidateTexSubImage](https://devdocs.io/opengl~4/glinvalidatetexsubimage.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsImageHandleResidentARB`](../../docs/core_catalog/bindings/image.lm2#L8193)

  **Форма вызова [`glIsImageHandleResidentARB`](../../docs/core_catalog/bindings/image.lm2#L8193):**

  ```lm2
  image\gpu\sdl\glIsImageHandleResidentARB(input_handle)
  ```

  Источник: [SDL_opengl_glext.h:3242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3242) · [Адаптер LMX: image.lm2:8188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8188) · [gl.xml:16943](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16943)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c24350ab0108bb89).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsImageHandleResidentNV`](../../docs/core_catalog/bindings/image.lm2#L8198)

  **Форма вызова [`glIsImageHandleResidentNV`](../../docs/core_catalog/bindings/image.lm2#L8198):**

  ```lm2
  image\gpu\sdl\glIsImageHandleResidentNV(input_handle)
  ```

  Источник: [SDL_opengl_glext.h:9910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9910) · [Адаптер LMX: image.lm2:8188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8188) · [gl.xml:16947](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16947)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_abb8d5296f7faa7d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glLGPUCopyImageSubDataNVX`](../../docs/core_catalog/bindings/image.lm2#L31512)

  **Форма вызова [`glLGPUCopyImageSubDataNVX`](../../docs/core_catalog/bindings/image.lm2#L31512):**

  ```lm2
  image\gpu\sdl\glLGPUCopyImageSubDataNVX(input_sourceGpu input_destinationGpuMask input_srcName input_srcTarget input_srcLevel input_srcX input_srxY input_srcZ input_dstName input_dstTarget input_dstLevel input_dstX input_dstY input_dstZ input_width input_height input_depth)
  ```

  Источник: [SDL_opengl_glext.h:9831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9831) · [Адаптер LMX: image.lm2:31475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31475) · [gl.xml:17130](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17130)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_460f9388a6a31375).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMakeImageHandleNonResidentARB`](../../docs/core_catalog/bindings/image.lm2#L8217)

  **Форма вызова [`glMakeImageHandleNonResidentARB`](../../docs/core_catalog/bindings/image.lm2#L8217):**

  ```lm2
  image\gpu\sdl\glMakeImageHandleNonResidentARB(input_handle)
  ```

  Источник: [SDL_opengl_glext.h:3236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3236) · [Адаптер LMX: image.lm2:8212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8212) · [gl.xml:17424](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17424)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_960a1903036312e0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMakeImageHandleNonResidentNV`](../../docs/core_catalog/bindings/image.lm2#L8222)

  **Форма вызова [`glMakeImageHandleNonResidentNV`](../../docs/core_catalog/bindings/image.lm2#L8222):**

  ```lm2
  image\gpu\sdl\glMakeImageHandleNonResidentNV(input_handle)
  ```

  Источник: [SDL_opengl_glext.h:9904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9904) · [Адаптер LMX: image.lm2:8212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8212) · [gl.xml:17428](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17428)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b548ef3f06fc0780).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMakeImageHandleResidentARB`](../../docs/core_catalog/bindings/image.lm2#L31373)

  **Форма вызова [`glMakeImageHandleResidentARB`](../../docs/core_catalog/bindings/image.lm2#L31373):**

  ```lm2
  image\gpu\sdl\glMakeImageHandleResidentARB(input_handle input_access)
  ```

  Источник: [SDL_opengl_glext.h:3235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3235) · [Адаптер LMX: image.lm2:31366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31366) · [gl.xml:17432](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17432)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_05a7580b85aba4ca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMakeImageHandleResidentNV`](../../docs/core_catalog/bindings/image.lm2#L31379)

  **Форма вызова [`glMakeImageHandleResidentNV`](../../docs/core_catalog/bindings/image.lm2#L31379):**

  ```lm2
  image\gpu\sdl\glMakeImageHandleResidentNV(input_handle input_access)
  ```

  Источник: [SDL_opengl_glext.h:9903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9903) · [Адаптер LMX: image.lm2:31366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31366) · [gl.xml:17437](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17437)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3c19b5d4ff539785).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-textures-sampling"></a>
### Sampler, фильтрация и параметры

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `unit`, `first`, `sampler`, `samplers` | Текстура, sampler или их массив; unit/texunit выбирает текстурный слот, first — первый слот при подключении нескольких объектов. |
| `pname`, `params`, `value` | pname/attribute выбирает свойство. В Set/Parameter передаётся новое значение; Get/Query записывает результат в выходной параметр. |
| `texture_sampler_bindings`, `compute_pass`, `render_pass`, `first_slot`, `num_bindings`, `count` | Пары «текстура — sampler», проход, первый слот и количество привязок/объектов. |

- [`image\gpu\BindGPUComputeSamplers`](../../docs/core_catalog/bindings/image.lm2#L45749)

  Связывает пары texture-сэмплер для использования в вычислительном shader.

  **Форма вызова [`SDL_BindGPUComputeSamplers`](../../docs/core_catalog/bindings/image.lm2#L45749):**

  ```lm2
  image\gpu\sdl\BindGPUComputeSamplers(input_compute_pass input_first_slot input_texture_sampler_bindings input_num_bindings)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  texture должны быть созданы с помощью SDL_GPU_TEXTUREUSAGE_SAMPLER.

  Привязываемые texture должны иметь соответствующий type, объявленный в shader (2D, 3D и т. д.). Мультисэмплированные texture не допускаются.

  Убедитесь, что ваш shader настроен в соответствии с требованиями, описанными в SDL_CreateGPUComputePipeline().

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateGPUComputePipeline

  </details>

  **Реализация C:** [SDL_gpu.c:2577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-2577)

  Источник: [SDL_gpu.h:3722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3722) · [Адаптер LMX: image.lm2:45738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45738) · [SDL_gpu.h:3744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3744) · [Адаптер LMX: image.lm2:45738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45738)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_64fbe637ed7a6f44).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_BindGPUComputeSamplers](https://wiki.libsdl.org/SDL3/SDL_BindGPUComputeSamplers) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\BindGPUFragmentSamplers`](../../docs/core_catalog/bindings/image.lm2#L46447)

  Связывает пары texture-сэмплер для использования во фрагментном shader.

  **Форма вызова [`SDL_BindGPUFragmentSamplers`](../../docs/core_catalog/bindings/image.lm2#L46447):**

  ```lm2
  image\gpu\sdl\BindGPUFragmentSamplers(input_render_pass input_first_slot input_texture_sampler_bindings input_num_bindings)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  texture должны быть созданы с помощью SDL_GPU_TEXTUREUSAGE_SAMPLER.

  Привязываемые texture должны иметь соответствующий type, объявленный в shader (2D, 3D и т. д.). Мультисэмплированные texture не допускаются.

  Убедитесь, что ваш shader настроен в соответствии с требованиями, описанными в SDL_CreateGPUShader().

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateGPUShader

  </details>

  **Реализация C:** [SDL_gpu.c:2204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-2204)

  Источник: [SDL_gpu.h:3468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3468) · [Адаптер LMX: image.lm2:46436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46436) · [SDL_gpu.h:3490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3490) · [Адаптер LMX: image.lm2:46436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46436)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f742f57bdbca2f51).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_BindGPUFragmentSamplers](https://wiki.libsdl.org/SDL3/SDL_BindGPUFragmentSamplers) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\BindGPUVertexSamplers`](../../docs/core_catalog/bindings/image.lm2#L46456)

  Связывает пары texture-сэмплер для использования в вершинном shader.

  **Форма вызова [`SDL_BindGPUVertexSamplers`](../../docs/core_catalog/bindings/image.lm2#L46456):**

  ```lm2
  image\gpu\sdl\BindGPUVertexSamplers(input_render_pass input_first_slot input_texture_sampler_bindings input_num_bindings)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  texture должны быть созданы с помощью SDL_GPU_TEXTUREUSAGE_SAMPLER.

  Привязываемые texture должны иметь соответствующий type, объявленный в shader (2D, 3D и т. д.). Мультисэмплированные texture не допускаются.

  Убедитесь, что ваш shader настроен в соответствии с требованиями, описанными в SDL_CreateGPUShader().

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateGPUShader

  </details>

  **Реализация C:** [SDL_gpu.c:2084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-2084)

  Источник: [SDL_gpu.h:3389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3389) · [Адаптер LMX: image.lm2:46436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46436) · [SDL_gpu.h:3411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3411) · [Адаптер LMX: image.lm2:46436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46436)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5c0792e9d1a3f7fc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_BindGPUVertexSamplers](https://wiki.libsdl.org/SDL3/SDL_BindGPUVertexSamplers) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindSampler`](../../docs/core_catalog/bindings/image.lm2#L9454)

  **Форма вызова [`glBindSampler`](../../docs/core_catalog/bindings/image.lm2#L9454):**

  ```lm2
  image\gpu\sdl\glBindSampler(input_unit input_sampler)
  ```

  Источник: [SDL_opengl_glext.h:1873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1873) · [Адаптер LMX: image.lm2:9447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9447) · [glBindSampler.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindSampler.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fda5900722909be6).

  **По теме:** [DevDocs: glBindSampler](https://devdocs.io/opengl~4/glbindsampler.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindSamplers`](../../docs/core_catalog/bindings/image.lm2#L41828)

  **Форма вызова [`glBindSamplers`](../../docs/core_catalog/bindings/image.lm2#L41828):**

  ```lm2
  image\gpu\sdl\glBindSamplers(input_first input_count input_samplers)
  ```

  Источник: [SDL_opengl_glext.h:2852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2852) · [Адаптер LMX: image.lm2:41819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41819) · [glBindSamplers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindSamplers.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cb5cdab2eb0865d5).

  **По теме:** [DevDocs: glBindSamplers](https://devdocs.io/opengl~4/glbindsamplers.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindTextureUnitParameterEXT`](../../docs/core_catalog/bindings/image.lm2#L5526)

  **Форма вызова [`glBindTextureUnitParameterEXT`](../../docs/core_catalog/bindings/image.lm2#L5526):**

  ```lm2
  image\gpu\sdl\glBindTextureUnitParameterEXT(input_unit input_value)
  ```

  Источник: [SDL_opengl_glext.h:9314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9314) · [Адаптер LMX: image.lm2:5519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5519) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_11de87cadf548f16).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetSamplerParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L35711)

  **Форма вызова [`glGetSamplerParameterIiv`](../../docs/core_catalog/bindings/image.lm2#L35711):**

  ```lm2
  image\gpu\sdl\glGetSamplerParameterIiv(input_sampler input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:1881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1881) · [Адаптер LMX: image.lm2:35699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35699) · [glGetSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetSamplerParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_173e6b147a0c3e14).

  **По теме:** [DevDocs: glGetSamplerParameterIiv](https://devdocs.io/opengl~4/glgetsamplerparameter.xhtml#glGetSamplerParameterIiv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetSamplerParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L35737)

  **Форма вызова [`glGetSamplerParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L35737):**

  ```lm2
  image\gpu\sdl\glGetSamplerParameterIivEXT(input_sampler input_pname input_params)
  ```

  Источник: [SDL_opengles2_gl2ext.h:2119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-2119) · [Адаптер LMX: image.lm2:35725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35725) · [glGetSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetSamplerParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cd1e938962992119).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetSamplerParameterIivOES`](../../docs/core_catalog/bindings/image.lm2#L35747)

  **Форма вызова [`glGetSamplerParameterIivOES`](../../docs/core_catalog/bindings/image.lm2#L35747):**

  ```lm2
  image\gpu\sdl\glGetSamplerParameterIivOES(input_sampler input_pname input_params)
  ```

  Источник: [SDL_opengles2_gl2ext.h:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-616) · [Адаптер LMX: image.lm2:35725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35725) · [glGetSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetSamplerParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_84738d7eb22d6582).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetSamplerParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L36049)

  **Форма вызова [`glGetSamplerParameterIuiv`](../../docs/core_catalog/bindings/image.lm2#L36049):**

  ```lm2
  image\gpu\sdl\glGetSamplerParameterIuiv(input_sampler input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:1883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1883) · [Адаптер LMX: image.lm2:36037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36037) · [glGetSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetSamplerParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ba7c10d0faab1a27).

  **По теме:** [DevDocs: glGetSamplerParameterIuiv](https://devdocs.io/opengl~4/glgetsamplerparameter.xhtml#glGetSamplerParameterIuiv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetSamplerParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L36065)

  **Форма вызова [`glGetSamplerParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L36065):**

  ```lm2
  image\gpu\sdl\glGetSamplerParameterIuivEXT(input_sampler input_pname input_params)
  ```

  Источник: [SDL_opengles2_gl2ext.h:2120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-2120) · [Адаптер LMX: image.lm2:36053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36053) · [glGetSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetSamplerParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b19ff8bff8ec52a8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetSamplerParameterIuivOES`](../../docs/core_catalog/bindings/image.lm2#L36075)

  **Форма вызова [`glGetSamplerParameterIuivOES`](../../docs/core_catalog/bindings/image.lm2#L36075):**

  ```lm2
  image\gpu\sdl\glGetSamplerParameterIuivOES(input_sampler input_pname input_params)
  ```

  Источник: [SDL_opengles2_gl2ext.h:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-617) · [Адаптер LMX: image.lm2:36053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36053) · [glGetSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetSamplerParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f619acd972a6f594).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetSamplerParameterfv`](../../docs/core_catalog/bindings/image.lm2#L35333)

  **Форма вызова [`glGetSamplerParameterfv`](../../docs/core_catalog/bindings/image.lm2#L35333):**

  ```lm2
  image\gpu\sdl\glGetSamplerParameterfv(input_sampler input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:1882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1882) · [Адаптер LMX: image.lm2:35321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35321) · [glGetSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetSamplerParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a466e07df63c67f6).

  **По теме:** [DevDocs: glGetSamplerParameterfv](https://devdocs.io/opengl~4/glgetsamplerparameter.xhtml#glGetSamplerParameterfv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetSamplerParameteriv`](../../docs/core_catalog/bindings/image.lm2#L35721)

  **Форма вызова [`glGetSamplerParameteriv`](../../docs/core_catalog/bindings/image.lm2#L35721):**

  ```lm2
  image\gpu\sdl\glGetSamplerParameteriv(input_sampler input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:1880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1880) · [Адаптер LMX: image.lm2:35699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35699) · [glGetSamplerParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetSamplerParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_16926a1ac743e64e).

  **По теме:** [DevDocs: glGetSamplerParameteriv](https://devdocs.io/opengl~4/glgetsamplerparameter.xhtml#glGetSamplerParameteriv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsSampler`](../../docs/core_catalog/bindings/image.lm2#L9305)

  **Форма вызова [`glIsSampler`](../../docs/core_catalog/bindings/image.lm2#L9305):**

  ```lm2
  image\gpu\sdl\glIsSampler(input_sampler)
  ```

  <a id="worked-capi_e3f3984576eaa08b"></a>
  **Пример на LMX · `glIsSampler`**

  Соберём входные данные для `glIsSampler` в одном описании метода.

  ```lm2
  ReadGlIsSampler:
      image\gpu\sdl\GLuint: sampler
      return: image\gpu\sdl\GLAPI_GLboolean_APIENTRY
      run:
          return: image\gpu\sdl\glIsSampler(sampler)
  ```

  При вызове `run` получим значение типа `GLAPI_GLboolean_APIENTRY`. Его можно передать следующему методу с таким же типом входа.

  Источник: [SDL_opengl_glext.h:1872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1872) · [Адаптер LMX: image.lm2:9300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9300) · [glIsSampler.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsSampler.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e3f3984576eaa08b).

  **По теме:** [DevDocs: glIsSampler](https://devdocs.io/opengl~4/glissampler.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-textures-binding"></a>
### Подключение текстур

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `texture`, `textures`, `texunit`, `unit`, `first`, `target` | Текстура, sampler или их массив; unit/texunit выбирает текстурный слот, first — первый слот при подключении нескольких объектов. |
| `count`, `n` | Количество последовательных привязок либо объектов для проверки. |
| `handle`, `residences` | Bindless-идентификатор и выходные признаки доступности текстур в памяти GPU. |

- [`image\gpu\glActiveTexture`](../../docs/core_catalog/bindings/image.lm2#L5459)

  texture_border_clamp

  **Форма вызова [`glActiveTexture`](../../docs/core_catalog/bindings/image.lm2#L5459):**

  ```lm2
  image\gpu\sdl\glActiveTexture(input_texture)
  ```

  <a id="worked-capi_7d8d2d8066da3a42"></a>
  **Пример на LMX · `glActiveTexture`**

  Посчитаем вызовы `glActiveTexture` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\gpu\sdl\glActiveTexture(texture)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl.h:2704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2704) · [Адаптер LMX: image.lm2:5451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5451) · [SDL_opengl.h:2709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2709) · [Адаптер LMX: image.lm2:5451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5451)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7d8d2d8066da3a42).

  **По теме:** [DevDocs: glActiveTexture](https://devdocs.io/opengl~4/glactivetexture.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glActiveTextureARB`](../../docs/core_catalog/bindings/image.lm2#L5467)

  GL_ARB_multitexture (ARB расширение 1 и OpenGL 1.2.1)

  **Форма вызова [`glActiveTextureARB`](../../docs/core_catalog/bindings/image.lm2#L5467):**

  ```lm2
  image\gpu\sdl\glActiveTextureARB(input_texture)
  ```

  Источник: [SDL_opengl.h:2913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2913) · [Адаптер LMX: image.lm2:5451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5451) · [SDL_opengl.h:2957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2957) · [Адаптер LMX: image.lm2:5451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5451)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4fdf28983e80d5af).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glAreTexturesResident`](../../docs/core_catalog/bindings/image.lm2#L31044)

  **Форма вызова [`glAreTexturesResident`](../../docs/core_catalog/bindings/image.lm2#L31044):**

  ```lm2
  image\gpu\sdl\glAreTexturesResident(input_n input_textures input_residences)
  ```

  Источник: [SDL_opengl.h:1356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1356) · [Адаптер LMX: image.lm2:31034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31034) · [glAreTexturesResident.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glAreTexturesResident.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_63ab095e07acc3ff).

  **По теме:** [DevDocs: glAreTexturesResident](https://devdocs.io/opengl~2.1/glaretexturesresident.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glAreTexturesResidentEXT`](../../docs/core_catalog/bindings/image.lm2#L31030)

  **Форма вызова [`glAreTexturesResidentEXT`](../../docs/core_catalog/bindings/image.lm2#L31030):**

  ```lm2
  image\gpu\sdl\glAreTexturesResidentEXT(input_n input_textures input_residences)
  ```

  Источник: [SDL_opengl_glext.h:8860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8860) · [Адаптер LMX: image.lm2:31021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31021) · [gl.xml:7350](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7350)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_863b361a8dbc0b8d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindMultiTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L16297)

  **Форма вызова [`glBindMultiTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L16297):**

  ```lm2
  image\gpu\sdl\glBindMultiTextureEXT(input_texunit input_target input_texture)
  ```

  Источник: [SDL_opengl_glext.h:7392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7392) · [Адаптер LMX: image.lm2:16288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16288) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_55744567f833ef51).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindTexture`](../../docs/core_catalog/bindings/image.lm2#L23779)

  **Форма вызова [`glBindTexture`](../../docs/core_catalog/bindings/image.lm2#L23779):**

  ```lm2
  image\gpu\sdl\glBindTexture(input_target input_texture)
  ```

  Источник: [SDL_opengl.h:1350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1350) · [Адаптер LMX: image.lm2:23769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23769) · [glBindTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindTexture.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_187af6af0897d6b8).

  **По теме:** [DevDocs: glBindTexture](https://devdocs.io/opengl~4/glbindtexture.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L23765)

  **Форма вызова [`glBindTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L23765):**

  ```lm2
  image\gpu\sdl\glBindTextureEXT(input_target input_texture)
  ```

  Источник: [SDL_opengl_glext.h:8861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8861) · [Адаптер LMX: image.lm2:23755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23755) · [glBindTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindTexture.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fab96b2e1e02b0e1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindTextureUnit`](../../docs/core_catalog/bindings/image.lm2#L9465)

  **Форма вызова [`glBindTextureUnit`](../../docs/core_catalog/bindings/image.lm2#L9465):**

  ```lm2
  image\gpu\sdl\glBindTextureUnit(input_unit input_texture)
  ```

  Источник: [SDL_opengl_glext.h:3085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3085) · [Адаптер LMX: image.lm2:9458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9458) · [glBindTextureUnit.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindTextureUnit.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_662254826485dc54).

  **По теме:** [DevDocs: glBindTextureUnit](https://devdocs.io/opengl~4/glbindtextureunit.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBindTextures`](../../docs/core_catalog/bindings/image.lm2#L41848)

  **Форма вызова [`glBindTextures`](../../docs/core_catalog/bindings/image.lm2#L41848):**

  ```lm2
  image\gpu\sdl\glBindTextures(input_first input_count input_textures)
  ```

  Источник: [SDL_opengl_glext.h:2851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2851) · [Адаптер LMX: image.lm2:41832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41832) · [glBindTextures.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindTextures.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_369407a3f1e90e58).

  **По теме:** [DevDocs: glBindTextures](https://devdocs.io/opengl~4/glbindtextures.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClientActiveTexture`](../../docs/core_catalog/bindings/image.lm2#L5474)

  **Форма вызова [`glClientActiveTexture`](../../docs/core_catalog/bindings/image.lm2#L5474):**

  ```lm2
  image\gpu\sdl\glClientActiveTexture(input_texture)
  ```

  Источник: [SDL_opengl.h:2711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2711) · [Адаптер LMX: image.lm2:5451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5451) · [glClientActiveTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glClientActiveTexture.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8ec23cef59327869).

  **По теме:** [DevDocs: glClientActiveTexture](https://devdocs.io/opengl~2.1/glclientactivetexture.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glClientActiveTextureARB`](../../docs/core_catalog/bindings/image.lm2#L5481)

  **Форма вызова [`glClientActiveTextureARB`](../../docs/core_catalog/bindings/image.lm2#L5481):**

  ```lm2
  image\gpu\sdl\glClientActiveTextureARB(input_texture)
  ```

  Источник: [SDL_opengl.h:2958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2958) · [Адаптер LMX: image.lm2:5451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5451) · [glClientActiveTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glClientActiveTexture.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9dfbb8d1e36a977e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsTextureHandleResidentARB`](../../docs/core_catalog/bindings/image.lm2#L8203)

  **Форма вызова [`glIsTextureHandleResidentARB`](../../docs/core_catalog/bindings/image.lm2#L8203):**

  ```lm2
  image\gpu\sdl\glIsTextureHandleResidentARB(input_handle)
  ```

  Источник: [SDL_opengl_glext.h:3241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3241) · [Адаптер LMX: image.lm2:8188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8188) · [gl.xml:17088](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17088)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6ce36636dab56650).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsTextureHandleResidentNV`](../../docs/core_catalog/bindings/image.lm2#L8208)

  **Форма вызова [`glIsTextureHandleResidentNV`](../../docs/core_catalog/bindings/image.lm2#L8208):**

  ```lm2
  image\gpu\sdl\glIsTextureHandleResidentNV(input_handle)
  ```

  Источник: [SDL_opengl_glext.h:9909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9909) · [Адаптер LMX: image.lm2:8188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8188) · [gl.xml:17092](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17092)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c70e5b83a9cea32a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMakeTextureHandleNonResidentARB`](../../docs/core_catalog/bindings/image.lm2#L8227)

  **Форма вызова [`glMakeTextureHandleNonResidentARB`](../../docs/core_catalog/bindings/image.lm2#L8227):**

  ```lm2
  image\gpu\sdl\glMakeTextureHandleNonResidentARB(input_handle)
  ```

  Источник: [SDL_opengl_glext.h:3233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3233) · [Адаптер LMX: image.lm2:8212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8212) · [gl.xml:17451](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17451)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_89a940c75d2dfde1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMakeTextureHandleNonResidentNV`](../../docs/core_catalog/bindings/image.lm2#L8232)

  **Форма вызова [`glMakeTextureHandleNonResidentNV`](../../docs/core_catalog/bindings/image.lm2#L8232):**

  ```lm2
  image\gpu\sdl\glMakeTextureHandleNonResidentNV(input_handle)
  ```

  Источник: [SDL_opengl_glext.h:9901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9901) · [Адаптер LMX: image.lm2:8212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8212) · [gl.xml:17455](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17455)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8609e2917c19863b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMakeTextureHandleResidentARB`](../../docs/core_catalog/bindings/image.lm2#L8237)

  **Форма вызова [`glMakeTextureHandleResidentARB`](../../docs/core_catalog/bindings/image.lm2#L8237):**

  ```lm2
  image\gpu\sdl\glMakeTextureHandleResidentARB(input_handle)
  ```

  Источник: [SDL_opengl_glext.h:3232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3232) · [Адаптер LMX: image.lm2:8212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8212) · [gl.xml:17459](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17459)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3f6d26bcd7940170).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMakeTextureHandleResidentNV`](../../docs/core_catalog/bindings/image.lm2#L8242)

  **Форма вызова [`glMakeTextureHandleResidentNV`](../../docs/core_catalog/bindings/image.lm2#L8242):**

  ```lm2
  image\gpu\sdl\glMakeTextureHandleResidentNV(input_handle)
  ```

  Источник: [SDL_opengl_glext.h:9900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9900) · [Адаптер LMX: image.lm2:8212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8212) · [gl.xml:17463](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17463)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_436d4ebf545b6ab3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-textures-coordinates"></a>
### Текстурные координаты

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `s`, `t`, `v`, `coords` | Компоненты текстурной координаты либо массив компонентов. Векторные варианты читают из массива число компонентов, указанное в имени метода. |
| `target`, `texture` | Текстурный слот или объект, для которого задаются/читаются координаты. |

- [`image\gpu\glMultiTexCoord1bOES`](../../docs/core_catalog/bindings/image.lm2#L12875)

  **Форма вызова [`glMultiTexCoord1bOES`](../../docs/core_catalog/bindings/image.lm2#L12875):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord1bOES(input_texture input_s)
  ```

  Источник: [SDL_opengl_glext.h:5378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5378) · [Адаптер LMX: image.lm2:12868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12868) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7da5da1c394f6044).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord1bvOES`](../../docs/core_catalog/bindings/image.lm2#L26236)

  **Форма вызова [`glMultiTexCoord1bvOES`](../../docs/core_catalog/bindings/image.lm2#L26236):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord1bvOES(input_texture input_coords)
  ```

  Источник: [SDL_opengl_glext.h:5379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5379) · [Адаптер LMX: image.lm2:26229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26229) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_001efa16009f6674).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord1d`](../../docs/core_catalog/bindings/image.lm2#L13001)

  **Форма вызова [`glMultiTexCoord1d`](../../docs/core_catalog/bindings/image.lm2#L13001):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord1d(input_target input_s)
  ```

  <a id="worked-capi_5344e82c447862b9"></a>
  **Пример на LMX · `glMultiTexCoord1d`**

  Посчитаем вызовы `glMultiTexCoord1d` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\gpu\sdl\glMultiTexCoord1d(target s)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl.h:2727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2727) · [Адаптер LMX: image.lm2:12991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12991) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5344e82c447862b9).

  **По теме:** [DevDocs: glMultiTexCoord1d](https://devdocs.io/opengl~2.1/glmultitexcoord.xml#glMultiTexCoord1d) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord1dARB`](../../docs/core_catalog/bindings/image.lm2#L13010)

  **Форма вызова [`glMultiTexCoord1dARB`](../../docs/core_catalog/bindings/image.lm2#L13010):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord1dARB(input_target input_s)
  ```

  Источник: [SDL_opengl.h:2959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2959) · [Адаптер LMX: image.lm2:12991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12991) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cdee9cd9dca630c1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord1dv`](../../docs/core_catalog/bindings/image.lm2#L26358)

  **Форма вызова [`glMultiTexCoord1dv`](../../docs/core_catalog/bindings/image.lm2#L26358):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord1dv(input_target input_v)
  ```

  Источник: [SDL_opengl.h:2729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2729) · [Адаптер LMX: image.lm2:26348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26348) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5c7f471fd6431e1e).

  **По теме:** [DevDocs: glMultiTexCoord1dv](https://devdocs.io/opengl~2.1/glmultitexcoord.xml#glMultiTexCoord1dv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord1dvARB`](../../docs/core_catalog/bindings/image.lm2#L26367)

  **Форма вызова [`glMultiTexCoord1dvARB`](../../docs/core_catalog/bindings/image.lm2#L26367):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord1dvARB(input_target input_v)
  ```

  Источник: [SDL_opengl.h:2960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2960) · [Адаптер LMX: image.lm2:26348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26348) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1167ed2643c1a258).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord1f`](../../docs/core_catalog/bindings/image.lm2#L18728)

  **Форма вызова [`glMultiTexCoord1f`](../../docs/core_catalog/bindings/image.lm2#L18728):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord1f(input_target input_s)
  ```

  Источник: [SDL_opengl.h:2731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2731) · [Адаптер LMX: image.lm2:18718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18718) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4ca2c82b61ec9e04).

  **По теме:** [DevDocs: glMultiTexCoord1f](https://devdocs.io/opengl~2.1/glmultitexcoord.xml#glMultiTexCoord1f) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord1fARB`](../../docs/core_catalog/bindings/image.lm2#L18737)

  **Форма вызова [`glMultiTexCoord1fARB`](../../docs/core_catalog/bindings/image.lm2#L18737):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord1fARB(input_target input_s)
  ```

  Источник: [SDL_opengl.h:2961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2961) · [Адаптер LMX: image.lm2:18718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18718) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_be53934328a12701).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord1fv`](../../docs/core_catalog/bindings/image.lm2#L26726)

  **Форма вызова [`glMultiTexCoord1fv`](../../docs/core_catalog/bindings/image.lm2#L26726):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord1fv(input_target input_v)
  ```

  Источник: [SDL_opengl.h:2733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2733) · [Адаптер LMX: image.lm2:26716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26716) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f1923e16917c0fc0).

  **По теме:** [DevDocs: glMultiTexCoord1fv](https://devdocs.io/opengl~2.1/glmultitexcoord.xml#glMultiTexCoord1fv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord1fvARB`](../../docs/core_catalog/bindings/image.lm2#L26735)

  **Форма вызова [`glMultiTexCoord1fvARB`](../../docs/core_catalog/bindings/image.lm2#L26735):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord1fvARB(input_target input_v)
  ```

  Источник: [SDL_opengl.h:2962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2962) · [Адаптер LMX: image.lm2:26716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26716) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ba412fd0e12bc438).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord1hNV`](../../docs/core_catalog/bindings/image.lm2#L19056)

  **Форма вызова [`glMultiTexCoord1hNV`](../../docs/core_catalog/bindings/image.lm2#L19056):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord1hNV(input_target input_s)
  ```

  Источник: [SDL_opengl_glext.h:10605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10605) · [Адаптер LMX: image.lm2:19049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19049) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d8eec9127e0a828a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord1hvNV`](../../docs/core_catalog/bindings/image.lm2#L26801)

  **Форма вызова [`glMultiTexCoord1hvNV`](../../docs/core_catalog/bindings/image.lm2#L26801):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord1hvNV(input_target input_v)
  ```

  Источник: [SDL_opengl_glext.h:10606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10606) · [Адаптер LMX: image.lm2:26794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26794) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5199c84cb4f8bdd2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord1i`](../../docs/core_catalog/bindings/image.lm2#L19323)

  **Форма вызова [`glMultiTexCoord1i`](../../docs/core_catalog/bindings/image.lm2#L19323):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord1i(input_target input_s)
  ```

  Источник: [SDL_opengl.h:2735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2735) · [Адаптер LMX: image.lm2:19313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19313) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fde5fa682fb7af9c).

  **По теме:** [DevDocs: glMultiTexCoord1i](https://devdocs.io/opengl~2.1/glmultitexcoord.xml#glMultiTexCoord1i) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord1iARB`](../../docs/core_catalog/bindings/image.lm2#L19332)

  **Форма вызова [`glMultiTexCoord1iARB`](../../docs/core_catalog/bindings/image.lm2#L19332):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord1iARB(input_target input_s)
  ```

  Источник: [SDL_opengl.h:2963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2963) · [Адаптер LMX: image.lm2:19313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-19313) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b1f4a33e72bfcf60).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord1iv`](../../docs/core_catalog/bindings/image.lm2#L26945)

  **Форма вызова [`glMultiTexCoord1iv`](../../docs/core_catalog/bindings/image.lm2#L26945):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord1iv(input_target input_v)
  ```

  Источник: [SDL_opengl.h:2737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2737) · [Адаптер LMX: image.lm2:26935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26935) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b47a6a667b97c47c).

  **По теме:** [DevDocs: glMultiTexCoord1iv](https://devdocs.io/opengl~2.1/glmultitexcoord.xml#glMultiTexCoord1iv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord1ivARB`](../../docs/core_catalog/bindings/image.lm2#L26954)

  **Форма вызова [`glMultiTexCoord1ivARB`](../../docs/core_catalog/bindings/image.lm2#L26954):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord1ivARB(input_target input_v)
  ```

  Источник: [SDL_opengl.h:2964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2964) · [Адаптер LMX: image.lm2:26935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26935) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_097b559f7fc140bb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord1s`](../../docs/core_catalog/bindings/image.lm2#L21715)

  **Форма вызова [`glMultiTexCoord1s`](../../docs/core_catalog/bindings/image.lm2#L21715):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord1s(input_target input_s)
  ```

  Источник: [SDL_opengl.h:2739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2739) · [Адаптер LMX: image.lm2:21705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21705) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_43c3dc492d272370).

  **По теме:** [DevDocs: glMultiTexCoord1s](https://devdocs.io/opengl~2.1/glmultitexcoord.xml#glMultiTexCoord1s) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord1sARB`](../../docs/core_catalog/bindings/image.lm2#L21724)

  **Форма вызова [`glMultiTexCoord1sARB`](../../docs/core_catalog/bindings/image.lm2#L21724):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord1sARB(input_target input_s)
  ```

  Источник: [SDL_opengl.h:2965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2965) · [Адаптер LMX: image.lm2:21705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21705) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c1adc93321f4cb5e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord1sv`](../../docs/core_catalog/bindings/image.lm2#L27101)

  **Форма вызова [`glMultiTexCoord1sv`](../../docs/core_catalog/bindings/image.lm2#L27101):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord1sv(input_target input_v)
  ```

  Источник: [SDL_opengl.h:2741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2741) · [Адаптер LMX: image.lm2:27091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27091) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7f69447d3395c9b1).

  **По теме:** [DevDocs: glMultiTexCoord1sv](https://devdocs.io/opengl~2.1/glmultitexcoord.xml#glMultiTexCoord1sv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord1svARB`](../../docs/core_catalog/bindings/image.lm2#L27110)

  **Форма вызова [`glMultiTexCoord1svARB`](../../docs/core_catalog/bindings/image.lm2#L27110):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord1svARB(input_target input_v)
  ```

  Источник: [SDL_opengl.h:2966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2966) · [Адаптер LMX: image.lm2:27091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-27091) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_afc3cd4095f13c47).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord1xOES`](../../docs/core_catalog/bindings/image.lm2#L18473)

  **Форма вызова [`glMultiTexCoord1xOES`](../../docs/core_catalog/bindings/image.lm2#L18473):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord1xOES(input_texture input_s)
  ```

  Источник: [SDL_opengl_glext.h:5590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5590) · [Адаптер LMX: image.lm2:18466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18466) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bb0ace90067a32b9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord1xvOES`](../../docs/core_catalog/bindings/image.lm2#L26472)

  **Форма вызова [`glMultiTexCoord1xvOES`](../../docs/core_catalog/bindings/image.lm2#L26472):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord1xvOES(input_texture input_coords)
  ```

  Источник: [SDL_opengl_glext.h:5591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5591) · [Адаптер LMX: image.lm2:26465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26465) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7d45448f265e6b1f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord2bOES`](../../docs/core_catalog/bindings/image.lm2#L12889)

  **Форма вызова [`glMultiTexCoord2bOES`](../../docs/core_catalog/bindings/image.lm2#L12889):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2bOES(input_texture input_s input_t)
  ```

  Источник: [SDL_opengl_glext.h:5380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5380) · [Адаптер LMX: image.lm2:12880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12880) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7d01829cfa7a3544).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord2bvOES`](../../docs/core_catalog/bindings/image.lm2#L26242)

  **Форма вызова [`glMultiTexCoord2bvOES`](../../docs/core_catalog/bindings/image.lm2#L26242):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2bvOES(input_texture input_coords)
  ```

  Источник: [SDL_opengl_glext.h:5381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5381) · [Адаптер LMX: image.lm2:26229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26229) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e7b35dcda3587ed9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord2d`](../../docs/core_catalog/bindings/image.lm2#L13041)

  **Форма вызова [`glMultiTexCoord2d`](../../docs/core_catalog/bindings/image.lm2#L13041):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2d(input_target input_s input_t)
  ```

  Источник: [SDL_opengl.h:2743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2743) · [Адаптер LMX: image.lm2:13028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13028) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_01e6b0005f1b8722).

  **По теме:** [DevDocs: glMultiTexCoord2d](https://devdocs.io/opengl~2.1/glmultitexcoord.xml#glMultiTexCoord2d) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord2dARB`](../../docs/core_catalog/bindings/image.lm2#L13052)

  **Форма вызова [`glMultiTexCoord2dARB`](../../docs/core_catalog/bindings/image.lm2#L13052):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2dARB(input_target input_s input_t)
  ```

  Источник: [SDL_opengl.h:2967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2967) · [Адаптер LMX: image.lm2:13028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13028) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1e52c898afef0e5b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiTexCoord2dv`](../../docs/core_catalog/bindings/image.lm2#L26376)

  **Форма вызова [`glMultiTexCoord2dv`](../../docs/core_catalog/bindings/image.lm2#L26376):**

  ```lm2
  image\gpu\sdl\glMultiTexCoord2dv(input_target input_v)
  ```

  Источник: [SDL_opengl.h:2745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2745) · [Адаптер LMX: image.lm2:26348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26348) · [glMultiTexCoord.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glMultiTexCoord.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a283adfcefa3e924).

  **По теме:** [DevDocs: glMultiTexCoord2dv](https://devdocs.io/opengl~2.1/glmultitexcoord.xml#glMultiTexCoord2dv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-textures-drawing"></a>
### Рисование текстуры

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `angle`, `center` | Поворот SDL_RenderTextureRotated в градусах по часовой стрелке и его центр; пустой center выбирает центр целевого прямоугольника. |
| `renderer`, `texture`, `sampler` | Renderer, исходная текстура и sampler фильтрации. |
| `srcrect`, `dstrect`, `x0`, `y0`, `x1`, `y1`, `z` | Исходный прямоугольник в текстуре и целевой прямоугольник/глубина. |
| `s0`, `t0`, `s1`, `t1` | Границы используемой области текстурных координат. |
| `flip`, `origin`, `right`, `down` | Поворот с центром, отражение либо три точки для аффинного размещения текстуры. |
| `top_height`, `bottom_height`, `left_width`, `right_width`, `scale`, `tileScale`, `u_mode`, `v_mode` | Ширины краёв девятичастного изображения, масштаб и режим повторения по осям. |

- [`image\gpu\RenderTexture`](../../docs/core_catalog/bindings/image.lm2#L47143)

  Скопируйте часть texture в текущую цель рендеринга с точностью до субпикселя.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_RenderTexture`](../../docs/core_catalog/bindings/image.lm2#L47143):**

  ```lm2
  image\gpu\sdl\RenderTexture(input_renderer input_texture input_srcrect input_dstrect)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_RenderTextureRotated
  са: SDL_RenderTextureTiled

  </details>

  **Реализация C:** [SDL_render.c:4078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-4078)

  Источник: [SDL_render.h:2258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2258) · [Адаптер LMX: image.lm2:47130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47130) · [SDL_render.h:2278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2278) · [Адаптер LMX: image.lm2:47130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47130)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e9a15e3a833c66b6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RenderTexture](https://wiki.libsdl.org/SDL3/SDL_RenderTexture) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\RenderTexture9Grid`](../../docs/core_catalog/bindings/image.lm2#L47104)

  Выполните масштабированную копию с использованием алгоритма сетки 9 для текущей цели рендеринга с точностью до субпикселя.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_RenderTexture9Grid`](../../docs/core_catalog/bindings/image.lm2#L47104):**

  ```lm2
  image\gpu\sdl\RenderTexture9Grid(input_renderer input_texture input_srcrect input_left_width input_right_width input_top_height input_bottom_height input_scale input_dstrect)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Пиксели в texture разделены на сетку 3x3, используя разные размеры углов для каждого угла, а стороны и центр составляют оставшиеся пиксели. Затем углы масштабируются с помощью `scale` и вписываются в углы целевого прямоугольника. Затем стороны и центр растягиваются на место, чтобы покрыть оставшийся целевой прямоугольник.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_RenderTexture
  са: SDL_RenderTexture9GridTiled

  </details>

  **Реализация C:** [SDL_render.c:4552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-4552)

  Источник: [SDL_render.h:2368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2368) · [Адаптер LMX: image.lm2:47079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47079) · [SDL_render.h:2401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2401) · [Адаптер LMX: image.lm2:47079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47079)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bd8a33304f1022f8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RenderTexture9Grid](https://wiki.libsdl.org/SDL3/SDL_RenderTexture9Grid) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\RenderTexture9GridTiled`](../../docs/core_catalog/bindings/image.lm2#L47074)

  Выполните масштабированную копию с использованием алгоритма сетки 9 для текущей цели рендеринга с точностью до субпикселя.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_RenderTexture9GridTiled`](../../docs/core_catalog/bindings/image.lm2#L47074):**

  ```lm2
  image\gpu\sdl\RenderTexture9GridTiled(input_renderer input_texture input_srcrect input_left_width input_right_width input_top_height input_bottom_height input_scale input_dstrect input_tileScale)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Пиксели в texture разделены на сетку 3x3, используя разные размеры углов для каждого угла, а стороны и центр составляют оставшиеся пиксели. Затем углы масштабируются с помощью `scale` и вписываются в углы целевого прямоугольника. Затем стороны и центр помещаются на место, чтобы покрыть оставшийся прямоугольник назначения.

  Вызывайте функцию только из главного потока.

  с: Эта function доступна с SDL 3.4.0.

  sa: SDL_RenderTexture
  са: SDL_RenderTexture9Grid

  </details>

  **Реализация C:** [SDL_render.c:4689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-4689)

  Источник: [SDL_render.h:2403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2403) · [Адаптер LMX: image.lm2:47046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47046) · [SDL_render.h:2439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2439) · [Адаптер LMX: image.lm2:47046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47046)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6f0819b3e91e9479).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RenderTexture9GridTiled](https://wiki.libsdl.org/SDL3/SDL_RenderTexture9GridTiled) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\RenderTextureAffine`](../../docs/core_catalog/bindings/image.lm2#L47169)

  Скопируйте часть исходной texture в текущую цель рендеринга с помощью аффинного преобразования с точностью до субпикселя.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_RenderTextureAffine`](../../docs/core_catalog/bindings/image.lm2#L47169):**

  ```lm2
  image\gpu\sdl\RenderTextureAffine(input_renderer input_texture input_srcrect input_origin input_right input_down)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  потокобезопасность: вы можете вызывать эту function только из main thread.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_RenderTexture

  </details>

  **Реализация C:** [SDL_render.c:4117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-4117)

  Источник: [SDL_render.h:2311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2311) · [Адаптер LMX: image.lm2:47148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47148) · [SDL_render.h:2337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2337) · [Адаптер LMX: image.lm2:47148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47148)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5ab100cf852d2197).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RenderTextureAffine](https://wiki.libsdl.org/SDL3/SDL_RenderTextureAffine) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\RenderTextureRotated`](../../docs/core_catalog/bindings/image.lm2#L47196)

  Скопируйте часть исходной texture в текущую цель рендеринга с вращением и переворачиванием с точностью до субпикселя.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_RenderTextureRotated`](../../docs/core_catalog/bindings/image.lm2#L47196):**

  ```lm2
  image\gpu\sdl\RenderTextureRotated(input_renderer input_texture input_srcrect input_dstrect input_angle input_center input_flip)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_RenderTexture

  </details>

  **Реализация C:** [SDL_render.c:4232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-4232)

  Источник: [SDL_render.h:2280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2280) · [Адаптер LMX: image.lm2:47174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47174) · [SDL_render.h:2306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2306) · [Адаптер LMX: image.lm2:47174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47174)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f02acc166f37e90c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RenderTextureRotated](https://wiki.libsdl.org/SDL3/SDL_RenderTextureRotated) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\RenderTextureTiled`](../../docs/core_catalog/bindings/image.lm2#L47125)

  Распределите часть texture по текущей цели рендеринга с точностью до субпикселя.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_RenderTextureTiled`](../../docs/core_catalog/bindings/image.lm2#L47125):**

  ```lm2
  image\gpu\sdl\RenderTextureTiled(input_renderer input_texture input_srcrect input_scale input_dstrect)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Пиксели в `srcrect` будут повторяться столько раз, сколько необходимо для полного заполнения `dstrect`.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_RenderTexture

  </details>

  **Реализация C:** [SDL_render.c:4493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-4493)

  Источник: [SDL_render.h:2341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2341) · [Адаптер LMX: image.lm2:47109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47109) · [SDL_render.h:2366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2366) · [Адаптер LMX: image.lm2:47109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47109)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_97feda4e31d32c1b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RenderTextureTiled](https://wiki.libsdl.org/SDL3/SDL_RenderTextureTiled) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\SetRenderTextureAddressMode`](../../docs/core_catalog/bindings/image.lm2#L46641)

  Установите режим адресации texture, используемый в SDL_RenderGeometry().

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetRenderTextureAddressMode`](../../docs/core_catalog/bindings/image.lm2#L46641):**

  ```lm2
  image\gpu\sdl\SetRenderTextureAddressMode(input_renderer input_u_mode input_v_mode)
  ```

  <a id="worked-capi_7646a9ceda3349c8"></a>
  **Пример на LMX · `SDL_SetRenderTextureAddressMode`**

  Сохраним ответ `SetRenderTextureAddressMode` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := image\gpu\sdl\SetRenderTextureAddressMode(renderer u_mode v_mode)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  с: Эта function доступна с SDL 3.4.0.

  sa: SDL_RenderGeometry
  са: SDL_RenderGeometryRaw
  са: SDL_GetRenderTextureAddressMode

  </details>

  **Реализация C:** [SDL_render.c:5382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-5382)

  Источник: [SDL_render.h:2505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2505) · [Адаптер LMX: image.lm2:46628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46628) · [SDL_render.h:2524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2524) · [Адаптер LMX: image.lm2:46628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46628)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7646a9ceda3349c8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetRenderTextureAddressMode](https://wiki.libsdl.org/SDL3/SDL_SetRenderTextureAddressMode) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawTextureNV`](../../docs/core_catalog/bindings/image.lm2#L42868)

  **Форма вызова [`glDrawTextureNV`](../../docs/core_catalog/bindings/image.lm2#L42868):**

  ```lm2
  image\gpu\sdl\glDrawTextureNV(input_texture input_sampler input_x0 input_y0 input_x1 input_y1 input_z input_s0 input_t0 input_s1 input_t1)
  ```

  Источник: [SDL_opengl_glext.h:10168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10168) · [Адаптер LMX: image.lm2:42843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42843) · [gl.xml:11637](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11637)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a233b32bd1a00728).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-textures-access"></a>
### Доступ к пикселям и обновление

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `texture`, `surface`, `level`, `rect` | Текстура, mip-уровень и изменяемая область; surface получает поверхность для записи пикселей. |
| `pixels`, `pitch`, `stride` | Пиксельная память и шаг строки в байтах. Lock возвращает адрес/шаг, Update читает переданный буфер. |
| `Yplane`, `Uplane`, `Vplane`, `UVplane`, `Ypitch`, `Upitch`, `Vpitch`, `UVpitch` | Плоскости YUV и шаг каждой плоскости в байтах; UVplane хранит чередующиеся компоненты. |
| `access`, `layout` | Режим доступа к нативному ресурсу и требуемое размещение изображения. |

- [`image\gpu\LockTexture`](../../docs/core_catalog/bindings/image.lm2#L47748)

  Заблокируйте часть texture для доступа к пикселям **только для записи**.

  **Результат:** true в случае успеха или false, если texture недействительна или не была создана с помощью `SDL_TEXTUREACCESS_STREAMING`; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_LockTexture`](../../docs/core_catalog/bindings/image.lm2#L47748):**

  ```lm2
  image\gpu\sdl\LockTexture(input_texture input_rect input_pixels input_pitch)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В целях оптимизации пиксели, доступные для редактирования, не обязательно содержат старые данные texture. Это операция только для записи, и если вам нужно сохранить копию данных texture, вам следует сделать это на уровне приложения.

  Вы должны использовать SDL_UnlockTexture(), чтобы разблокировать пиксели и применить любые изменения.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_LockTextureToSurface
  са: SDL_UnlockTexture

  </details>

  **Реализация C:** [SDL_render.c:2624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-2624)

  Источник: [SDL_render.h:1396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1396) · [Адаптер LMX: image.lm2:47731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47731) · [SDL_render.h:1426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1426) · [Адаптер LMX: image.lm2:47731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47731)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0dfde10da2591cf6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_LockTexture](https://wiki.libsdl.org/SDL3/SDL_LockTexture) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\LockTextureToSurface`](../../docs/core_catalog/bindings/image.lm2#L47726)

  Заблокируйте часть texture для доступа к пикселям **только для записи** и отобразите ее как поверхность SDL.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_LockTextureToSurface`](../../docs/core_catalog/bindings/image.lm2#L47726):**

  ```lm2
  image\gpu\sdl\LockTextureToSurface(input_texture input_rect input_surface)
  ```

  <a id="worked-capi_5f9ba76207d29464"></a>
  **Пример на LMX · `SDL_LockTextureToSurface`**

  Сохраним ответ `LockTextureToSurface` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := image\gpu\sdl\LockTextureToSurface(texture rect surface)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Помимо предоставления SDL_Surface вместо необработанных данных пикселей, эта function работает аналогично SDL_LockTexture.

  В целях оптимизации пиксели, доступные для редактирования, не обязательно содержат старые данные texture. Это операция только для записи, и если вам нужно сохранить копию данных texture, вам следует сделать это на уровне приложения.

  Вы должны использовать SDL_UnlockTexture(), чтобы разблокировать пиксели и применить любые изменения.

  Возвращаемая поверхность освобождается внутренне после вызова SDL_UnlockTexture() или SDL_DestroyTexture(). Вызывающий абонент не должен освобождать его.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_LockTexture
  са: SDL_UnlockTexture

  </details>

  **Реализация C:** [SDL_render.c:2664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-2664)

  Источник: [SDL_render.h:1430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1430) · [Адаптер LMX: image.lm2:47712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47712) · [SDL_render.h:1464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1464) · [Адаптер LMX: image.lm2:47712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47712)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5f9ba76207d29464).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_LockTextureToSurface](https://wiki.libsdl.org/SDL3/SDL_LockTextureToSurface) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\UnlockTexture`](../../docs/core_catalog/bindings/image.lm2#L48904)

  Разблокируйте texture, загрузив изменения в видеопамять, если необходимо.

  **Форма вызова [`SDL_UnlockTexture`](../../docs/core_catalog/bindings/image.lm2#L48904):**

  ```lm2
  image\gpu\sdl\UnlockTexture(input_texture)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  **Предупреждение**. Обратите внимание, что SDL_LockTexture() предназначен только для записи; это не гарантирует, что предыдущее содержимое texture будет предоставлено. Вы должны полностью инициализировать любую область texture, которую вы блокируете, прежде чем разблокировать ее, поскольку в противном случае пиксели могут оказаться неинициализированной memory.

  То есть lock и немедленная разблокировка texture может привести к повреждению texture, в зависимости от используемого средства визуализации.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_LockTexture

  </details>

  **Реализация C:** [SDL_render.c:2748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-2748)

  Источник: [SDL_render.h:1466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1466) · [Адаптер LMX: image.lm2:48893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48893) · [SDL_render.h:1485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1485) · [Адаптер LMX: image.lm2:48893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48893)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8f323dad2575df75).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_UnlockTexture](https://wiki.libsdl.org/SDL3/SDL_UnlockTexture) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\UpdateNVTexture`](../../docs/core_catalog/bindings/image.lm2#L47707)

  Обновите прямоугольник внутри плоской texture NV12 или NV21 новыми пикселями.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_UpdateNVTexture`](../../docs/core_catalog/bindings/image.lm2#L47707):**

  ```lm2
  image\gpu\sdl\UpdateNVTexture(input_texture input_rect input_Yplane input_Ypitch input_UVplane input_UVpitch)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вы можете использовать SDL_UpdateTexture(), если ваши пиксельные данные представляют собой непрерывный блок плоскостей NV12/21  в правильном порядке, но эта function доступна, если ваши пиксельные данные не являются смежными.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_UpdateTexture
  са: SDL_UpdateYUVTexture

  </details>

  **Реализация C:** [SDL_render.c:2536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-2536)

  Источник: [SDL_render.h:1365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1365) · [Адаптер LMX: image.lm2:47690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47690) · [SDL_render.h:1391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1391) · [Адаптер LMX: image.lm2:47690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47690)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ffcb8b6d028dc3be).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_UpdateNVTexture](https://wiki.libsdl.org/SDL3/SDL_UpdateNVTexture) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\UpdateTexture`](../../docs/core_catalog/bindings/image.lm2#L47659)

  Обновите данный прямоугольник texture новыми данными пикселей.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_UpdateTexture`](../../docs/core_catalog/bindings/image.lm2#L47659):**

  ```lm2
  image\gpu\sdl\UpdateTexture(input_texture input_rect input_pixels input_pitch)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Данные пикселей должны быть в format пикселей texture, который можно запросить с помощью свойства SDL_PROP_TEXTURE_FORMAT_NUMBER.

  Это довольно медленная function, предназначенная для использования со статическими texture, которые не часто меняются.

  Если предполагается, что texture будет часто обновляться, предпочтительно создавать потоковую texture и использовать function lock, указанные ниже.
  Хотя эта function будет работать с потоковыми texture, из соображений оптимизации вы можете не вернуть пиксели, если впоследствии заблокируете texture.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_LockTexture
  са: SDL_UnlockTexture
  са: SDL_UpdateNVTexture
  са: SDL_UpdateYUVTexture

  </details>

  **Реализация C:** [SDL_render.c:2321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-2321)

  Источник: [SDL_render.h:1295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1295) · [Адаптер LMX: image.lm2:47645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47645) · [SDL_render.h:1327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1327) · [Адаптер LMX: image.lm2:47645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47645)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_50958ef997950b97).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_UpdateTexture](https://wiki.libsdl.org/SDL3/SDL_UpdateTexture) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\UpdateYUVTexture`](../../docs/core_catalog/bindings/image.lm2#L47685)

  Обновите прямоугольник внутри плоской texture YV12 или IYUV новыми пиксельными данными.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_UpdateYUVTexture`](../../docs/core_catalog/bindings/image.lm2#L47685):**

  ```lm2
  image\gpu\sdl\UpdateYUVTexture(input_texture input_rect input_Yplane input_Ypitch input_Uplane input_Upitch input_Vplane input_Vpitch)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вы можете использовать SDL_UpdateTexture(), если ваши пиксельные данные представляют собой непрерывный блок плоскостей Y и U/V в правильном порядке, но эта function доступна, если ваши пиксельные данные не являются смежными.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_UpdateNVTexture
  са: SDL_UpdateTexture

  </details>

  **Реализация C:** [SDL_render.c:2469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-2469)

  Источник: [SDL_render.h:1329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1329) · [Адаптер LMX: image.lm2:47664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47664) · [SDL_render.h:1359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1359) · [Адаптер LMX: image.lm2:47664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47664)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6871d052e77aedeb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_UpdateYUVTexture](https://wiki.libsdl.org/SDL3/SDL_UpdateYUVTexture) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMapTexture2DINTEL`](../../docs/core_catalog/bindings/image.lm2#L37221)

  **Форма вызова [`glMapTexture2DINTEL`](../../docs/core_catalog/bindings/image.lm2#L37221):**

  ```lm2
  image\gpu\sdl\glMapTexture2DINTEL(input_texture input_level input_access input_stride input_layout)
  ```

  Источник: [SDL_opengl_glext.h:9590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9590) · [Адаптер LMX: image.lm2:37208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37208) · [gl.xml:17670](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17670)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6eaeaa8cfb846d53).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-textures-settings"></a>
### Параметры цвета, чтения и окружения

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `device`, `renderer` | Устройство, renderer, окно или дисплей, которому принадлежит ресурс. Передавайте ресурс вместе с создавшим его устройством. |
| `texture`, `target` | Текстура, sampler или их массив; unit/texunit выбирает текстурный слот, first — первый слот при подключении нескольких объектов. |
| `pname`, `param` | pname/attribute выбирает свойство. В Set/Parameter передаётся новое значение; Get/Query записывает результат в выходной параметр. |
| `r`, `g`, `b`, `alpha` | Коэффициенты цветовой модуляции текстуры. |
| `blendMode`, `scaleMode`, `scale_mode` | Режим смешивания/масштабирования или выбираемая грань/режим текстурного окружения. |
| `n`, `palette`, `points`, `text` | Число текстур и их приоритеты, таблица цветов/контрольных точек либо отладочное имя текстуры. |

- [`image\gpu\SetDefaultTextureScaleMode`](../../docs/core_catalog/bindings/image.lm2#L46623)

  Установите режим масштабирования по умолчанию для новых texture для данного рендерера.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetDefaultTextureScaleMode`](../../docs/core_catalog/bindings/image.lm2#L46623):**

  ```lm2
  image\gpu\sdl\SetDefaultTextureScaleMode(input_renderer input_scale_mode)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При создании средства визуализации scale_mode по умолчанию принимает значение SDL_SCALEMODE_LINEAR.

  Вызывайте функцию только из главного потока.

  с: Эта function доступна с SDL 3.4.0.

  sa: SDL_GetDefaultTextureScaleMode

  </details>

  **Реализация C:** [SDL_render.c:6065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-6065)

  Источник: [SDL_render.h:2886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2886) · [Адаптер LMX: image.lm2:46614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46614) · [SDL_render.h:2902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2902) · [Адаптер LMX: image.lm2:46614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46614)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_73de293b42ea9191).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetDefaultTextureScaleMode](https://wiki.libsdl.org/SDL3/SDL_SetDefaultTextureScaleMode) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\SetGPUTextureName`](../../docs/core_catalog/bindings/image.lm2#L46068)

  Устанавливает произвольную строковую константу для обозначения texture.

  **Форма вызова [`SDL_SetGPUTextureName`](../../docs/core_catalog/bindings/image.lm2#L46068):**

  ```lm2
  image\gpu\sdl\SetGPUTextureName(input_device input_texture input_text)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вместо этой function следует использовать SDL_PROP_GPU_TEXTURE_CREATE_NAME_STRING с SDL_CreateGPUTexture, чтобы избежать проблем с thread-safe.

  thread-safe: эта function не является thread-safe, вы должны убедиться, что texture не используется одновременно каким-либо другим thread.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateGPUTexture

  </details>

  **Реализация C:** [SDL_gpu.c:1454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-1454)

  Источник: [SDL_gpu.h:2961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2961) · [Адаптер LMX: image.lm2:46059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46059) · [SDL_gpu.h:2979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2979) · [Адаптер LMX: image.lm2:46059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46059)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d1ffa5bbbcfc3053).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_SetGPUTextureName](https://wiki.libsdl.org/SDL3/SDL_SetGPUTextureName) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\SetTextureAlphaMod`](../../docs/core_catalog/bindings/image.lm2#L47516)

  Установите дополнительное значение альфа, умноженное на операции рендеринга копирования.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetTextureAlphaMod`](../../docs/core_catalog/bindings/image.lm2#L47516):**

  ```lm2
  image\gpu\sdl\SetTextureAlphaMod(input_texture input_alpha)
  ```

  <a id="worked-capi_255fc04d8077bb72"></a>
  **Пример на LMX · `SDL_SetTextureAlphaMod`**

  Сохраним ответ `SetTextureAlphaMod` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := image\gpu\sdl\SetTextureAlphaMod(texture alpha)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При рендеринге этой texture во время операции копирования исходное значение альфа модулируется этим значением альфа в соответствии со следующей формулой:

  `srcA = srcA * (alpha / 255)`

  Альфа-модуляция не всегда поддерживается средством рендеринга; он вернет false, если альфа-модуляция не поддерживается.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetTextureAlphaMod
  са: SDL_SetTextureAlphaModFloat
  са: SDL_SetTextureColorMod

  </details>

  **Реализация C:** [SDL_render.c:2102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-2102)

  Источник: [SDL_render.h:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1133) · [Адаптер LMX: image.lm2:47507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47507) · [SDL_render.h:1157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1157) · [Адаптер LMX: image.lm2:47507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47507)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_255fc04d8077bb72).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetTextureAlphaMod](https://wiki.libsdl.org/SDL3/SDL_SetTextureAlphaMod) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\SetTextureAlphaModFloat`](../../docs/core_catalog/bindings/image.lm2#L47548)

  Установите дополнительное значение альфа, умноженное на операции рендеринга копирования.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetTextureAlphaModFloat`](../../docs/core_catalog/bindings/image.lm2#L47548):**

  ```lm2
  image\gpu\sdl\SetTextureAlphaModFloat(input_texture input_alpha)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При рендеринге этой texture во время операции копирования исходное значение альфа модулируется этим значением альфа в соответствии со следующей формулой:

  `srcA = srcA * alpha`

  Альфа-модуляция не всегда поддерживается средством рендеринга; он вернет false, если альфа-модуляция не поддерживается.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetTextureAlphaModFloat
  са: SDL_SetTextureAlphaMod
  са: SDL_SetTextureColorModFloat

  </details>

  **Реализация C:** [SDL_render.c:2109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-2109)

  Источник: [SDL_render.h:1159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1159) · [Адаптер LMX: image.lm2:47539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47539) · [SDL_render.h:1183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1183) · [Адаптер LMX: image.lm2:47539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47539)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_803a2dbf4618f3a0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetTextureAlphaModFloat](https://wiki.libsdl.org/SDL3/SDL_SetTextureAlphaModFloat) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\SetTextureBlendMode`](../../docs/core_catalog/bindings/image.lm2#L47488)

  Установите режим наложения texture, используемый SDL_RenderTexture().

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetTextureBlendMode`](../../docs/core_catalog/bindings/image.lm2#L47488):**

  ```lm2
  image\gpu\sdl\SetTextureBlendMode(input_texture input_blendMode)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Этот режим наложения используется для любого рисунка, включающего эту texture.

  Если режим наложения не поддерживается, выбирается ближайший поддерживаемый режим, и эта function возвращает false.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetTextureBlendMode
  са: SDL_SetRenderDrawBlendMode

  </details>

  **Реализация C:** [SDL_render.c:2151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-2151)

  Источник: [SDL_render.h:1221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1221) · [Адаптер LMX: image.lm2:47479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47479) · [SDL_render.h:1241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1241) · [Адаптер LMX: image.lm2:47479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47479)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e15f8ea04ba47e57).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetTextureBlendMode](https://wiki.libsdl.org/SDL3/SDL_SetTextureBlendMode) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\SetTextureColorMod`](../../docs/core_catalog/bindings/image.lm2#L47534)

  Установите дополнительное значение цвета, умноженное на операции рендеринга копирования.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetTextureColorMod`](../../docs/core_catalog/bindings/image.lm2#L47534):**

  ```lm2
  image\gpu\sdl\SetTextureColorMod(input_texture input_r input_g input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При рендеринге этой texture во время операции копирования каждый исходный цветовой канал модулируется соответствующим значением цвета в соответствии со следующей формулой:

  `srcC = srcC * (color / 255)`

  Модуляция цвета не всегда поддерживается средством визуализации; он вернет false, если цветовая модуляция не поддерживается.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetTextureColorMod
  са: SDL_SetTextureAlphaMod
  са: SDL_SetTextureColorModFloat

  </details>

  **Реализация C:** [SDL_render.c:2021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-2021)

  Источник: [SDL_render.h:1033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1033) · [Адаптер LMX: image.lm2:47521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47521) · [SDL_render.h:1060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1060) · [Адаптер LMX: image.lm2:47521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47521)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5376899b42fc693c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetTextureColorMod](https://wiki.libsdl.org/SDL3/SDL_SetTextureColorMod) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\SetTextureColorModFloat`](../../docs/core_catalog/bindings/image.lm2#L47566)

  Установите дополнительное значение цвета, умноженное на операции рендеринга копирования.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetTextureColorModFloat`](../../docs/core_catalog/bindings/image.lm2#L47566):**

  ```lm2
  image\gpu\sdl\SetTextureColorModFloat(input_texture input_r input_g input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При рендеринге этой texture во время операции копирования каждый исходный цветовой канал модулируется соответствующим значением цвета в соответствии со следующей формулой:

  `srcC = srcC * color`

  Модуляция цвета не всегда поддерживается средством визуализации; он вернет false, если цветовая модуляция не поддерживается.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetTextureColorModFloat
  са: SDL_SetTextureAlphaModFloat
  са: SDL_SetTextureColorMod

  </details>

  **Реализация C:** [SDL_render.c:2030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-2030)

  Источник: [SDL_render.h:1063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1063) · [Адаптер LMX: image.lm2:47553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47553) · [SDL_render.h:1090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1090) · [Адаптер LMX: image.lm2:47553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47553)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_aa42955623817226).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetTextureColorModFloat](https://wiki.libsdl.org/SDL3/SDL_SetTextureColorModFloat) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\SetTexturePalette`](../../docs/core_catalog/bindings/image.lm2#L47594)

  Установите палитру, используемую texture.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetTexturePalette`](../../docs/core_catalog/bindings/image.lm2#L47594):**

  ```lm2
  image\gpu\sdl\SetTexturePalette(input_texture input_palette)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установка палитры сохраняет внутреннюю ссылку на палитру, которую впоследствии можно безопасно уничтожить.

  Одну палитру можно использовать со многими texture.

  Вызывайте функцию только из главного потока.

  с: Эта function доступна с SDL 3.4.0.

  sa: SDL_CreatePalette
  са: SDL_GetTexturePalette

  </details>

  **Реализация C:** [SDL_render.c:1942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-1942)

  Источник: [SDL_render.h:996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-996) · [Адаптер LMX: image.lm2:47585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47585) · [SDL_render.h:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1016) · [Адаптер LMX: image.lm2:47585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47585)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2ce660aa52236fa3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetTexturePalette](https://wiki.libsdl.org/SDL3/SDL_SetTexturePalette) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\SetTextureScaleMode`](../../docs/core_catalog/bindings/image.lm2#L47502)

  Установите режим масштабирования, используемый для операций масштабирования texture.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetTextureScaleMode`](../../docs/core_catalog/bindings/image.lm2#L47502):**

  ```lm2
  image\gpu\sdl\SetTextureScaleMode(input_texture input_scaleMode)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Режим масштабирования texture по умолчанию — SDL_SCALEMODE_LINEAR.

  Если режим масштабирования не поддерживается, выбирается ближайший поддерживаемый режим.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetTextureScaleMode

  </details>

  **Реализация C:** [SDL_render.c:2186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-2186)

  Источник: [SDL_render.h:1259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1259) · [Адаптер LMX: image.lm2:47493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47493) · [SDL_render.h:1277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1277) · [Адаптер LMX: image.lm2:47493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47493)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a94df8c6ad2e0cd2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetTextureScaleMode](https://wiki.libsdl.org/SDL3/SDL_SetTextureScaleMode) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDetailTexFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L23162)

  **Форма вызова [`glDetailTexFuncSGIS`](../../docs/core_catalog/bindings/image.lm2#L23162):**

  ```lm2
  image\gpu\sdl\glDetailTexFuncSGIS(input_target input_n input_points)
  ```

  Источник: [SDL_opengl_glext.h:12374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12374) · [Адаптер LMX: image.lm2:23153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23153) · [gl.xml:11066](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11066)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1665f86525715b0d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glExtTexObjectStateOverrideiQCOM`](../../docs/core_catalog/bindings/image.lm2#L14866)

  **Форма вызова [`glExtTexObjectStateOverrideiQCOM`](../../docs/core_catalog/bindings/image.lm2#L14866):**

  ```lm2
  image\gpu\sdl\glExtTexObjectStateOverrideiQCOM(input_target input_pname input_param)
  ```

  Источник: [SDL_opengles2_gl2ext.h:3863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3863) · [Адаптер LMX: image.lm2:14857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14857)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b3e5786d56c81afb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-textures-view"></a>
### Представления и размещение памяти

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `texunit`, `target` | Текстура, sampler или их массив; unit/texunit выбирает текстурный слот, first — первый слот при подключении нескольких объектов. |
| `internalformat` | Формат хранения и тип передаваемых компонентов. internalformat определяет хранение на GPU; format/type — представление данных при передаче. |
| `buffer` | Буфер/объект памяти, смещение и длина диапазона в байтах; pointer — адрес внешней памяти. |

- [`image\gpu\glMultiTexBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L13856)

  **Форма вызова [`glMultiTexBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L13856):**

  ```lm2
  image\gpu\sdl\glMultiTexBufferEXT(input_texunit input_target input_internalformat input_buffer)
  ```

  <a id="worked-capi_6cce9c0c99addc1d"></a>
  **Пример на LMX · `glMultiTexBufferEXT`**

  Посчитаем вызовы `glMultiTexBufferEXT` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\gpu\sdl\glMultiTexBufferEXT(texunit target internalformat buffer)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl_glext.h:7490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7490) · [Адаптер LMX: image.lm2:13845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-13845) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6cce9c0c99addc1d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-textures-state"></a>
### Состояние текстур

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `texture`, `mode` | Текстура для проверки/управления mipmap и выбранный режим подготовки. |

- [`image\gpu\glApplyTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L4882)

  **Форма вызова [`glApplyTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L4882):**

  ```lm2
  image\gpu\sdl\glApplyTextureEXT(input_mode)
  ```

  Источник: [SDL_opengl_glext.h:8035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8035) · [Адаптер LMX: image.lm2:4872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4872) · [gl.xml:7326](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7326)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_312bafccaf79e76e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsTexture`](../../docs/core_catalog/bindings/image.lm2#L9401)

  **Форма вызова [`glIsTexture`](../../docs/core_catalog/bindings/image.lm2#L9401):**

  ```lm2
  image\gpu\sdl\glIsTexture(input_texture)
  ```

  <a id="worked-capi_243084fa425571c5"></a>
  **Пример на LMX · `glIsTexture`**

  Соберём входные данные для `glIsTexture` в одном описании метода.

  ```lm2
  ReadGlIsTexture:
      image\gpu\sdl\GLuint: texture
      return: image\gpu\sdl\GLAPI_GLboolean_GLAPIENTRY
      run:
          return: image\gpu\sdl\glIsTexture(texture)
  ```

  При вызове `run` получим значение типа `GLAPI_GLboolean_GLAPIENTRY`. Его можно передать следующему методу с таким же типом входа.

  Источник: [SDL_opengl.h:1360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1360) · [Адаптер LMX: image.lm2:9396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9396) · [glIsTexture.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsTexture.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_243084fa425571c5).

  **По теме:** [DevDocs: glIsTexture](https://devdocs.io/opengl~4/glistexture.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L9392)

  **Форма вызова [`glIsTextureEXT`](../../docs/core_catalog/bindings/image.lm2#L9392):**

  ```lm2
  image\gpu\sdl\glIsTextureEXT(input_texture)
  ```

  Источник: [SDL_opengl_glext.h:8864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8864) · [Адаптер LMX: image.lm2:9387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9387) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0977986f859a7b11).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-textures-motion"></a>
### Оценка и экстраполяция движения

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `src1`, `src2`, `output` | Два предшествующих кадра в хронологическом порядке и текстура для вычисленного кадра. Все три текстуры имеют одинаковые размер и формат; используется базовый mip-уровень. |
| `scaleFactor` | Время прогноза относительно src2 в долях интервала между src1 и src2: 1.0 — ещё один такой интервал, 0.5 — половина интервала. Значение должно отличаться от нуля. |

- [`image\gpu\glExtrapolateTex2DQCOM`](../../docs/core_catalog/bindings/image.lm2#L43566)

  **Форма вызова [`glExtrapolateTex2DQCOM`](../../docs/core_catalog/bindings/image.lm2#L43566):**

  ```lm2
  image\gpu\sdl\glExtrapolateTex2DQCOM(input_src1 input_src2 input_output input_scaleFactor)
  ```

  <a id="worked-capi_eec9a79225fb4d8f"></a>
  **Пример на LMX · `glExtrapolateTex2DQCOM`**

  Посчитаем вызовы `glExtrapolateTex2DQCOM` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\gpu\sdl\glExtrapolateTex2DQCOM(src1 src2 output scaleFactor)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengles2_gl2ext.h:3887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3887) · [Адаптер LMX: image.lm2:43555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43555) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_eec9a79225fb4d8f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
