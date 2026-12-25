# Буферы и передача данных

Буферы и передача данных — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `image.gpu`.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L54035) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2584) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-buffers"></a>
## Буферы и передача данных

Буферы хранят вершины, индексы и другие данные GPU. Выделение памяти, её заполнение и подключение буфера к командам — отдельные операции. В SDL transfer buffer служит промежуточной памятью для передачи между приложением и GPU.

Данные треугольника: три пары координат и три индекса. Вершинный буфер содержит шесть float; индексный — три u16.

```lmx
Triangle:
    position :[3][2]float [[-1.0 -1.0] [1.0 -1.0] [0.0 1.0]]
    index :[3]u16 [0 1 2]
```

<a id="family-buffers-lifetime"></a>
### Создание и освобождение хранилища

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `device` | Устройство, renderer, окно или дисплей, которому принадлежит ресурс. Передавайте ресурс вместе с создавшим его устройством. |
| `buffer`, `buffers`, `buf`, `transfer_buffer`, `memoryObjects`, `target` | Буфер или объект памяти. target выбирает привязанный буфер OpenGL; buffer/buf задаёт конкретный объект. transfer_buffer используется для обмена CPU↔GPU. |
| `createinfo`, `desc` | Описание размера, назначения и начального содержимого создаваемого буфера. |
| `offset`, `length`, `size` | Смещение и длина диапазона буфера в байтах. Массивы offsets/sizes задают отдельный диапазон для каждого подключаемого буфера. |
| `access`, `address`, `index`, `pname`, `n`, `user_data` | Режим доступа, адрес/индекс привязки, выбранное свойство или число создаваемых объектов. user_data передаётся выделителю памяти. |

- [`image.gpu\CreateGPUBuffer`](../../docs/core_catalog/bindings/image.lm2#L44115)

  Создает object buffer для использования в графических или вычислительных рабочих процессах.

  **Результат:** object buffer в случае успеха или NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_CreateGPUBuffer`](../../docs/core_catalog/bindings/image.lm2#L44115):**

  ```lm2
  image.gpu\sdl\CreateGPUBuffer(input_device input_createinfo)
  ```

  <a id="worked-capi_77f84acf5b8ac998"></a>
  **Пример на LMX · `SDL_CreateGPUBuffer`**

  Сохраним адрес, возвращённый `CreateGPUBuffer`, и проверим его перед обращением к данным.

  ```lm2
  address :@image.gpu\sdl\SDL_GPUBuffer image.gpu\sdl\CreateGPUBuffer(device createinfo)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Содержимое этого buffer не определено до тех пор, пока в него не будут записаны данные.

  Обратите внимание, что некоторые комбинации flag использования недействительны. Например, buffer не может иметь одновременно flag VERTEX и INDEX.

  Если вы используете flag STORAGE, данные в buffer должны соответствовать соглашениям о макете std140. На практике это означает, что вы должны убедиться, что field vec3 и vec4 выровнены по byte 16.

  Для лучшего понимания основных концепций и управления memory с помощью SDL GPU API,  вы можете обратиться к [этому сообщению в блоге] (https://moonside.games/posts/sdl-gpu-concepts-cycling/) .

  Существуют дополнительные свойства, которые можно предоставить с помощью `props`. Вот поддерживаемые свойства:

  - `SDL_PROP_GPU_BUFFER_CREATE_NAME_STRING`: имя, которое может отображаться в инструментах отладки.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_UploadToGPUBuffer
  са: SDL_DownloadFromGPUBuffer
  са: SDL_CopyGPUBufferToBuffer
  са: SDL_BindGPUVertexBuffers
  са: SDL_BindGPUIndexBuffer
  са: SDL_BindGPUVertexStorageBuffers
  са: SDL_BindGPUFragmentStorageBuffers
  са: SDL_DrawGPUPrimitivesIndirect
  са: SDL_DrawGPUIndexedPrimitivesIndirect
  са: SDL_BindGPUComputeStorageBuffers
  са: SDL_DispatchGPUComputeIndirect
  са: SDL_ReleaseGPUBuffer

  </details>

  **Реализация C:** [SDL_gpu.c:1378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-1378)

  Источник: [SDL_gpu.h:2854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2854) · [LMX adapter: image.lm2:44106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44106) · [SDL_gpu.h:2898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2898) · [LMX adapter: image.lm2:44106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44106)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_77f84acf5b8ac998).

  <a id="reading-method-capi_77f84acf5b8ac998"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\CreateGPUTransferBuffer`](../../docs/core_catalog/bindings/image.lm2#L44202)

  Создает buffer передачи, который будет использоваться при загрузке или загрузке графических ресурсов.

  **Результат:** buffer передачи в случае успеха или NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_CreateGPUTransferBuffer`](../../docs/core_catalog/bindings/image.lm2#L44202):**

  ```lm2
  image.gpu\sdl\CreateGPUTransferBuffer(input_device input_createinfo)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создание buffer загрузки может быть особенно дорогостоящим, поэтому рекомендуется использовать их повторно, если данные будут загружаться регулярно.

  Существуют дополнительные свойства, которые можно предоставить через `props`. Вот поддерживаемые свойства:

  - `SDL_PROP_GPU_TRANSFERBUFFER_CREATE_NAME_STRING`: имя, которое может отображаться в инструментах отладки.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_UploadToGPUBuffer
  са: SDL_DownloadFromGPUBuffer
  са: SDL_UploadToGPUTexture
  са: SDL_DownloadFromGPUTexture
  са: SDL_ReleaseGPUTransferBuffer

  </details>

  **Реализация C:** [SDL_gpu.c:1404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-1404)

  Источник: [SDL_gpu.h:2904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2904) · [LMX adapter: image.lm2:44192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44192) · [SDL_gpu.h:2931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2931) · [LMX adapter: image.lm2:44192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44192)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7524ffa2678a9fe6).

  <a id="reading-method-capi_7524ffa2678a9fe6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\ReleaseGPUBuffer`](../../docs/core_catalog/bindings/image.lm2#L43843)

  Освобождает указанный buffer, как только это становится безопасным.

  **Форма вызова [`SDL_ReleaseGPUBuffer`](../../docs/core_catalog/bindings/image.lm2#L43843):**

  ```lm2
  image.gpu\sdl\ReleaseGPUBuffer(input_device input_buffer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вы не должны ссылаться на buffer после вызова этой function.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gpu.c:1567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-1567)

  Источник: [SDL_gpu.h:3081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3081) · [LMX adapter: image.lm2:43836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43836) · [SDL_gpu.h:3091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3091) · [LMX adapter: image.lm2:43836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43836)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_441c7d3d762a7fae).

  <a id="reading-method-capi_441c7d3d762a7fae"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\ReleaseGPUTransferBuffer`](../../docs/core_catalog/bindings/image.lm2#L43968)

  Освобождает данный buffer передачи, как только это становится безопасным.

  **Форма вызова [`SDL_ReleaseGPUTransferBuffer`](../../docs/core_catalog/bindings/image.lm2#L43968):**

  ```lm2
  image.gpu\sdl\ReleaseGPUTransferBuffer(input_device input_transfer_buffer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вы не должны ссылаться на buffer передачи после вызова этой function.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gpu.c:1582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-1582)

  Источник: [SDL_gpu.h:3095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3095) · [LMX adapter: image.lm2:43961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43961) · [SDL_gpu.h:3105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3105) · [LMX adapter: image.lm2:43961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43961)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e55c8bd157e88948).

  <a id="reading-method-capi_e55c8bd157e88948"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBindBufferRangeNV`](../../docs/core_catalog/bindings/image.lm2#L23454)

  **Форма вызова [`glBindBufferRangeNV`](../../docs/core_catalog/bindings/image.lm2#L23454):**

  ```lm2
  image.gpu\sdl\glBindBufferRangeNV(input_target input_index input_buffer input_offset input_size)
  ```

  Источник: [SDL_opengl_glext.h:11731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11731) · [LMX adapter: image.lm2:23418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23418) · [glBindBufferRange.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindBufferRange.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b853f83725136947).

  <a id="reading-method-capi_b853f83725136947"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBufferAddressRangeNV`](../../docs/core_catalog/bindings/image.lm2#L23373)

  **Форма вызова [`glBufferAddressRangeNV`](../../docs/core_catalog/bindings/image.lm2#L23373):**

  ```lm2
  image.gpu\sdl\glBufferAddressRangeNV(input_pname input_index input_address input_length)
  ```

  Источник: [SDL_opengl_glext.h:11917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11917) · [LMX adapter: image.lm2:23362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23362) · [gl.xml:8292](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L8292)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7e0951551e1db50a).

  <a id="reading-method-capi_7e0951551e1db50a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glCreateBuffers`](../../docs/core_catalog/bindings/image.lm2#L28852)

  **Форма вызова [`glCreateBuffers`](../../docs/core_catalog/bindings/image.lm2#L28852):**

  ```lm2
  image.gpu\sdl\glCreateBuffers(input_n input_buffers)
  ```

  Источник: [SDL_opengl_glext.h:3024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3024) · [LMX adapter: image.lm2:28845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28845) · [glCreateBuffers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCreateBuffers.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_36ab071606b6ef69).

  <a id="reading-method-capi_36ab071606b6ef69"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glCreateMemoryObjectsEXT`](../../docs/core_catalog/bindings/image.lm2#L28978)

  **Форма вызова [`glCreateMemoryObjectsEXT`](../../docs/core_catalog/bindings/image.lm2#L28978):**

  ```lm2
  image.gpu\sdl\glCreateMemoryObjectsEXT(input_n input_memoryObjects)
  ```

  Источник: [SDL_opengl_glext.h:8078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8078) · [LMX adapter: image.lm2:28971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28971) · [gl.xml:10450](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10450)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_952bb512db8b7c97).

  <a id="reading-method-capi_952bb512db8b7c97"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDeleteBuffers`](../../docs/core_catalog/bindings/image.lm2#L29320)

  **Форма вызова [`glDeleteBuffers`](../../docs/core_catalog/bindings/image.lm2#L29320):**

  ```lm2
  image.gpu\sdl\glDeleteBuffers(input_n input_buffers)
  ```

  Источник: [SDL_opengl_glext.h:846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-846) · [LMX adapter: image.lm2:29313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29313) · [glDeleteBuffers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteBuffers.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cfd063f17ffe8780).

  <a id="reading-method-capi_cfd063f17ffe8780"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDeleteBuffersARB`](../../docs/core_catalog/bindings/image.lm2#L29326)

  **Форма вызова [`glDeleteBuffersARB`](../../docs/core_catalog/bindings/image.lm2#L29326):**

  ```lm2
  image.gpu\sdl\glDeleteBuffersARB(input_n input_buffers)
  ```

  Источник: [SDL_opengl_glext.h:5041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5041) · [LMX adapter: image.lm2:29313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29313) · [glDeleteBuffers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteBuffers.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1d5d87dc15c1abff).

  <a id="reading-method-capi_1d5d87dc15c1abff"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDeleteMemoryObjectsEXT`](../../docs/core_catalog/bindings/image.lm2#L29428)

  **Форма вызова [`glDeleteMemoryObjectsEXT`](../../docs/core_catalog/bindings/image.lm2#L29428):**

  ```lm2
  image.gpu\sdl\glDeleteMemoryObjectsEXT(input_n input_memoryObjects)
  ```

  Источник: [SDL_opengl_glext.h:8076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8076) · [LMX adapter: image.lm2:29421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29421) · [gl.xml:10770](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10770)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f870c951cb9b3fa5).

  <a id="reading-method-capi_f870c951cb9b3fa5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGenBuffers`](../../docs/core_catalog/bindings/image.lm2#L28858)

  **Форма вызова [`glGenBuffers`](../../docs/core_catalog/bindings/image.lm2#L28858):**

  ```lm2
  image.gpu\sdl\glGenBuffers(input_n input_buffers)
  ```

  Источник: [SDL_opengl_glext.h:847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-847) · [LMX adapter: image.lm2:28845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28845) · [glGenBuffers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenBuffers.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0f83c21b55219e16).

  <a id="reading-method-capi_0f83c21b55219e16"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGenBuffersARB`](../../docs/core_catalog/bindings/image.lm2#L28864)

  **Форма вызова [`glGenBuffersARB`](../../docs/core_catalog/bindings/image.lm2#L28864):**

  ```lm2
  image.gpu\sdl\glGenBuffersARB(input_n input_buffers)
  ```

  Источник: [SDL_opengl_glext.h:5042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5042) · [LMX adapter: image.lm2:28845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28845) · [glGenBuffers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenBuffers.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1dac2d27ef04b511).

  <a id="reading-method-capi_1dac2d27ef04b511"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMakeBufferNonResidentNV`](../../docs/core_catalog/bindings/image.lm2#L6242)

  **Форма вызова [`glMakeBufferNonResidentNV`](../../docs/core_catalog/bindings/image.lm2#L6242):**

  ```lm2
  image.gpu\sdl\glMakeBufferNonResidentNV(input_target)
  ```

  Источник: [SDL_opengl_glext.h:11393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11393) · [LMX adapter: image.lm2:6201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6201)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_17827773d5770bbe).

  <a id="reading-method-capi_17827773d5770bbe"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMakeBufferResidentNV`](../../docs/core_catalog/bindings/image.lm2#L6087)

  **Форма вызова [`glMakeBufferResidentNV`](../../docs/core_catalog/bindings/image.lm2#L6087):**

  ```lm2
  image.gpu\sdl\glMakeBufferResidentNV(input_target input_access)
  ```

  Источник: [SDL_opengl_glext.h:11392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11392) · [LMX adapter: image.lm2:6081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6081) · [gl.xml:17419](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17419)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8922f18610d19ab0).

  <a id="reading-method-capi_8922f18610d19ab0"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMakeNamedBufferNonResidentNV`](../../docs/core_catalog/bindings/image.lm2#L8767)

  **Форма вызова [`glMakeNamedBufferNonResidentNV`](../../docs/core_catalog/bindings/image.lm2#L8767):**

  ```lm2
  image.gpu\sdl\glMakeNamedBufferNonResidentNV(input_buffer)
  ```

  Источник: [SDL_opengl_glext.h:11396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11396) · [LMX adapter: image.lm2:8752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8752) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fe47f3f47089a124).

  <a id="reading-method-capi_fe47f3f47089a124"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMakeNamedBufferResidentNV`](../../docs/core_catalog/bindings/image.lm2#L30441)

  **Форма вызова [`glMakeNamedBufferResidentNV`](../../docs/core_catalog/bindings/image.lm2#L30441):**

  ```lm2
  image.gpu\sdl\glMakeNamedBufferResidentNV(input_buffer input_access)
  ```

  Источник: [SDL_opengl_glext.h:11395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11395) · [LMX adapter: image.lm2:30434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30434) · [gl.xml:17446](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17446)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7a18e5c6a159a947).

  <a id="reading-method-capi_7a18e5c6a159a947"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_alloc_buffer`](../../docs/core_catalog/bindings/image.lm2#L56042)

  отдельное распределение и инициализация ресурсов (для асинхронной настройки)

  **Форма вызова [`sg_alloc_buffer`](../../docs/core_catalog/bindings/image.lm2#L56042):**

  ```lm2
  image.gpu\sokol\sg_alloc_buffer()
  ```

  **Реализация в заголовке:** [sokol_gfx.h:28915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28915) · [LMX adapter: image.lm2:56036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56036)

  Источник: [sokol_gfx.h:6390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6390) · [LMX adapter: image.lm2:56036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56036) · [sokol_gfx.h:6391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6391) · [LMX adapter: image.lm2:56036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56036)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_09738acafa7e4d1a).

  <a id="reading-method-capi_09738acafa7e4d1a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_dealloc_buffer`](../../docs/core_catalog/bindings/image.lm2#L57147)

  **Форма вызова [`sg_dealloc_buffer`](../../docs/core_catalog/bindings/image.lm2#L57147):**

  ```lm2
  image.gpu\sokol\sg_dealloc_buffer(input_buf)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:28957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28957) · [LMX adapter: image.lm2:57143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57143)

  Источник: [sokol_gfx.h:6397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6397) · [LMX adapter: image.lm2:57143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57143)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_6b449d0d4ab9a9de).

  <a id="reading-method-capi_6b449d0d4ab9a9de"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_destroy_buffer`](../../docs/core_catalog/bindings/image.lm2#L57152)

  **Форма вызова [`sg_destroy_buffer`](../../docs/core_catalog/bindings/image.lm2#L57152):**

  ```lm2
  image.gpu\sokol\sg_destroy_buffer(input_buf)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29425) · [LMX adapter: image.lm2:57143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57143)

  Источник: [sokol_gfx.h:6303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6303) · [LMX adapter: image.lm2:57143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57143)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_9bd7737b5156b35f).

  <a id="reading-method-capi_9bd7737b5156b35f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_fail_buffer`](../../docs/core_catalog/bindings/image.lm2#L57157)

  **Форма вызова [`sg_fail_buffer`](../../docs/core_catalog/bindings/image.lm2#L57157):**

  ```lm2
  image.gpu\sokol\sg_fail_buffer(input_buf)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29215) · [LMX adapter: image.lm2:57143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57143)

  Источник: [sokol_gfx.h:6415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6415) · [LMX adapter: image.lm2:57143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57143)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_d956ef303da6b892).

  <a id="reading-method-capi_d956ef303da6b892"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_init_buffer`](../../docs/core_catalog/bindings/image.lm2#L55370)

  **Форма вызова [`sg_init_buffer`](../../docs/core_catalog/bindings/image.lm2#L55370):**

  ```lm2
  image.gpu\sokol\sg_init_buffer(input_buf input_desc)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29035) · [LMX adapter: image.lm2:55364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55364)

  Источник: [sokol_gfx.h:6403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6403) · [LMX adapter: image.lm2:55364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55364)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_7d6d9d0b4b33f8b5).

  <a id="reading-method-capi_7d6d9d0b4b33f8b5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_make_buffer`](../../docs/core_catalog/bindings/image.lm2#L56574)

  создание и уничтожение ресурсов

  **Форма вызова [`sg_make_buffer`](../../docs/core_catalog/bindings/image.lm2#L56574):**

  ```lm2
  image.gpu\sokol\sg_make_buffer(input_desc)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29335) · [LMX adapter: image.lm2:56568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56568)

  Источник: [sokol_gfx.h:6296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6296) · [LMX adapter: image.lm2:56568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56568) · [sokol_gfx.h:6297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6297) · [LMX adapter: image.lm2:56568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56568)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_0c6947c205901ea5).

  <a id="reading-method-capi_0c6947c205901ea5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_uninit_buffer`](../../docs/core_catalog/bindings/image.lm2#L57167)

  **Форма вызова [`sg_uninit_buffer`](../../docs/core_catalog/bindings/image.lm2#L57167):**

  ```lm2
  image.gpu\sokol\sg_uninit_buffer(input_buf)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29131) · [LMX adapter: image.lm2:57143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57143)

  Источник: [sokol_gfx.h:6409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6409) · [LMX adapter: image.lm2:57143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57143)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_3242ef4eec8c6ece).

  <a id="reading-method-capi_3242ef4eec8c6ece"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\smemtrack_alloc`](../../docs/core_catalog/bindings/image.lm2#L55498)

  **Форма вызова [`smemtrack_alloc`](../../docs/core_catalog/bindings/image.lm2#L55498):**

  ```lm2
  image.gpu\sokol\smemtrack_alloc(input_size input_user_data)
  ```

  **Реализация в заголовке:** [sokol_memtrack.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_memtrack.h&lang=ru#line-136) · [LMX adapter: image.lm2:55491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55491)

  Источник: [sokol_memtrack.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_memtrack.h&lang=ru#line-99) · [LMX adapter: image.lm2:55491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55491) · [sokol_memtrack.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_memtrack.h&lang=ru#line-99) · [LMX adapter: image.lm2:55491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55491)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_f062eb4c8d5d54b8).

  <a id="reading-method-capi_f062eb4c8d5d54b8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-buffers-mapping"></a>
### Отображение памяти и видимость записи

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `device` | Устройство, renderer, окно или дисплей, которому принадлежит ресурс. Передавайте ресурс вместе с создавшим его устройством. |
| `buffer`, `transfer_buffer`, `target` | Буфер или объект памяти. target выбирает привязанный буфер OpenGL; buffer/buf задаёт конкретный объект. transfer_buffer используется для обмена CPU↔GPU. |
| `offset`, `length` | Смещение и длина диапазона буфера в байтах. Массивы offsets/sizes задают отдельный диапазон для каждого подключаемого буфера. |
| `access` | Флаги чтения/записи и поведения отображения памяти. |
| `cycle` | Разрешение использовать новое хранилище SDL, если прежнее ещё занято GPU. |

- [`image.gpu\MapGPUTransferBuffer`](../../docs/core_catalog/bindings/image.lm2#L43992)

  Сопоставляет buffer передачи с address space приложения.

  **Результат:** адрес отображаемой буферной memory передачи или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_MapGPUTransferBuffer`](../../docs/core_catalog/bindings/image.lm2#L43992):**

  ```lm2
  image.gpu\sdl\MapGPUTransferBuffer(input_device input_transfer_buffer input_cycle)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вы должны отключить buffer передачи перед кодированием команд загрузки. memory принадлежит графическому драйверу — не вызывайте SDL_free() для возвращаемого pointer.

  Данные TransferBuffer

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gpu.c:2764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-2764)

  Источник: [SDL_gpu.c:2762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-2762) · [SDL_gpu.h:3865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3865) · [LMX adapter: image.lm2:43980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43980)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_80ed6ac73fcca6ba).

  <a id="reading-method-capi_80ed6ac73fcca6ba"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\UnmapGPUTransferBuffer`](../../docs/core_catalog/bindings/image.lm2#L43975)

  Отменяет сопоставление ранее сопоставленного buffer передачи.

  **Форма вызова [`SDL_UnmapGPUTransferBuffer`](../../docs/core_catalog/bindings/image.lm2#L43975):**

  ```lm2
  image.gpu\sdl\UnmapGPUTransferBuffer(input_device input_transfer_buffer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gpu.c:2782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-2782)

  Источник: [SDL_gpu.h:3885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3885) · [LMX adapter: image.lm2:43961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43961) · [SDL_gpu.h:3893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3893) · [LMX adapter: image.lm2:43961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43961)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_aa2d55653ef2a3d1).

  <a id="reading-method-capi_aa2d55653ef2a3d1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMapBuffer`](../../docs/core_catalog/bindings/image.lm2#L6100)

  **Форма вызова [`glMapBuffer`](../../docs/core_catalog/bindings/image.lm2#L6100):**

  ```lm2
  image.gpu\sdl\glMapBuffer(input_target input_access)
  ```

  Источник: [SDL_opengl_glext.h:852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-852) · [LMX adapter: image.lm2:6091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6091) · [glMapBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMapBuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9bd732a8d901f618).

  <a id="reading-method-capi_9bd732a8d901f618"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMapBufferARB`](../../docs/core_catalog/bindings/image.lm2#L6109)

  **Форма вызова [`glMapBufferARB`](../../docs/core_catalog/bindings/image.lm2#L6109):**

  ```lm2
  image.gpu\sdl\glMapBufferARB(input_target input_access)
  ```

  Источник: [SDL_opengl_glext.h:5047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5047) · [LMX adapter: image.lm2:6091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6091) · [glMapBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMapBuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_051b25fea48ed328).

  <a id="reading-method-capi_051b25fea48ed328"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMapBufferOES`](../../docs/core_catalog/bindings/image.lm2#L6122)

  **Форма вызова [`glMapBufferOES`](../../docs/core_catalog/bindings/image.lm2#L6122):**

  ```lm2
  image.gpu\sdl\glMapBufferOES(input_target input_access)
  ```

  Источник: [SDL_opengles2_gl2ext.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-427) · [LMX adapter: image.lm2:6113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6113) · [glMapBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMapBuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fedefc6d5a340c9c).

  <a id="reading-method-capi_fedefc6d5a340c9c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMapBufferRange`](../../docs/core_catalog/bindings/image.lm2#L20384)

  **Форма вызова [`glMapBufferRange`](../../docs/core_catalog/bindings/image.lm2#L20384):**

  ```lm2
  image.gpu\sdl\glMapBufferRange(input_target input_offset input_length input_access)
  ```

  Источник: [SDL_opengl_glext.h:1580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1580) · [LMX adapter: image.lm2:20371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20371) · [glMapBufferRange.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMapBufferRange.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_79923a5ab2f8fd8d).

  <a id="reading-method-capi_79923a5ab2f8fd8d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMapBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L20401)

  **Форма вызова [`glMapBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L20401):**

  ```lm2
  image.gpu\sdl\glMapBufferRangeEXT(input_target input_offset input_length input_access)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1531) · [LMX adapter: image.lm2:20388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20388) · [glMapBufferRange.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMapBufferRange.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c81b22cf7879f218).

  <a id="reading-method-capi_c81b22cf7879f218"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMapNamedBuffer`](../../docs/core_catalog/bindings/image.lm2#L30454)

  **Форма вызова [`glMapNamedBuffer`](../../docs/core_catalog/bindings/image.lm2#L30454):**

  ```lm2
  image.gpu\sdl\glMapNamedBuffer(input_buffer input_access)
  ```

  Источник: [SDL_opengl_glext.h:3031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3031) · [LMX adapter: image.lm2:30445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30445) · [glMapBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMapBuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_866cdbb133286881).

  <a id="reading-method-capi_866cdbb133286881"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMapNamedBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L30460)

  **Форма вызова [`glMapNamedBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L30460):**

  ```lm2
  image.gpu\sdl\glMapNamedBufferEXT(input_buffer input_access)
  ```

  Источник: [SDL_opengl_glext.h:7459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7459) · [LMX adapter: image.lm2:30445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30445) · [gl.xml:17635](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17635)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_84c8ac1de33ff440).

  <a id="reading-method-capi_84c8ac1de33ff440"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMapNamedBufferRange`](../../docs/core_catalog/bindings/image.lm2#L38451)

  **Форма вызова [`glMapNamedBufferRange`](../../docs/core_catalog/bindings/image.lm2#L38451):**

  ```lm2
  image.gpu\sdl\glMapNamedBufferRange(input_buffer input_offset input_length input_access)
  ```

  Источник: [SDL_opengl_glext.h:3032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3032) · [LMX adapter: image.lm2:38439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38439) · [glMapBufferRange.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMapBufferRange.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e340f5e3d925bd3f).

  <a id="reading-method-capi_e340f5e3d925bd3f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMapNamedBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L38459)

  **Форма вызова [`glMapNamedBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L38459):**

  ```lm2
  image.gpu\sdl\glMapNamedBufferRangeEXT(input_buffer input_offset input_length input_access)
  ```

  Источник: [SDL_opengl_glext.h:7571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7571) · [LMX adapter: image.lm2:38439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38439) · [gl.xml:17647](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17647)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8560dd68f8abb96e).

  <a id="reading-method-capi_8560dd68f8abb96e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMapObjectBufferATI`](../../docs/core_catalog/bindings/image.lm2#L8781)

  **Форма вызова [`glMapObjectBufferATI`](../../docs/core_catalog/bindings/image.lm2#L8781):**

  ```lm2
  image.gpu\sdl\glMapObjectBufferATI(input_buffer)
  ```

  Источник: [SDL_opengl_glext.h:6526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6526) · [LMX adapter: image.lm2:8776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8776) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d5afcda43dc99678).

  <a id="reading-method-capi_d5afcda43dc99678"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUnmapBuffer`](../../docs/core_catalog/bindings/image.lm2#L6175)

  **Форма вызова [`glUnmapBuffer`](../../docs/core_catalog/bindings/image.lm2#L6175):**

  ```lm2
  image.gpu\sdl\glUnmapBuffer(input_target)
  ```

  <a id="worked-capi_81367d1708aa3aee"></a>
  **Пример на LMX · `glUnmapBuffer`**

  Соберём входные данные для `glUnmapBuffer` в одном описании метода.

  ```lm2
  ReadGlUnmapBuffer:
      target :image.gpu\sdl\GLenum
      return: image.gpu\sdl\GLAPI_GLboolean_APIENTRY
      run:
          return: image.gpu\sdl\glUnmapBuffer(target)
  ```

  При вызове `run` получим значение типа `GLAPI_GLboolean_APIENTRY`. Его можно передать следующему методу с таким же типом входа.

  Источник: [SDL_opengl_glext.h:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-853) · [LMX adapter: image.lm2:6164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6164) · [glUnmapBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUnmapBuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_81367d1708aa3aee).

  <a id="reading-method-capi_81367d1708aa3aee"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUnmapBufferARB`](../../docs/core_catalog/bindings/image.lm2#L6181)

  **Форма вызова [`glUnmapBufferARB`](../../docs/core_catalog/bindings/image.lm2#L6181):**

  ```lm2
  image.gpu\sdl\glUnmapBufferARB(input_target)
  ```

  Источник: [SDL_opengl_glext.h:5048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5048) · [LMX adapter: image.lm2:6164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6164) · [glUnmapBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUnmapBuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_51a21921a34b5501).

  <a id="reading-method-capi_51a21921a34b5501"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUnmapBufferOES`](../../docs/core_catalog/bindings/image.lm2#L6276)

  **Форма вызова [`glUnmapBufferOES`](../../docs/core_catalog/bindings/image.lm2#L6276):**

  ```lm2
  image.gpu\sdl\glUnmapBufferOES(input_target)
  ```

  Источник: [SDL_opengles2_gl2ext.h:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-428) · [LMX adapter: image.lm2:6270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6270) · [glUnmapBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUnmapBuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b54b683b01700182).

  <a id="reading-method-capi_b54b683b01700182"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUnmapNamedBuffer`](../../docs/core_catalog/bindings/image.lm2#L8743)

  **Форма вызова [`glUnmapNamedBuffer`](../../docs/core_catalog/bindings/image.lm2#L8743):**

  ```lm2
  image.gpu\sdl\glUnmapNamedBuffer(input_buffer)
  ```

  Источник: [SDL_opengl_glext.h:3033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3033) · [LMX adapter: image.lm2:8718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8718) · [glUnmapBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glUnmapBuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d481ea84a5375a08).

  <a id="reading-method-capi_d481ea84a5375a08"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUnmapNamedBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L8748)

  **Форма вызова [`glUnmapNamedBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L8748):**

  ```lm2
  image.gpu\sdl\glUnmapNamedBufferEXT(input_buffer)
  ```

  Источник: [SDL_opengl_glext.h:7460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7460) · [LMX adapter: image.lm2:8718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8718) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_37ae7820f4a8b2a9).

  <a id="reading-method-capi_37ae7820f4a8b2a9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUnmapObjectBufferATI`](../../docs/core_catalog/bindings/image.lm2#L8772)

  **Форма вызова [`glUnmapObjectBufferATI`](../../docs/core_catalog/bindings/image.lm2#L8772):**

  ```lm2
  image.gpu\sdl\glUnmapObjectBufferATI(input_buffer)
  ```

  Источник: [SDL_opengl_glext.h:6527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6527) · [LMX adapter: image.lm2:8752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8752) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d564c4528c65dc86).

  <a id="reading-method-capi_d564c4528c65dc86"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-buffers-transfer"></a>
### Загрузка, копирование и чтение данных

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `buffer`, `target` | Буфер или объект памяти. target выбирает привязанный буфер OpenGL; buffer/buf задаёт конкретный объект. transfer_buffer используется для обмена CPU↔GPU. |
| `offset`, `length`, `size`, `readOffset`, `writeOffset` | Смещение и длина диапазона буфера в байтах. Массивы offsets/sizes задают отдельный диапазон для каждого подключаемого буфера. |
| `data`, `pointer`, `value` | Входные байты для загрузки, выходная память для чтения либо значение заполнения. |
| `copy_pass`, `source`, `destination`, `readBuffer`, `writeBuffer`, `readTarget`, `writeTarget` | Проход копирования и описания исходного/целевого диапазона либо два буфера OpenGL. |
| `desc`, `usage`, `format`, `internalformat`, `type` | Описание обновления, предполагаемое использование памяти и формат элементов для очистки буфера. |
| `drawbuffer`, `depth`, `stencil`, `mask`, `preserve` | Выбранная цель очистки, значения depth/stencil и маски очищаемых/сохраняемых компонентов. |
| `cycle`, `gpuMask`, `readGpu`, `writeGpuMask` | Разрешение сменить занятое хранилище SDL либо выбор исходного GPU и маска GPU назначения. |

- [`image.gpu\CopyGPUBufferToBuffer`](../../docs/core_catalog/bindings/image.lm2#L43684)

  Выполняет копирование из buffer в buffer.

  **Форма вызова [`SDL_CopyGPUBufferToBuffer`](../../docs/core_catalog/bindings/image.lm2#L43684):**

  ```lm2
  image.gpu\sdl\CopyGPUBufferToBuffer(input_copy_pass input_source input_destination input_size input_cycle)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта копия находится на временной шкале GPU. Вы можете предположить, что копирование завершилось в последующих командах.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gpu.c:2954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-2954)

  Источник: [SDL_gpu.h:3989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3989) · [LMX adapter: image.lm2:43672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43672) · [SDL_gpu.h:4004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4004) · [LMX adapter: image.lm2:43672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43672)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_692e1bf4183d0aef).

  <a id="reading-method-capi_692e1bf4183d0aef"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\DownloadFromGPUBuffer`](../../docs/core_catalog/bindings/image.lm2#L43698)

  Копирует данные из buffer в buffer передачи на временной шкале GPU.

  **Форма вызова [`SDL_DownloadFromGPUBuffer`](../../docs/core_catalog/bindings/image.lm2#L43698):**

  ```lm2
  image.gpu\sdl\DownloadFromGPUBuffer(input_copy_pass input_source input_destination)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Копирование этих данных не гарантируется до тех пор, пока не будет получен сигнал об ограничении command buffer.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gpu.c:3030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-3030)

  Источник: [SDL_gpu.h:4029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4029) · [LMX adapter: image.lm2:43689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43689) · [SDL_gpu.h:4041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4041) · [LMX adapter: image.lm2:43689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43689)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_82568af5b8b5044e).

  <a id="reading-method-capi_82568af5b8b5044e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\UploadToGPUBuffer`](../../docs/core_catalog/bindings/image.lm2#L43765)

  Загружает данные из buffer передачи в buffer.

  **Форма вызова [`SDL_UploadToGPUBuffer`](../../docs/core_catalog/bindings/image.lm2#L43765):**

  ```lm2
  image.gpu\sdl\UploadToGPUBuffer(input_copy_pass input_source input_destination input_cycle)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Загрузка происходит на временной шкале GPU. Вы можете предположить, что загрузка завершилась в последующих командах.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gpu.c:2865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-2865)

  Источник: [SDL_gpu.h:3939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3939) · [LMX adapter: image.lm2:43754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43754) · [SDL_gpu.h:3953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3953) · [LMX adapter: image.lm2:43754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43754)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0caa4e3b8fbb68cc).

  <a id="reading-method-capi_0caa4e3b8fbb68cc"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBufferData`](../../docs/core_catalog/bindings/image.lm2#L22144)

  **Форма вызова [`glBufferData`](../../docs/core_catalog/bindings/image.lm2#L22144):**

  ```lm2
  image.gpu\sdl\glBufferData(input_target input_size input_data input_usage)
  ```

  Источник: [SDL_opengl_glext.h:849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-849) · [LMX adapter: image.lm2:22129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22129) · [glBufferData.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBufferData.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2f74f8594e7c0757).

  <a id="reading-method-capi_2f74f8594e7c0757"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBufferDataARB`](../../docs/core_catalog/bindings/image.lm2#L22069)

  **Форма вызова [`glBufferDataARB`](../../docs/core_catalog/bindings/image.lm2#L22069):**

  ```lm2
  image.gpu\sdl\glBufferDataARB(input_target input_size input_data input_usage)
  ```

  Источник: [SDL_opengl_glext.h:5044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5044) · [LMX adapter: image.lm2:22055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22055) · [glBufferData.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBufferData.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a2317734e7ab310e).

  <a id="reading-method-capi_a2317734e7ab310e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L20473)

  **Форма вызова [`glBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L20473):**

  ```lm2
  image.gpu\sdl\glBufferSubData(input_target input_offset input_size input_data)
  ```

  Источник: [SDL_opengl_glext.h:850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-850) · [LMX adapter: image.lm2:20460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20460) · [glBufferSubData.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBufferSubData.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e15c070c16c72699).

  <a id="reading-method-capi_e15c070c16c72699"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBufferSubDataARB`](../../docs/core_catalog/bindings/image.lm2#L20292)

  **Форма вызова [`glBufferSubDataARB`](../../docs/core_catalog/bindings/image.lm2#L20292):**

  ```lm2
  image.gpu\sdl\glBufferSubDataARB(input_target input_offset input_size input_data)
  ```

  Источник: [SDL_opengl_glext.h:5045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5045) · [LMX adapter: image.lm2:20280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20280) · [glBufferSubData.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBufferSubData.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_db53cb9411dfd9a1).

  <a id="reading-method-capi_db53cb9411dfd9a1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glClearBufferData`](../../docs/core_catalog/bindings/image.lm2#L12888)

  **Форма вызова [`glClearBufferData`](../../docs/core_catalog/bindings/image.lm2#L12888):**

  ```lm2
  image.gpu\sdl\glClearBufferData(input_target input_internalformat input_format input_type input_data)
  ```

  Источник: [SDL_opengl_glext.h:2769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2769) · [LMX adapter: image.lm2:12876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12876) · [glClearBufferData.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClearBufferData.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_91f284104b4d8c25).

  <a id="reading-method-capi_91f284104b4d8c25"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glClearBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L14860)

  **Форма вызова [`glClearBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L14860):**

  ```lm2
  image.gpu\sdl\glClearBufferSubData(input_target input_internalformat input_offset input_size input_format input_type input_data)
  ```

  Источник: [SDL_opengl_glext.h:2770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2770) · [LMX adapter: image.lm2:14842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14842) · [glClearBufferSubData.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClearBufferSubData.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7cfe358bbd6e206b).

  <a id="reading-method-capi_7cfe358bbd6e206b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glClearBufferfi`](../../docs/core_catalog/bindings/image.lm2#L18904)

  **Форма вызова [`glClearBufferfi`](../../docs/core_catalog/bindings/image.lm2#L18904):**

  ```lm2
  image.gpu\sdl\glClearBufferfi(input_buffer input_drawbuffer input_depth input_stencil)
  ```

  Источник: [SDL_opengl_glext.h:1558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1558) · [LMX adapter: image.lm2:18893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18893) · [glClearBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClearBuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_90decbff6b338cc3).

  <a id="reading-method-capi_90decbff6b338cc3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glClearBufferfv`](../../docs/core_catalog/bindings/image.lm2#L20247)

  **Форма вызова [`glClearBufferfv`](../../docs/core_catalog/bindings/image.lm2#L20247):**

  ```lm2
  image.gpu\sdl\glClearBufferfv(input_buffer input_drawbuffer input_value)
  ```

  Источник: [SDL_opengl_glext.h:1557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1557) · [LMX adapter: image.lm2:20238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20238) · [glClearBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClearBuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_253d9869fd77013d).

  <a id="reading-method-capi_253d9869fd77013d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glClearBufferiv`](../../docs/core_catalog/bindings/image.lm2#L20261)

  **Форма вызова [`glClearBufferiv`](../../docs/core_catalog/bindings/image.lm2#L20261):**

  ```lm2
  image.gpu\sdl\glClearBufferiv(input_buffer input_drawbuffer input_value)
  ```

  Источник: [SDL_opengl_glext.h:1555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1555) · [LMX adapter: image.lm2:20252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20252) · [glClearBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClearBuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ea194af113bfaa7f).

  <a id="reading-method-capi_ea194af113bfaa7f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glClearBufferuiv`](../../docs/core_catalog/bindings/image.lm2#L20275)

  **Форма вызова [`glClearBufferuiv`](../../docs/core_catalog/bindings/image.lm2#L20275):**

  ```lm2
  image.gpu\sdl\glClearBufferuiv(input_buffer input_drawbuffer input_value)
  ```

  Источник: [SDL_opengl_glext.h:1556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1556) · [LMX adapter: image.lm2:20266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20266) · [glClearBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClearBuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f648def852e0a5d1).

  <a id="reading-method-capi_f648def852e0a5d1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glClearNamedBufferData`](../../docs/core_catalog/bindings/image.lm2#L31033)

  **Форма вызова [`glClearNamedBufferData`](../../docs/core_catalog/bindings/image.lm2#L31033):**

  ```lm2
  image.gpu\sdl\glClearNamedBufferData(input_buffer input_internalformat input_format input_type input_data)
  ```

  Источник: [SDL_opengl_glext.h:3029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3029) · [LMX adapter: image.lm2:31021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31021) · [glClearBufferData.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClearBufferData.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4c9a4513bf588ab0).

  <a id="reading-method-capi_4c9a4513bf588ab0"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glClearNamedBufferDataEXT`](../../docs/core_catalog/bindings/image.lm2#L31042)

  **Форма вызова [`glClearNamedBufferDataEXT`](../../docs/core_catalog/bindings/image.lm2#L31042):**

  ```lm2
  image.gpu\sdl\glClearNamedBufferDataEXT(input_buffer input_internalformat input_format input_type input_data)
  ```

  Источник: [SDL_opengl_glext.h:7574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7574) · [LMX adapter: image.lm2:31021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31021) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e5676be4bfaa478c).

  <a id="reading-method-capi_e5676be4bfaa478c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glClearNamedBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L32301)

  **Форма вызова [`glClearNamedBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L32301):**

  ```lm2
  image.gpu\sdl\glClearNamedBufferSubData(input_buffer input_internalformat input_offset input_size input_format input_type input_data)
  ```

  Источник: [SDL_opengl_glext.h:3030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3030) · [LMX adapter: image.lm2:32283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32283) · [glClearBufferSubData.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glClearBufferSubData.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_76d93ee571d7d437).

  <a id="reading-method-capi_76d93ee571d7d437"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glClearNamedBufferSubDataEXT`](../../docs/core_catalog/bindings/image.lm2#L32589)

  **Форма вызова [`glClearNamedBufferSubDataEXT`](../../docs/core_catalog/bindings/image.lm2#L32589):**

  ```lm2
  image.gpu\sdl\glClearNamedBufferSubDataEXT(input_buffer input_internalformat input_offset input_size input_format input_type input_data)
  ```

  Источник: [SDL_opengl_glext.h:7575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7575) · [LMX adapter: image.lm2:32574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32574) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2165ad84eaea964d).

  <a id="reading-method-capi_2165ad84eaea964d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glCopyBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L14818)

  **Форма вызова [`glCopyBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L14818):**

  ```lm2
  image.gpu\sdl\glCopyBufferSubData(input_readTarget input_writeTarget input_readOffset input_writeOffset input_size)
  ```

  Источник: [SDL_opengl_glext.h:1669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1669) · [LMX adapter: image.lm2:14803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14803) · [glCopyBufferSubData.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCopyBufferSubData.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f3907b19e8179781).

  <a id="reading-method-capi_f3907b19e8179781"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glCopyBufferSubDataNV`](../../docs/core_catalog/bindings/image.lm2#L14837)

  **Форма вызова [`glCopyBufferSubDataNV`](../../docs/core_catalog/bindings/image.lm2#L14837):**

  ```lm2
  image.gpu\sdl\glCopyBufferSubDataNV(input_readTarget input_writeTarget input_readOffset input_writeOffset input_size)
  ```

  Источник: [SDL_opengles2_gl2ext.h:2729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-2729) · [LMX adapter: image.lm2:14822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14822) · [glCopyBufferSubData.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCopyBufferSubData.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0a3d97bc458d491e).

  <a id="reading-method-capi_0a3d97bc458d491e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glCopyNamedBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L41177)

  **Форма вызова [`glCopyNamedBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L41177):**

  ```lm2
  image.gpu\sdl\glCopyNamedBufferSubData(input_readBuffer input_writeBuffer input_readOffset input_writeOffset input_size)
  ```

  Источник: [SDL_opengl_glext.h:3028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3028) · [LMX adapter: image.lm2:41163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41163) · [glCopyBufferSubData.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCopyBufferSubData.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1f66dcbac21cf5af).

  <a id="reading-method-capi_1f66dcbac21cf5af"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L20491)

  **Форма вызова [`glGetBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L20491):**

  ```lm2
  image.gpu\sdl\glGetBufferSubData(input_target input_offset input_size input_data)
  ```

  Источник: [SDL_opengl_glext.h:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-851) · [LMX adapter: image.lm2:20478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20478) · [glGetBufferSubData.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetBufferSubData.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5085c5e49c6a3cae).

  <a id="reading-method-capi_5085c5e49c6a3cae"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetBufferSubDataARB`](../../docs/core_catalog/bindings/image.lm2#L20309)

  **Форма вызова [`glGetBufferSubDataARB`](../../docs/core_catalog/bindings/image.lm2#L20309):**

  ```lm2
  image.gpu\sdl\glGetBufferSubDataARB(input_target input_offset input_size input_data)
  ```

  Источник: [SDL_opengl_glext.h:5046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5046) · [LMX adapter: image.lm2:20297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20297) · [glGetBufferSubData.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetBufferSubData.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8d210299b166ccc0).

  <a id="reading-method-capi_8d210299b166ccc0"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetNamedBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L38564)

  **Форма вызова [`glGetNamedBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L38564):**

  ```lm2
  image.gpu\sdl\glGetNamedBufferSubData(input_buffer input_offset input_size input_data)
  ```

  Источник: [SDL_opengl_glext.h:3038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3038) · [LMX adapter: image.lm2:38552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38552) · [glGetBufferSubData.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetBufferSubData.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7fc22438e668962c).

  <a id="reading-method-capi_7fc22438e668962c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetNamedBufferSubDataEXT`](../../docs/core_catalog/bindings/image.lm2#L38572)

  **Форма вызова [`glGetNamedBufferSubDataEXT`](../../docs/core_catalog/bindings/image.lm2#L38572):**

  ```lm2
  image.gpu\sdl\glGetNamedBufferSubDataEXT(input_buffer input_offset input_size input_data)
  ```

  Источник: [SDL_opengl_glext.h:7463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7463) · [LMX adapter: image.lm2:38552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38552) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cd69fbba12534719).

  <a id="reading-method-capi_cd69fbba12534719"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glInvalidateBufferData`](../../docs/core_catalog/bindings/image.lm2#L8762)

  **Форма вызова [`glInvalidateBufferData`](../../docs/core_catalog/bindings/image.lm2#L8762):**

  ```lm2
  image.gpu\sdl\glInvalidateBufferData(input_buffer)
  ```

  <a id="worked-capi_10695ceda5970bbf"></a>
  **Пример на LMX · `glInvalidateBufferData`**

  Посчитаем вызовы `glInvalidateBufferData` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image.gpu\sdl\glInvalidateBufferData(buffer)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl_glext.h:2780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2780) · [LMX adapter: image.lm2:8752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8752) · [glInvalidateBufferData.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glInvalidateBufferData.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_10695ceda5970bbf).

  <a id="reading-method-capi_10695ceda5970bbf"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glInvalidateBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L38434)

  **Форма вызова [`glInvalidateBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L38434):**

  ```lm2
  image.gpu\sdl\glInvalidateBufferSubData(input_buffer input_offset input_length)
  ```

  Источник: [SDL_opengl_glext.h:2779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2779) · [LMX adapter: image.lm2:38411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38411) · [glInvalidateBufferSubData.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glInvalidateBufferSubData.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_591c453eae93e322).

  <a id="reading-method-capi_591c453eae93e322"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glLGPUNamedBufferSubDataNVX`](../../docs/core_catalog/bindings/image.lm2#L12102)

  **Форма вызова [`glLGPUNamedBufferSubDataNVX`](../../docs/core_catalog/bindings/image.lm2#L12102):**

  ```lm2
  image.gpu\sdl\glLGPUNamedBufferSubDataNVX(input_gpuMask input_buffer input_offset input_size input_data)
  ```

  Источник: [SDL_opengl_glext.h:9830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9830) · [LMX adapter: image.lm2:12089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12089) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_afe623c07eb405b6).

  <a id="reading-method-capi_afe623c07eb405b6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMulticastBufferSubDataNV`](../../docs/core_catalog/bindings/image.lm2#L12111)

  **Форма вызова [`glMulticastBufferSubDataNV`](../../docs/core_catalog/bindings/image.lm2#L12111):**

  ```lm2
  image.gpu\sdl\glMulticastBufferSubDataNV(input_gpuMask input_buffer input_offset input_size input_data)
  ```

  Источник: [SDL_opengl_glext.h:10448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10448) · [LMX adapter: image.lm2:12089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12089) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_390f5eea369c2daf).

  <a id="reading-method-capi_390f5eea369c2daf"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMulticastCopyBufferSubDataNV`](../../docs/core_catalog/bindings/image.lm2#L30079)

  **Форма вызова [`glMulticastCopyBufferSubDataNV`](../../docs/core_catalog/bindings/image.lm2#L30079):**

  ```lm2
  image.gpu\sdl\glMulticastCopyBufferSubDataNV(input_readGpu input_writeGpuMask input_readBuffer input_writeBuffer input_readOffset input_writeOffset input_size)
  ```

  Источник: [SDL_opengl_glext.h:10449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10449) · [LMX adapter: image.lm2:30064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30064) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ad89aab5f967cc66).

  <a id="reading-method-capi_ad89aab5f967cc66"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNamedBufferData`](../../docs/core_catalog/bindings/image.lm2#L40078)

  **Форма вызова [`glNamedBufferData`](../../docs/core_catalog/bindings/image.lm2#L40078):**

  ```lm2
  image.gpu\sdl\glNamedBufferData(input_buffer input_size input_data input_usage)
  ```

  Источник: [SDL_opengl_glext.h:3026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3026) · [LMX adapter: image.lm2:40064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40064) · [glBufferData.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBufferData.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7b7a18e929145aa9).

  <a id="reading-method-capi_7b7a18e929145aa9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNamedBufferDataEXT`](../../docs/core_catalog/bindings/image.lm2#L40086)

  **Форма вызова [`glNamedBufferDataEXT`](../../docs/core_catalog/bindings/image.lm2#L40086):**

  ```lm2
  image.gpu\sdl\glNamedBufferDataEXT(input_buffer input_size input_data input_usage)
  ```

  Источник: [SDL_opengl_glext.h:7457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7457) · [LMX adapter: image.lm2:40064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40064) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4601663eb41a3839).

  <a id="reading-method-capi_4601663eb41a3839"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNamedBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L38538)

  **Форма вызова [`glNamedBufferSubData`](../../docs/core_catalog/bindings/image.lm2#L38538):**

  ```lm2
  image.gpu\sdl\glNamedBufferSubData(input_buffer input_offset input_size input_data)
  ```

  Источник: [SDL_opengl_glext.h:3027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3027) · [LMX adapter: image.lm2:38526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38526) · [glBufferSubData.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBufferSubData.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1fd1d16fc0016fc1).

  <a id="reading-method-capi_1fd1d16fc0016fc1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNamedBufferSubDataEXT`](../../docs/core_catalog/bindings/image.lm2#L38547)

  **Форма вызова [`glNamedBufferSubDataEXT`](../../docs/core_catalog/bindings/image.lm2#L38547):**

  ```lm2
  image.gpu\sdl\glNamedBufferSubDataEXT(input_buffer input_offset input_size input_data)
  ```

  Источник: [SDL_opengl_glext.h:7458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7458) · [LMX adapter: image.lm2:38526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38526) · [glBufferSubData.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBufferSubData.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4b2e141feff18d01).

  <a id="reading-method-capi_4b2e141feff18d01"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNamedCopyBufferSubDataEXT`](../../docs/core_catalog/bindings/image.lm2#L41186)

  **Форма вызова [`glNamedCopyBufferSubDataEXT`](../../docs/core_catalog/bindings/image.lm2#L41186):**

  ```lm2
  image.gpu\sdl\glNamedCopyBufferSubDataEXT(input_readBuffer input_writeBuffer input_readOffset input_writeOffset input_size)
  ```

  Источник: [SDL_opengl_glext.h:7546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7546) · [LMX adapter: image.lm2:41163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41163) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5a19c1b060315806).

  <a id="reading-method-capi_5a19c1b060315806"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUpdateObjectBufferATI`](../../docs/core_catalog/bindings/image.lm2#L41233)

  **Форма вызова [`glUpdateObjectBufferATI`](../../docs/core_catalog/bindings/image.lm2#L41233):**

  ```lm2
  image.gpu\sdl\glUpdateObjectBufferATI(input_buffer input_offset input_size input_pointer input_preserve)
  ```

  Источник: [SDL_opengl_glext.h:6636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6636) · [LMX adapter: image.lm2:41221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41221) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7390f686c32ecfdc).

  <a id="reading-method-capi_7390f686c32ecfdc"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glUploadGpuMaskNVX`](../../docs/core_catalog/bindings/image.lm2#L4739)

  **Форма вызова [`glUploadGpuMaskNVX`](../../docs/core_catalog/bindings/image.lm2#L4739):**

  ```lm2
  image.gpu\sdl\glUploadGpuMaskNVX(input_mask)
  ```

  Источник: [SDL_opengl_glext.h:9813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9813) · [LMX adapter: image.lm2:4709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4709) · [gl.xml:26657](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L26657)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_233ec741161c253f).

  <a id="reading-method-capi_233ec741161c253f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_copy_buffer_to_buffer`](../../docs/core_catalog/bindings/image.lm2#L56594)

  **Форма вызова [`sg_copy_buffer_to_buffer`](../../docs/core_catalog/bindings/image.lm2#L56594):**

  ```lm2
  image.gpu\sokol\sg_copy_buffer_to_buffer(input_desc)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30002) · [LMX adapter: image.lm2:56589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56589)

  Источник: [sokol_gfx.h:6334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6334) · [LMX adapter: image.lm2:56589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56589)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_d8914ac9086374e8).

  <a id="reading-method-capi_d8914ac9086374e8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-buffers-binding"></a>
### Подключение буферов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `buffer`, `buffers`, `target` | Буфер или объект памяти. target выбирает привязанный буфер OpenGL; buffer/buf задаёт конкретный объект. transfer_buffer используется для обмена CPU↔GPU. |
| `offset`, `offsets`, `size`, `sizes` | Смещение и длина диапазона буфера в байтах. Массивы offsets/sizes задают отдельный диапазон для каждого подключаемого буфера. |
| `compute_pass`, `render_pass`, `vaobj` | Вычислительный/графический проход или vertex array, в котором меняются привязки. |
| `binding`, `bindingindex`, `bindings`, `index`, `first`, `first_slot`, `count`, `num_bindings` | Номер привязки, начальный слот и количество последовательных привязок. bindings содержит их описания. |
| `storage_buffers` | Массив подключаемых storage-буферов. |
| `stride`, `strides`, `index_element_size` | Шаг записей вершин в байтах; index_element_size выбирает ширину индекса при индексированном рисовании. |

- [`image.gpu\BindGPUComputeStorageBuffers`](../../docs/core_catalog/bindings/image.lm2#L43609)

  Привязывает buffer хранения только для чтения для использования в вычислительном конвейере.

  **Форма вызова [`SDL_BindGPUComputeStorageBuffers`](../../docs/core_catalog/bindings/image.lm2#L43609):**

  ```lm2
  image.gpu\sdl\BindGPUComputeStorageBuffers(input_compute_pass input_first_slot input_storage_buffers input_num_bindings)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эти buffer должны быть созданы с помощью SDL_GPU_BUFFERUSAGE_COMPUTE_STORAGE_READ.

  Убедитесь, что ваш shader настроен в соответствии с требованиями, описанными в SDL_CreateGPUComputePipeline().

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateGPUComputePipeline

  </details>

  **Реализация C:** [SDL_gpu.c:2653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-2653)

  Источник: [SDL_gpu.h:3777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3777) · [LMX adapter: image.lm2:43598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43598) · [SDL_gpu.h:3795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3795) · [LMX adapter: image.lm2:43598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43598)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a415fb31dbba7f01).

  <a id="reading-method-capi_a415fb31dbba7f01"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\BindGPUFragmentStorageBuffers`](../../docs/core_catalog/bindings/image.lm2#L44263)

  Связывает buffer хранения для использования во фрагментном shader.

  **Форма вызова [`SDL_BindGPUFragmentStorageBuffers`](../../docs/core_catalog/bindings/image.lm2#L44263):**

  ```lm2
  image.gpu\sdl\BindGPUFragmentStorageBuffers(input_render_pass input_first_slot input_storage_buffers input_num_bindings)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эти buffer должны быть созданы с помощью SDL_GPU_BUFFERUSAGE_GRAPHICS_STORAGE_READ.

  Убедитесь, что ваш shader настроен в соответствии с требованиями, описанными в SDL_CreateGPUShader().

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateGPUShader

  </details>

  **Реализация C:** [SDL_gpu.c:2289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-2289)

  Источник: [SDL_gpu.h:3523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3523) · [LMX adapter: image.lm2:44252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44252) · [SDL_gpu.h:3541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3541) · [LMX adapter: image.lm2:44252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44252)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2e9009618ccdc9b4).

  <a id="reading-method-capi_2e9009618ccdc9b4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\BindGPUIndexBuffer`](../../docs/core_catalog/bindings/image.lm2#L44401)

  Связывает buffer index с command buffer для использования при последующих вызовах отрисовки.

  **Форма вызова [`SDL_BindGPUIndexBuffer`](../../docs/core_catalog/bindings/image.lm2#L44401):**

  ```lm2
  image.gpu\sdl\BindGPUIndexBuffer(input_render_pass input_binding input_index_element_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gpu.c:2060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-2060)

  Источник: [SDL_gpu.h:3373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3373) · [LMX adapter: image.lm2:44392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44392) · [SDL_gpu.h:3384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3384) · [LMX adapter: image.lm2:44392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44392)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_69a60db64f81fcd7).

  <a id="reading-method-capi_69a60db64f81fcd7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\BindGPUVertexBuffers`](../../docs/core_catalog/bindings/image.lm2#L44314)

  Связывает vertex buffer с командным buffer для использования при последующих вызовах отрисовки.

  **Форма вызова [`SDL_BindGPUVertexBuffers`](../../docs/core_catalog/bindings/image.lm2#L44314):**

  ```lm2
  image.gpu\sdl\BindGPUVertexBuffers(input_render_pass input_first_slot input_bindings input_num_bindings)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gpu.c:2030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-2030)

  Источник: [SDL_gpu.h:3355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3355) · [LMX adapter: image.lm2:44302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44302) · [SDL_gpu.h:3367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3367) · [LMX adapter: image.lm2:44302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44302)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ad303fe6e29a667d).

  <a id="reading-method-capi_ad303fe6e29a667d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\BindGPUVertexStorageBuffers`](../../docs/core_catalog/bindings/image.lm2#L44272)

  Связывает buffer хранения для использования в вершинном shader.

  **Форма вызова [`SDL_BindGPUVertexStorageBuffers`](../../docs/core_catalog/bindings/image.lm2#L44272):**

  ```lm2
  image.gpu\sdl\BindGPUVertexStorageBuffers(input_render_pass input_first_slot input_storage_buffers input_num_bindings)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эти buffer должны быть созданы с помощью SDL_GPU_BUFFERUSAGE_GRAPHICS_STORAGE_READ.

  Убедитесь, что ваш shader настроен в соответствии с требованиями, описанными в SDL_CreateGPUShader().

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateGPUShader

  </details>

  **Реализация C:** [SDL_gpu.c:2170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-2170)

  Источник: [SDL_gpu.h:3444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3444) · [LMX adapter: image.lm2:44252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44252) · [SDL_gpu.h:3462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3462) · [LMX adapter: image.lm2:44252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44252)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3c17fbe15241a012).

  <a id="reading-method-capi_3c17fbe15241a012"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBindBuffer`](../../docs/core_catalog/bindings/image.lm2#L22278)

  **Форма вызова [`glBindBuffer`](../../docs/core_catalog/bindings/image.lm2#L22278):**

  ```lm2
  image.gpu\sdl\glBindBuffer(input_target input_buffer)
  ```

  <a id="worked-capi_ddaf448ccc0c107a"></a>
  **Пример на LMX · `glBindBuffer`**

  Вызовем `glBindBuffer` только при изменении настроек.

  ```lm2
  if: settingsChanged
      image.gpu\sdl\glBindBuffer(target buffer)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  Источник: [SDL_opengl_glext.h:845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-845) · [LMX adapter: image.lm2:22270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22270) · [glBindBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindBuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ddaf448ccc0c107a).

  <a id="reading-method-capi_ddaf448ccc0c107a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBindBufferARB`](../../docs/core_catalog/bindings/image.lm2#L22285)

  **Форма вызова [`glBindBufferARB`](../../docs/core_catalog/bindings/image.lm2#L22285):**

  ```lm2
  image.gpu\sdl\glBindBufferARB(input_target input_buffer)
  ```

  Источник: [SDL_opengl_glext.h:5040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5040) · [LMX adapter: image.lm2:22270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22270) · [glBindBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindBuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3cc5f8141b2277f1).

  <a id="reading-method-capi_3cc5f8141b2277f1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBindBufferBase`](../../docs/core_catalog/bindings/image.lm2#L23308)

  **Форма вызова [`glBindBufferBase`](../../docs/core_catalog/bindings/image.lm2#L23308):**

  ```lm2
  image.gpu\sdl\glBindBufferBase(input_target input_index input_buffer)
  ```

  Источник: [SDL_opengl_glext.h:1511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1511) · [LMX adapter: image.lm2:23299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23299) · [glBindBufferBase.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindBufferBase.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c67f01f31b05aaca).

  <a id="reading-method-capi_c67f01f31b05aaca"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBindBufferBaseEXT`](../../docs/core_catalog/bindings/image.lm2#L23316)

  **Форма вызова [`glBindBufferBaseEXT`](../../docs/core_catalog/bindings/image.lm2#L23316):**

  ```lm2
  image.gpu\sdl\glBindBufferBaseEXT(input_target input_index input_buffer)
  ```

  Источник: [SDL_opengl_glext.h:9026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9026) · [LMX adapter: image.lm2:23299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23299) · [glBindBufferBase.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindBufferBase.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_49e01d0591f93cb8).

  <a id="reading-method-capi_49e01d0591f93cb8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBindBufferBaseNV`](../../docs/core_catalog/bindings/image.lm2#L23324)

  **Форма вызова [`glBindBufferBaseNV`](../../docs/core_catalog/bindings/image.lm2#L23324):**

  ```lm2
  image.gpu\sdl\glBindBufferBaseNV(input_target input_index input_buffer)
  ```

  Источник: [SDL_opengl_glext.h:11733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11733) · [LMX adapter: image.lm2:23299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23299) · [glBindBufferBase.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindBufferBase.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bcf05fc75ffe1877).

  <a id="reading-method-capi_bcf05fc75ffe1877"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBindBufferOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L23405)

  **Форма вызова [`glBindBufferOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L23405):**

  ```lm2
  image.gpu\sdl\glBindBufferOffsetEXT(input_target input_index input_buffer input_offset)
  ```

  Источник: [SDL_opengl_glext.h:9025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9025) · [LMX adapter: image.lm2:23395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23395) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3a1060788f0972c9).

  <a id="reading-method-capi_3a1060788f0972c9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBindBufferOffsetNV`](../../docs/core_catalog/bindings/image.lm2#L23413)

  **Форма вызова [`glBindBufferOffsetNV`](../../docs/core_catalog/bindings/image.lm2#L23413):**

  ```lm2
  image.gpu\sdl\glBindBufferOffsetNV(input_target input_index input_buffer input_offset)
  ```

  Источник: [SDL_opengl_glext.h:11732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11732) · [LMX adapter: image.lm2:23395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23395) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fbfccaae41c008d0).

  <a id="reading-method-capi_fbfccaae41c008d0"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBindBufferRange`](../../docs/core_catalog/bindings/image.lm2#L23432)

  **Форма вызова [`glBindBufferRange`](../../docs/core_catalog/bindings/image.lm2#L23432):**

  ```lm2
  image.gpu\sdl\glBindBufferRange(input_target input_index input_buffer input_offset input_size)
  ```

  Источник: [SDL_opengl_glext.h:1510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1510) · [LMX adapter: image.lm2:23418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23418) · [glBindBufferRange.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindBufferRange.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a154775c17e71c5d).

  <a id="reading-method-capi_a154775c17e71c5d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBindBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L23443)

  **Форма вызова [`glBindBufferRangeEXT`](../../docs/core_catalog/bindings/image.lm2#L23443):**

  ```lm2
  image.gpu\sdl\glBindBufferRangeEXT(input_target input_index input_buffer input_offset input_size)
  ```

  Источник: [SDL_opengl_glext.h:9024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9024) · [LMX adapter: image.lm2:23418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23418) · [glBindBufferRange.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindBufferRange.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e8d15d68077a92bc).

  <a id="reading-method-capi_e8d15d68077a92bc"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBindBuffersBase`](../../docs/core_catalog/bindings/image.lm2#L23224)

  **Форма вызова [`glBindBuffersBase`](../../docs/core_catalog/bindings/image.lm2#L23224):**

  ```lm2
  image.gpu\sdl\glBindBuffersBase(input_target input_first input_count input_buffers)
  ```

  Источник: [SDL_opengl_glext.h:2849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2849) · [LMX adapter: image.lm2:23211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23211) · [glBindBuffersBase.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindBuffersBase.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ffe7af7d94b56abf).

  <a id="reading-method-capi_ffe7af7d94b56abf"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBindBuffersRange`](../../docs/core_catalog/bindings/image.lm2#L23267)

  **Форма вызова [`glBindBuffersRange`](../../docs/core_catalog/bindings/image.lm2#L23267):**

  ```lm2
  image.gpu\sdl\glBindBuffersRange(input_target input_first input_count input_buffers input_offsets input_sizes)
  ```

  Источник: [SDL_opengl_glext.h:2850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2850) · [LMX adapter: image.lm2:23252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23252) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2f7ecb04a885c489).

  <a id="reading-method-capi_2f7ecb04a885c489"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBindVertexBuffer`](../../docs/core_catalog/bindings/image.lm2#L41201)

  **Форма вызова [`glBindVertexBuffer`](../../docs/core_catalog/bindings/image.lm2#L41201):**

  ```lm2
  image.gpu\sdl\glBindVertexBuffer(input_bindingindex input_buffer input_offset input_stride)
  ```

  Источник: [SDL_opengl_glext.h:2796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2796) · [LMX adapter: image.lm2:41191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41191) · [glBindVertexBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindVertexBuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_540ebc6faecd7b93).

  <a id="reading-method-capi_540ebc6faecd7b93"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBindVertexBuffers`](../../docs/core_catalog/bindings/image.lm2#L39982)

  **Форма вызова [`glBindVertexBuffers`](../../docs/core_catalog/bindings/image.lm2#L39982):**

  ```lm2
  image.gpu\sdl\glBindVertexBuffers(input_first input_count input_buffers input_offsets input_strides)
  ```

  Источник: [SDL_opengl_glext.h:2854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2854) · [LMX adapter: image.lm2:39969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39969) · [glBindVertexBuffers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindVertexBuffers.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cfcb1aebec44a4b1).

  <a id="reading-method-capi_cfcb1aebec44a4b1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexArrayBindVertexBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L41624)

  **Форма вызова [`glVertexArrayBindVertexBufferEXT`](../../docs/core_catalog/bindings/image.lm2#L41624):**

  ```lm2
  image.gpu\sdl\glVertexArrayBindVertexBufferEXT(input_vaobj input_bindingindex input_buffer input_offset input_stride)
  ```

  Источник: [SDL_opengl_glext.h:7601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7601) · [LMX adapter: image.lm2:41613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41613) · [gl.xml:27088](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L27088)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dad9ba31cc4c1a3f).

  <a id="reading-method-capi_dad9ba31cc4c1a3f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-buffers-query"></a>
### Параметры и состояние буфера

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `buffer`, `buffers`, `memoryObject`, `memory`, `target` | Буфер или объект памяти. target выбирает привязанный буфер OpenGL; buffer/buf задаёт конкретный объект. transfer_buffer используется для обмена CPU↔GPU. |
| `pname`, `params` | pname/attribute выбирает свойство. В Set/Parameter передаётся новое значение; Get/Query записывает результат в выходной параметр. |
| `program`, `bufferIndex`, `first`, `count`, `maxBuffers`, `numBuffers` | Программа/индекс привязки либо диапазон запросов. maxBuffers ограничивает выходной массив, numBuffers возвращает фактическое число буферов. |

- [`image.gpu\glExtGetBufferPointervQCOM`](../../docs/core_catalog/bindings/image.lm2#L26046)

  **Форма вызова [`glExtGetBufferPointervQCOM`](../../docs/core_catalog/bindings/image.lm2#L26046):**

  ```lm2
  image.gpu\sdl\glExtGetBufferPointervQCOM(input_target input_params)
  ```

  Источник: [SDL_opengles2_gl2ext.h:3865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3865) · [LMX adapter: image.lm2:26039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26039)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c79a8b75c0bdd1d9).

  <a id="reading-method-capi_c79a8b75c0bdd1d9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glExtGetBuffersQCOM`](../../docs/core_catalog/bindings/image.lm2#L43361)

  **Форма вызова [`glExtGetBuffersQCOM`](../../docs/core_catalog/bindings/image.lm2#L43361):**

  ```lm2
  image.gpu\sdl\glExtGetBuffersQCOM(input_buffers input_maxBuffers input_numBuffers)
  ```

  Источник: [SDL_opengles2_gl2ext.h:3859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3859) · [LMX adapter: image.lm2:43352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43352) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_83f842c2a21bf5da).

  <a id="reading-method-capi_83f842c2a21bf5da"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetActiveAtomicCounterBufferiv`](../../docs/core_catalog/bindings/image.lm2#L40633)

  **Форма вызова [`glGetActiveAtomicCounterBufferiv`](../../docs/core_catalog/bindings/image.lm2#L40633):**

  ```lm2
  image.gpu\sdl\glGetActiveAtomicCounterBufferiv(input_program input_bufferIndex input_pname input_params)
  ```

  <a id="worked-capi_69ab219cf0b05cf3"></a>
  **Пример на LMX · `glGetActiveAtomicCounterBufferiv`**

  Посчитаем вызовы `glGetActiveAtomicCounterBufferiv` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image.gpu\sdl\glGetActiveAtomicCounterBufferiv(program bufferIndex pname params)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl_glext.h:2452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2452) · [LMX adapter: image.lm2:40623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40623) · [glGetActiveAtomicCounterBufferiv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetActiveAtomicCounterBufferiv.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_69ab219cf0b05cf3).

  <a id="reading-method-capi_69ab219cf0b05cf3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetBufferParameteri64v`](../../docs/core_catalog/bindings/image.lm2#L16730)

  **Форма вызова [`glGetBufferParameteri64v`](../../docs/core_catalog/bindings/image.lm2#L16730):**

  ```lm2
  image.gpu\sdl\glGetBufferParameteri64v(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:1782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1782) · [LMX adapter: image.lm2:16721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16721) · [glGetBufferParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetBufferParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4d2ee86d85fb7847).

  <a id="reading-method-capi_4d2ee86d85fb7847"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetBufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L16409)

  **Форма вызова [`glGetBufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L16409):**

  ```lm2
  image.gpu\sdl\glGetBufferParameteriv(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-854) · [LMX adapter: image.lm2:16400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16400) · [glGetBufferParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetBufferParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ca110b8f409163a2).

  <a id="reading-method-capi_ca110b8f409163a2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetBufferParameterivARB`](../../docs/core_catalog/bindings/image.lm2#L16417)

  **Форма вызова [`glGetBufferParameterivARB`](../../docs/core_catalog/bindings/image.lm2#L16417):**

  ```lm2
  image.gpu\sdl\glGetBufferParameterivARB(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:5049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5049) · [LMX adapter: image.lm2:16400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16400) · [glGetBufferParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetBufferParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1b51374221903472).

  <a id="reading-method-capi_1b51374221903472"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetBufferParameterui64vNV`](../../docs/core_catalog/bindings/image.lm2#L16825)

  **Форма вызова [`glGetBufferParameterui64vNV`](../../docs/core_catalog/bindings/image.lm2#L16825):**

  ```lm2
  image.gpu\sdl\glGetBufferParameterui64vNV(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:11398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11398) · [LMX adapter: image.lm2:16817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16817) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_32aac3ed4f6a59d3).

  <a id="reading-method-capi_32aac3ed4f6a59d3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetBufferPointerv`](../../docs/core_catalog/bindings/image.lm2#L17412)

  **Форма вызова [`glGetBufferPointerv`](../../docs/core_catalog/bindings/image.lm2#L17412):**

  ```lm2
  image.gpu\sdl\glGetBufferPointerv(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-855) · [LMX adapter: image.lm2:17403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17403) · [glGetBufferPointerv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetBufferPointerv.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_504daf0a730fb2b6).

  <a id="reading-method-capi_504daf0a730fb2b6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetBufferPointervARB`](../../docs/core_catalog/bindings/image.lm2#L17420)

  **Форма вызова [`glGetBufferPointervARB`](../../docs/core_catalog/bindings/image.lm2#L17420):**

  ```lm2
  image.gpu\sdl\glGetBufferPointervARB(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:5050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5050) · [LMX adapter: image.lm2:17403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17403) · [glGetBufferPointerv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetBufferPointerv.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_98f03bc1417cf333).

  <a id="reading-method-capi_98f03bc1417cf333"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetBufferPointervOES`](../../docs/core_catalog/bindings/image.lm2#L17440)

  **Форма вызова [`glGetBufferPointervOES`](../../docs/core_catalog/bindings/image.lm2#L17440):**

  ```lm2
  image.gpu\sdl\glGetBufferPointervOES(input_target input_pname input_params)
  ```

  Источник: [SDL_opengles2_gl2ext.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-429) · [LMX adapter: image.lm2:17431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-17431) · [glGetBufferPointerv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetBufferPointerv.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bbd25fcc5aef139d).

  <a id="reading-method-capi_bbd25fcc5aef139d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetMemoryObjectDetachedResourcesuivNV`](../../docs/core_catalog/bindings/image.lm2#L32214)

  **Форма вызова [`glGetMemoryObjectDetachedResourcesuivNV`](../../docs/core_catalog/bindings/image.lm2#L32214):**

  ```lm2
  image.gpu\sdl\glGetMemoryObjectDetachedResourcesuivNV(input_memory input_pname input_first input_count input_params)
  ```

  Источник: [SDL_opengl_glext.h:10671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10671) · [LMX adapter: image.lm2:32201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32201) · [gl.xml:14171](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14171)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7289a171b3ff6af6).

  <a id="reading-method-capi_7289a171b3ff6af6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetMemoryObjectParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L33953)

  **Форма вызова [`glGetMemoryObjectParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L33953):**

  ```lm2
  image.gpu\sdl\glGetMemoryObjectParameterivEXT(input_memoryObject input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:8080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8080) · [LMX adapter: image.lm2:33944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33944) · [gl.xml:14179](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14179)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4b3fb5ca1b0f524d).

  <a id="reading-method-capi_4b3fb5ca1b0f524d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetNamedBufferParameteri64v`](../../docs/core_catalog/bindings/image.lm2#L34224)

  **Форма вызова [`glGetNamedBufferParameteri64v`](../../docs/core_catalog/bindings/image.lm2#L34224):**

  ```lm2
  image.gpu\sdl\glGetNamedBufferParameteri64v(input_buffer input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:3036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3036) · [LMX adapter: image.lm2:34214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34214) · [glGetBufferParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetBufferParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d965dee6b740a5ba).

  <a id="reading-method-capi_d965dee6b740a5ba"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetNamedBufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L33706)

  **Форма вызова [`glGetNamedBufferParameteriv`](../../docs/core_catalog/bindings/image.lm2#L33706):**

  ```lm2
  image.gpu\sdl\glGetNamedBufferParameteriv(input_buffer input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:3035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3035) · [LMX adapter: image.lm2:33696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33696) · [glGetBufferParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetBufferParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_68a040ce8bcb154d).

  <a id="reading-method-capi_68a040ce8bcb154d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetNamedBufferParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L33713)

  **Форма вызова [`glGetNamedBufferParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L33713):**

  ```lm2
  image.gpu\sdl\glGetNamedBufferParameterivEXT(input_buffer input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7461) · [LMX adapter: image.lm2:33696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33696) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b54591344193989c).

  <a id="reading-method-capi_b54591344193989c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetNamedBufferParameterui64vNV`](../../docs/core_catalog/bindings/image.lm2#L34502)

  **Форма вызова [`glGetNamedBufferParameterui64vNV`](../../docs/core_catalog/bindings/image.lm2#L34502):**

  ```lm2
  image.gpu\sdl\glGetNamedBufferParameterui64vNV(input_buffer input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:11399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11399) · [LMX adapter: image.lm2:34493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34493) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_15554ab9d4e1ff26).

  <a id="reading-method-capi_15554ab9d4e1ff26"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetNamedBufferPointerv`](../../docs/core_catalog/bindings/image.lm2#L34911)

  **Форма вызова [`glGetNamedBufferPointerv`](../../docs/core_catalog/bindings/image.lm2#L34911):**

  ```lm2
  image.gpu\sdl\glGetNamedBufferPointerv(input_buffer input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:3037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3037) · [LMX adapter: image.lm2:34902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34902) · [glGetBufferPointerv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetBufferPointerv.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_be751e8050dca264).

  <a id="reading-method-capi_be751e8050dca264"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetNamedBufferPointervEXT`](../../docs/core_catalog/bindings/image.lm2#L34918)

  **Форма вызова [`glGetNamedBufferPointervEXT`](../../docs/core_catalog/bindings/image.lm2#L34918):**

  ```lm2
  image.gpu\sdl\glGetNamedBufferPointervEXT(input_buffer input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7462) · [LMX adapter: image.lm2:34902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34902) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_18555ed12f4fe944).

  <a id="reading-method-capi_18555ed12f4fe944"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetObjectBufferfvATI`](../../docs/core_catalog/bindings/image.lm2#L33542)

  **Форма вызова [`glGetObjectBufferfvATI`](../../docs/core_catalog/bindings/image.lm2#L33542):**

  ```lm2
  image.gpu\sdl\glGetObjectBufferfvATI(input_buffer input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:6637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6637) · [LMX adapter: image.lm2:33533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33533) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_78811d5012497540).

  <a id="reading-method-capi_78811d5012497540"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetObjectBufferivATI`](../../docs/core_catalog/bindings/image.lm2#L33720)

  **Форма вызова [`glGetObjectBufferivATI`](../../docs/core_catalog/bindings/image.lm2#L33720):**

  ```lm2
  image.gpu\sdl\glGetObjectBufferivATI(input_buffer input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:6638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6638) · [LMX adapter: image.lm2:33696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33696) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f5bc4bcc134490c9).

  <a id="reading-method-capi_f5bc4bcc134490c9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glIsBuffer`](../../docs/core_catalog/bindings/image.lm2#L8723)

  **Форма вызова [`glIsBuffer`](../../docs/core_catalog/bindings/image.lm2#L8723):**

  ```lm2
  image.gpu\sdl\glIsBuffer(input_buffer)
  ```

  Источник: [SDL_opengl_glext.h:848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-848) · [LMX adapter: image.lm2:8718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8718) · [glIsBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsBuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_17ab04e3a648eaf0).

  <a id="reading-method-capi_17ab04e3a648eaf0"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glIsBufferARB`](../../docs/core_catalog/bindings/image.lm2#L8728)

  **Форма вызова [`glIsBufferARB`](../../docs/core_catalog/bindings/image.lm2#L8728):**

  ```lm2
  image.gpu\sdl\glIsBufferARB(input_buffer)
  ```

  Источник: [SDL_opengl_glext.h:5043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5043) · [LMX adapter: image.lm2:8718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8718) · [glIsBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsBuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3a805e1db69d5a48).

  <a id="reading-method-capi_3a805e1db69d5a48"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glIsBufferResidentNV`](../../docs/core_catalog/bindings/image.lm2#L6169)

  **Форма вызова [`glIsBufferResidentNV`](../../docs/core_catalog/bindings/image.lm2#L6169):**

  ```lm2
  image.gpu\sdl\glIsBufferResidentNV(input_target)
  ```

  Источник: [SDL_opengl_glext.h:11394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11394) · [LMX adapter: image.lm2:6164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6164)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dec92744940f86a8).

  <a id="reading-method-capi_dec92744940f86a8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glIsMemoryObjectEXT`](../../docs/core_catalog/bindings/image.lm2#L9247)

  **Форма вызова [`glIsMemoryObjectEXT`](../../docs/core_catalog/bindings/image.lm2#L9247):**

  ```lm2
  image.gpu\sdl\glIsMemoryObjectEXT(input_memoryObject)
  ```

  Источник: [SDL_opengl_glext.h:8077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8077) · [LMX adapter: image.lm2:9242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9242) · [gl.xml:16956](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16956)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7abde394804cbb78).

  <a id="reading-method-capi_7abde394804cbb78"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glIsNamedBufferResidentNV`](../../docs/core_catalog/bindings/image.lm2#L8733)

  **Форма вызова [`glIsNamedBufferResidentNV`](../../docs/core_catalog/bindings/image.lm2#L8733):**

  ```lm2
  image.gpu\sdl\glIsNamedBufferResidentNV(input_buffer)
  ```

  Источник: [SDL_opengl_glext.h:11397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11397) · [LMX adapter: image.lm2:8718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8718) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b58f6c9935b13a34).

  <a id="reading-method-capi_b58f6c9935b13a34"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glIsObjectBufferATI`](../../docs/core_catalog/bindings/image.lm2#L8738)

  **Форма вызова [`glIsObjectBufferATI`](../../docs/core_catalog/bindings/image.lm2#L8738):**

  ```lm2
  image.gpu\sdl\glIsObjectBufferATI(input_buffer)
  ```

  Источник: [SDL_opengl_glext.h:6635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6635) · [LMX adapter: image.lm2:8718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8718) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e4078162d5d09a0a).

  <a id="reading-method-capi_e4078162d5d09a0a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-buffers-storage"></a>
### Память, размещение и параметры буфера

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `buffer`, `memoryObject`, `memory`, `target` | Буфер или объект памяти. target выбирает привязанный буфер OpenGL; buffer/buf задаёт конкретный объект. transfer_buffer используется для обмена CPU↔GPU. |
| `offset`, `size`, `memOffset` | Смещение и длина диапазона буфера в байтах. Массивы offsets/sizes задают отдельный диапазон для каждого подключаемого буфера. |
| `data`, `pointer`, `clientBuffer` | Начальные данные, выходной адрес отображённой памяти или внешняя память клиента. |
| `flags`, `usage`, `commit` | Флаги хранения, ожидаемый способ использования и выделение/освобождение физических страниц sparse-буфера. |
| `pname`, `param`, `params` | pname/attribute выбирает свойство. В Set/Parameter передаётся новое значение; Get/Query записывает результат в выходной параметр. |

- [`image.gpu\glBufferAttachMemoryNV`](../../docs/core_catalog/bindings/image.lm2#L23350)

  **Форма вызова [`glBufferAttachMemoryNV`](../../docs/core_catalog/bindings/image.lm2#L23350):**

  ```lm2
  image.gpu\sdl\glBufferAttachMemoryNV(input_target input_memory input_offset)
  ```

  Источник: [SDL_opengl_glext.h:10674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10674) · [LMX adapter: image.lm2:23341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23341) · [gl.xml:8299](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L8299)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4f71d3739c203645).

  <a id="reading-method-capi_4f71d3739c203645"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBufferPageCommitmentARB`](../../docs/core_catalog/bindings/image.lm2#L20417)

  **Форма вызова [`glBufferPageCommitmentARB`](../../docs/core_catalog/bindings/image.lm2#L20417):**

  ```lm2
  image.gpu\sdl\glBufferPageCommitmentARB(input_target input_offset input_size input_commit)
  ```

  Источник: [SDL_opengl_glext.h:4574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4574) · [LMX adapter: image.lm2:20406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20406) · [gl.xml:8320](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L8320)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4e5da2ec5d47c09d).

  <a id="reading-method-capi_4e5da2ec5d47c09d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBufferPageCommitmentMemNV`](../../docs/core_catalog/bindings/image.lm2#L20455)

  **Форма вызова [`glBufferPageCommitmentMemNV`](../../docs/core_catalog/bindings/image.lm2#L20455):**

  ```lm2
  image.gpu\sdl\glBufferPageCommitmentMemNV(input_target input_offset input_size input_memory input_memOffset input_commit)
  ```

  Источник: [SDL_opengl_glext.h:10687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10687) · [LMX adapter: image.lm2:20440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20440) · [gl.xml:8327](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L8327)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ca70ec0fa4ea4b07).

  <a id="reading-method-capi_ca70ec0fa4ea4b07"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBufferParameteriAPPLE`](../../docs/core_catalog/bindings/image.lm2#L14062)

  **Форма вызова [`glBufferParameteriAPPLE`](../../docs/core_catalog/bindings/image.lm2#L14062):**

  ```lm2
  image.gpu\sdl\glBufferParameteriAPPLE(input_target input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:6191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6191) · [LMX adapter: image.lm2:14054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14054)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b2d8878ccbb086f5).

  <a id="reading-method-capi_b2d8878ccbb086f5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBufferStorage`](../../docs/core_catalog/bindings/image.lm2#L22105)

  **Форма вызова [`glBufferStorage`](../../docs/core_catalog/bindings/image.lm2#L22105):**

  ```lm2
  image.gpu\sdl\glBufferStorage(input_target input_size input_data input_flags)
  ```

  Источник: [SDL_opengl_glext.h:2846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2846) · [LMX adapter: image.lm2:22090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22090) · [glBufferStorage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBufferStorage.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c7204accda1fe547).

  <a id="reading-method-capi_c7204accda1fe547"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBufferStorageEXT`](../../docs/core_catalog/bindings/image.lm2#L22124)

  **Форма вызова [`glBufferStorageEXT`](../../docs/core_catalog/bindings/image.lm2#L22124):**

  ```lm2
  image.gpu\sdl\glBufferStorageEXT(input_target input_size input_data input_flags)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1160) · [LMX adapter: image.lm2:22109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22109) · [glBufferStorage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBufferStorage.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_31b74bcb2d29d6ba).

  <a id="reading-method-capi_31b74bcb2d29d6ba"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBufferStorageExternalEXT`](../../docs/core_catalog/bindings/image.lm2#L20435)

  **Форма вызова [`glBufferStorageExternalEXT`](../../docs/core_catalog/bindings/image.lm2#L20435):**

  ```lm2
  image.gpu\sdl\glBufferStorageExternalEXT(input_target input_offset input_size input_clientBuffer input_flags)
  ```

  Источник: [SDL_opengl_glext.h:7647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7647) · [LMX adapter: image.lm2:20422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20422) · [gl.xml:8357](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L8357)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f0c6003e489426c1).

  <a id="reading-method-capi_f0c6003e489426c1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBufferStorageMemEXT`](../../docs/core_catalog/bindings/image.lm2#L22085)

  **Форма вызова [`glBufferStorageMemEXT`](../../docs/core_catalog/bindings/image.lm2#L22085):**

  ```lm2
  image.gpu\sdl\glBufferStorageMemEXT(input_target input_size input_memory input_offset)
  ```

  Источник: [SDL_opengl_glext.h:8085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8085) · [LMX adapter: image.lm2:22074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22074) · [gl.xml:8365](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L8365)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b3b74cdebc8b330f).

  <a id="reading-method-capi_b3b74cdebc8b330f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glFreeObjectBufferATI`](../../docs/core_catalog/bindings/image.lm2#L8757)

  **Форма вызова [`glFreeObjectBufferATI`](../../docs/core_catalog/bindings/image.lm2#L8757):**

  ```lm2
  image.gpu\sdl\glFreeObjectBufferATI(input_buffer)
  ```

  Источник: [SDL_opengl_glext.h:6639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6639) · [LMX adapter: image.lm2:8752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8752) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_185ba8078af2a550).

  <a id="reading-method-capi_185ba8078af2a550"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMemoryObjectParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L34701)

  **Форма вызова [`glMemoryObjectParameterivEXT`](../../docs/core_catalog/bindings/image.lm2#L34701):**

  ```lm2
  image.gpu\sdl\glMemoryObjectParameterivEXT(input_memoryObject input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:8079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8079) · [LMX adapter: image.lm2:34692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34692) · [gl.xml:17987](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17987)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a17804be308b9ffd).

  <a id="reading-method-capi_a17804be308b9ffd"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNamedBufferAttachMemoryNV`](../../docs/core_catalog/bindings/image.lm2#L41481)

  **Форма вызова [`glNamedBufferAttachMemoryNV`](../../docs/core_catalog/bindings/image.lm2#L41481):**

  ```lm2
  image.gpu\sdl\glNamedBufferAttachMemoryNV(input_buffer input_memory input_offset)
  ```

  Источник: [SDL_opengl_glext.h:10676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10676) · [LMX adapter: image.lm2:41473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41473) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_81d9c475902aecdf).

  <a id="reading-method-capi_81d9c475902aecdf"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNamedBufferPageCommitmentARB`](../../docs/core_catalog/bindings/image.lm2#L38475)

  **Форма вызова [`glNamedBufferPageCommitmentARB`](../../docs/core_catalog/bindings/image.lm2#L38475):**

  ```lm2
  image.gpu\sdl\glNamedBufferPageCommitmentARB(input_buffer input_offset input_size input_commit)
  ```

  Источник: [SDL_opengl_glext.h:4576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4576) · [LMX adapter: image.lm2:38464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38464) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_927ebdb477124ee9).

  <a id="reading-method-capi_927ebdb477124ee9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNamedBufferPageCommitmentEXT`](../../docs/core_catalog/bindings/image.lm2#L38483)

  **Форма вызова [`glNamedBufferPageCommitmentEXT`](../../docs/core_catalog/bindings/image.lm2#L38483):**

  ```lm2
  image.gpu\sdl\glNamedBufferPageCommitmentEXT(input_buffer input_offset input_size input_commit)
  ```

  Источник: [SDL_opengl_glext.h:4575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4575) · [LMX adapter: image.lm2:38464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38464) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f534f6b9f58c04a3).

  <a id="reading-method-capi_f534f6b9f58c04a3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNamedBufferPageCommitmentMemNV`](../../docs/core_catalog/bindings/image.lm2#L38521)

  **Форма вызова [`glNamedBufferPageCommitmentMemNV`](../../docs/core_catalog/bindings/image.lm2#L38521):**

  ```lm2
  image.gpu\sdl\glNamedBufferPageCommitmentMemNV(input_buffer input_offset input_size input_memory input_memOffset input_commit)
  ```

  Источник: [SDL_opengl_glext.h:10689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10689) · [LMX adapter: image.lm2:38506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38506) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b0596264ec7ae28a).

  <a id="reading-method-capi_b0596264ec7ae28a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNamedBufferStorage`](../../docs/core_catalog/bindings/image.lm2#L40048)

  **Форма вызова [`glNamedBufferStorage`](../../docs/core_catalog/bindings/image.lm2#L40048):**

  ```lm2
  image.gpu\sdl\glNamedBufferStorage(input_buffer input_size input_data input_flags)
  ```

  Источник: [SDL_opengl_glext.h:3025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3025) · [LMX adapter: image.lm2:40034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40034) · [glBufferStorage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBufferStorage.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1e300570f0f532c5).

  <a id="reading-method-capi_1e300570f0f532c5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNamedBufferStorageEXT`](../../docs/core_catalog/bindings/image.lm2#L40059)

  **Форма вызова [`glNamedBufferStorageEXT`](../../docs/core_catalog/bindings/image.lm2#L40059):**

  ```lm2
  image.gpu\sdl\glNamedBufferStorageEXT(input_buffer input_size input_data input_flags)
  ```

  Источник: [SDL_opengl_glext.h:7573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7573) · [LMX adapter: image.lm2:40034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40034) · [glBufferStorage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBufferStorage.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_208fa1791920ae2c).

  <a id="reading-method-capi_208fa1791920ae2c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNamedBufferStorageExternalEXT`](../../docs/core_catalog/bindings/image.lm2#L38501)

  **Форма вызова [`glNamedBufferStorageExternalEXT`](../../docs/core_catalog/bindings/image.lm2#L38501):**

  ```lm2
  image.gpu\sdl\glNamedBufferStorageExternalEXT(input_buffer input_offset input_size input_clientBuffer input_flags)
  ```

  Источник: [SDL_opengl_glext.h:7648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7648) · [LMX adapter: image.lm2:38488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38488) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_76741f08b7d70fef).

  <a id="reading-method-capi_76741f08b7d70fef"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNamedBufferStorageMemEXT`](../../docs/core_catalog/bindings/image.lm2#L40029)

  **Форма вызова [`glNamedBufferStorageMemEXT`](../../docs/core_catalog/bindings/image.lm2#L40029):**

  ```lm2
  image.gpu\sdl\glNamedBufferStorageMemEXT(input_buffer input_size input_memory input_offset)
  ```

  Источник: [SDL_opengl_glext.h:8090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8090) · [LMX adapter: image.lm2:40018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40018) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_40c8da846a6d59a9).

  <a id="reading-method-capi_40c8da846a6d59a9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNewObjectBufferATI`](../../docs/core_catalog/bindings/image.lm2#L28724)

  **Форма вызова [`glNewObjectBufferATI`](../../docs/core_catalog/bindings/image.lm2#L28724):**

  ```lm2
  image.gpu\sdl\glNewObjectBufferATI(input_size input_pointer input_usage)
  ```

  Источник: [SDL_opengl_glext.h:6634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6634) · [LMX adapter: image.lm2:28715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28715) · [gl.xml:19692](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19692)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_19c4295462a78604).

  <a id="reading-method-capi_19c4295462a78604"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glResetMemoryObjectParameterNV`](../../docs/core_catalog/bindings/image.lm2#L30634)

  **Форма вызова [`glResetMemoryObjectParameterNV`](../../docs/core_catalog/bindings/image.lm2#L30634):**

  ```lm2
  image.gpu\sdl\glResetMemoryObjectParameterNV(input_memory input_pname)
  ```

  Источник: [SDL_opengl_glext.h:10672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10672) · [LMX adapter: image.lm2:30627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30627)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_73729ad5734748f7).

  <a id="reading-method-capi_73729ad5734748f7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glResizeBuffersMESA`](../../docs/core_catalog/bindings/image.lm2#L46141)

  **Форма вызова [`glResizeBuffersMESA`](../../docs/core_catalog/bindings/image.lm2#L46141):**

  ```lm2
  image.gpu\sdl\glResizeBuffersMESA()
  ```

  <a id="worked-capi_313f0733519e88fd"></a>
  **Пример на LMX · `glResizeBuffersMESA`**

  Посчитаем вызовы `glResizeBuffersMESA` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image.gpu\sdl\glResizeBuffersMESA()
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl_glext.h:9704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9704) · [LMX adapter: image.lm2:45996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45996)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_313f0733519e88fd).

  <a id="reading-method-capi_313f0733519e88fd"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-buffers-external"></a>
### Подключение внешней памяти

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `memory` | Объект памяти GPU, которому передаётся внешнее хранилище. |
| `size` | Объём импортируемой памяти в байтах. |
| `fd`, `handle`, `name`, `handleType` | Дескриптор, handle или имя внешней памяти и тип этого идентификатора. |

- [`image.gpu\glImportMemoryFdEXT`](../../docs/core_catalog/bindings/image.lm2#L40284)

  **Форма вызова [`glImportMemoryFdEXT`](../../docs/core_catalog/bindings/image.lm2#L40284):**

  ```lm2
  image.gpu\sdl\glImportMemoryFdEXT(input_memory input_size input_handleType input_fd)
  ```

  <a id="worked-capi_e6bbc38e2bdf5f70"></a>
  **Пример на LMX · `glImportMemoryFdEXT`**

  Посчитаем вызовы `glImportMemoryFdEXT` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image.gpu\sdl\glImportMemoryFdEXT(memory size handleType fd)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl_glext.h:8101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8101) · [LMX adapter: image.lm2:40273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40273) · [gl.xml:16628](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16628)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e6bbc38e2bdf5f70).

  <a id="reading-method-capi_e6bbc38e2bdf5f70"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glImportMemoryWin32HandleEXT`](../../docs/core_catalog/bindings/image.lm2#L40316)

  **Форма вызова [`glImportMemoryWin32HandleEXT`](../../docs/core_catalog/bindings/image.lm2#L40316):**

  ```lm2
  image.gpu\sdl\glImportMemoryWin32HandleEXT(input_memory input_size input_handleType input_handle)
  ```

  Источник: [SDL_opengl_glext.h:8119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8119) · [LMX adapter: image.lm2:40305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40305) · [gl.xml:16635](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16635)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ef8646942b7ed78f).

  <a id="reading-method-capi_ef8646942b7ed78f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glImportMemoryWin32NameEXT`](../../docs/core_catalog/bindings/image.lm2#L40300)

  **Форма вызова [`glImportMemoryWin32NameEXT`](../../docs/core_catalog/bindings/image.lm2#L40300):**

  ```lm2
  image.gpu\sdl\glImportMemoryWin32NameEXT(input_memory input_size input_handleType input_name)
  ```

  Источник: [SDL_opengl_glext.h:8120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8120) · [LMX adapter: image.lm2:40289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40289) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5000af7d7dc42b0d).

  <a id="reading-method-capi_5000af7d7dc42b0d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-buffers-layout"></a>
### Буферы массивов вершин

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `vaobj`, `bindingindex`, `first`, `count` | Vertex array, первая привязка и число изменяемых привязок. |
| `buffer`, `buffers` | Буфер вершин или массив буферов. |
| `offset`, `offsets`, `stride`, `strides` | Начальные смещения и шаги записей в байтах, отдельно для каждого буфера. |

- [`image.gpu\glVertexArrayElementBuffer`](../../docs/core_catalog/bindings/image.lm2#L9831)

  **Форма вызова [`glVertexArrayElementBuffer`](../../docs/core_catalog/bindings/image.lm2#L9831):**

  ```lm2
  image.gpu\sdl\glVertexArrayElementBuffer(input_vaobj input_buffer)
  ```

  <a id="worked-capi_ad1edb9a7f4e1b83"></a>
  **Пример на LMX · `glVertexArrayElementBuffer`**

  Посчитаем вызовы `glVertexArrayElementBuffer` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image.gpu\sdl\glVertexArrayElementBuffer(vaobj buffer)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl_glext.h:3097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3097) · [LMX adapter: image.lm2:9825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9825) · [glVertexArrayElementBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glVertexArrayElementBuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ad1edb9a7f4e1b83).

  <a id="reading-method-capi_ad1edb9a7f4e1b83"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexArrayVertexBuffer`](../../docs/core_catalog/bindings/image.lm2#L41634)

  **Форма вызова [`glVertexArrayVertexBuffer`](../../docs/core_catalog/bindings/image.lm2#L41634):**

  ```lm2
  image.gpu\sdl\glVertexArrayVertexBuffer(input_vaobj input_bindingindex input_buffer input_offset input_stride)
  ```

  Источник: [SDL_opengl_glext.h:3098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3098) · [LMX adapter: image.lm2:41613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41613) · [glBindVertexBuffer.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindVertexBuffer.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_49b9beb17ef6f1c1).

  <a id="reading-method-capi_49b9beb17ef6f1c1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glVertexArrayVertexBuffers`](../../docs/core_catalog/bindings/image.lm2#L41468)

  **Форма вызова [`glVertexArrayVertexBuffers`](../../docs/core_catalog/bindings/image.lm2#L41468):**

  ```lm2
  image.gpu\sdl\glVertexArrayVertexBuffers(input_vaobj input_first input_count input_buffers input_offsets input_strides)
  ```

  Источник: [SDL_opengl_glext.h:3099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3099) · [LMX adapter: image.lm2:41454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41454) · [glBindVertexBuffers.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindVertexBuffers.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_19176e838e8c2e8c).

  <a id="reading-method-capi_19176e838e8c2e8c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-buffers-samples"></a>
### Параметры буфера отсчётов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `mask` | Маска разрешённых отсчётов multisampling, применяемая к маске каждого фрагмента. glTagSampleBufferSGIX отмечает текущий sample-buffer без аргументов. |

- [`image.gpu\glTagSampleBufferSGIX`](../../docs/core_catalog/bindings/image.lm2#L46166)

  **Форма вызова [`glTagSampleBufferSGIX`](../../docs/core_catalog/bindings/image.lm2#L46166):**

  ```lm2
  image.gpu\sdl\glTagSampleBufferSGIX()
  ```

  Источник: [SDL_opengl_glext.h:12906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12906) · [LMX adapter: image.lm2:45996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45996)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7f55e6b09d90295d).

  <a id="reading-method-capi_7f55e6b09d90295d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTbufferMask3DFX`](../../docs/core_catalog/bindings/image.lm2#L9222)

  **Форма вызова [`glTbufferMask3DFX`](../../docs/core_catalog/bindings/image.lm2#L9222):**

  ```lm2
  image.gpu\sdl\glTbufferMask3DFX(input_mask)
  ```

  <a id="worked-capi_7a8626ee44122aa6"></a>
  **Пример на LMX · `glTbufferMask3DFX`**

  Посчитаем вызовы `glTbufferMask3DFX` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image.gpu\sdl\glTbufferMask3DFX(mask)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl_glext.h:5675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5675) · [LMX adapter: image.lm2:9217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9217) · [gl.xml:23833](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23833)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7a8626ee44122aa6).

  <a id="reading-method-capi_7a8626ee44122aa6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-buffers-paths"></a>
### Данные глифов в памяти

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `fontData`, `fontSize` | Байты шрифта и их длина. |
| `fontTarget`, `faceIndex` | Формат источника шрифта и номер начертания в файле. |
| `firstGlyphIndex`, `numGlyphs`, `firstPathName` | Первый глиф, число глифов и первый идентификатор создаваемого пути. |
| `pathParameterTemplate`, `emScale` | Путь-образец параметров и масштаб единицы em. |

- [`image.gpu\glPathMemoryGlyphIndexArrayNV`](../../docs/core_catalog/bindings/image.lm2#L32615)

  **Форма вызова [`glPathMemoryGlyphIndexArrayNV`](../../docs/core_catalog/bindings/image.lm2#L32615):**

  ```lm2
  image.gpu\sdl\glPathMemoryGlyphIndexArrayNV(input_firstPathName input_fontTarget input_fontSize input_fontData input_faceIndex input_firstGlyphIndex input_numGlyphs input_pathParameterTemplate input_emScale)
  ```

  <a id="worked-capi_fadece8f771edd10"></a>
  **Пример на LMX · `glPathMemoryGlyphIndexArrayNV`**

  Соберём входные данные для `glPathMemoryGlyphIndexArrayNV` в одном описании метода.

  ```lm2
  ReadGlPathMemoryGlyphIndexArrayNV:
      firstPathName :image.gpu\sdl\GLuint
      fontTarget :image.gpu\sdl\GLenum
      fontSize :image.gpu\sdl\GLsizeiptr
      const: fontData :@
      faceIndex :image.gpu\sdl\GLsizei
      firstGlyphIndex :image.gpu\sdl\GLuint
      numGlyphs :image.gpu\sdl\GLsizei
      pathParameterTemplate :image.gpu\sdl\GLuint
      emScale :image.gpu\sdl\GLfloat
      return: image.gpu\sdl\GLAPI_GLenum_APIENTRY
      run:
          return: image.gpu\sdl\glPathMemoryGlyphIndexArrayNV(firstPathName fontTarget fontSize fontData faceIndex firstGlyphIndex numGlyphs pathParameterTemplate emScale)
  ```

  При вызове `run` получим значение типа `GLAPI_GLenum_APIENTRY`. Его можно передать следующему методу с таким же типом входа.

  Источник: [SDL_opengl_glext.h:11100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11100) · [LMX adapter: image.lm2:32594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32594) · [gl.xml:20116](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20116)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fadece8f771edd10).

  <a id="reading-method-capi_fadece8f771edd10"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-buffers-transient"></a>
### Запись временных буферов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `buf`, `desc` | Буфер и описание записываемого диапазона/содержимого. |

- [`image.gpu\sg_seal_buffer`](../../docs/core_catalog/bindings/image.lm2#L57162)

  **Форма вызова [`sg_seal_buffer`](../../docs/core_catalog/bindings/image.lm2#L57162):**

  ```lm2
  image.gpu\sokol\sg_seal_buffer(input_buf)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29972) · [LMX adapter: image.lm2:57143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57143)

  Источник: [sokol_gfx.h:6332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6332) · [LMX adapter: image.lm2:57143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57143)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_3e52d683cafc4b20).

  <a id="reading-method-capi_3e52d683cafc4b20"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_write_buffer_transient`](../../docs/core_catalog/bindings/image.lm2#L56761)

  function обновления ресурсов (wip new resource update api)

  **Форма вызова [`sg_write_buffer_transient`](../../docs/core_catalog/bindings/image.lm2#L56761):**

  ```lm2
  image.gpu\sokol\sg_write_buffer_transient(input_desc)
  ```

  <a id="worked-capi_e4308525245de0b6"></a>
  **Пример на LMX · `sg_write_buffer_transient`**

  Посчитаем вызовы `sg_write_buffer_transient` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image.gpu\sokol\sg_write_buffer_transient(desc)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация в заголовке:** [sokol_gfx.h:29874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29874) · [LMX adapter: image.lm2:56755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56755)

  Источник: [sokol_gfx.h:6327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6327) · [LMX adapter: image.lm2:56755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56755) · [sokol_gfx.h:6328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6328) · [LMX adapter: image.lm2:56755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56755)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_e4308525245de0b6).

  <a id="reading-method-capi_e4308525245de0b6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_write_buffer_unsealed`](../../docs/core_catalog/bindings/image.lm2#L56767)

  **Форма вызова [`sg_write_buffer_unsealed`](../../docs/core_catalog/bindings/image.lm2#L56767):**

  ```lm2
  image.gpu\sokol\sg_write_buffer_unsealed(input_desc)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29932) · [LMX adapter: image.lm2:56755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56755)

  Источник: [sokol_gfx.h:6330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6330) · [LMX adapter: image.lm2:56755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56755)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_912dd8f212ea1ae3).

  <a id="reading-method-capi_912dd8f212ea1ae3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-buffers-tracking"></a>
### Учёт выделенной памяти

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `ptr`, `user_data` | Освобождаемый адрес и данные настроенного выделителя памяти. |

- [`image.gpu\smemtrack_free`](../../docs/core_catalog/bindings/image.lm2#L56427)

  **Форма вызова [`smemtrack_free`](../../docs/core_catalog/bindings/image.lm2#L56427):**

  ```lm2
  image.gpu\sokol\smemtrack_free(input_ptr input_user_data)
  ```

  **Реализация в заголовке:** [sokol_memtrack.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_memtrack.h&lang=ru#line-152) · [LMX adapter: image.lm2:56422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56422)

  Источник: [sokol_memtrack.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_memtrack.h&lang=ru#line-100) · [LMX adapter: image.lm2:56422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56422) · [sokol_memtrack.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_memtrack.h&lang=ru#line-100) · [LMX adapter: image.lm2:56422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56422)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_bd3f3e121ed5bef6).

  <a id="reading-method-capi_bd3f3e121ed5bef6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\smemtrack_info`](../../docs/core_catalog/bindings/image.lm2#L56168)

  **Форма вызова [`smemtrack_info`](../../docs/core_catalog/bindings/image.lm2#L56168):**

  ```lm2
  image.gpu\sokol\smemtrack_info()
  ```

  <a id="worked-capi_10e912279224607b"></a>
  **Пример на LMX · `smemtrack_info`**

  Соберём входные данные для `smemtrack_info` в одном описании метода.

  ```lm2
  ReadSmemtrackInfo:
      return: image.gpu\sokol\smemtrack_info_t
      run:
          return: image.gpu\sokol\smemtrack_info()
  ```

  При вызове `run` получим значение типа `smemtrack_info_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [sokol_memtrack.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_memtrack.h&lang=ru#line-163) · [LMX adapter: image.lm2:56163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56163)

  Источник: [sokol_memtrack.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_memtrack.h&lang=ru#line-98) · [LMX adapter: image.lm2:56163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56163)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_10e912279224607b).

  <a id="reading-method-capi_10e912279224607b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
