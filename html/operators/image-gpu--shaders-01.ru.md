# Шейдеры, программы и uniform — 1

Шейдеры, программы и uniform — библиотека SDL 3.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `image.gpu`.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2585) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-shaders"></a>
## Шейдеры, программы и uniform

Шейдер описывает одну стадию вычислений, программа объединяет стадии. Uniform передаёт небольшие общие параметры: числа, векторы и матрицы. Сначала подготовьте программу, затем получите нужные параметры и задайте их значения.

<a id="family-shaders-lifetime"></a>
### Создание и компиляция

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `device` | Устройство, renderer, окно или дисплей, которому принадлежит ресурс. Передавайте ресурс вместе с создавшим его устройством. |
| `shader`, `shaderObj`, `program`, `programs`, `pipelines`, `obj` | Shader, связанная программа или pipeline. Attach/Detach получает программу и shader; Use выбирает программу для последующих команд. |
| `type`, `shaderType`, `shadertype`, `createinfo` | Стадия shader и описание создаваемого объекта: исходный код/байткод, точка входа и ресурсы. |
| `source`, `string`, `strings`, `count`, `length`, `binary`, `binaryFormat` | Массив строк исходника и их длины либо бинарный код с длиной и форматом. count у ShaderSource — число строк, у ShaderBinary — число shader-объектов. |
| `n`, `id`, `index`, `name`, `namelen`, `path`, `programInterface`, `propCount`, `props`, `params`, `bufSize`, `maxLength` | Количество/номер объекта, имя ресурса и его длина либо интерфейс и список запрашиваемых свойств. bufSize/maxLength ограничивают выходной массив. |

- [`image.gpu\CreateGPUShader`](../../docs/core_catalog/bindings/image.lm2#L44174)

  Создает shader, который будет использоваться при создании графического конвейера.

  **Результат:** object shader в случае успеха или NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_CreateGPUShader`](../../docs/core_catalog/bindings/image.lm2#L44174):**

  ```lm2
  image.gpu\sdl\CreateGPUShader(input_device input_createinfo)
  ```

  <a id="worked-capi_82e0d8f475065ce9"></a>
  **Пример на LMX · `SDL_CreateGPUShader`**

  Сохраним адрес, возвращённый `CreateGPUShader`, и проверим его перед обращением к данным.

  ```lm2
  address :@image.gpu\sdl\SDL_GPUShader image.gpu\sdl\CreateGPUShader(device createinfo)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  binding ресурсов shader должны быть созданы в определенном порядке в зависимости от format shader.

  Для shader SPIR-V используйте следующие наборы ресурсов:

  Для вершинных shader:

  - 0: sampled textures, за которыми следуют storage textures, а затем storage buffers.
  - 1: uniform buffers.

  Для фрагментных shader:

  - 2: sampled textures, за которыми следуют storage textures, а затем storage buffers.
  - 3: uniform buffers.

  Для shader DXBC и DXIL используйте следующий порядок регистров:

  Для вершинных shader:

  - (t[n], space0): sampled textures, за которыми следуют storage textures, а затем storage buffers.
  - (s[n], space0): семплеры с index, соответствующими sampled textures.
  - (b[n], space1): uniform buffers

  Для пиксельных shader:

  - (t[n], space2): sampled textures, за которыми следуют storage textures, а затем storage buffers.
  - (s[n], space2): семплеры с index, соответствующими sampled textures.
  - (b[n], space3): uniform buffers

  Для MSL/metallib используйте следующий порядок:

  - [[texture]]: sampled textures, за которыми следуют storage textures.
  - [[sampler]]: семплеры с index, соответствующими sampled textures.
  - [[buffer]]: uniform buffers, за которыми следуют storage buffers. vertex buffer 0 привязан к [[buffer(14)]], vertex buffer 1 к [[buffer(15)]] и так далее.
  Вместо того, чтобы вручную создавать index vertex buffer, используйте атрибут [[stage_in]], который будет автоматически использовать входную информацию vertex из SDL_GPUGraphicsPipeline.

  Семантика shader, отличная от семантики системных значений, не имеет значения в D3D12, и для простоты использования реализация SDL предполагает, что вся семантика несистемных значений будет TEXCOORD. Если вы используете HLSL в качестве исходного языка shader, ваша семантика vertex должна начинаться с TEXCOORD0 и увеличиваться следующим образом: TEXCOORD1, TEXCOORD2 и так далее. Если вы хотите изменить семантический префикс на что-то отличное от TEXCOORD, вы можете использовать SDL_PROP_GPU_DEVICE_CREATE_D3D12_SEMANTIC_NAME_STRING с SDL_CreateGPUDeviceWithProperties().

  Существуют дополнительные свойства, которые можно предоставить с помощью `props`. Вот поддерживаемые свойства:

  - `SDL_PROP_GPU_SHADER_CREATE_NAME_STRING`: имя, которое может отображаться в инструментах отладки.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateGPUGraphicsPipeline
  са: SDL_ReleaseGPUShader

  </details>

  **Реализация C:** [SDL_gpu.c:1190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-1190)

  Источник: [SDL_gpu.h:2705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2705) · [LMX adapter: image.lm2:44165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44165) · [SDL_gpu.h:2778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2778) · [LMX adapter: image.lm2:44165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44165)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_82e0d8f475065ce9).

  <a id="reading-method-capi_82e0d8f475065ce9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\ReleaseGPUShader`](../../docs/core_catalog/bindings/image.lm2#L43931)

  Освобождает данный shader, как только это становится безопасным.

  **Форма вызова [`SDL_ReleaseGPUShader`](../../docs/core_catalog/bindings/image.lm2#L43931):**

  ```lm2
  image.gpu\sdl\ReleaseGPUShader(input_device input_shader)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вы не должны ссылаться на shader после вызова этой function.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gpu.c:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-1597)

  Источник: [SDL_gpu.h:3123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3123) · [LMX adapter: image.lm2:43924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43924) · [SDL_gpu.h:3133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3133) · [LMX adapter: image.lm2:43924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43924)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_301af869f9a85e04).

  <a id="reading-method-capi_301af869f9a85e04"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glCompileShader`](../../docs/core_catalog/bindings/image.lm2#L9656)

  **Форма вызова [`glCompileShader`](../../docs/core_catalog/bindings/image.lm2#L9656):**

  ```lm2
  image.gpu\sdl\glCompileShader(input_shader)
  ```

  Источник: [SDL_opengl_glext.h:1047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1047) · [LMX adapter: image.lm2:9651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9651) · [glCompileShader.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCompileShader.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_23a55945ecc190ca).

  <a id="reading-method-capi_23a55945ecc190ca"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glCompileShaderARB`](../../docs/core_catalog/bindings/image.lm2#L7667)

  **Форма вызова [`glCompileShaderARB`](../../docs/core_catalog/bindings/image.lm2#L7667):**

  ```lm2
  image.gpu\sdl\glCompileShaderARB(input_shaderObj)
  ```

  Источник: [SDL_opengl_glext.h:4455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4455) · [LMX adapter: image.lm2:7662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7662) · [gl.xml:9394](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9394)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_89e343339944fcc0).

  <a id="reading-method-capi_89e343339944fcc0"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glCompileShaderIncludeARB`](../../docs/core_catalog/bindings/image.lm2#L39406)

  **Форма вызова [`glCompileShaderIncludeARB`](../../docs/core_catalog/bindings/image.lm2#L39406):**

  ```lm2
  image.gpu\sdl\glCompileShaderIncludeARB(input_shader input_count input_path input_length)
  ```

  Источник: [SDL_opengl_glext.h:4543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4543) · [LMX adapter: image.lm2:39395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39395) · [gl.xml:9399](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9399)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0fad375836df1f3d).

  <a id="reading-method-capi_0fad375836df1f3d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glCreateProgram`](../../docs/core_catalog/bindings/image.lm2#L45989)

  **Форма вызова [`glCreateProgram`](../../docs/core_catalog/bindings/image.lm2#L45989):**

  ```lm2
  image.gpu\sdl\glCreateProgram()
  ```

  Источник: [SDL_opengl_glext.h:1048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1048) · [LMX adapter: image.lm2:45984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45984)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8385dd0231d3565e).

  <a id="reading-method-capi_8385dd0231d3565e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glCreateProgramObjectARB`](../../docs/core_catalog/bindings/image.lm2#L45973)

  **Форма вызова [`glCreateProgramObjectARB`](../../docs/core_catalog/bindings/image.lm2#L45973):**

  ```lm2
  image.gpu\sdl\glCreateProgramObjectARB()
  ```

  Источник: [SDL_opengl_glext.h:4456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4456) · [LMX adapter: image.lm2:45968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45968)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_342d23090b1f155c).

  <a id="reading-method-capi_342d23090b1f155c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glCreateProgramPipelines`](../../docs/core_catalog/bindings/image.lm2#L29007)

  **Форма вызова [`glCreateProgramPipelines`](../../docs/core_catalog/bindings/image.lm2#L29007):**

  ```lm2
  image.gpu\sdl\glCreateProgramPipelines(input_n input_pipelines)
  ```

  Источник: [SDL_opengl_glext.h:3109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3109) · [LMX adapter: image.lm2:29000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29000) · [glCreateProgramPipelines.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCreateProgramPipelines.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d698ab304e635bab).

  <a id="reading-method-capi_d698ab304e635bab"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glCreateShader`](../../docs/core_catalog/bindings/image.lm2#L6340)

  **Форма вызова [`glCreateShader`](../../docs/core_catalog/bindings/image.lm2#L6340):**

  ```lm2
  image.gpu\sdl\glCreateShader(input_type)
  ```

  Источник: [SDL_opengl_glext.h:1049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1049) · [LMX adapter: image.lm2:6334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6334) · [glCreateShader.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCreateShader.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_14a0b40dfbe243d3).

  <a id="reading-method-capi_14a0b40dfbe243d3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glCreateShaderObjectARB`](../../docs/core_catalog/bindings/image.lm2#L6046)

  **Форма вызова [`glCreateShaderObjectARB`](../../docs/core_catalog/bindings/image.lm2#L6046):**

  ```lm2
  image.gpu\sdl\glCreateShaderObjectARB(input_shaderType)
  ```

  Источник: [SDL_opengl_glext.h:4453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4453) · [LMX adapter: image.lm2:6039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6039) · [glCreateShader.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCreateShader.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0e4c6761bf5d2925).

  <a id="reading-method-capi_0e4c6761bf5d2925"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glCreateShaderProgramEXT`](../../docs/core_catalog/bindings/image.lm2#L24924)

  **Форма вызова [`glCreateShaderProgramEXT`](../../docs/core_catalog/bindings/image.lm2#L24924):**

  ```lm2
  image.gpu\sdl\glCreateShaderProgramEXT(input_type input_string)
  ```

  Источник: [SDL_opengl_glext.h:8435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8435) · [LMX adapter: image.lm2:24917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24917) · [gl.xml:10505](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10505)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2d1ee7dd9bc1d8e9).

  <a id="reading-method-capi_2d1ee7dd9bc1d8e9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glCreateShaderProgramv`](../../docs/core_catalog/bindings/image.lm2#L21837)

  **Форма вызова [`glCreateShaderProgramv`](../../docs/core_catalog/bindings/image.lm2#L21837):**

  ```lm2
  image.gpu\sdl\glCreateShaderProgramv(input_type input_count input_strings)
  ```

  Источник: [SDL_opengl_glext.h:2240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2240) · [LMX adapter: image.lm2:21828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21828) · [gl.xml:10510](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10510)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e7c5cc802f6a9977).

  <a id="reading-method-capi_e7c5cc802f6a9977"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glCreateShaderProgramvEXT`](../../docs/core_catalog/bindings/image.lm2#L22051)

  **Форма вызова [`glCreateShaderProgramvEXT`](../../docs/core_catalog/bindings/image.lm2#L22051):**

  ```lm2
  image.gpu\sdl\glCreateShaderProgramvEXT(input_type input_count input_strings)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1904) · [LMX adapter: image.lm2:22041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22041) · [EXT_separate_shader_objects.gles.txt:368](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/extensions/EXT/EXT_separate_shader_objects.gles.txt#L368)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5101409132a4d57d).

  <a id="reading-method-capi_5101409132a4d57d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDeleteFragmentShaderATI`](../../docs/core_catalog/bindings/image.lm2#L8967)

  **Форма вызова [`glDeleteFragmentShaderATI`](../../docs/core_catalog/bindings/image.lm2#L8967):**

  ```lm2
  image.gpu\sdl\glDeleteFragmentShaderATI(input_id)
  ```

  Источник: [SDL_opengl_glext.h:6506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6506) · [LMX adapter: image.lm2:8942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8942) · [gl.xml:10742](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10742)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d6083ef9abde863e).

  <a id="reading-method-capi_d6083ef9abde863e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDeleteNamedStringARB`](../../docs/core_catalog/bindings/image.lm2#L28178)

  **Форма вызова [`glDeleteNamedStringARB`](../../docs/core_catalog/bindings/image.lm2#L28178):**

  ```lm2
  image.gpu\sdl\glDeleteNamedStringARB(input_namelen input_name)
  ```

  Источник: [SDL_opengl_glext.h:4542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4542) · [LMX adapter: image.lm2:28171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28171) · [gl.xml:10775](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10775)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d1a853471fdf14eb).

  <a id="reading-method-capi_d1a853471fdf14eb"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDeleteObjectARB`](../../docs/core_catalog/bindings/image.lm2#L7639)

  **Форма вызова [`glDeleteObjectARB`](../../docs/core_catalog/bindings/image.lm2#L7639):**

  ```lm2
  image.gpu\sdl\glDeleteObjectARB(input_obj)
  ```

  Источник: [SDL_opengl_glext.h:4450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4450) · [LMX adapter: image.lm2:7634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7634) · [gl.xml:10786](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10786)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_01df2511001a5094).

  <a id="reading-method-capi_01df2511001a5094"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDeleteProgram`](../../docs/core_catalog/bindings/image.lm2#L9431)

  **Форма вызова [`glDeleteProgram`](../../docs/core_catalog/bindings/image.lm2#L9431):**

  ```lm2
  image.gpu\sdl\glDeleteProgram(input_program)
  ```

  Источник: [SDL_opengl_glext.h:1050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1050) · [LMX adapter: image.lm2:9421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9421) · [glDeleteProgram.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteProgram.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6b269258d5ba902a).

  <a id="reading-method-capi_6b269258d5ba902a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDeleteProgramPipelines`](../../docs/core_catalog/bindings/image.lm2#L29440)

  **Форма вызова [`glDeleteProgramPipelines`](../../docs/core_catalog/bindings/image.lm2#L29440):**

  ```lm2
  image.gpu\sdl\glDeleteProgramPipelines(input_n input_pipelines)
  ```

  Источник: [SDL_opengl_glext.h:2242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2242) · [LMX adapter: image.lm2:29433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29433) · [glDeleteProgramPipelines.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteProgramPipelines.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1d9ceb1be88f5276).

  <a id="reading-method-capi_1d9ceb1be88f5276"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDeleteProgramPipelinesEXT`](../../docs/core_catalog/bindings/image.lm2#L29451)

  **Форма вызова [`glDeleteProgramPipelinesEXT`](../../docs/core_catalog/bindings/image.lm2#L29451):**

  ```lm2
  image.gpu\sdl\glDeleteProgramPipelinesEXT(input_n input_pipelines)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1905) · [LMX adapter: image.lm2:29444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29444) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b3647f5667bb2c95).

  <a id="reading-method-capi_b3647f5667bb2c95"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDeleteProgramsARB`](../../docs/core_catalog/bindings/image.lm2#L29462)

  **Форма вызова [`glDeleteProgramsARB`](../../docs/core_catalog/bindings/image.lm2#L29462):**

  ```lm2
  image.gpu\sdl\glDeleteProgramsARB(input_n input_programs)
  ```

  Источник: [SDL_opengl_glext.h:3579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3579) · [LMX adapter: image.lm2:29455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29455) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_be3b2280e170ab29).

  <a id="reading-method-capi_be3b2280e170ab29"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDeleteProgramsNV`](../../docs/core_catalog/bindings/image.lm2#L29468)

  **Форма вызова [`glDeleteProgramsNV`](../../docs/core_catalog/bindings/image.lm2#L29468):**

  ```lm2
  image.gpu\sdl\glDeleteProgramsNV(input_n input_programs)
  ```

  Источник: [SDL_opengl_glext.h:12084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12084) · [LMX adapter: image.lm2:29455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29455) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5ee542a0e0abe32e).

  <a id="reading-method-capi_5ee542a0e0abe32e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDeleteShader`](../../docs/core_catalog/bindings/image.lm2#L9661)

  **Форма вызова [`glDeleteShader`](../../docs/core_catalog/bindings/image.lm2#L9661):**

  ```lm2
  image.gpu\sdl\glDeleteShader(input_shader)
  ```

  Источник: [SDL_opengl_glext.h:1051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1051) · [LMX adapter: image.lm2:9651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9651) · [glDeleteShader.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteShader.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cc86c3c0e8c2c2bf).

  <a id="reading-method-capi_cc86c3c0e8c2c2bf"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDeleteVertexShaderEXT`](../../docs/core_catalog/bindings/image.lm2#L8972)

  **Форма вызова [`glDeleteVertexShaderEXT`](../../docs/core_catalog/bindings/image.lm2#L8972):**

  ```lm2
  image.gpu\sdl\glDeleteVertexShaderEXT(input_id)
  ```

  Источник: [SDL_opengl_glext.h:9289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9289) · [LMX adapter: image.lm2:8942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8942) · [gl.xml:10947](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10947)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_10ce6871fcdc197c).

  <a id="reading-method-capi_10ce6871fcdc197c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glExtGetProgramBinarySourceQCOM`](../../docs/core_catalog/bindings/image.lm2#L33467)

  **Форма вызова [`glExtGetProgramBinarySourceQCOM`](../../docs/core_catalog/bindings/image.lm2#L33467):**

  ```lm2
  image.gpu\sdl\glExtGetProgramBinarySourceQCOM(input_program input_shadertype input_source input_length)
  ```

  Источник: [SDL_opengles2_gl2ext.h:3879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3879) · [LMX adapter: image.lm2:33456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33456) · [gl.xml:12050](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12050)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5c6f1c1bf8adef34).

  <a id="reading-method-capi_5c6f1c1bf8adef34"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glExtIsProgramBinaryQCOM`](../../docs/core_catalog/bindings/image.lm2#L9456)

  **Форма вызова [`glExtIsProgramBinaryQCOM`](../../docs/core_catalog/bindings/image.lm2#L9456):**

  ```lm2
  image.gpu\sdl\glExtIsProgramBinaryQCOM(input_program)
  ```

  Источник: [SDL_opengles2_gl2ext.h:3878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3878) · [LMX adapter: image.lm2:9451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9451) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_acf4bf2647ea0752).

  <a id="reading-method-capi_acf4bf2647ea0752"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetProgramBinary`](../../docs/core_catalog/bindings/image.lm2#L39316)

  **Форма вызова [`glGetProgramBinary`](../../docs/core_catalog/bindings/image.lm2#L39316):**

  ```lm2
  image.gpu\sdl\glGetProgramBinary(input_program input_bufSize input_length input_binaryFormat input_binary)
  ```

  Источник: [SDL_opengl_glext.h:2235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2235) · [LMX adapter: image.lm2:39302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39302) · [glGetProgramBinary.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetProgramBinary.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_77c21015bf462489).

  <a id="reading-method-capi_77c21015bf462489"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetProgramBinaryOES`](../../docs/core_catalog/bindings/image.lm2#L39334)

  **Форма вызова [`glGetProgramBinaryOES`](../../docs/core_catalog/bindings/image.lm2#L39334):**

  ```lm2
  image.gpu\sdl\glGetProgramBinaryOES(input_program input_bufSize input_length input_binaryFormat input_binary)
  ```

  Источник: [SDL_opengles2_gl2ext.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-408) · [LMX adapter: image.lm2:39320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39320) · [glGetProgramBinary.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetProgramBinary.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_54721b875ed166cd).

  <a id="reading-method-capi_54721b875ed166cd"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetProgramResourceIndex`](../../docs/core_catalog/bindings/image.lm2#L34570)

  **Форма вызова [`glGetProgramResourceIndex`](../../docs/core_catalog/bindings/image.lm2#L34570):**

  ```lm2
  image.gpu\sdl\glGetProgramResourceIndex(input_program input_programInterface input_name)
  ```

  Источник: [SDL_opengl_glext.h:2786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2786) · [LMX adapter: image.lm2:34561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34561) · [gl.xml:14968](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14968)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fc21477c7e015351).

  <a id="reading-method-capi_fc21477c7e015351"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetProgramResourceLocation`](../../docs/core_catalog/bindings/image.lm2#L34550)

  **Форма вызова [`glGetProgramResourceLocation`](../../docs/core_catalog/bindings/image.lm2#L34550):**

  ```lm2
  image.gpu\sdl\glGetProgramResourceLocation(input_program input_programInterface input_name)
  ```

  Источник: [SDL_opengl_glext.h:2789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2789) · [LMX adapter: image.lm2:34541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34541) · [gl.xml:14974](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14974)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9666c9e529ce8b7b).

  <a id="reading-method-capi_9666c9e529ce8b7b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetProgramResourceLocationIndex`](../../docs/core_catalog/bindings/image.lm2#L34557)

  **Форма вызова [`glGetProgramResourceLocationIndex`](../../docs/core_catalog/bindings/image.lm2#L34557):**

  ```lm2
  image.gpu\sdl\glGetProgramResourceLocationIndex(input_program input_programInterface input_name)
  ```

  Источник: [SDL_opengl_glext.h:2790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2790) · [LMX adapter: image.lm2:34541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34541) · [gl.xml:14980](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14980)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6e969a7900eb73df).

  <a id="reading-method-capi_6e969a7900eb73df"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetProgramResourceLocationIndexEXT`](../../docs/core_catalog/bindings/image.lm2#L34583)

  **Форма вызова [`glGetProgramResourceLocationIndexEXT`](../../docs/core_catalog/bindings/image.lm2#L34583):**

  ```lm2
  image.gpu\sdl\glGetProgramResourceLocationIndexEXT(input_program input_programInterface input_name)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1136) · [LMX adapter: image.lm2:34574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34574) · [gl.xml:14986](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14986)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_396b29119ad36e78).

  <a id="reading-method-capi_396b29119ad36e78"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetProgramResourceName`](../../docs/core_catalog/bindings/image.lm2#L32909)

  **Форма вызова [`glGetProgramResourceName`](../../docs/core_catalog/bindings/image.lm2#L32909):**

  ```lm2
  image.gpu\sdl\glGetProgramResourceName(input_program input_programInterface input_index input_bufSize input_length input_name)
  ```

  Источник: [SDL_opengl_glext.h:2787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2787) · [LMX adapter: image.lm2:32894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32894) · [gl.xml:14992](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14992)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5a9d9a7fc0a0d127).

  <a id="reading-method-capi_5a9d9a7fc0a0d127"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetProgramResourcefvNV`](../../docs/core_catalog/bindings/image.lm2#L32968)

  **Форма вызова [`glGetProgramResourcefvNV`](../../docs/core_catalog/bindings/image.lm2#L32968):**

  ```lm2
  image.gpu\sdl\glGetProgramResourcefvNV(input_program input_programInterface input_index input_propCount input_props input_count input_length input_params)
  ```

  Источник: [SDL_opengl_glext.h:11102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11102) · [LMX adapter: image.lm2:32949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32949) · [gl.xml:15001](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15001)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d202df39c9b47cbb).

  <a id="reading-method-capi_d202df39c9b47cbb"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetProgramResourceiv`](../../docs/core_catalog/bindings/image.lm2#L32993)

  **Форма вызова [`glGetProgramResourceiv`](../../docs/core_catalog/bindings/image.lm2#L32993):**

  ```lm2
  image.gpu\sdl\glGetProgramResourceiv(input_program input_programInterface input_index input_propCount input_props input_count input_length input_params)
  ```

  Источник: [SDL_opengl_glext.h:2788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2788) · [LMX adapter: image.lm2:32973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32973) · [gl.xml:15012](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15012)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bb339551ba168236).

  <a id="reading-method-capi_bb339551ba168236"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetShaderSource`](../../docs/core_catalog/bindings/image.lm2#L39282)

  **Форма вызова [`glGetShaderSource`](../../docs/core_catalog/bindings/image.lm2#L39282):**

  ```lm2
  image.gpu\sdl\glGetShaderSource(input_shader input_bufSize input_length input_source)
  ```

  Источник: [SDL_opengl_glext.h:1063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1063) · [LMX adapter: image.lm2:39271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39271) · [glGetShaderSource.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetShaderSource.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0669c49e2221ba24).

  <a id="reading-method-capi_0669c49e2221ba24"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetShaderSourceARB`](../../docs/core_catalog/bindings/image.lm2#L26181)

  **Форма вызова [`glGetShaderSourceARB`](../../docs/core_catalog/bindings/image.lm2#L26181):**

  ```lm2
  image.gpu\sdl\glGetShaderSourceARB(input_obj input_maxLength input_length input_source)
  ```

  Источник: [SDL_opengl_glext.h:4488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4488) · [LMX adapter: image.lm2:26170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26170) · [gl.xml:15321](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15321)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d92de9828b0e0d35).

  <a id="reading-method-capi_d92de9828b0e0d35"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetTranslatedShaderSourceANGLE`](../../docs/core_catalog/bindings/image.lm2#L39297)

  **Форма вызова [`glGetTranslatedShaderSourceANGLE`](../../docs/core_catalog/bindings/image.lm2#L39297):**

  ```lm2
  image.gpu\sdl\glGetTranslatedShaderSourceANGLE(input_shader input_bufSize input_length input_source)
  ```

  Источник: [SDL_opengles2_gl2ext.h:932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-932) · [LMX adapter: image.lm2:39286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39286) · [gl.xml:15793](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15793)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_136f1d9a9003aea1).

  <a id="reading-method-capi_136f1d9a9003aea1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMaxShaderCompilerThreadsARB`](../../docs/core_catalog/bindings/image.lm2#L8809)

  **Форма вызова [`glMaxShaderCompilerThreadsARB`](../../docs/core_catalog/bindings/image.lm2#L8809):**

  ```lm2
  image.gpu\sdl\glMaxShaderCompilerThreadsARB(input_count)
  ```

  Источник: [SDL_opengl_glext.h:4159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4159) · [LMX adapter: image.lm2:8804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8804) · [gl.xml:17969](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17969)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ee1cf311061132df).

  <a id="reading-method-capi_ee1cf311061132df"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMaxShaderCompilerThreadsKHR`](../../docs/core_catalog/bindings/image.lm2#L8814)

  **Форма вызова [`glMaxShaderCompilerThreadsKHR`](../../docs/core_catalog/bindings/image.lm2#L8814):**

  ```lm2
  image.gpu\sdl\glMaxShaderCompilerThreadsKHR(input_count)
  ```

  Источник: [SDL_opengl_glext.h:5284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5284) · [LMX adapter: image.lm2:8804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8804) · [gl.xml:17965](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17965)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_03e60d17ad2ff603).

  <a id="reading-method-capi_03e60d17ad2ff603"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramBinary`](../../docs/core_catalog/bindings/image.lm2#L33409)

  **Форма вызова [`glProgramBinary`](../../docs/core_catalog/bindings/image.lm2#L33409):**

  ```lm2
  image.gpu\sdl\glProgramBinary(input_program input_binaryFormat input_binary input_length)
  ```

  Источник: [SDL_opengl_glext.h:2236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2236) · [LMX adapter: image.lm2:33398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33398) · [glProgramBinary.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramBinary.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_416832616e26228d).

  <a id="reading-method-capi_416832616e26228d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramBinaryOES`](../../docs/core_catalog/bindings/image.lm2#L33393)

  **Форма вызова [`glProgramBinaryOES`](../../docs/core_catalog/bindings/image.lm2#L33393):**

  ```lm2
  image.gpu\sdl\glProgramBinaryOES(input_program input_binaryFormat input_binary input_length)
  ```

  Источник: [SDL_opengles2_gl2ext.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-409) · [LMX adapter: image.lm2:33382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33382) · [glProgramBinary.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramBinary.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_52b8e162153b8fa2).

  <a id="reading-method-capi_52b8e162153b8fa2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-shaders-link"></a>
### Связывание стадий и выбор программы

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `size`, `type` | Выходы GetActiveUniform/ARB: число значений uniform и GLSL-тип одного значения; например, один vec3 имеет size = 1. |
| `shader`, `shaders`, `program`, `programObj`, `pipeline`, `obj`, `containerObj`, `attachedObj` | Shader, связанная программа или pipeline. Attach/Detach получает программу и shader; Use выбирает программу для последующих команд. |
| `target`, `shadertype` | Маска стадий pipeline или тип подключаемой стадии/ресурса. |
| `uniformBlockIndex`, `uniformBlockName` | Индекс/имя блока параметров и номер привязки его буфера. Uniform- и storage-блоки имеют отдельные привязки. |
| `uniformIndex`, `uniformIndices`, `uniformName`, `uniformCount`, `index`, `count` | Индексы/имена параметров и число проверяемых параметров или присоединённых shader-объектов. |
| `op`, `arg1`, `arg2`, `arg3`, `arg1Rep`, `arg2Rep`, `arg3Rep`, `arg1Mod`, `arg2Mod`, `arg3Mod` | Операция расширения shader-assembly и идентификаторы её операндов; Rep выбирает компонент, Mod — преобразование операнда. |
| `dst`, `dstMask`, `dstMod`, `color`, `colorNumber`, `slot_index` | Регистр результата и маска/модификатор записи, номер цветовой константы либо слот ресурса. |
| `data`, `state`, `value`, `values`, `pname`, `params`, `id`, `name`, `length`, `range`, `bufSize`, `maxCount`, `maxLength` | Данные параметра/состояния и выходные сведения о программе. length/size/range описывают результат; bufSize/maxCount/maxLength ограничивают выходную память. |

- [`image.gpu\SetGPURenderStateFragmentUniforms`](../../docs/core_catalog/bindings/image.lm2#L44444)

  Установите универсальные переменные фрагментного shader в пользовательском состоянии рендеринга GPU.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetGPURenderStateFragmentUniforms`](../../docs/core_catalog/bindings/image.lm2#L44444):**

  ```lm2
  image.gpu\sdl\SetGPURenderStateFragmentUniforms(input_state input_slot_index input_data input_length)
  ```

  <a id="worked-capi_d783f9c6f9e77727"></a>
  **Пример на LMX · `SDL_SetGPURenderStateFragmentUniforms`**

  Сохраним ответ `SetGPURenderStateFragmentUniforms` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool image.gpu\sdl\SetGPURenderStateFragmentUniforms(state slot_index data length)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Данные копируются и будут отправлены с помощью SDL_PushGPUFragmentUniformData() во время выполнения вызова отрисовки.

  потокобезопасность: эту function следует вызывать в thread, создавшем средство визуализации.

  с: Эта function доступна с SDL 3.4.0..

  </details>

  **Реализация C:** [SDL_render.c:6149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-6149)

  Источник: [SDL_render.h:2976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2976) · [LMX adapter: image.lm2:44431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44431) · [SDL_render.h:2994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2994) · [LMX adapter: image.lm2:44431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44431)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d783f9c6f9e77727).

  <a id="reading-method-capi_d783f9c6f9e77727"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glActiveProgramEXT`](../../docs/core_catalog/bindings/image.lm2#L9426)

  **Форма вызова [`glActiveProgramEXT`](../../docs/core_catalog/bindings/image.lm2#L9426):**

  ```lm2
  image.gpu\sdl\glActiveProgramEXT(input_program)
  ```

  Источник: [SDL_opengl_glext.h:8434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8434) · [LMX adapter: image.lm2:9421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9421) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a904e6fecd285b80).

  <a id="reading-method-capi_a904e6fecd285b80"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glActiveShaderProgram`](../../docs/core_catalog/bindings/image.lm2#L9320)

  **Форма вызова [`glActiveShaderProgram`](../../docs/core_catalog/bindings/image.lm2#L9320):**

  ```lm2
  image.gpu\sdl\glActiveShaderProgram(input_pipeline input_program)
  ```

  Источник: [SDL_opengl_glext.h:2239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2239) · [LMX adapter: image.lm2:9314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9314) · [glActiveShaderProgram.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glActiveShaderProgram.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fc6cf6b64e5532a9).

  <a id="reading-method-capi_fc6cf6b64e5532a9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glActiveShaderProgramEXT`](../../docs/core_catalog/bindings/image.lm2#L9330)

  **Форма вызова [`glActiveShaderProgramEXT`](../../docs/core_catalog/bindings/image.lm2#L9330):**

  ```lm2
  image.gpu\sdl\glActiveShaderProgramEXT(input_pipeline input_program)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1902) · [LMX adapter: image.lm2:9324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9324) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9ad4da0658ed660f).

  <a id="reading-method-capi_9ad4da0658ed660f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glAlphaFragmentOp1ATI`](../../docs/core_catalog/bindings/image.lm2#L23682)

  **Форма вызова [`glAlphaFragmentOp1ATI`](../../docs/core_catalog/bindings/image.lm2#L23682):**

  ```lm2
  image.gpu\sdl\glAlphaFragmentOp1ATI(input_op input_dst input_dstMod input_arg1 input_arg1Rep input_arg1Mod)
  ```

  Источник: [SDL_opengl_glext.h:6514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6514) · [LMX adapter: image.lm2:23671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23671) · [gl.xml:7262](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7262)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e11743b5ecfb576a).

  <a id="reading-method-capi_e11743b5ecfb576a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glAlphaFragmentOp2ATI`](../../docs/core_catalog/bindings/image.lm2#L23743)

  **Форма вызова [`glAlphaFragmentOp2ATI`](../../docs/core_catalog/bindings/image.lm2#L23743):**

  ```lm2
  image.gpu\sdl\glAlphaFragmentOp2ATI(input_op input_dst input_dstMod input_arg1 input_arg1Rep input_arg1Mod input_arg2 input_arg2Rep input_arg2Mod)
  ```

  Источник: [SDL_opengl_glext.h:6515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6515) · [LMX adapter: image.lm2:23729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23729) · [gl.xml:7271](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7271)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_11254c8ff8a982fe).

  <a id="reading-method-capi_11254c8ff8a982fe"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glAlphaFragmentOp3ATI`](../../docs/core_catalog/bindings/image.lm2#L23785)

  **Форма вызова [`glAlphaFragmentOp3ATI`](../../docs/core_catalog/bindings/image.lm2#L23785):**

  ```lm2
  image.gpu\sdl\glAlphaFragmentOp3ATI(input_op input_dst input_dstMod input_arg1 input_arg1Rep input_arg1Mod input_arg2 input_arg2Rep input_arg2Mod input_arg3 input_arg3Rep input_arg3Mod)
  ```

  Источник: [SDL_opengl_glext.h:6516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6516) · [LMX adapter: image.lm2:23768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23768) · [gl.xml:7283](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7283)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5116254a9e0ce235).

  <a id="reading-method-capi_5116254a9e0ce235"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glAttachObjectARB`](../../docs/core_catalog/bindings/image.lm2#L7630)

  **Форма вызова [`glAttachObjectARB`](../../docs/core_catalog/bindings/image.lm2#L7630):**

  ```lm2
  image.gpu\sdl\glAttachObjectARB(input_containerObj input_obj)
  ```

  Источник: [SDL_opengl_glext.h:4457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4457) · [LMX adapter: image.lm2:7624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7624) · [gl.xml:7421](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7421)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e7b593acfeaabeb6).

  <a id="reading-method-capi_e7b593acfeaabeb6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glAttachShader`](../../docs/core_catalog/bindings/image.lm2#L9386)

  **Форма вызова [`glAttachShader`](../../docs/core_catalog/bindings/image.lm2#L9386):**

  ```lm2
  image.gpu\sdl\glAttachShader(input_program input_shader)
  ```

  Источник: [SDL_opengl_glext.h:1045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1045) · [LMX adapter: image.lm2:9380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9380) · [glAttachShader.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glAttachShader.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0da02e3401669f3d).

  <a id="reading-method-capi_0da02e3401669f3d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBeginFragmentShaderATI`](../../docs/core_catalog/bindings/image.lm2#L46007)

  **Форма вызова [`glBeginFragmentShaderATI`](../../docs/core_catalog/bindings/image.lm2#L46007):**

  ```lm2
  image.gpu\sdl\glBeginFragmentShaderATI()
  ```

  Источник: [SDL_opengl_glext.h:6507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6507) · [LMX adapter: image.lm2:45997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45997)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ce6997b6a22a7b99).

  <a id="reading-method-capi_ce6997b6a22a7b99"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBeginVertexShaderEXT`](../../docs/core_catalog/bindings/image.lm2#L46012)

  **Форма вызова [`glBeginVertexShaderEXT`](../../docs/core_catalog/bindings/image.lm2#L46012):**

  ```lm2
  image.gpu\sdl\glBeginVertexShaderEXT()
  ```

  Источник: [SDL_opengl_glext.h:9285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9285) · [LMX adapter: image.lm2:45997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45997)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_91677fbe23073eaa).

  <a id="reading-method-capi_91677fbe23073eaa"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBindFragDataLocation`](../../docs/core_catalog/bindings/image.lm2#L41841)

  **Форма вызова [`glBindFragDataLocation`](../../docs/core_catalog/bindings/image.lm2#L41841):**

  ```lm2
  image.gpu\sdl\glBindFragDataLocation(input_program input_color input_name)
  ```

  Источник: [SDL_opengl_glext.h:1541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1541) · [LMX adapter: image.lm2:41833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41833) · [gl.xml:7616](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7616)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_773e14d76797eb28).

  <a id="reading-method-capi_773e14d76797eb28"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBindFragDataLocationEXT`](../../docs/core_catalog/bindings/image.lm2#L41848)

  **Форма вызова [`glBindFragDataLocationEXT`](../../docs/core_catalog/bindings/image.lm2#L41848):**

  ```lm2
  image.gpu\sdl\glBindFragDataLocationEXT(input_program input_color input_name)
  ```

  Источник: [SDL_opengl_glext.h:7906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7906) · [LMX adapter: image.lm2:41833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41833) · [gl.xml:7622](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7622)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8258b5c4e9019e34).

  <a id="reading-method-capi_8258b5c4e9019e34"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBindFragDataLocationIndexed`](../../docs/core_catalog/bindings/image.lm2#L41736)

  **Форма вызова [`glBindFragDataLocationIndexed`](../../docs/core_catalog/bindings/image.lm2#L41736):**

  ```lm2
  image.gpu\sdl\glBindFragDataLocationIndexed(input_program input_colorNumber input_index input_name)
  ```

  Источник: [SDL_opengl_glext.h:1868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1868) · [LMX adapter: image.lm2:41727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41727) · [gl.xml:7629](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7629)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c25dc85605b69517).

  <a id="reading-method-capi_c25dc85605b69517"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBindFragDataLocationIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L41749)

  **Форма вызова [`glBindFragDataLocationIndexedEXT`](../../docs/core_catalog/bindings/image.lm2#L41749):**

  ```lm2
  image.gpu\sdl\glBindFragDataLocationIndexedEXT(input_program input_colorNumber input_index input_name)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1134) · [LMX adapter: image.lm2:41740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41740) · [gl.xml:7636](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7636)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_90dc996b8237ca9a).

  <a id="reading-method-capi_90dc996b8237ca9a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBindFragmentShaderATI`](../../docs/core_catalog/bindings/image.lm2#L8957)

  **Форма вызова [`glBindFragmentShaderATI`](../../docs/core_catalog/bindings/image.lm2#L8957):**

  ```lm2
  image.gpu\sdl\glBindFragmentShaderATI(input_id)
  ```

  Источник: [SDL_opengl_glext.h:6505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6505) · [LMX adapter: image.lm2:8942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8942) · [gl.xml:7644](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7644)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cdb6f1190e5e5888).

  <a id="reading-method-capi_cdb6f1190e5e5888"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBindParameterEXT`](../../docs/core_catalog/bindings/image.lm2#L6370)

  **Форма вызова [`glBindParameterEXT`](../../docs/core_catalog/bindings/image.lm2#L6370):**

  ```lm2
  image.gpu\sdl\glBindParameterEXT(input_value)
  ```

  Источник: [SDL_opengl_glext.h:9315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9315) · [LMX adapter: image.lm2:6365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6365) · [gl.xml:7707](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7707)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4d411dbb2adb1e57).

  <a id="reading-method-capi_4d411dbb2adb1e57"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBindProgramARB`](../../docs/core_catalog/bindings/image.lm2#L22479)

  **Форма вызова [`glBindProgramARB`](../../docs/core_catalog/bindings/image.lm2#L22479):**

  ```lm2
  image.gpu\sdl\glBindProgramARB(input_target input_program)
  ```

  Источник: [SDL_opengl_glext.h:3578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3578) · [LMX adapter: image.lm2:22472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22472) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3960848456fbb665).

  <a id="reading-method-capi_3960848456fbb665"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBindProgramNV`](../../docs/core_catalog/bindings/image.lm2#L22328)

  **Форма вызова [`glBindProgramNV`](../../docs/core_catalog/bindings/image.lm2#L22328):**

  ```lm2
  image.gpu\sdl\glBindProgramNV(input_target input_id)
  ```

  Источник: [SDL_opengl_glext.h:12083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12083) · [LMX adapter: image.lm2:22307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22307) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a9b1b21a7df164bc).

  <a id="reading-method-capi_a9b1b21a7df164bc"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBindProgramPipeline`](../../docs/core_catalog/bindings/image.lm2#L9348)

  **Форма вызова [`glBindProgramPipeline`](../../docs/core_catalog/bindings/image.lm2#L9348):**

  ```lm2
  image.gpu\sdl\glBindProgramPipeline(input_pipeline)
  ```

  Источник: [SDL_opengl_glext.h:2241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2241) · [LMX adapter: image.lm2:9343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9343) · [glBindProgramPipeline.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBindProgramPipeline.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d6825dc77e42cdc8).

  <a id="reading-method-capi_d6825dc77e42cdc8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBindProgramPipelineEXT`](../../docs/core_catalog/bindings/image.lm2#L9371)

  **Форма вызова [`glBindProgramPipelineEXT`](../../docs/core_catalog/bindings/image.lm2#L9371):**

  ```lm2
  image.gpu\sdl\glBindProgramPipelineEXT(input_pipeline)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1903) · [LMX adapter: image.lm2:9366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9366) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3591388159cf0815).

  <a id="reading-method-capi_3591388159cf0815"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBindVertexShaderEXT`](../../docs/core_catalog/bindings/image.lm2#L8962)

  **Форма вызова [`glBindVertexShaderEXT`](../../docs/core_catalog/bindings/image.lm2#L8962):**

  ```lm2
  image.gpu\sdl\glBindVertexShaderEXT(input_id)
  ```

  Источник: [SDL_opengl_glext.h:9287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9287) · [LMX adapter: image.lm2:8942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8942) · [gl.xml:7838](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7838)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6ad5913ce74d01a5).

  <a id="reading-method-capi_6ad5913ce74d01a5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColorFragmentOp1ATI`](../../docs/core_catalog/bindings/image.lm2#L23724)

  **Форма вызова [`glColorFragmentOp1ATI`](../../docs/core_catalog/bindings/image.lm2#L23724):**

  ```lm2
  image.gpu\sdl\glColorFragmentOp1ATI(input_op input_dst input_dstMask input_dstMod input_arg1 input_arg1Rep input_arg1Mod)
  ```

  Источник: [SDL_opengl_glext.h:6511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6511) · [LMX adapter: image.lm2:23712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23712) · [gl.xml:9106](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9106)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8eb0a675a1a6569c).

  <a id="reading-method-capi_8eb0a675a1a6569c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColorFragmentOp2ATI`](../../docs/core_catalog/bindings/image.lm2#L23763)

  **Форма вызова [`glColorFragmentOp2ATI`](../../docs/core_catalog/bindings/image.lm2#L23763):**

  ```lm2
  image.gpu\sdl\glColorFragmentOp2ATI(input_op input_dst input_dstMask input_dstMod input_arg1 input_arg1Rep input_arg1Mod input_arg2 input_arg2Rep input_arg2Mod)
  ```

  Источник: [SDL_opengl_glext.h:6512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6512) · [LMX adapter: image.lm2:23748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23748) · [gl.xml:9116](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9116)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0d5057fb82b097ec).

  <a id="reading-method-capi_0d5057fb82b097ec"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glColorFragmentOp3ATI`](../../docs/core_catalog/bindings/image.lm2#L23808)

  **Форма вызова [`glColorFragmentOp3ATI`](../../docs/core_catalog/bindings/image.lm2#L23808):**

  ```lm2
  image.gpu\sdl\glColorFragmentOp3ATI(input_op input_dst input_dstMask input_dstMod input_arg1 input_arg1Rep input_arg1Mod input_arg2 input_arg2Rep input_arg2Mod input_arg3 input_arg3Rep input_arg3Mod)
  ```

  Источник: [SDL_opengl_glext.h:6513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6513) · [LMX adapter: image.lm2:23790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23790) · [gl.xml:9129](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9129)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e0150dd567f46941).

  <a id="reading-method-capi_e0150dd567f46941"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDetachObjectARB`](../../docs/core_catalog/bindings/image.lm2#L7620)

  **Форма вызова [`glDetachObjectARB`](../../docs/core_catalog/bindings/image.lm2#L7620):**

  ```lm2
  image.gpu\sdl\glDetachObjectARB(input_containerObj input_attachedObj)
  ```

  Источник: [SDL_opengl_glext.h:4452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4452) · [LMX adapter: image.lm2:7614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7614) · [gl.xml:11055](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11055)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6e97cb098bc8f588).

  <a id="reading-method-capi_6e97cb098bc8f588"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDetachShader`](../../docs/core_catalog/bindings/image.lm2#L9392)

  **Форма вызова [`glDetachShader`](../../docs/core_catalog/bindings/image.lm2#L9392):**

  ```lm2
  image.gpu\sdl\glDetachShader(input_program input_shader)
  ```

  Источник: [SDL_opengl_glext.h:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1052) · [LMX adapter: image.lm2:9380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9380) · [glDetachShader.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDetachShader.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9e84cb4e9c56c60d).

  <a id="reading-method-capi_9e84cb4e9c56c60d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glEndFragmentShaderATI`](../../docs/core_catalog/bindings/image.lm2#L46042)

  **Форма вызова [`glEndFragmentShaderATI`](../../docs/core_catalog/bindings/image.lm2#L46042):**

  ```lm2
  image.gpu\sdl\glEndFragmentShaderATI()
  ```

  Источник: [SDL_opengl_glext.h:6508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6508) · [LMX adapter: image.lm2:45997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45997)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e3f9bd13085a89c7).

  <a id="reading-method-capi_e3f9bd13085a89c7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glEndVertexShaderEXT`](../../docs/core_catalog/bindings/image.lm2#L46067)

  **Форма вызова [`glEndVertexShaderEXT`](../../docs/core_catalog/bindings/image.lm2#L46067):**

  ```lm2
  image.gpu\sdl\glEndVertexShaderEXT()
  ```

  Источник: [SDL_opengl_glext.h:9286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9286) · [LMX adapter: image.lm2:45997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45997)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3ede8ccc82356e4a).

  <a id="reading-method-capi_3ede8ccc82356e4a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGenVertexShadersEXT`](../../docs/core_catalog/bindings/image.lm2#L9501)

  **Форма вызова [`glGenVertexShadersEXT`](../../docs/core_catalog/bindings/image.lm2#L9501):**

  ```lm2
  image.gpu\sdl\glGenVertexShadersEXT(input_range)
  ```

  Источник: [SDL_opengl_glext.h:9288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9288) · [LMX adapter: image.lm2:9491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9491) · [gl.xml:13011](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13011)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d46d1b7e0d57f90f).

  <a id="reading-method-capi_d46d1b7e0d57f90f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetActiveSubroutineName`](../../docs/core_catalog/bindings/image.lm2#L32930)

  **Форма вызова [`glGetActiveSubroutineName`](../../docs/core_catalog/bindings/image.lm2#L32930):**

  ```lm2
  image.gpu\sdl\glGetActiveSubroutineName(input_program input_shadertype input_index input_bufSize input_length input_name)
  ```

  Источник: [SDL_opengl_glext.h:2084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2084) · [LMX adapter: image.lm2:32913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32913) · [glGetActiveSubroutineName.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetActiveSubroutineName.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_63e10693aa4b4ae5).

  <a id="reading-method-capi_63e10693aa4b4ae5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetActiveSubroutineUniformName`](../../docs/core_catalog/bindings/image.lm2#L32944)

  **Форма вызова [`glGetActiveSubroutineUniformName`](../../docs/core_catalog/bindings/image.lm2#L32944):**

  ```lm2
  image.gpu\sdl\glGetActiveSubroutineUniformName(input_program input_shadertype input_index input_bufSize input_length input_name)
  ```

  Источник: [SDL_opengl_glext.h:2083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2083) · [LMX adapter: image.lm2:32913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32913) · [glGetActiveSubroutineUniformName.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetActiveSubroutineUniformName.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_14a8df0dcd5b0dcc).

  <a id="reading-method-capi_14a8df0dcd5b0dcc"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetActiveSubroutineUniformiv`](../../docs/core_catalog/bindings/image.lm2#L32765)

  **Форма вызова [`glGetActiveSubroutineUniformiv`](../../docs/core_catalog/bindings/image.lm2#L32765):**

  ```lm2
  image.gpu\sdl\glGetActiveSubroutineUniformiv(input_program input_shadertype input_index input_pname input_values)
  ```

  Источник: [SDL_opengl_glext.h:2082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2082) · [LMX adapter: image.lm2:32749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32749) · [glGetActiveSubroutineUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetActiveSubroutineUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8a27c3f5036ec678).

  <a id="reading-method-capi_8a27c3f5036ec678"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetActiveUniform`](../../docs/core_catalog/bindings/image.lm2#L41324)

  **Форма вызова [`glGetActiveUniform`](../../docs/core_catalog/bindings/image.lm2#L41324):**

  ```lm2
  image.gpu\sdl\glGetActiveUniform(input_program input_index input_bufSize input_length input_size input_type input_name)
  ```

  Источник: [SDL_opengl_glext.h:1056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1056) · [LMX adapter: image.lm2:41293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41293) · [glGetActiveUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetActiveUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_84cfdf313a24ea0a).

  <a id="reading-method-capi_84cfdf313a24ea0a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetActiveUniformARB`](../../docs/core_catalog/bindings/image.lm2#L26246)

  **Форма вызова [`glGetActiveUniformARB`](../../docs/core_catalog/bindings/image.lm2#L26246):**

  ```lm2
  image.gpu\sdl\glGetActiveUniformARB(input_programObj input_index input_maxLength input_length input_size input_type input_name)
  ```

  Источник: [SDL_opengl_glext.h:4485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4485) · [LMX adapter: image.lm2:26218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26218) · [gl.xml:13108](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13108)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_704226775f15e6f8).

  <a id="reading-method-capi_704226775f15e6f8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetActiveUniformBlockName`](../../docs/core_catalog/bindings/image.lm2#L41269)

  **Форма вызова [`glGetActiveUniformBlockName`](../../docs/core_catalog/bindings/image.lm2#L41269):**

  ```lm2
  image.gpu\sdl\glGetActiveUniformBlockName(input_program input_uniformBlockIndex input_bufSize input_length input_uniformBlockName)
  ```

  Источник: [SDL_opengl_glext.h:1675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1675) · [LMX adapter: image.lm2:41255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41255) · [glGetActiveUniformBlockName.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetActiveUniformBlockName.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2514615f1583564a).

  <a id="reading-method-capi_2514615f1583564a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetActiveUniformBlockiv`](../../docs/core_catalog/bindings/image.lm2#L40648)

  **Форма вызова [`glGetActiveUniformBlockiv`](../../docs/core_catalog/bindings/image.lm2#L40648):**

  ```lm2
  image.gpu\sdl\glGetActiveUniformBlockiv(input_program input_uniformBlockIndex input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:1674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1674) · [LMX adapter: image.lm2:40638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40638) · [glGetActiveUniformBlock.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetActiveUniformBlock.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_410eeab8b5fcea2a).

  <a id="reading-method-capi_410eeab8b5fcea2a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetActiveUniformName`](../../docs/core_catalog/bindings/image.lm2#L41288)

  **Форма вызова [`glGetActiveUniformName`](../../docs/core_catalog/bindings/image.lm2#L41288):**

  ```lm2
  image.gpu\sdl\glGetActiveUniformName(input_program input_uniformIndex input_bufSize input_length input_uniformName)
  ```

  Источник: [SDL_opengl_glext.h:1672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1672) · [LMX adapter: image.lm2:41273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41273) · [glGetActiveUniformName.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetActiveUniformName.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fe330d668235d2b9).

  <a id="reading-method-capi_fe330d668235d2b9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetActiveUniformsiv`](../../docs/core_catalog/bindings/image.lm2#L39949)

  **Форма вызова [`glGetActiveUniformsiv`](../../docs/core_catalog/bindings/image.lm2#L39949):**

  ```lm2
  image.gpu\sdl\glGetActiveUniformsiv(input_program input_uniformCount input_uniformIndices input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:1671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1671) · [LMX adapter: image.lm2:39932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39932) · [glGetActiveUniformsiv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetActiveUniformsiv.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_263bbe8ea515a1df).

  <a id="reading-method-capi_263bbe8ea515a1df"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetAttachedShaders`](../../docs/core_catalog/bindings/image.lm2#L39350)

  **Форма вызова [`glGetAttachedShaders`](../../docs/core_catalog/bindings/image.lm2#L39350):**

  ```lm2
  image.gpu\sdl\glGetAttachedShaders(input_program input_maxCount input_count input_shaders)
  ```

  Источник: [SDL_opengl_glext.h:1057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1057) · [LMX adapter: image.lm2:39339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39339) · [glGetAttachedShaders.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetAttachedShaders.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f268875bcba58ba7).

  <a id="reading-method-capi_f268875bcba58ba7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glLinkProgram`](../../docs/core_catalog/bindings/image.lm2#L9436)

  **Форма вызова [`glLinkProgram`](../../docs/core_catalog/bindings/image.lm2#L9436):**

  ```lm2
  image.gpu\sdl\glLinkProgram(input_program)
  ```

  Источник: [SDL_opengl_glext.h:1073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1073) · [LMX adapter: image.lm2:9421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9421) · [glLinkProgram.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glLinkProgram.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6445c3bf464b21ca).

  <a id="reading-method-capi_6445c3bf464b21ca"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glLinkProgramARB`](../../docs/core_catalog/bindings/image.lm2#L7648)

  **Форма вызова [`glLinkProgramARB`](../../docs/core_catalog/bindings/image.lm2#L7648):**

  ```lm2
  image.gpu\sdl\glLinkProgramARB(input_programObj)
  ```

  Источник: [SDL_opengl_glext.h:4458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4458) · [LMX adapter: image.lm2:7643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7643) · [gl.xml:17292](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17292)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5eff4fdde1c9a0b5).

  <a id="reading-method-capi_5eff4fdde1c9a0b5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramParameteri`](../../docs/core_catalog/bindings/image.lm2#L31534)

  **Форма вызова [`glProgramParameteri`](../../docs/core_catalog/bindings/image.lm2#L31534):**

  ```lm2
  image.gpu\sdl\glProgramParameteri(input_program input_pname input_value)
  ```

  Источник: [SDL_opengl_glext.h:2237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2237) · [LMX adapter: image.lm2:31525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31525) · [glProgramParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9b4b00e5aa9ae3a1).

  <a id="reading-method-capi_9b4b00e5aa9ae3a1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramParameteriARB`](../../docs/core_catalog/bindings/image.lm2#L31541)

  **Форма вызова [`glProgramParameteriARB`](../../docs/core_catalog/bindings/image.lm2#L31541):**

  ```lm2
  image.gpu\sdl\glProgramParameteriARB(input_program input_pname input_value)
  ```

  Источник: [SDL_opengl_glext.h:3651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3651) · [LMX adapter: image.lm2:31525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31525) · [glProgramParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_67cdb5a8258b8927).

  <a id="reading-method-capi_67cdb5a8258b8927"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L31548)

  **Форма вызова [`glProgramParameteriEXT`](../../docs/core_catalog/bindings/image.lm2#L31548):**

  ```lm2
  image.gpu\sdl\glProgramParameteriEXT(input_program input_pname input_value)
  ```

  Источник: [SDL_opengl_glext.h:7826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7826) · [LMX adapter: image.lm2:31525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31525) · [glProgramParameter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramParameter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_03c1d54bba684d53).

  <a id="reading-method-capi_03c1d54bba684d53"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetAttachedObjectsARB`](../../docs/core_catalog/bindings/image.lm2#L26197)

  **Форма вызова [`glGetAttachedObjectsARB`](../../docs/core_catalog/bindings/image.lm2#L26197):**

  ```lm2
  image.gpu\sdl\glGetAttachedObjectsARB(input_containerObj input_maxCount input_count input_obj)
  ```

  Источник: [SDL_opengl_glext.h:4483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4483) · [LMX adapter: image.lm2:26186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26186) · [gl.xml:13176](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13176)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_aad335ffbb646d69).

  <a id="reading-method-capi_aad335ffbb646d69"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-shaders-query"></a>
### Поиск параметров и сведения о программе

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `device` | Устройство, renderer, окно или дисплей, которому принадлежит ресурс. Передавайте ресурс вместе с создавшим его устройством. |
| `shader`, `program`, `programObj`, `pipeline` | Shader, связанная программа или pipeline. Attach/Detach получает программу и shader; Use выбирает программу для последующих команд. |
| `name`, `namelen`, `uniformBlockName`, `uniformNames`, `uniformIndices`, `uniformCount`, `location`, `index`, `id` | Имя параметра/блока, индекс или location. При пакетном запросе передаются массив имён/индексов и количество. |
| `programInterface`, `pname`, `cap`, `target`, `shadertype`, `precisiontype` | Интерфейс программы, выбранное свойство/возможность и тип точности, для которых запрашиваются сведения. |
| `bufSize`, `length`, `len`, `stringlen`, `infoLog`, `string`, `data`, `param`, `params`, `value`, `values`, `range`, `precision` | Выходные данные запроса: журнал, строка, значение, диапазон и точность. bufSize задаёт ёмкость буфера, length/stringlen возвращает фактическую длину. |

- [`image.gpu\GetGPUShaderFormats`](../../docs/core_catalog/bindings/image.lm2#L46451)

  Возвращает поддерживаемые format shader для этого context GPU.

  **Результат:** битовый флаг, указывающий, какие format shader может использовать драйвер.

  **Форма вызова [`SDL_GetGPUShaderFormats`](../../docs/core_catalog/bindings/image.lm2#L46451):**

  ```lm2
  image.gpu\sdl\GetGPUShaderFormats(input_device)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gpu.c:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-787)

  Источник: [SDL_gpu.h:2477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2477) · [LMX adapter: image.lm2:46444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46444) · [SDL_gpu.h:2486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2486) · [LMX adapter: image.lm2:46444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46444)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bd3479b059b1ee64).

  <a id="reading-method-capi_bd3479b059b1ee64"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetFragDataLocation`](../../docs/core_catalog/bindings/image.lm2#L42071)

  **Форма вызова [`glGetFragDataLocation`](../../docs/core_catalog/bindings/image.lm2#L42071):**

  ```lm2
  image.gpu\sdl\glGetFragDataLocation(input_program input_name)
  ```

  Источник: [SDL_opengl_glext.h:1542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1542) · [LMX adapter: image.lm2:42051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42051) · [gl.xml:13710](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13710)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_77b38a24829684fe).

  <a id="reading-method-capi_77b38a24829684fe"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetFragDataLocationEXT`](../../docs/core_catalog/bindings/image.lm2#L42077)

  **Форма вызова [`glGetFragDataLocationEXT`](../../docs/core_catalog/bindings/image.lm2#L42077):**

  ```lm2
  image.gpu\sdl\glGetFragDataLocationEXT(input_program input_name)
  ```

  Источник: [SDL_opengl_glext.h:7907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7907) · [LMX adapter: image.lm2:42051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42051) · [gl.xml:13715](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13715)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fdd728aecee358f4).

  <a id="reading-method-capi_fdd728aecee358f4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetInvariantBooleanvEXT`](../../docs/core_catalog/bindings/image.lm2#L33437)

  **Форма вызова [`glGetInvariantBooleanvEXT`](../../docs/core_catalog/bindings/image.lm2#L33437):**

  ```lm2
  image.gpu\sdl\glGetInvariantBooleanvEXT(input_id input_value input_data)
  ```

  Источник: [SDL_opengl_glext.h:9321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9321) · [LMX adapter: image.lm2:33428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33428) · [gl.xml:13996](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13996)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_226a09223a3e8bb3).

  <a id="reading-method-capi_226a09223a3e8bb3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetInvariantFloatvEXT`](../../docs/core_catalog/bindings/image.lm2#L33569)

  **Форма вызова [`glGetInvariantFloatvEXT`](../../docs/core_catalog/bindings/image.lm2#L33569):**

  ```lm2
  image.gpu\sdl\glGetInvariantFloatvEXT(input_id input_value input_data)
  ```

  Источник: [SDL_opengl_glext.h:9323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9323) · [LMX adapter: image.lm2:33560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33560) · [gl.xml:14002](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14002)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_efeac21ce570e554).

  <a id="reading-method-capi_efeac21ce570e554"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetInvariantIntegervEXT`](../../docs/core_catalog/bindings/image.lm2#L33846)

  **Форма вызова [`glGetInvariantIntegervEXT`](../../docs/core_catalog/bindings/image.lm2#L33846):**

  ```lm2
  image.gpu\sdl\glGetInvariantIntegervEXT(input_id input_value input_data)
  ```

  Источник: [SDL_opengl_glext.h:9322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9322) · [LMX adapter: image.lm2:33837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33837) · [gl.xml:14008](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14008)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_48b39584ff379429).

  <a id="reading-method-capi_48b39584ff379429"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetLocalConstantBooleanvEXT`](../../docs/core_catalog/bindings/image.lm2#L33444)

  **Форма вызова [`glGetLocalConstantBooleanvEXT`](../../docs/core_catalog/bindings/image.lm2#L33444):**

  ```lm2
  image.gpu\sdl\glGetLocalConstantBooleanvEXT(input_id input_value input_data)
  ```

  Источник: [SDL_opengl_glext.h:9324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9324) · [LMX adapter: image.lm2:33428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33428) · [gl.xml:14058](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14058)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7d01ddac1cff0dd6).

  <a id="reading-method-capi_7d01ddac1cff0dd6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetLocalConstantFloatvEXT`](../../docs/core_catalog/bindings/image.lm2#L33576)

  **Форма вызова [`glGetLocalConstantFloatvEXT`](../../docs/core_catalog/bindings/image.lm2#L33576):**

  ```lm2
  image.gpu\sdl\glGetLocalConstantFloatvEXT(input_id input_value input_data)
  ```

  Источник: [SDL_opengl_glext.h:9326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9326) · [LMX adapter: image.lm2:33560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33560) · [gl.xml:14064](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14064)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ef1574dc7f71ac73).

  <a id="reading-method-capi_ef1574dc7f71ac73"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetLocalConstantIntegervEXT`](../../docs/core_catalog/bindings/image.lm2#L33853)

  **Форма вызова [`glGetLocalConstantIntegervEXT`](../../docs/core_catalog/bindings/image.lm2#L33853):**

  ```lm2
  image.gpu\sdl\glGetLocalConstantIntegervEXT(input_id input_value input_data)
  ```

  Источник: [SDL_opengl_glext.h:9325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9325) · [LMX adapter: image.lm2:33837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33837) · [gl.xml:14070](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14070)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_93c2fbb5ef4249b9).

  <a id="reading-method-capi_93c2fbb5ef4249b9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetNamedProgramLocalParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L33148)

  **Форма вызова [`glGetNamedProgramLocalParameterIivEXT`](../../docs/core_catalog/bindings/image.lm2#L33148):**

  ```lm2
  image.gpu\sdl\glGetNamedProgramLocalParameterIivEXT(input_program input_target input_index input_params)
  ```

  Источник: [SDL_opengl_glext.h:7514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7514) · [LMX adapter: image.lm2:33137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33137) · [gl.xml:14418](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14418)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8f9122ae73e3bbdb).

  <a id="reading-method-capi_8f9122ae73e3bbdb"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetNamedProgramLocalParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L33201)

  **Форма вызова [`glGetNamedProgramLocalParameterIuivEXT`](../../docs/core_catalog/bindings/image.lm2#L33201):**

  ```lm2
  image.gpu\sdl\glGetNamedProgramLocalParameterIuivEXT(input_program input_target input_index input_params)
  ```

  Источник: [SDL_opengl_glext.h:7515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7515) · [LMX adapter: image.lm2:33190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33190) · [gl.xml:14425](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14425)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7f19933dd6c9ff92).

  <a id="reading-method-capi_7f19933dd6c9ff92"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetNamedProgramLocalParameterdvEXT`](../../docs/core_catalog/bindings/image.lm2#L33116)

  **Форма вызова [`glGetNamedProgramLocalParameterdvEXT`](../../docs/core_catalog/bindings/image.lm2#L33116):**

  ```lm2
  image.gpu\sdl\glGetNamedProgramLocalParameterdvEXT(input_program input_target input_index input_params)
  ```

  Источник: [SDL_opengl_glext.h:7526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7526) · [LMX adapter: image.lm2:33105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33105) · [gl.xml:14432](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14432)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9b685bb2f8dbdd0a).

  <a id="reading-method-capi_9b685bb2f8dbdd0a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetNamedProgramLocalParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L33132)

  **Форма вызова [`glGetNamedProgramLocalParameterfvEXT`](../../docs/core_catalog/bindings/image.lm2#L33132):**

  ```lm2
  image.gpu\sdl\glGetNamedProgramLocalParameterfvEXT(input_program input_target input_index input_params)
  ```

  Источник: [SDL_opengl_glext.h:7527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7527) · [LMX adapter: image.lm2:33121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33121) · [gl.xml:14439](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14439)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_668ce1a2e5424a93).

  <a id="reading-method-capi_668ce1a2e5424a93"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetNamedProgramStringEXT`](../../docs/core_catalog/bindings/image.lm2#L31226)

  **Форма вызова [`glGetNamedProgramStringEXT`](../../docs/core_catalog/bindings/image.lm2#L31226):**

  ```lm2
  image.gpu\sdl\glGetNamedProgramStringEXT(input_program input_target input_pname input_string)
  ```

  Источник: [SDL_opengl_glext.h:7529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7529) · [LMX adapter: image.lm2:31216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31216) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f18e0ea939c4fa8c).

  <a id="reading-method-capi_f18e0ea939c4fa8c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetNamedProgramivEXT`](../../docs/core_catalog/bindings/image.lm2#L31311)

  **Форма вызова [`glGetNamedProgramivEXT`](../../docs/core_catalog/bindings/image.lm2#L31311):**

  ```lm2
  image.gpu\sdl\glGetNamedProgramivEXT(input_program input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:7528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7528) · [LMX adapter: image.lm2:31301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31301) · [gl.xml:14453](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14453)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ce56a27f66f65c05).

  <a id="reading-method-capi_ce56a27f66f65c05"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetNamedStringARB`](../../docs/core_catalog/bindings/image.lm2#L28223)

  **Форма вызова [`glGetNamedStringARB`](../../docs/core_catalog/bindings/image.lm2#L28223):**

  ```lm2
  image.gpu\sdl\glGetNamedStringARB(input_namelen input_name input_bufSize input_stringlen input_string)
  ```

  Источник: [SDL_opengl_glext.h:4545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4545) · [LMX adapter: image.lm2:28210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28210) · [gl.xml:14472](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14472)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e23ca92bba4e3bfa).

  <a id="reading-method-capi_e23ca92bba4e3bfa"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetNamedStringivARB`](../../docs/core_catalog/bindings/image.lm2#L28205)

  **Форма вызова [`glGetNamedStringivARB`](../../docs/core_catalog/bindings/image.lm2#L28205):**

  ```lm2
  image.gpu\sdl\glGetNamedStringivARB(input_namelen input_name input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:4546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4546) · [LMX adapter: image.lm2:28194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28194) · [gl.xml:14480](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14480)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_95b178185e45d4f4).

  <a id="reading-method-capi_95b178185e45d4f4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetProgramEnvParameterIivNV`](../../docs/core_catalog/bindings/image.lm2#L24085)

  **Форма вызова [`glGetProgramEnvParameterIivNV`](../../docs/core_catalog/bindings/image.lm2#L24085):**

  ```lm2
  image.gpu\sdl\glGetProgramEnvParameterIivNV(input_target input_index input_params)
  ```

  Источник: [SDL_opengl_glext.h:10503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10503) · [LMX adapter: image.lm2:24076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24076) · [gl.xml:14847](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14847)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_beee7e30dd6cd4ef).

  <a id="reading-method-capi_beee7e30dd6cd4ef"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetProgramEnvParameterIuivNV`](../../docs/core_catalog/bindings/image.lm2#L24161)

  **Форма вызова [`glGetProgramEnvParameterIuivNV`](../../docs/core_catalog/bindings/image.lm2#L24161):**

  ```lm2
  image.gpu\sdl\glGetProgramEnvParameterIuivNV(input_target input_index input_params)
  ```

  Источник: [SDL_opengl_glext.h:10504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10504) · [LMX adapter: image.lm2:24152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24152) · [gl.xml:14853](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14853)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6b587a461445a74f).

  <a id="reading-method-capi_6b587a461445a74f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetProgramEnvParameterdvARB`](../../docs/core_catalog/bindings/image.lm2#L23930)

  **Форма вызова [`glGetProgramEnvParameterdvARB`](../../docs/core_catalog/bindings/image.lm2#L23930):**

  ```lm2
  image.gpu\sdl\glGetProgramEnvParameterdvARB(input_target input_index input_params)
  ```

  Источник: [SDL_opengl_glext.h:3589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3589) · [LMX adapter: image.lm2:23921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23921) · [gl.xml:14859](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14859)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_62470fa8503ed403).

  <a id="reading-method-capi_62470fa8503ed403"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetProgramEnvParameterfvARB`](../../docs/core_catalog/bindings/image.lm2#L24029)

  **Форма вызова [`glGetProgramEnvParameterfvARB`](../../docs/core_catalog/bindings/image.lm2#L24029):**

  ```lm2
  image.gpu\sdl\glGetProgramEnvParameterfvARB(input_target input_index input_params)
  ```

  Источник: [SDL_opengl_glext.h:3590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3590) · [LMX adapter: image.lm2:24020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24020) · [gl.xml:14865](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14865)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c58ca8a2543dc63c).

  <a id="reading-method-capi_c58ca8a2543dc63c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetProgramInfoLog`](../../docs/core_catalog/bindings/image.lm2#L39252)

  **Форма вызова [`glGetProgramInfoLog`](../../docs/core_catalog/bindings/image.lm2#L39252):**

  ```lm2
  image.gpu\sdl\glGetProgramInfoLog(input_program input_bufSize input_length input_infoLog)
  ```

  Источник: [SDL_opengl_glext.h:1060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1060) · [LMX adapter: image.lm2:39241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39241) · [glGetProgramInfoLog.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetProgramInfoLog.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b191c6fba8d88279).

  <a id="reading-method-capi_b191c6fba8d88279"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetProgramInterfaceiv`](../../docs/core_catalog/bindings/image.lm2#L31279)

  **Форма вызова [`glGetProgramInterfaceiv`](../../docs/core_catalog/bindings/image.lm2#L31279):**

  ```lm2
  image.gpu\sdl\glGetProgramInterfaceiv(input_program input_programInterface input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:2785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2785) · [LMX adapter: image.lm2:31269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31269) · [glGetProgramInterface.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetProgramInterface.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4f30a480afdef903).

  <a id="reading-method-capi_4f30a480afdef903"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetProgramLocalParameterIivNV`](../../docs/core_catalog/bindings/image.lm2#L24092)

  **Форма вызова [`glGetProgramLocalParameterIivNV`](../../docs/core_catalog/bindings/image.lm2#L24092):**

  ```lm2
  image.gpu\sdl\glGetProgramLocalParameterIivNV(input_target input_index input_params)
  ```

  Источник: [SDL_opengl_glext.h:10501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10501) · [LMX adapter: image.lm2:24076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24076) · [gl.xml:14886](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14886)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fd359298ce3981e1).

  <a id="reading-method-capi_fd359298ce3981e1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetProgramLocalParameterIuivNV`](../../docs/core_catalog/bindings/image.lm2#L24168)

  **Форма вызова [`glGetProgramLocalParameterIuivNV`](../../docs/core_catalog/bindings/image.lm2#L24168):**

  ```lm2
  image.gpu\sdl\glGetProgramLocalParameterIuivNV(input_target input_index input_params)
  ```

  Источник: [SDL_opengl_glext.h:10502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10502) · [LMX adapter: image.lm2:24152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24152) · [gl.xml:14892](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14892)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_77b18fefed169ed2).

  <a id="reading-method-capi_77b18fefed169ed2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetProgramLocalParameterdvARB`](../../docs/core_catalog/bindings/image.lm2#L23937)

  **Форма вызова [`glGetProgramLocalParameterdvARB`](../../docs/core_catalog/bindings/image.lm2#L23937):**

  ```lm2
  image.gpu\sdl\glGetProgramLocalParameterdvARB(input_target input_index input_params)
  ```

  Источник: [SDL_opengl_glext.h:3591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3591) · [LMX adapter: image.lm2:23921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23921) · [gl.xml:14898](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14898)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b898ca69c7f21aeb).

  <a id="reading-method-capi_b898ca69c7f21aeb"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetProgramLocalParameterfvARB`](../../docs/core_catalog/bindings/image.lm2#L24036)

  **Форма вызова [`glGetProgramLocalParameterfvARB`](../../docs/core_catalog/bindings/image.lm2#L24036):**

  ```lm2
  image.gpu\sdl\glGetProgramLocalParameterfvARB(input_target input_index input_params)
  ```

  Источник: [SDL_opengl_glext.h:3592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3592) · [LMX adapter: image.lm2:24020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24020) · [gl.xml:14904](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14904)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9d5e2a98623e3a6c).

  <a id="reading-method-capi_9d5e2a98623e3a6c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetProgramNamedParameterdvNV`](../../docs/core_catalog/bindings/image.lm2#L39845)

  **Форма вызова [`glGetProgramNamedParameterdvNV`](../../docs/core_catalog/bindings/image.lm2#L39845):**

  ```lm2
  image.gpu\sdl\glGetProgramNamedParameterdvNV(input_id input_len input_name input_params)
  ```

  Источник: [SDL_opengl_glext.h:10343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10343) · [LMX adapter: image.lm2:39834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39834) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7a543ad9e1fd6252).

  <a id="reading-method-capi_7a543ad9e1fd6252"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetProgramNamedParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L39861)

  **Форма вызова [`glGetProgramNamedParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L39861):**

  ```lm2
  image.gpu\sdl\glGetProgramNamedParameterfvNV(input_id input_len input_name input_params)
  ```

  Источник: [SDL_opengl_glext.h:10342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10342) · [LMX adapter: image.lm2:39850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39850) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7e1a0523a4a2fd4e).

  <a id="reading-method-capi_7e1a0523a4a2fd4e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetProgramParameterdvNV`](../../docs/core_catalog/bindings/image.lm2#L22785)

  **Форма вызова [`glGetProgramParameterdvNV`](../../docs/core_catalog/bindings/image.lm2#L22785):**

  ```lm2
  image.gpu\sdl\glGetProgramParameterdvNV(input_target input_index input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12087) · [LMX adapter: image.lm2:22774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22774) · [gl.xml:14926](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14926)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2a5780114c8d5213).

  <a id="reading-method-capi_2a5780114c8d5213"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetProgramParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L22809)

  **Форма вызова [`glGetProgramParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L22809):**

  ```lm2
  image.gpu\sdl\glGetProgramParameterfvNV(input_target input_index input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12088) · [LMX adapter: image.lm2:22790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22790) · [gl.xml:14934](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14934)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_11a71086024dc15a).

  <a id="reading-method-capi_11a71086024dc15a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetProgramPipelineInfoLog`](../../docs/core_catalog/bindings/image.lm2#L39222)

  **Форма вызова [`glGetProgramPipelineInfoLog`](../../docs/core_catalog/bindings/image.lm2#L39222):**

  ```lm2
  image.gpu\sdl\glGetProgramPipelineInfoLog(input_pipeline input_bufSize input_length input_infoLog)
  ```

  Источник: [SDL_opengl_glext.h:2297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2297) · [LMX adapter: image.lm2:39208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39208) · [glGetProgramPipelineInfoLog.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetProgramPipelineInfoLog.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_946f580e6f43c619).

  <a id="reading-method-capi_946f580e6f43c619"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetProgramPipelineInfoLogEXT`](../../docs/core_catalog/bindings/image.lm2#L39237)

  **Форма вызова [`glGetProgramPipelineInfoLogEXT`](../../docs/core_catalog/bindings/image.lm2#L39237):**

  ```lm2
  image.gpu\sdl\glGetProgramPipelineInfoLogEXT(input_pipeline input_bufSize input_length input_infoLog)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1907) · [LMX adapter: image.lm2:39226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39226) · [gl.xml:14949](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14949)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f130381b85fcbc69).

  <a id="reading-method-capi_f130381b85fcbc69"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetProgramPipelineiv`](../../docs/core_catalog/bindings/image.lm2#L33981)

  **Форма вызова [`glGetProgramPipelineiv`](../../docs/core_catalog/bindings/image.lm2#L33981):**

  ```lm2
  image.gpu\sdl\glGetProgramPipelineiv(input_pipeline input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:2245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2245) · [LMX adapter: image.lm2:33971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33971) · [glGetProgramPipeline.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetProgramPipeline.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_773a79507df2e491).

  <a id="reading-method-capi_773a79507df2e491"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetProgramPipelineivEXT`](../../docs/core_catalog/bindings/image.lm2#L33994)

  **Форма вызова [`glGetProgramPipelineivEXT`](../../docs/core_catalog/bindings/image.lm2#L33994):**

  ```lm2
  image.gpu\sdl\glGetProgramPipelineivEXT(input_pipeline input_pname input_params)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1908) · [LMX adapter: image.lm2:33985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33985) · [gl.xml:14962](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14962)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_988dbe27b9cbf915).

  <a id="reading-method-capi_988dbe27b9cbf915"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetProgramStageiv`](../../docs/core_catalog/bindings/image.lm2#L31297)

  **Форма вызова [`glGetProgramStageiv`](../../docs/core_catalog/bindings/image.lm2#L31297):**

  ```lm2
  image.gpu\sdl\glGetProgramStageiv(input_program input_shadertype input_pname input_values)
  ```

  Источник: [SDL_opengl_glext.h:2087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2087) · [LMX adapter: image.lm2:31283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31283) · [glGetProgramStage.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetProgramStage.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6c5e7c5e2e81fafc).

  <a id="reading-method-capi_6c5e7c5e2e81fafc"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetProgramStringARB`](../../docs/core_catalog/bindings/image.lm2#L15908)

  **Форма вызова [`glGetProgramStringARB`](../../docs/core_catalog/bindings/image.lm2#L15908):**

  ```lm2
  image.gpu\sdl\glGetProgramStringARB(input_target input_pname input_string)
  ```

  Источник: [SDL_opengl_glext.h:3594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3594) · [LMX adapter: image.lm2:15900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15900) · [gl.xml:15030](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15030)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f62eebd61a34512f).

  <a id="reading-method-capi_f62eebd61a34512f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetProgramStringNV`](../../docs/core_catalog/bindings/image.lm2#L34294)

  **Форма вызова [`glGetProgramStringNV`](../../docs/core_catalog/bindings/image.lm2#L34294):**

  ```lm2
  image.gpu\sdl\glGetProgramStringNV(input_id input_pname input_program)
  ```

  Источник: [SDL_opengl_glext.h:12090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12090) · [LMX adapter: image.lm2:34285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34285) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_57aaac5ef7d6cceb).

  <a id="reading-method-capi_57aaac5ef7d6cceb"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetProgramSubroutineParameteruivNV`](../../docs/core_catalog/bindings/image.lm2#L24148)

  **Форма вызова [`glGetProgramSubroutineParameteruivNV`](../../docs/core_catalog/bindings/image.lm2#L24148):**

  ```lm2
  image.gpu\sdl\glGetProgramSubroutineParameteruivNV(input_target input_index input_param)
  ```

  Источник: [SDL_opengl_glext.h:10522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10522) · [LMX adapter: image.lm2:24139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24139) · [gl.xml:15043](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15043)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_35ccad34b92c5a87).

  <a id="reading-method-capi_35ccad34b92c5a87"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetProgramiv`](../../docs/core_catalog/bindings/image.lm2#L34013)

  **Форма вызова [`glGetProgramiv`](../../docs/core_catalog/bindings/image.lm2#L34013):**

  ```lm2
  image.gpu\sdl\glGetProgramiv(input_program input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:1059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1059) · [LMX adapter: image.lm2:33998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33998) · [glGetProgram.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetProgram.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_57e771111e381e16).

  <a id="reading-method-capi_57e771111e381e16"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetProgramivARB`](../../docs/core_catalog/bindings/image.lm2#L16501)

  **Форма вызова [`glGetProgramivARB`](../../docs/core_catalog/bindings/image.lm2#L16501):**

  ```lm2
  image.gpu\sdl\glGetProgramivARB(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:3593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3593) · [LMX adapter: image.lm2:16401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16401) · [gl.xml:15056](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15056)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0bdfafbaf0d148ba).

  <a id="reading-method-capi_0bdfafbaf0d148ba"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetProgramivNV`](../../docs/core_catalog/bindings/image.lm2#L33787)

  **Форма вызова [`glGetProgramivNV`](../../docs/core_catalog/bindings/image.lm2#L33787):**

  ```lm2
  image.gpu\sdl\glGetProgramivNV(input_id input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12089) · [LMX adapter: image.lm2:33771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33771) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2cd9aabd64d56922).

  <a id="reading-method-capi_2cd9aabd64d56922"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetShaderInfoLog`](../../docs/core_catalog/bindings/image.lm2#L39267)

  **Форма вызова [`glGetShaderInfoLog`](../../docs/core_catalog/bindings/image.lm2#L39267):**

  ```lm2
  image.gpu\sdl\glGetShaderInfoLog(input_shader input_bufSize input_length input_infoLog)
  ```

  Источник: [SDL_opengl_glext.h:1062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1062) · [LMX adapter: image.lm2:39256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39256) · [glGetShaderInfoLog.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetShaderInfoLog.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_04405dc1edcaec2e).

  <a id="reading-method-capi_04405dc1edcaec2e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetShaderPrecisionFormat`](../../docs/core_catalog/bindings/image.lm2#L16748)

  **Форма вызова [`glGetShaderPrecisionFormat`](../../docs/core_catalog/bindings/image.lm2#L16748):**

  ```lm2
  image.gpu\sdl\glGetShaderPrecisionFormat(input_shadertype input_precisiontype input_range input_precision)
  ```

  Источник: [SDL_opengl_glext.h:2232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2232) · [LMX adapter: image.lm2:16736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16736) · [glGetShaderPrecisionFormat.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetShaderPrecisionFormat.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4204761f7b319695).

  <a id="reading-method-capi_4204761f7b319695"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetShaderiv`](../../docs/core_catalog/bindings/image.lm2#L34112)

  **Форма вызова [`glGetShaderiv`](../../docs/core_catalog/bindings/image.lm2#L34112):**

  ```lm2
  image.gpu\sdl\glGetShaderiv(input_shader input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:1061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1061) · [LMX adapter: image.lm2:34102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34102) · [glGetShader.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetShader.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8297a8cc8d393213).

  <a id="reading-method-capi_8297a8cc8d393213"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetSubroutineIndex`](../../docs/core_catalog/bindings/image.lm2#L34613)

  **Форма вызова [`glGetSubroutineIndex`](../../docs/core_catalog/bindings/image.lm2#L34613):**

  ```lm2
  image.gpu\sdl\glGetSubroutineIndex(input_program input_shadertype input_name)
  ```

  Источник: [SDL_opengl_glext.h:2081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2081) · [LMX adapter: image.lm2:34602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34602) · [glGetSubroutineIndex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetSubroutineIndex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_467235329b68c898).

  <a id="reading-method-capi_467235329b68c898"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetSubroutineUniformLocation`](../../docs/core_catalog/bindings/image.lm2#L34598)

  **Форма вызова [`glGetSubroutineUniformLocation`](../../docs/core_catalog/bindings/image.lm2#L34598):**

  ```lm2
  image.gpu\sdl\glGetSubroutineUniformLocation(input_program input_shadertype input_name)
  ```

  Источник: [SDL_opengl_glext.h:2080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2080) · [LMX adapter: image.lm2:34587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34587) · [glGetSubroutineUniformLocation.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetSubroutineUniformLocation.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_24ef27094f7d03b2).

  <a id="reading-method-capi_24ef27094f7d03b2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetUniformBlockIndex`](../../docs/core_catalog/bindings/image.lm2#L42124)

  **Форма вызова [`glGetUniformBlockIndex`](../../docs/core_catalog/bindings/image.lm2#L42124):**

  ```lm2
  image.gpu\sdl\glGetUniformBlockIndex(input_program input_uniformBlockName)
  ```

  Источник: [SDL_opengl_glext.h:1673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1673) · [LMX adapter: image.lm2:42116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42116) · [glGetUniformBlockIndex.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniformBlockIndex.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f6c905e574db42e8).

  <a id="reading-method-capi_f6c905e574db42e8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetUniformBufferSizeEXT`](../../docs/core_catalog/bindings/image.lm2#L35389)

  **Форма вызова [`glGetUniformBufferSizeEXT`](../../docs/core_catalog/bindings/image.lm2#L35389):**

  ```lm2
  image.gpu\sdl\glGetUniformBufferSizeEXT(input_program input_location)
  ```

  <a id="worked-capi_0de22c7fc6106120"></a>
  **Пример на LMX · `glGetUniformBufferSizeEXT`**

  Соберём входные данные для `glGetUniformBufferSizeEXT` в одном описании метода.

  ```lm2
  ReadGlGetUniformBufferSizeEXT:
      program :image.gpu\sdl\GLuint
      location :image.gpu\sdl\GLint
      return: image.gpu\sdl\GLAPI_GLint_APIENTRY
      run:
          return: image.gpu\sdl\glGetUniformBufferSizeEXT(program location)
  ```

  При вызове `run` получим значение типа `GLAPI_GLint_APIENTRY`. Его можно передать следующему методу с таким же типом входа.

  Источник: [SDL_opengl_glext.h:6814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6814) · [LMX adapter: image.lm2:35382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35382) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0de22c7fc6106120).

  <a id="reading-method-capi_0de22c7fc6106120"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetUniformIndices`](../../docs/core_catalog/bindings/image.lm2#L39390)

  **Форма вызова [`glGetUniformIndices`](../../docs/core_catalog/bindings/image.lm2#L39390):**

  ```lm2
  image.gpu\sdl\glGetUniformIndices(input_program input_uniformCount input_uniformNames input_uniformIndices)
  ```

  Источник: [SDL_opengl_glext.h:1670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1670) · [LMX adapter: image.lm2:39379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39379) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_93dbd120558b551b).

  <a id="reading-method-capi_93dbd120558b551b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetUniformLocation`](../../docs/core_catalog/bindings/image.lm2#L42084)

  **Форма вызова [`glGetUniformLocation`](../../docs/core_catalog/bindings/image.lm2#L42084):**

  ```lm2
  image.gpu\sdl\glGetUniformLocation(input_program input_name)
  ```

  Источник: [SDL_opengl_glext.h:1064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1064) · [LMX adapter: image.lm2:42051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42051) · [glGetUniformLocation.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniformLocation.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d067f25ad65e1e0b).

  <a id="reading-method-capi_d067f25ad65e1e0b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetUniformLocationARB`](../../docs/core_catalog/bindings/image.lm2#L26278)

  **Форма вызова [`glGetUniformLocationARB`](../../docs/core_catalog/bindings/image.lm2#L26278):**

  ```lm2
  image.gpu\sdl\glGetUniformLocationARB(input_programObj input_name)
  ```

  Источник: [SDL_opengl_glext.h:4484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4484) · [LMX adapter: image.lm2:26265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26265) · [gl.xml:15824](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15824)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1a0463ed1a36a772).

  <a id="reading-method-capi_1a0463ed1a36a772"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetUniformOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L35400)

  **Форма вызова [`glGetUniformOffsetEXT`](../../docs/core_catalog/bindings/image.lm2#L35400):**

  ```lm2
  image.gpu\sdl\glGetUniformOffsetEXT(input_program input_location)
  ```

  Источник: [SDL_opengl_glext.h:6815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6815) · [LMX adapter: image.lm2:35393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35393) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4fee0c665fe04938).

  <a id="reading-method-capi_4fee0c665fe04938"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetUniformSubroutineuiv`](../../docs/core_catalog/bindings/image.lm2#L20183)

  **Форма вызова [`glGetUniformSubroutineuiv`](../../docs/core_catalog/bindings/image.lm2#L20183):**

  ```lm2
  image.gpu\sdl\glGetUniformSubroutineuiv(input_shadertype input_location input_params)
  ```

  Источник: [SDL_opengl_glext.h:2086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2086) · [LMX adapter: image.lm2:20171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20171) · [glGetUniformSubroutine.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniformSubroutine.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5d95af3915140eae).

  <a id="reading-method-capi_5d95af3915140eae"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetUniformdv`](../../docs/core_catalog/bindings/image.lm2#L38302)

  **Форма вызова [`glGetUniformdv`](../../docs/core_catalog/bindings/image.lm2#L38302):**

  ```lm2
  image.gpu\sdl\glGetUniformdv(input_program input_location input_params)
  ```

  Источник: [SDL_opengl_glext.h:2079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2079) · [LMX adapter: image.lm2:38293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38293) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b76c12e70b687dae).

  <a id="reading-method-capi_b76c12e70b687dae"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetUniformfv`](../../docs/core_catalog/bindings/image.lm2#L38316)

  **Форма вызова [`glGetUniformfv`](../../docs/core_catalog/bindings/image.lm2#L38316):**

  ```lm2
  image.gpu\sdl\glGetUniformfv(input_program input_location input_params)
  ```

  Источник: [SDL_opengl_glext.h:1065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1065) · [LMX adapter: image.lm2:38307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38307) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9125b4592ae72e57).

  <a id="reading-method-capi_9125b4592ae72e57"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetUniformfvARB`](../../docs/core_catalog/bindings/image.lm2#L26136)

  **Форма вызова [`glGetUniformfvARB`](../../docs/core_catalog/bindings/image.lm2#L26136):**

  ```lm2
  image.gpu\sdl\glGetUniformfvARB(input_programObj input_location input_params)
  ```

  Источник: [SDL_opengl_glext.h:4486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4486) · [LMX adapter: image.lm2:26127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26127) · [gl.xml:15853](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15853)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cfba1ec5be066f8a).

  <a id="reading-method-capi_cfba1ec5be066f8a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetUniformi64vARB`](../../docs/core_catalog/bindings/image.lm2#L38344)

  **Форма вызова [`glGetUniformi64vARB`](../../docs/core_catalog/bindings/image.lm2#L38344):**

  ```lm2
  image.gpu\sdl\glGetUniformi64vARB(input_program input_location input_params)
  ```

  Источник: [SDL_opengl_glext.h:3746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3746) · [LMX adapter: image.lm2:38335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38335) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e8a8ab1822b2b4c6).

  <a id="reading-method-capi_e8a8ab1822b2b4c6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetUniformi64vNV`](../../docs/core_catalog/bindings/image.lm2#L38358)

  **Форма вызова [`glGetUniformi64vNV`](../../docs/core_catalog/bindings/image.lm2#L38358):**

  ```lm2
  image.gpu\sdl\glGetUniformi64vNV(input_program input_location input_params)
  ```

  Источник: [SDL_opengl_glext.h:5881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5881) · [LMX adapter: image.lm2:38349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38349) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dda7f9e11a462929).

  <a id="reading-method-capi_dda7f9e11a462929"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetUniformiv`](../../docs/core_catalog/bindings/image.lm2#L38330)

  **Форма вызова [`glGetUniformiv`](../../docs/core_catalog/bindings/image.lm2#L38330):**

  ```lm2
  image.gpu\sdl\glGetUniformiv(input_program input_location input_params)
  ```

  Источник: [SDL_opengl_glext.h:1066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1066) · [LMX adapter: image.lm2:38321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38321) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d2b27218f62fe739).

  <a id="reading-method-capi_d2b27218f62fe739"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetUniformivARB`](../../docs/core_catalog/bindings/image.lm2#L26150)

  **Форма вызова [`glGetUniformivARB`](../../docs/core_catalog/bindings/image.lm2#L26150):**

  ```lm2
  image.gpu\sdl\glGetUniformivARB(input_programObj input_location input_params)
  ```

  Источник: [SDL_opengl_glext.h:4487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4487) · [LMX adapter: image.lm2:26141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26141) · [gl.xml:15878](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15878)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_15b62312cde93a38).

  <a id="reading-method-capi_15b62312cde93a38"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetUniformui64vARB`](../../docs/core_catalog/bindings/image.lm2#L38393)

  **Форма вызова [`glGetUniformui64vARB`](../../docs/core_catalog/bindings/image.lm2#L38393):**

  ```lm2
  image.gpu\sdl\glGetUniformui64vARB(input_program input_location input_params)
  ```

  Источник: [SDL_opengl_glext.h:3747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3747) · [LMX adapter: image.lm2:38384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38384) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0ce9c478a51191fe).

  <a id="reading-method-capi_0ce9c478a51191fe"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetUniformui64vNV`](../../docs/core_catalog/bindings/image.lm2#L38407)

  **Форма вызова [`glGetUniformui64vNV`](../../docs/core_catalog/bindings/image.lm2#L38407):**

  ```lm2
  image.gpu\sdl\glGetUniformui64vNV(input_program input_location input_params)
  ```

  Источник: [SDL_opengl_glext.h:5882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5882) · [LMX adapter: image.lm2:38398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38398) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ff5f38608a3bce35).

  <a id="reading-method-capi_ff5f38608a3bce35"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetUniformuiv`](../../docs/core_catalog/bindings/image.lm2#L38372)

  **Форма вызова [`glGetUniformuiv`](../../docs/core_catalog/bindings/image.lm2#L38372):**

  ```lm2
  image.gpu\sdl\glGetUniformuiv(input_program input_location input_params)
  ```

  Источник: [SDL_opengl_glext.h:1540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1540) · [LMX adapter: image.lm2:38363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38363) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ce3c0efc2865bc49).

  <a id="reading-method-capi_ce3c0efc2865bc49"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetUniformuivEXT`](../../docs/core_catalog/bindings/image.lm2#L38379)

  **Форма вызова [`glGetUniformuivEXT`](../../docs/core_catalog/bindings/image.lm2#L38379):**

  ```lm2
  image.gpu\sdl\glGetUniformuivEXT(input_program input_location input_params)
  ```

  Источник: [SDL_opengl_glext.h:7905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7905) · [LMX adapter: image.lm2:38363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38363) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_586ed043481670b6).

  <a id="reading-method-capi_586ed043481670b6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetVariantArrayObjectfvATI`](../../docs/core_catalog/bindings/image.lm2#L33556)

  **Форма вызова [`glGetVariantArrayObjectfvATI`](../../docs/core_catalog/bindings/image.lm2#L33556):**

  ```lm2
  image.gpu\sdl\glGetVariantArrayObjectfvATI(input_id input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:6644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6644) · [LMX adapter: image.lm2:33547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33547) · [gl.xml:15921](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15921)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2c0edff0efbdd98b).

  <a id="reading-method-capi_2c0edff0efbdd98b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetVariantArrayObjectivATI`](../../docs/core_catalog/bindings/image.lm2#L33816)

  **Форма вызова [`glGetVariantArrayObjectivATI`](../../docs/core_catalog/bindings/image.lm2#L33816):**

  ```lm2
  image.gpu\sdl\glGetVariantArrayObjectivATI(input_id input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:6645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6645) · [LMX adapter: image.lm2:33771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33771) · [gl.xml:15927](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15927)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_01ff70fe4d94e938).

  <a id="reading-method-capi_01ff70fe4d94e938"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetVariantBooleanvEXT`](../../docs/core_catalog/bindings/image.lm2#L33451)

  **Форма вызова [`glGetVariantBooleanvEXT`](../../docs/core_catalog/bindings/image.lm2#L33451):**

  ```lm2
  image.gpu\sdl\glGetVariantBooleanvEXT(input_id input_value input_data)
  ```

  Источник: [SDL_opengl_glext.h:9317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9317) · [LMX adapter: image.lm2:33428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33428) · [gl.xml:15933](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15933)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8a8b20ea0cb6c26b).

  <a id="reading-method-capi_8a8b20ea0cb6c26b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetVariantFloatvEXT`](../../docs/core_catalog/bindings/image.lm2#L33583)

  **Форма вызова [`glGetVariantFloatvEXT`](../../docs/core_catalog/bindings/image.lm2#L33583):**

  ```lm2
  image.gpu\sdl\glGetVariantFloatvEXT(input_id input_value input_data)
  ```

  Источник: [SDL_opengl_glext.h:9319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9319) · [LMX adapter: image.lm2:33560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33560) · [gl.xml:15939](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15939)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_24a80439e1d10a47).

  <a id="reading-method-capi_24a80439e1d10a47"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetVariantIntegervEXT`](../../docs/core_catalog/bindings/image.lm2#L33860)

  **Форма вызова [`glGetVariantIntegervEXT`](../../docs/core_catalog/bindings/image.lm2#L33860):**

  ```lm2
  image.gpu\sdl\glGetVariantIntegervEXT(input_id input_value input_data)
  ```

  Источник: [SDL_opengl_glext.h:9318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9318) · [LMX adapter: image.lm2:33837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33837) · [gl.xml:15945](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15945)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5e89b4fe40ad6984).

  <a id="reading-method-capi_5e89b4fe40ad6984"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetVariantPointervEXT`](../../docs/core_catalog/bindings/image.lm2#L34932)

  **Форма вызова [`glGetVariantPointervEXT`](../../docs/core_catalog/bindings/image.lm2#L34932):**

  ```lm2
  image.gpu\sdl\glGetVariantPointervEXT(input_id input_value input_data)
  ```

  Источник: [SDL_opengl_glext.h:9320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9320) · [LMX adapter: image.lm2:34923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34923) · [gl.xml:15951](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15951)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_60794051731210a7).

  <a id="reading-method-capi_60794051731210a7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetnUniformdv`](../../docs/core_catalog/bindings/image.lm2#L37265)

  **Форма вызова [`glGetnUniformdv`](../../docs/core_catalog/bindings/image.lm2#L37265):**

  ```lm2
  image.gpu\sdl\glGetnUniformdv(input_program input_location input_bufSize input_params)
  ```

  Источник: [SDL_opengl_glext.h:3121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3121) · [LMX adapter: image.lm2:37254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37254) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_53b9ff2a4b89acf5).

  <a id="reading-method-capi_53b9ff2a4b89acf5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetnUniformdvARB`](../../docs/core_catalog/bindings/image.lm2#L37273)

  **Форма вызова [`glGetnUniformdvARB`](../../docs/core_catalog/bindings/image.lm2#L37273):**

  ```lm2
  image.gpu\sdl\glGetnUniformdvARB(input_program input_location input_bufSize input_params)
  ```

  Источник: [SDL_opengl_glext.h:4266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4266) · [LMX adapter: image.lm2:37254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37254) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f91128b9989aa1a8).

  <a id="reading-method-capi_f91128b9989aa1a8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetnUniformfv`](../../docs/core_catalog/bindings/image.lm2#L37289)

  **Форма вызова [`glGetnUniformfv`](../../docs/core_catalog/bindings/image.lm2#L37289):**

  ```lm2
  image.gpu\sdl\glGetnUniformfv(input_program input_location input_bufSize input_params)
  ```

  Источник: [SDL_opengl_glext.h:3122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3122) · [LMX adapter: image.lm2:37278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37278) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_809dad2a0fe6a77d).

  <a id="reading-method-capi_809dad2a0fe6a77d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetnUniformfvARB`](../../docs/core_catalog/bindings/image.lm2#L37297)

  **Форма вызова [`glGetnUniformfvARB`](../../docs/core_catalog/bindings/image.lm2#L37297):**

  ```lm2
  image.gpu\sdl\glGetnUniformfvARB(input_program input_location input_bufSize input_params)
  ```

  Источник: [SDL_opengl_glext.h:4263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4263) · [LMX adapter: image.lm2:37278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37278) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a40b6072469cc887).

  <a id="reading-method-capi_a40b6072469cc887"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetnUniformfvEXT`](../../docs/core_catalog/bindings/image.lm2#L37312)

  **Форма вызова [`glGetnUniformfvEXT`](../../docs/core_catalog/bindings/image.lm2#L37312):**

  ```lm2
  image.gpu\sdl\glGetnUniformfvEXT(input_program input_location input_bufSize input_params)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1778) · [LMX adapter: image.lm2:37301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37301) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1ea54e4d00940614).

  <a id="reading-method-capi_1ea54e4d00940614"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetnUniformfvKHR`](../../docs/core_catalog/bindings/image.lm2#L37320)

  **Форма вызова [`glGetnUniformfvKHR`](../../docs/core_catalog/bindings/image.lm2#L37320):**

  ```lm2
  image.gpu\sdl\glGetnUniformfvKHR(input_program input_location input_bufSize input_params)
  ```

  Источник: [SDL_opengles2_gl2ext.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-175) · [LMX adapter: image.lm2:37301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37301) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a6b76f16c80e0818).

  <a id="reading-method-capi_a6b76f16c80e0818"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetnUniformi64vARB`](../../docs/core_catalog/bindings/image.lm2#L37383)

  **Форма вызова [`glGetnUniformi64vARB`](../../docs/core_catalog/bindings/image.lm2#L37383):**

  ```lm2
  image.gpu\sdl\glGetnUniformi64vARB(input_program input_location input_bufSize input_params)
  ```

  Источник: [SDL_opengl_glext.h:3748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3748) · [LMX adapter: image.lm2:37372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37372) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4a68d2ee4e6f2cb4).

  <a id="reading-method-capi_4a68d2ee4e6f2cb4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetnUniformiv`](../../docs/core_catalog/bindings/image.lm2#L37336)

  **Форма вызова [`glGetnUniformiv`](../../docs/core_catalog/bindings/image.lm2#L37336):**

  ```lm2
  image.gpu\sdl\glGetnUniformiv(input_program input_location input_bufSize input_params)
  ```

  Источник: [SDL_opengl_glext.h:3123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3123) · [LMX adapter: image.lm2:37325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37325) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2f05d2b92e2dcc7b).

  <a id="reading-method-capi_2f05d2b92e2dcc7b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetnUniformivARB`](../../docs/core_catalog/bindings/image.lm2#L37344)

  **Форма вызова [`glGetnUniformivARB`](../../docs/core_catalog/bindings/image.lm2#L37344):**

  ```lm2
  image.gpu\sdl\glGetnUniformivARB(input_program input_location input_bufSize input_params)
  ```

  Источник: [SDL_opengl_glext.h:4264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4264) · [LMX adapter: image.lm2:37325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37325) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_41830985cf34d8d0).

  <a id="reading-method-capi_41830985cf34d8d0"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetnUniformivEXT`](../../docs/core_catalog/bindings/image.lm2#L37359)

  **Форма вызова [`glGetnUniformivEXT`](../../docs/core_catalog/bindings/image.lm2#L37359):**

  ```lm2
  image.gpu\sdl\glGetnUniformivEXT(input_program input_location input_bufSize input_params)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1779) · [LMX adapter: image.lm2:37348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37348) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c58875c17c7a20b2).

  <a id="reading-method-capi_c58875c17c7a20b2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetnUniformivKHR`](../../docs/core_catalog/bindings/image.lm2#L37367)

  **Форма вызова [`glGetnUniformivKHR`](../../docs/core_catalog/bindings/image.lm2#L37367):**

  ```lm2
  image.gpu\sdl\glGetnUniformivKHR(input_program input_location input_bufSize input_params)
  ```

  Источник: [SDL_opengles2_gl2ext.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-176) · [LMX adapter: image.lm2:37348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37348) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8affaf553839bf7c).

  <a id="reading-method-capi_8affaf553839bf7c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetnUniformui64vARB`](../../docs/core_catalog/bindings/image.lm2#L37438)

  **Форма вызова [`glGetnUniformui64vARB`](../../docs/core_catalog/bindings/image.lm2#L37438):**

  ```lm2
  image.gpu\sdl\glGetnUniformui64vARB(input_program input_location input_bufSize input_params)
  ```

  Источник: [SDL_opengl_glext.h:3749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3749) · [LMX adapter: image.lm2:37427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37427) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b7b0d1af469941ac).

  <a id="reading-method-capi_b7b0d1af469941ac"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetnUniformuiv`](../../docs/core_catalog/bindings/image.lm2#L37399)

  **Форма вызова [`glGetnUniformuiv`](../../docs/core_catalog/bindings/image.lm2#L37399):**

  ```lm2
  image.gpu\sdl\glGetnUniformuiv(input_program input_location input_bufSize input_params)
  ```

  Источник: [SDL_opengl_glext.h:3124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3124) · [LMX adapter: image.lm2:37388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37388) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6de17fb7787c8914).

  <a id="reading-method-capi_6de17fb7787c8914"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetnUniformuivARB`](../../docs/core_catalog/bindings/image.lm2#L37407)

  **Форма вызова [`glGetnUniformuivARB`](../../docs/core_catalog/bindings/image.lm2#L37407):**

  ```lm2
  image.gpu\sdl\glGetnUniformuivARB(input_program input_location input_bufSize input_params)
  ```

  Источник: [SDL_opengl_glext.h:4265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4265) · [LMX adapter: image.lm2:37388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37388) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a2c193529904a024).

  <a id="reading-method-capi_a2c193529904a024"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetnUniformuivKHR`](../../docs/core_catalog/bindings/image.lm2#L37422)

  **Форма вызова [`glGetnUniformuivKHR`](../../docs/core_catalog/bindings/image.lm2#L37422):**

  ```lm2
  image.gpu\sdl\glGetnUniformuivKHR(input_program input_location input_bufSize input_params)
  ```

  Источник: [SDL_opengles2_gl2ext.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-177) · [LMX adapter: image.lm2:37411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37411) · [glGetUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_61093158888a6f22).

  <a id="reading-method-capi_61093158888a6f22"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glIsNamedStringARB`](../../docs/core_catalog/bindings/image.lm2#L28167)

  **Форма вызова [`glIsNamedStringARB`](../../docs/core_catalog/bindings/image.lm2#L28167):**

  ```lm2
  image.gpu\sdl\glIsNamedStringARB(input_namelen input_name)
  ```

  Источник: [SDL_opengl_glext.h:4544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4544) · [LMX adapter: image.lm2:28160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28160) · [gl.xml:16969](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16969)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8dd5521098fd4234).

  <a id="reading-method-capi_8dd5521098fd4234"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glIsProgram`](../../docs/core_catalog/bindings/image.lm2#L9412)

  **Форма вызова [`glIsProgram`](../../docs/core_catalog/bindings/image.lm2#L9412):**

  ```lm2
  image.gpu\sdl\glIsProgram(input_program)
  ```

  Источник: [SDL_opengl_glext.h:1071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1071) · [LMX adapter: image.lm2:9407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9407) · [glIsProgram.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsProgram.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cb235b0160e97adb).

  <a id="reading-method-capi_cb235b0160e97adb"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glIsProgramARB`](../../docs/core_catalog/bindings/image.lm2#L9417)

  **Форма вызова [`glIsProgramARB`](../../docs/core_catalog/bindings/image.lm2#L9417):**

  ```lm2
  image.gpu\sdl\glIsProgramARB(input_program)
  ```

  Источник: [SDL_opengl_glext.h:3595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3595) · [LMX adapter: image.lm2:9407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9407) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_932facf509930c4c).

  <a id="reading-method-capi_932facf509930c4c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glIsProgramNV`](../../docs/core_catalog/bindings/image.lm2#L8918)

  **Форма вызова [`glIsProgramNV`](../../docs/core_catalog/bindings/image.lm2#L8918):**

  ```lm2
  image.gpu\sdl\glIsProgramNV(input_id)
  ```

  Источник: [SDL_opengl_glext.h:12096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12096) · [LMX adapter: image.lm2:8908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8908) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ecc86de5ebbe7b70).

  <a id="reading-method-capi_ecc86de5ebbe7b70"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glIsProgramPipeline`](../../docs/core_catalog/bindings/image.lm2#L9339)

  **Форма вызова [`glIsProgramPipeline`](../../docs/core_catalog/bindings/image.lm2#L9339):**

  ```lm2
  image.gpu\sdl\glIsProgramPipeline(input_pipeline)
  ```

  Источник: [SDL_opengl_glext.h:2244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2244) · [LMX adapter: image.lm2:9334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9334) · [glIsProgramPipeline.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsProgramPipeline.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ce2e1b5d8035b79d).

  <a id="reading-method-capi_ce2e1b5d8035b79d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glIsProgramPipelineEXT`](../../docs/core_catalog/bindings/image.lm2#L9362)

  **Форма вызова [`glIsProgramPipelineEXT`](../../docs/core_catalog/bindings/image.lm2#L9362):**

  ```lm2
  image.gpu\sdl\glIsProgramPipelineEXT(input_pipeline)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1909) · [LMX adapter: image.lm2:9357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9357) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3f649dd34d4c4816).

  <a id="reading-method-capi_3f649dd34d4c4816"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glIsShader`](../../docs/core_catalog/bindings/image.lm2#L9647)

  **Форма вызова [`glIsShader`](../../docs/core_catalog/bindings/image.lm2#L9647):**

  ```lm2
  image.gpu\sdl\glIsShader(input_shader)
  ```

  Источник: [SDL_opengl_glext.h:1072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1072) · [LMX adapter: image.lm2:9642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9642) · [glIsShader.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsShader.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_783bb6dfb19841b8).

  <a id="reading-method-capi_783bb6dfb19841b8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glIsVariantEnabledEXT`](../../docs/core_catalog/bindings/image.lm2#L30546)

  **Форма вызова [`glIsVariantEnabledEXT`](../../docs/core_catalog/bindings/image.lm2#L30546):**

  ```lm2
  image.gpu\sdl\glIsVariantEnabledEXT(input_id input_cap)
  ```

  Источник: [SDL_opengl_glext.h:9316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9316) · [LMX adapter: image.lm2:30539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30539) · [gl.xml:17105](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17105)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6f0e2918a6c6cbf9).

  <a id="reading-method-capi_6f0e2918a6c6cbf9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-shaders-uniform"></a>
### Скалярные и векторные uniform

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `count`, `value` | Массив значений и число scalar/vector-записей: один элемент Uniform3*v содержит три компонента. В UniformSubroutinesuiv count задаёт число индексов subroutine. |
| `program`, `location` | Программа и location uniform. Варианты без program изменяют текущую программу. |
| `v0`, `v1`, `v2`, `x`, `y`, `z` | Отдельные компоненты скалярного или векторного значения. |
| `command_buffer`, `slot_index`, `data`, `length` | Командный буфер, слот uniform-блока и передаваемый блок данных. length ограничивает копируемые данные в байтах. |

- [`image.gpu\PushGPUComputeUniformData`](../../docs/core_catalog/bindings/image.lm2#L43443)

  Помещает данные в универсальный слот командного buffer.

  **Форма вызова [`SDL_PushGPUComputeUniformData`](../../docs/core_catalog/bindings/image.lm2#L43443):**

  ```lm2
  image.gpu\sdl\PushGPUComputeUniformData(input_command_buffer input_slot_index input_data input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Последующие вызовы отрисовки в этом командном buffer будут использовать эти унифицированные данные.

  Пересылаемые данные должны соответствовать соглашениям о макете std140. На практике это означает, что вы должны убедиться, что field vec3 и vec4 выровнены по 16-byte.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gpu.c:1752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-1752)

  Источник: [SDL_gpu.h:3227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3227) · [LMX adapter: image.lm2:43432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43432) · [SDL_gpu.h:3243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3243) · [LMX adapter: image.lm2:43432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43432)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e1e624b211df726f).

  <a id="reading-method-capi_e1e624b211df726f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\PushGPUFragmentUniformData`](../../docs/core_catalog/bindings/image.lm2#L43452)

  Помещает данные в универсальный слот фрагмента в командном buffer.

  **Форма вызова [`SDL_PushGPUFragmentUniformData`](../../docs/core_catalog/bindings/image.lm2#L43452):**

  ```lm2
  image.gpu\sdl\PushGPUFragmentUniformData(input_command_buffer input_slot_index input_data input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Последующие вызовы отрисовки в этом командном buffer будут использовать эти унифицированные данные.

  Пересылаемые данные должны соответствовать соглашениям о макете std140. На практике это означает, что вы должны убедиться, что field vec3 и vec4 выровнены по 16-byte.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gpu.c:1722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-1722)

  Источник: [SDL_gpu.h:3205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3205) · [LMX adapter: image.lm2:43432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43432) · [SDL_gpu.h:3221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3221) · [LMX adapter: image.lm2:43432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43432)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_652aa8cd0f11791e).

  <a id="reading-method-capi_652aa8cd0f11791e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\PushGPUVertexUniformData`](../../docs/core_catalog/bindings/image.lm2#L43461)

  Помещает данные в универсальный слот vertex в командном buffer.

  **Форма вызова [`SDL_PushGPUVertexUniformData`](../../docs/core_catalog/bindings/image.lm2#L43461):**

  ```lm2
  image.gpu\sdl\PushGPUVertexUniformData(input_command_buffer input_slot_index input_data input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Последующие вызовы отрисовки в этом командном buffer будут использовать эти унифицированные данные.

  Пересылаемые данные должны соответствовать соглашениям о макете std140. На практике это означает, что вы должны убедиться, что field vec3 и vec4 выровнены по 16-byte.

  Подробную информацию о доступе к универсальным данным из shader см. в SDL_CreateGPUShader.

  Униформа

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gpu.c:1692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-1692)

  Источник: [SDL_gpu.c:1690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-1690) · [SDL_gpu.h:3180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3180) · [LMX adapter: image.lm2:43432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43432)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5006904278b430d1).

  <a id="reading-method-capi_5006904278b430d1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform1d`](../../docs/core_catalog/bindings/image.lm2#L35530)

  **Форма вызова [`glProgramUniform1d`](../../docs/core_catalog/bindings/image.lm2#L35530):**

  ```lm2
  image.gpu\sdl\glProgramUniform1d(input_program input_location input_v0)
  ```

  <a id="worked-capi_161129a95ed29ead"></a>
  **Пример на LMX · `glProgramUniform1d`**

  Посчитаем вызовы `glProgramUniform1d` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image.gpu\sdl\glProgramUniform1d(program location v0)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl_glext.h:2250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2250) · [LMX adapter: image.lm2:35521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35521) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_161129a95ed29ead).

  <a id="reading-method-capi_161129a95ed29ead"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform1dEXT`](../../docs/core_catalog/bindings/image.lm2#L35543)

  **Форма вызова [`glProgramUniform1dEXT`](../../docs/core_catalog/bindings/image.lm2#L35543):**

  ```lm2
  image.gpu\sdl\glProgramUniform1dEXT(input_program input_location input_x)
  ```

  Источник: [SDL_opengl_glext.h:7578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7578) · [LMX adapter: image.lm2:35534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35534) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4621a6a73f18e9a3).

  <a id="reading-method-capi_4621a6a73f18e9a3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform1dv`](../../docs/core_catalog/bindings/image.lm2#L37454)

  **Форма вызова [`glProgramUniform1dv`](../../docs/core_catalog/bindings/image.lm2#L37454):**

  ```lm2
  image.gpu\sdl\glProgramUniform1dv(input_program input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:2251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2251) · [LMX adapter: image.lm2:37443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37443) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d428cfe378717ca9).

  <a id="reading-method-capi_d428cfe378717ca9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform1dvEXT`](../../docs/core_catalog/bindings/image.lm2#L37462)

  **Форма вызова [`glProgramUniform1dvEXT`](../../docs/core_catalog/bindings/image.lm2#L37462):**

  ```lm2
  image.gpu\sdl\glProgramUniform1dvEXT(input_program input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:7582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7582) · [LMX adapter: image.lm2:37443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37443) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c9ad02fec35d48b7).

  <a id="reading-method-capi_c9ad02fec35d48b7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform1f`](../../docs/core_catalog/bindings/image.lm2#L36031)

  **Форма вызова [`glProgramUniform1f`](../../docs/core_catalog/bindings/image.lm2#L36031):**

  ```lm2
  image.gpu\sdl\glProgramUniform1f(input_program input_location input_v0)
  ```

  Источник: [SDL_opengl_glext.h:2248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2248) · [LMX adapter: image.lm2:36022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36022) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_aef45e8958c49529).

  <a id="reading-method-capi_aef45e8958c49529"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform1fEXT`](../../docs/core_catalog/bindings/image.lm2#L36038)

  **Форма вызова [`glProgramUniform1fEXT`](../../docs/core_catalog/bindings/image.lm2#L36038):**

  ```lm2
  image.gpu\sdl\glProgramUniform1fEXT(input_program input_location input_v0)
  ```

  Источник: [SDL_opengl_glext.h:7464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7464) · [LMX adapter: image.lm2:36022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36022) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_559876ba1d6fdf56).

  <a id="reading-method-capi_559876ba1d6fdf56"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform1fv`](../../docs/core_catalog/bindings/image.lm2#L37528)

  **Форма вызова [`glProgramUniform1fv`](../../docs/core_catalog/bindings/image.lm2#L37528):**

  ```lm2
  image.gpu\sdl\glProgramUniform1fv(input_program input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:2249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2249) · [LMX adapter: image.lm2:37515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37515) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c3047b540f51c79b).

  <a id="reading-method-capi_c3047b540f51c79b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform1fvEXT`](../../docs/core_catalog/bindings/image.lm2#L37538)

  **Форма вызова [`glProgramUniform1fvEXT`](../../docs/core_catalog/bindings/image.lm2#L37538):**

  ```lm2
  image.gpu\sdl\glProgramUniform1fvEXT(input_program input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:7472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7472) · [LMX adapter: image.lm2:37515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37515) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e8b547fb0bcf805b).

  <a id="reading-method-capi_e8b547fb0bcf805b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform1i`](../../docs/core_catalog/bindings/image.lm2#L36145)

  **Форма вызова [`glProgramUniform1i`](../../docs/core_catalog/bindings/image.lm2#L36145):**

  ```lm2
  image.gpu\sdl\glProgramUniform1i(input_program input_location input_v0)
  ```

  Источник: [SDL_opengl_glext.h:2246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2246) · [LMX adapter: image.lm2:36137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36137) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_106735ecd7becac3).

  <a id="reading-method-capi_106735ecd7becac3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform1i64ARB`](../../docs/core_catalog/bindings/image.lm2#L36166)

  **Форма вызова [`glProgramUniform1i64ARB`](../../docs/core_catalog/bindings/image.lm2#L36166):**

  ```lm2
  image.gpu\sdl\glProgramUniform1i64ARB(input_program input_location input_x)
  ```

  Источник: [SDL_opengl_glext.h:3750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3750) · [LMX adapter: image.lm2:36157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36157) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8ef473e383a44c44).

  <a id="reading-method-capi_8ef473e383a44c44"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform1i64NV`](../../docs/core_catalog/bindings/image.lm2#L36180)

  **Форма вызова [`glProgramUniform1i64NV`](../../docs/core_catalog/bindings/image.lm2#L36180):**

  ```lm2
  image.gpu\sdl\glProgramUniform1i64NV(input_program input_location input_x)
  ```

  Источник: [SDL_opengl_glext.h:5883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5883) · [LMX adapter: image.lm2:36171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36171) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_545cc73ce17e7a85).

  <a id="reading-method-capi_545cc73ce17e7a85"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform1i64vARB`](../../docs/core_catalog/bindings/image.lm2#L37702)

  **Форма вызова [`glProgramUniform1i64vARB`](../../docs/core_catalog/bindings/image.lm2#L37702):**

  ```lm2
  image.gpu\sdl\glProgramUniform1i64vARB(input_program input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:3754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3754) · [LMX adapter: image.lm2:37691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37691) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b65d228e9d7c1639).

  <a id="reading-method-capi_b65d228e9d7c1639"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform1i64vNV`](../../docs/core_catalog/bindings/image.lm2#L37742)

  **Форма вызова [`glProgramUniform1i64vNV`](../../docs/core_catalog/bindings/image.lm2#L37742):**

  ```lm2
  image.gpu\sdl\glProgramUniform1i64vNV(input_program input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:5887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5887) · [LMX adapter: image.lm2:37731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37731) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fef29b2b44d7ef76).

  <a id="reading-method-capi_fef29b2b44d7ef76"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform1iEXT`](../../docs/core_catalog/bindings/image.lm2#L36152)

  **Форма вызова [`glProgramUniform1iEXT`](../../docs/core_catalog/bindings/image.lm2#L36152):**

  ```lm2
  image.gpu\sdl\glProgramUniform1iEXT(input_program input_location input_v0)
  ```

  Источник: [SDL_opengl_glext.h:7468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7468) · [LMX adapter: image.lm2:36137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36137) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_975bb624c6f52769).

  <a id="reading-method-capi_975bb624c6f52769"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform1iv`](../../docs/core_catalog/bindings/image.lm2#L37616)

  **Форма вызова [`glProgramUniform1iv`](../../docs/core_catalog/bindings/image.lm2#L37616):**

  ```lm2
  image.gpu\sdl\glProgramUniform1iv(input_program input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:2247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2247) · [LMX adapter: image.lm2:37603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37603) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_40f0c23e472a9265).

  <a id="reading-method-capi_40f0c23e472a9265"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform1ivEXT`](../../docs/core_catalog/bindings/image.lm2#L37626)

  **Форма вызова [`glProgramUniform1ivEXT`](../../docs/core_catalog/bindings/image.lm2#L37626):**

  ```lm2
  image.gpu\sdl\glProgramUniform1ivEXT(input_program input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:7476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7476) · [LMX adapter: image.lm2:37603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37603) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_06c2f1b4f7b57de2).

  <a id="reading-method-capi_06c2f1b4f7b57de2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform1ui`](../../docs/core_catalog/bindings/image.lm2#L38020)

  **Форма вызова [`glProgramUniform1ui`](../../docs/core_catalog/bindings/image.lm2#L38020):**

  ```lm2
  image.gpu\sdl\glProgramUniform1ui(input_program input_location input_v0)
  ```

  Источник: [SDL_opengl_glext.h:2252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2252) · [LMX adapter: image.lm2:38011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38011) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_31ef886f0221a143).

  <a id="reading-method-capi_31ef886f0221a143"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform1ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L38074)

  **Форма вызова [`glProgramUniform1ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L38074):**

  ```lm2
  image.gpu\sdl\glProgramUniform1ui64ARB(input_program input_location input_x)
  ```

  Источник: [SDL_opengl_glext.h:3758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3758) · [LMX adapter: image.lm2:38065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38065) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c9cbb7aaf4054da8).

  <a id="reading-method-capi_c9cbb7aaf4054da8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform1ui64NV`](../../docs/core_catalog/bindings/image.lm2#L38101)

  **Форма вызова [`glProgramUniform1ui64NV`](../../docs/core_catalog/bindings/image.lm2#L38101):**

  ```lm2
  image.gpu\sdl\glProgramUniform1ui64NV(input_program input_location input_x)
  ```

  Источник: [SDL_opengl_glext.h:5891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5891) · [LMX adapter: image.lm2:38092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38092) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ff0ff1fb2b9d18ae).

  <a id="reading-method-capi_ff0ff1fb2b9d18ae"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform1ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L37870)

  **Форма вызова [`glProgramUniform1ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L37870):**

  ```lm2
  image.gpu\sdl\glProgramUniform1ui64vARB(input_program input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:3762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3762) · [LMX adapter: image.lm2:37859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37859) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0e51d3248d857410).

  <a id="reading-method-capi_0e51d3248d857410"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform1ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L37948)

  **Форма вызова [`glProgramUniform1ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L37948):**

  ```lm2
  image.gpu\sdl\glProgramUniform1ui64vNV(input_program input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:5895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5895) · [LMX adapter: image.lm2:37937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37937) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cdeea000112f7ecf).

  <a id="reading-method-capi_cdeea000112f7ecf"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform1uiEXT`](../../docs/core_catalog/bindings/image.lm2#L38027)

  **Форма вызова [`glProgramUniform1uiEXT`](../../docs/core_catalog/bindings/image.lm2#L38027):**

  ```lm2
  image.gpu\sdl\glProgramUniform1uiEXT(input_program input_location input_v0)
  ```

  Источник: [SDL_opengl_glext.h:7499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7499) · [LMX adapter: image.lm2:38011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38011) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_151a7be0cc47e88a).

  <a id="reading-method-capi_151a7be0cc47e88a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform1uiv`](../../docs/core_catalog/bindings/image.lm2#L37784)

  **Форма вызова [`glProgramUniform1uiv`](../../docs/core_catalog/bindings/image.lm2#L37784):**

  ```lm2
  image.gpu\sdl\glProgramUniform1uiv(input_program input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:2253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2253) · [LMX adapter: image.lm2:37771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37771) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_323247786c460be8).

  <a id="reading-method-capi_323247786c460be8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform1uivEXT`](../../docs/core_catalog/bindings/image.lm2#L37794)

  **Форма вызова [`glProgramUniform1uivEXT`](../../docs/core_catalog/bindings/image.lm2#L37794):**

  ```lm2
  image.gpu\sdl\glProgramUniform1uivEXT(input_program input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:7503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7503) · [LMX adapter: image.lm2:37771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37771) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_596ae983df6d45aa).

  <a id="reading-method-capi_596ae983df6d45aa"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform2d`](../../docs/core_catalog/bindings/image.lm2#L35558)

  **Форма вызова [`glProgramUniform2d`](../../docs/core_catalog/bindings/image.lm2#L35558):**

  ```lm2
  image.gpu\sdl\glProgramUniform2d(input_program input_location input_v0 input_v1)
  ```

  Источник: [SDL_opengl_glext.h:2258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2258) · [LMX adapter: image.lm2:35548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35548) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2dc01b0352a7862c).

  <a id="reading-method-capi_2dc01b0352a7862c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform2dEXT`](../../docs/core_catalog/bindings/image.lm2#L35572)

  **Форма вызова [`glProgramUniform2dEXT`](../../docs/core_catalog/bindings/image.lm2#L35572):**

  ```lm2
  image.gpu\sdl\glProgramUniform2dEXT(input_program input_location input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:7579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7579) · [LMX adapter: image.lm2:35562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35562) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e5dae98e17797c4a).

  <a id="reading-method-capi_e5dae98e17797c4a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform2dv`](../../docs/core_catalog/bindings/image.lm2#L37470)

  **Форма вызова [`glProgramUniform2dv`](../../docs/core_catalog/bindings/image.lm2#L37470):**

  ```lm2
  image.gpu\sdl\glProgramUniform2dv(input_program input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:2259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2259) · [LMX adapter: image.lm2:37443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37443) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bfdad5bab38d6e8b).

  <a id="reading-method-capi_bfdad5bab38d6e8b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform2dvEXT`](../../docs/core_catalog/bindings/image.lm2#L37478)

  **Форма вызова [`glProgramUniform2dvEXT`](../../docs/core_catalog/bindings/image.lm2#L37478):**

  ```lm2
  image.gpu\sdl\glProgramUniform2dvEXT(input_program input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:7583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7583) · [LMX adapter: image.lm2:37443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37443) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cf1766d71ff87b6f).

  <a id="reading-method-capi_cf1766d71ff87b6f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform2f`](../../docs/core_catalog/bindings/image.lm2#L36053)

  **Форма вызова [`glProgramUniform2f`](../../docs/core_catalog/bindings/image.lm2#L36053):**

  ```lm2
  image.gpu\sdl\glProgramUniform2f(input_program input_location input_v0 input_v1)
  ```

  Источник: [SDL_opengl_glext.h:2256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2256) · [LMX adapter: image.lm2:36043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36043) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_27b6ec742b9fce21).

  <a id="reading-method-capi_27b6ec742b9fce21"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform2fEXT`](../../docs/core_catalog/bindings/image.lm2#L36061)

  **Форма вызова [`glProgramUniform2fEXT`](../../docs/core_catalog/bindings/image.lm2#L36061):**

  ```lm2
  image.gpu\sdl\glProgramUniform2fEXT(input_program input_location input_v0 input_v1)
  ```

  Источник: [SDL_opengl_glext.h:7465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7465) · [LMX adapter: image.lm2:36043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36043) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a09a78a84fcb02d8).

  <a id="reading-method-capi_a09a78a84fcb02d8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform2fv`](../../docs/core_catalog/bindings/image.lm2#L37548)

  **Форма вызова [`glProgramUniform2fv`](../../docs/core_catalog/bindings/image.lm2#L37548):**

  ```lm2
  image.gpu\sdl\glProgramUniform2fv(input_program input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:2257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2257) · [LMX adapter: image.lm2:37515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37515) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_86513caf7368bc25).

  <a id="reading-method-capi_86513caf7368bc25"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform2fvEXT`](../../docs/core_catalog/bindings/image.lm2#L37558)

  **Форма вызова [`glProgramUniform2fvEXT`](../../docs/core_catalog/bindings/image.lm2#L37558):**

  ```lm2
  image.gpu\sdl\glProgramUniform2fvEXT(input_program input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:7473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7473) · [LMX adapter: image.lm2:37515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37515) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f7166c875e943d8b).

  <a id="reading-method-capi_f7166c875e943d8b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform2i`](../../docs/core_catalog/bindings/image.lm2#L36311)

  **Форма вызова [`glProgramUniform2i`](../../docs/core_catalog/bindings/image.lm2#L36311):**

  ```lm2
  image.gpu\sdl\glProgramUniform2i(input_program input_location input_v0 input_v1)
  ```

  Источник: [SDL_opengl_glext.h:2254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2254) · [LMX adapter: image.lm2:36302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36302) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e3bd0d4f1aa8dee9).

  <a id="reading-method-capi_e3bd0d4f1aa8dee9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform2i64ARB`](../../docs/core_catalog/bindings/image.lm2#L36243)

  **Форма вызова [`glProgramUniform2i64ARB`](../../docs/core_catalog/bindings/image.lm2#L36243):**

  ```lm2
  image.gpu\sdl\glProgramUniform2i64ARB(input_program input_location input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:3751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3751) · [LMX adapter: image.lm2:36233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36233) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fe856768b0a2e24b).

  <a id="reading-method-capi_fe856768b0a2e24b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform2i64NV`](../../docs/core_catalog/bindings/image.lm2#L36195)

  **Форма вызова [`glProgramUniform2i64NV`](../../docs/core_catalog/bindings/image.lm2#L36195):**

  ```lm2
  image.gpu\sdl\glProgramUniform2i64NV(input_program input_location input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:5884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5884) · [LMX adapter: image.lm2:36185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36185) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_36e6e9a281238e0c).

  <a id="reading-method-capi_36e6e9a281238e0c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform2i64vARB`](../../docs/core_catalog/bindings/image.lm2#L37710)

  **Форма вызова [`glProgramUniform2i64vARB`](../../docs/core_catalog/bindings/image.lm2#L37710):**

  ```lm2
  image.gpu\sdl\glProgramUniform2i64vARB(input_program input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:3755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3755) · [LMX adapter: image.lm2:37691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37691) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0b52f62622fc922d).

  <a id="reading-method-capi_0b52f62622fc922d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform2i64vNV`](../../docs/core_catalog/bindings/image.lm2#L37750)

  **Форма вызова [`glProgramUniform2i64vNV`](../../docs/core_catalog/bindings/image.lm2#L37750):**

  ```lm2
  image.gpu\sdl\glProgramUniform2i64vNV(input_program input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:5888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5888) · [LMX adapter: image.lm2:37731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37731) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d53cacd7976ecfb6).

  <a id="reading-method-capi_d53cacd7976ecfb6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform2iEXT`](../../docs/core_catalog/bindings/image.lm2#L36319)

  **Форма вызова [`glProgramUniform2iEXT`](../../docs/core_catalog/bindings/image.lm2#L36319):**

  ```lm2
  image.gpu\sdl\glProgramUniform2iEXT(input_program input_location input_v0 input_v1)
  ```

  Источник: [SDL_opengl_glext.h:7469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7469) · [LMX adapter: image.lm2:36302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-36302) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1a7a0f0ea19e155c).

  <a id="reading-method-capi_1a7a0f0ea19e155c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform2iv`](../../docs/core_catalog/bindings/image.lm2#L37636)

  **Форма вызова [`glProgramUniform2iv`](../../docs/core_catalog/bindings/image.lm2#L37636):**

  ```lm2
  image.gpu\sdl\glProgramUniform2iv(input_program input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:2255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2255) · [LMX adapter: image.lm2:37603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37603) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_25ec948967e59c69).

  <a id="reading-method-capi_25ec948967e59c69"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform2ivEXT`](../../docs/core_catalog/bindings/image.lm2#L37646)

  **Форма вызова [`glProgramUniform2ivEXT`](../../docs/core_catalog/bindings/image.lm2#L37646):**

  ```lm2
  image.gpu\sdl\glProgramUniform2ivEXT(input_program input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:7477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7477) · [LMX adapter: image.lm2:37603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37603) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6b161fe0d22577ee).

  <a id="reading-method-capi_6b161fe0d22577ee"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform2ui`](../../docs/core_catalog/bindings/image.lm2#L38228)

  **Форма вызова [`glProgramUniform2ui`](../../docs/core_catalog/bindings/image.lm2#L38228):**

  ```lm2
  image.gpu\sdl\glProgramUniform2ui(input_program input_location input_v0 input_v1)
  ```

  Источник: [SDL_opengl_glext.h:2260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2260) · [LMX adapter: image.lm2:38218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38218) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3a2bb5387d08db7d).

  <a id="reading-method-capi_3a2bb5387d08db7d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform2ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L38164)

  **Форма вызова [`glProgramUniform2ui64ARB`](../../docs/core_catalog/bindings/image.lm2#L38164):**

  ```lm2
  image.gpu\sdl\glProgramUniform2ui64ARB(input_program input_location input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:3759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3759) · [LMX adapter: image.lm2:38154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38154) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9f9635b6314d43c7).

  <a id="reading-method-capi_9f9635b6314d43c7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform2ui64NV`](../../docs/core_catalog/bindings/image.lm2#L38116)

  **Форма вызова [`glProgramUniform2ui64NV`](../../docs/core_catalog/bindings/image.lm2#L38116):**

  ```lm2
  image.gpu\sdl\glProgramUniform2ui64NV(input_program input_location input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:5892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5892) · [LMX adapter: image.lm2:38106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38106) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9881cea41b339eba).

  <a id="reading-method-capi_9881cea41b339eba"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform2ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L37878)

  **Форма вызова [`glProgramUniform2ui64vARB`](../../docs/core_catalog/bindings/image.lm2#L37878):**

  ```lm2
  image.gpu\sdl\glProgramUniform2ui64vARB(input_program input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:3763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3763) · [LMX adapter: image.lm2:37859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37859) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2107950851c17807).

  <a id="reading-method-capi_2107950851c17807"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform2ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L37956)

  **Форма вызова [`glProgramUniform2ui64vNV`](../../docs/core_catalog/bindings/image.lm2#L37956):**

  ```lm2
  image.gpu\sdl\glProgramUniform2ui64vNV(input_program input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:5896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5896) · [LMX adapter: image.lm2:37937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37937) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2c7b586fb99ec7fa).

  <a id="reading-method-capi_2c7b586fb99ec7fa"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform2uiEXT`](../../docs/core_catalog/bindings/image.lm2#L38236)

  **Форма вызова [`glProgramUniform2uiEXT`](../../docs/core_catalog/bindings/image.lm2#L38236):**

  ```lm2
  image.gpu\sdl\glProgramUniform2uiEXT(input_program input_location input_v0 input_v1)
  ```

  Источник: [SDL_opengl_glext.h:7500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7500) · [LMX adapter: image.lm2:38218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38218) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a4dd195b9ff3dfeb).

  <a id="reading-method-capi_a4dd195b9ff3dfeb"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform2uiv`](../../docs/core_catalog/bindings/image.lm2#L37804)

  **Форма вызова [`glProgramUniform2uiv`](../../docs/core_catalog/bindings/image.lm2#L37804):**

  ```lm2
  image.gpu\sdl\glProgramUniform2uiv(input_program input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:2261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2261) · [LMX adapter: image.lm2:37771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37771) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6baca001c4e143aa).

  <a id="reading-method-capi_6baca001c4e143aa"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform2uivEXT`](../../docs/core_catalog/bindings/image.lm2#L37814)

  **Форма вызова [`glProgramUniform2uivEXT`](../../docs/core_catalog/bindings/image.lm2#L37814):**

  ```lm2
  image.gpu\sdl\glProgramUniform2uivEXT(input_program input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:7504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7504) · [LMX adapter: image.lm2:37771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37771) · [glProgramUniform.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glProgramUniform.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_caf36ec29046e702).

  <a id="reading-method-capi_caf36ec29046e702"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform3d`](../../docs/core_catalog/bindings/image.lm2#L35588)

  **Форма вызова [`glProgramUniform3d`](../../docs/core_catalog/bindings/image.lm2#L35588):**

  ```lm2
  image.gpu\sdl\glProgramUniform3d(input_program input_location input_v0 input_v1 input_v2)
  ```

  Источник: [SDL_opengl_glext.h:2266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2266) · [LMX adapter: image.lm2:35577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35577) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3b4d8a20dcb7cf87).

  <a id="reading-method-capi_3b4d8a20dcb7cf87"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform3dEXT`](../../docs/core_catalog/bindings/image.lm2#L35603)

  **Форма вызова [`glProgramUniform3dEXT`](../../docs/core_catalog/bindings/image.lm2#L35603):**

  ```lm2
  image.gpu\sdl\glProgramUniform3dEXT(input_program input_location input_x input_y input_z)
  ```

  Источник: [SDL_opengl_glext.h:7580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7580) · [LMX adapter: image.lm2:35592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35592) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ed667466a92dc03b).

  <a id="reading-method-capi_ed667466a92dc03b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform3dv`](../../docs/core_catalog/bindings/image.lm2#L37486)

  **Форма вызова [`glProgramUniform3dv`](../../docs/core_catalog/bindings/image.lm2#L37486):**

  ```lm2
  image.gpu\sdl\glProgramUniform3dv(input_program input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:2267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2267) · [LMX adapter: image.lm2:37443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37443) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_32dc9d191acb7cc5).

  <a id="reading-method-capi_32dc9d191acb7cc5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramUniform3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L37494)

  **Форма вызова [`glProgramUniform3dvEXT`](../../docs/core_catalog/bindings/image.lm2#L37494):**

  ```lm2
  image.gpu\sdl\glProgramUniform3dvEXT(input_program input_location input_count input_value)
  ```

  Источник: [SDL_opengl_glext.h:7584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7584) · [LMX adapter: image.lm2:37443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-37443) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_876d9665d0026492).

  <a id="reading-method-capi_876d9665d0026492"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-shaders-program-storage"></a>
### Загрузка и размещение программы

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `shaders`, `program`, `programs`, `pipelines` | Shader, связанная программа или pipeline. Attach/Detach получает программу и shader; Use выбирает программу для последующих команд. |
| `target`, `format`, `string`, `len`, `stringlen` | Категория/формат программы и её исходный текст или байты с длиной. |
| `n`, `numPrograms`, `maxPrograms`, `numShaders`, `maxShaders`, `residences` | Количество объектов/ёмкость списка и выходные признаки размещения в памяти GPU. |
| `id`, `name`, `namelen`, `location`, `type`, `params`, `range`, `coeffs`, `components`, `genMode` | Идентификатор/имя параметра, место результата и параметры генерации значений программы. |

- [`image.gpu\glAreProgramsResidentNV`](../../docs/core_catalog/bindings/image.lm2#L29568)

  **Форма вызова [`glAreProgramsResidentNV`](../../docs/core_catalog/bindings/image.lm2#L29568):**

  ```lm2
  image.gpu\sdl\glAreProgramsResidentNV(input_n input_programs input_residences)
  ```

  Источник: [SDL_opengl_glext.h:12082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12082) · [LMX adapter: image.lm2:29559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29559) · [gl.xml:7336](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7336)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9d91fe17d0a62a88).

  <a id="reading-method-capi_9d91fe17d0a62a88"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glExecuteProgramNV`](../../docs/core_catalog/bindings/image.lm2#L24243)

  **Форма вызова [`glExecuteProgramNV`](../../docs/core_catalog/bindings/image.lm2#L24243):**

  ```lm2
  image.gpu\sdl\glExecuteProgramNV(input_target input_id input_params)
  ```

  Источник: [SDL_opengl_glext.h:12085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12085) · [LMX adapter: image.lm2:24234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24234) · [gl.xml:12026](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12026)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b79f01c345a5b859).

  <a id="reading-method-capi_b79f01c345a5b859"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glExtGetProgramsQCOM`](../../docs/core_catalog/bindings/image.lm2#L43388)

  **Форма вызова [`glExtGetProgramsQCOM`](../../docs/core_catalog/bindings/image.lm2#L43388):**

  ```lm2
  image.gpu\sdl\glExtGetProgramsQCOM(input_programs input_maxPrograms input_numPrograms)
  ```

  Источник: [SDL_opengles2_gl2ext.h:3877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3877) · [LMX adapter: image.lm2:43379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43379) · [gl.xml:12057](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12057)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f963e823e97e76fd).

  <a id="reading-method-capi_f963e823e97e76fd"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glExtGetShadersQCOM`](../../docs/core_catalog/bindings/image.lm2#L43414)

  **Форма вызова [`glExtGetShadersQCOM`](../../docs/core_catalog/bindings/image.lm2#L43414):**

  ```lm2
  image.gpu\sdl\glExtGetShadersQCOM(input_shaders input_maxShaders input_numShaders)
  ```

  Источник: [SDL_opengles2_gl2ext.h:3876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-3876) · [LMX adapter: image.lm2:43405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43405) · [gl.xml:12069](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12069)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a97bdb7d3bb0d2f8).

  <a id="reading-method-capi_a97bdb7d3bb0d2f8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGenFragmentShadersATI`](../../docs/core_catalog/bindings/image.lm2#L9496)

  **Форма вызова [`glGenFragmentShadersATI`](../../docs/core_catalog/bindings/image.lm2#L9496):**

  ```lm2
  image.gpu\sdl\glGenFragmentShadersATI(input_range)
  ```

  <a id="worked-capi_53368d25c890b4db"></a>
  **Пример на LMX · `glGenFragmentShadersATI`**

  Соберём входные данные для `glGenFragmentShadersATI` в одном описании метода.

  ```lm2
  ReadGlGenFragmentShadersATI:
      range :image.gpu\sdl\GLuint
      return: image.gpu\sdl\GLAPI_GLuint_APIENTRY
      run:
          return: image.gpu\sdl\glGenFragmentShadersATI(range)
  ```

  При вызове `run` получим значение типа `GLAPI_GLuint_APIENTRY`. Его можно передать следующему методу с таким же типом входа.

  Источник: [SDL_opengl_glext.h:6504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6504) · [LMX adapter: image.lm2:9491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9491) · [gl.xml:12843](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12843)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_53368d25c890b4db).

  <a id="reading-method-capi_53368d25c890b4db"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGenProgramPipelines`](../../docs/core_catalog/bindings/image.lm2#L29013)

  **Форма вызова [`glGenProgramPipelines`](../../docs/core_catalog/bindings/image.lm2#L29013):**

  ```lm2
  image.gpu\sdl\glGenProgramPipelines(input_n input_pipelines)
  ```

  Источник: [SDL_opengl_glext.h:2243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2243) · [LMX adapter: image.lm2:29000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29000) · [glGenProgramPipelines.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenProgramPipelines.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_be64c3cd8df1fb8a).

  <a id="reading-method-capi_be64c3cd8df1fb8a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGenProgramPipelinesEXT`](../../docs/core_catalog/bindings/image.lm2#L29024)

  **Форма вызова [`glGenProgramPipelinesEXT`](../../docs/core_catalog/bindings/image.lm2#L29024):**

  ```lm2
  image.gpu\sdl\glGenProgramPipelinesEXT(input_n input_pipelines)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1906) · [LMX adapter: image.lm2:29017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29017) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1e430ba7d99bdf04).

  <a id="reading-method-capi_1e430ba7d99bdf04"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGenProgramsARB`](../../docs/core_catalog/bindings/image.lm2#L29035)

  **Форма вызова [`glGenProgramsARB`](../../docs/core_catalog/bindings/image.lm2#L29035):**

  ```lm2
  image.gpu\sdl\glGenProgramsARB(input_n input_programs)
  ```

  Источник: [SDL_opengl_glext.h:3580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3580) · [LMX adapter: image.lm2:29028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29028) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bad287c93cfb715d).

  <a id="reading-method-capi_bad287c93cfb715d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGenProgramsNV`](../../docs/core_catalog/bindings/image.lm2#L29041)

  **Форма вызова [`glGenProgramsNV`](../../docs/core_catalog/bindings/image.lm2#L29041):**

  ```lm2
  image.gpu\sdl\glGenProgramsNV(input_n input_programs)
  ```

  Источник: [SDL_opengl_glext.h:12086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12086) · [LMX adapter: image.lm2:29028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29028) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7873378d67653e52).

  <a id="reading-method-capi_7873378d67653e52"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glLoadProgramNV`](../../docs/core_catalog/bindings/image.lm2#L23207)

  **Форма вызова [`glLoadProgramNV`](../../docs/core_catalog/bindings/image.lm2#L23207):**

  ```lm2
  image.gpu\sdl\glLoadProgramNV(input_target input_id input_len input_program)
  ```

  Источник: [SDL_opengl_glext.h:12097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12097) · [LMX adapter: image.lm2:23196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23196) · [gl.xml:17375](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17375)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2d89ad7f4149e41d).

  <a id="reading-method-capi_2d89ad7f4149e41d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNamedProgramStringEXT`](../../docs/core_catalog/bindings/image.lm2#L31110)

  **Форма вызова [`glNamedProgramStringEXT`](../../docs/core_catalog/bindings/image.lm2#L31110):**

  ```lm2
  image.gpu\sdl\glNamedProgramStringEXT(input_program input_target input_format input_len input_string)
  ```

  Источник: [SDL_opengl_glext.h:7521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7521) · [LMX adapter: image.lm2:31098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31098) · [gl.xml:19622](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19622)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d1cb7ac8d223c84b).

  <a id="reading-method-capi_d1cb7ac8d223c84b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNamedStringARB`](../../docs/core_catalog/bindings/image.lm2#L20220)

  **Форма вызова [`glNamedStringARB`](../../docs/core_catalog/bindings/image.lm2#L20220):**

  ```lm2
  image.gpu\sdl\glNamedStringARB(input_type input_namelen input_name input_stringlen input_string)
  ```

  Источник: [SDL_opengl_glext.h:4541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4541) · [LMX adapter: image.lm2:20207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20207) · [gl.xml:19678](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19678)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a22a00d5c5b1add1).

  <a id="reading-method-capi_a22a00d5c5b1add1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramPathFragmentInputGenNV`](../../docs/core_catalog/bindings/image.lm2#L35827)

  **Форма вызова [`glProgramPathFragmentInputGenNV`](../../docs/core_catalog/bindings/image.lm2#L35827):**

  ```lm2
  image.gpu\sdl\glProgramPathFragmentInputGenNV(input_program input_location input_genMode input_components input_coeffs)
  ```

  Источник: [SDL_opengl_glext.h:11101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11101) · [LMX adapter: image.lm2:35813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35813) · [gl.xml:20979](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20979)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_621e145ebfc1f4ca).

  <a id="reading-method-capi_621e145ebfc1f4ca"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramStringARB`](../../docs/core_catalog/bindings/image.lm2#L15229)

  **Форма вызова [`glProgramStringARB`](../../docs/core_catalog/bindings/image.lm2#L15229):**

  ```lm2
  image.gpu\sdl\glProgramStringARB(input_target input_format input_len input_string)
  ```

  Источник: [SDL_opengl_glext.h:3577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3577) · [LMX adapter: image.lm2:15219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-15219) · [gl.xml:20987](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20987)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_91d1fd240531dc5a).

  <a id="reading-method-capi_91d1fd240531dc5a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-shaders-program-params"></a>
### Параметры программ расширений

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `program`, `target`, `id`, `index`, `bindingIndex`, `wordIndex` | Программа, категория/номер параметра, номер привязки или слова параметра. |
| `x`, `y`, `z`, `w`, `v`, `params`, `count` | Компоненты значения либо массив параметров и число записей. |
| `name`, `len` | Имя параметра и длина имени. |

- [`image.gpu\glNamedProgramLocalParameter4dEXT`](../../docs/core_catalog/bindings/image.lm2#L32675)

  **Форма вызова [`glNamedProgramLocalParameter4dEXT`](../../docs/core_catalog/bindings/image.lm2#L32675):**

  ```lm2
  image.gpu\sdl\glNamedProgramLocalParameter4dEXT(input_program input_target input_index input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:7522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7522) · [LMX adapter: image.lm2:32661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32661) · [gl.xml:19526](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19526)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_82cf280ab781ab92).

  <a id="reading-method-capi_82cf280ab781ab92"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNamedProgramLocalParameter4dvEXT`](../../docs/core_catalog/bindings/image.lm2#L33217)

  **Форма вызова [`glNamedProgramLocalParameter4dvEXT`](../../docs/core_catalog/bindings/image.lm2#L33217):**

  ```lm2
  image.gpu\sdl\glNamedProgramLocalParameter4dvEXT(input_program input_target input_index input_params)
  ```

  Источник: [SDL_opengl_glext.h:7523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7523) · [LMX adapter: image.lm2:33206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33206) · [gl.xml:19537](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19537)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_80b9e2e883591859).

  <a id="reading-method-capi_80b9e2e883591859"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNamedProgramLocalParameter4fEXT`](../../docs/core_catalog/bindings/image.lm2#L32784)

  **Форма вызова [`glNamedProgramLocalParameter4fEXT`](../../docs/core_catalog/bindings/image.lm2#L32784):**

  ```lm2
  image.gpu\sdl\glNamedProgramLocalParameter4fEXT(input_program input_target input_index input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:7524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7524) · [LMX adapter: image.lm2:32770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32770) · [gl.xml:19544](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19544)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c86219a99c0ab255).

  <a id="reading-method-capi_c86219a99c0ab255"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNamedProgramLocalParameter4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L33233)

  **Форма вызова [`glNamedProgramLocalParameter4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L33233):**

  ```lm2
  image.gpu\sdl\glNamedProgramLocalParameter4fvEXT(input_program input_target input_index input_params)
  ```

  Источник: [SDL_opengl_glext.h:7525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7525) · [LMX adapter: image.lm2:33222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33222) · [gl.xml:19555](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19555)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b7d779f1c79e27a6).

  <a id="reading-method-capi_b7d779f1c79e27a6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNamedProgramLocalParameterI4iEXT`](../../docs/core_catalog/bindings/image.lm2#L32871)

  **Форма вызова [`glNamedProgramLocalParameterI4iEXT`](../../docs/core_catalog/bindings/image.lm2#L32871):**

  ```lm2
  image.gpu\sdl\glNamedProgramLocalParameterI4iEXT(input_program input_target input_index input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:7508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7508) · [LMX adapter: image.lm2:32857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32857) · [gl.xml:19562](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19562)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ddbfab5a941bf28b).

  <a id="reading-method-capi_ddbfab5a941bf28b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNamedProgramLocalParameterI4ivEXT`](../../docs/core_catalog/bindings/image.lm2#L33249)

  **Форма вызова [`glNamedProgramLocalParameterI4ivEXT`](../../docs/core_catalog/bindings/image.lm2#L33249):**

  ```lm2
  image.gpu\sdl\glNamedProgramLocalParameterI4ivEXT(input_program input_target input_index input_params)
  ```

  Источник: [SDL_opengl_glext.h:7509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7509) · [LMX adapter: image.lm2:33238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33238) · [gl.xml:19573](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19573)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_afe5d8a1a37cce45).

  <a id="reading-method-capi_afe5d8a1a37cce45"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNamedProgramLocalParameterI4uiEXT`](../../docs/core_catalog/bindings/image.lm2#L33084)

  **Форма вызова [`glNamedProgramLocalParameterI4uiEXT`](../../docs/core_catalog/bindings/image.lm2#L33084):**

  ```lm2
  image.gpu\sdl\glNamedProgramLocalParameterI4uiEXT(input_program input_target input_index input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:7511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7511) · [LMX adapter: image.lm2:33071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33071) · [gl.xml:19580](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19580)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_964313e146acefb7).

  <a id="reading-method-capi_964313e146acefb7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNamedProgramLocalParameterI4uivEXT`](../../docs/core_catalog/bindings/image.lm2#L33265)

  **Форма вызова [`glNamedProgramLocalParameterI4uivEXT`](../../docs/core_catalog/bindings/image.lm2#L33265):**

  ```lm2
  image.gpu\sdl\glNamedProgramLocalParameterI4uivEXT(input_program input_target input_index input_params)
  ```

  Источник: [SDL_opengl_glext.h:7512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7512) · [LMX adapter: image.lm2:33254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33254) · [gl.xml:19591](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19591)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_68752215fceec87f).

  <a id="reading-method-capi_68752215fceec87f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNamedProgramLocalParameters4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L33011)

  **Форма вызова [`glNamedProgramLocalParameters4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L33011):**

  ```lm2
  image.gpu\sdl\glNamedProgramLocalParameters4fvEXT(input_program input_target input_index input_count input_params)
  ```

  Источник: [SDL_opengl_glext.h:7507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7507) · [LMX adapter: image.lm2:32998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32998) · [gl.xml:19598](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19598)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_742bfc8c5759747e).

  <a id="reading-method-capi_742bfc8c5759747e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNamedProgramLocalParametersI4ivEXT`](../../docs/core_catalog/bindings/image.lm2#L33029)

  **Форма вызова [`glNamedProgramLocalParametersI4ivEXT`](../../docs/core_catalog/bindings/image.lm2#L33029):**

  ```lm2
  image.gpu\sdl\glNamedProgramLocalParametersI4ivEXT(input_program input_target input_index input_count input_params)
  ```

  Источник: [SDL_opengl_glext.h:7510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7510) · [LMX adapter: image.lm2:33016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33016) · [gl.xml:19606](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19606)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3ceacad5ef20b2bb).

  <a id="reading-method-capi_3ceacad5ef20b2bb"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glNamedProgramLocalParametersI4uivEXT`](../../docs/core_catalog/bindings/image.lm2#L33047)

  **Форма вызова [`glNamedProgramLocalParametersI4uivEXT`](../../docs/core_catalog/bindings/image.lm2#L33047):**

  ```lm2
  image.gpu\sdl\glNamedProgramLocalParametersI4uivEXT(input_program input_target input_index input_count input_params)
  ```

  Источник: [SDL_opengl_glext.h:7513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7513) · [LMX adapter: image.lm2:33034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33034) · [gl.xml:19614](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19614)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6b7b39c42bbdf92d).

  <a id="reading-method-capi_6b7b39c42bbdf92d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramBufferParametersIivNV`](../../docs/core_catalog/bindings/image.lm2#L23620)

  **Форма вызова [`glProgramBufferParametersIivNV`](../../docs/core_catalog/bindings/image.lm2#L23620):**

  ```lm2
  image.gpu\sdl\glProgramBufferParametersIivNV(input_target input_bindingIndex input_wordIndex input_count input_params)
  ```

  Источник: [SDL_opengl_glext.h:10807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10807) · [LMX adapter: image.lm2:23608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23608) · [gl.xml:20675](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20675)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c82cd64d4530712b).

  <a id="reading-method-capi_c82cd64d4530712b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramBufferParametersIuivNV`](../../docs/core_catalog/bindings/image.lm2#L23637)

  **Форма вызова [`glProgramBufferParametersIuivNV`](../../docs/core_catalog/bindings/image.lm2#L23637):**

  ```lm2
  image.gpu\sdl\glProgramBufferParametersIuivNV(input_target input_bindingIndex input_wordIndex input_count input_params)
  ```

  Источник: [SDL_opengl_glext.h:10808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10808) · [LMX adapter: image.lm2:23625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23625) · [gl.xml:20683](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20683)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a1075d4478d1bc32).

  <a id="reading-method-capi_a1075d4478d1bc32"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramBufferParametersfvNV`](../../docs/core_catalog/bindings/image.lm2#L23603)

  **Форма вызова [`glProgramBufferParametersfvNV`](../../docs/core_catalog/bindings/image.lm2#L23603):**

  ```lm2
  image.gpu\sdl\glProgramBufferParametersfvNV(input_target input_bindingIndex input_wordIndex input_count input_params)
  ```

  Источник: [SDL_opengl_glext.h:10806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10806) · [LMX adapter: image.lm2:23591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23591) · [gl.xml:20691](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20691)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1dbbd225a8658d4b).

  <a id="reading-method-capi_1dbbd225a8658d4b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramEnvParameter4dARB`](../../docs/core_catalog/bindings/image.lm2#L22650)

  **Форма вызова [`glProgramEnvParameter4dARB`](../../docs/core_catalog/bindings/image.lm2#L22650):**

  ```lm2
  image.gpu\sdl\glProgramEnvParameter4dARB(input_target input_index input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:3581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3581) · [LMX adapter: image.lm2:22638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22638) · [gl.xml:20699](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20699)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2586fde004103b55).

  <a id="reading-method-capi_2586fde004103b55"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramEnvParameter4dvARB`](../../docs/core_catalog/bindings/image.lm2#L24196)

  **Форма вызова [`glProgramEnvParameter4dvARB`](../../docs/core_catalog/bindings/image.lm2#L24196):**

  ```lm2
  image.gpu\sdl\glProgramEnvParameter4dvARB(input_target input_index input_params)
  ```

  Источник: [SDL_opengl_glext.h:3582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3582) · [LMX adapter: image.lm2:24187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24187) · [gl.xml:20709](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20709)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bc905543dd991566).

  <a id="reading-method-capi_bc905543dd991566"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramEnvParameter4fARB`](../../docs/core_catalog/bindings/image.lm2#L22883)

  **Форма вызова [`glProgramEnvParameter4fARB`](../../docs/core_catalog/bindings/image.lm2#L22883):**

  ```lm2
  image.gpu\sdl\glProgramEnvParameter4fARB(input_target input_index input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:3583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3583) · [LMX adapter: image.lm2:22871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22871) · [gl.xml:20715](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20715)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3744cefab27a959d).

  <a id="reading-method-capi_3744cefab27a959d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramEnvParameter4fvARB`](../../docs/core_catalog/bindings/image.lm2#L24256)

  **Форма вызова [`glProgramEnvParameter4fvARB`](../../docs/core_catalog/bindings/image.lm2#L24256):**

  ```lm2
  image.gpu\sdl\glProgramEnvParameter4fvARB(input_target input_index input_params)
  ```

  Источник: [SDL_opengl_glext.h:3584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3584) · [LMX adapter: image.lm2:24247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24247) · [gl.xml:20725](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20725)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_640b9a8d300d0204).

  <a id="reading-method-capi_640b9a8d300d0204"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramEnvParameterI4iNV`](../../docs/core_catalog/bindings/image.lm2#L22920)

  **Форма вызова [`glProgramEnvParameterI4iNV`](../../docs/core_catalog/bindings/image.lm2#L22920):**

  ```lm2
  image.gpu\sdl\glProgramEnvParameterI4iNV(input_target input_index input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:10495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10495) · [LMX adapter: image.lm2:22908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22908) · [gl.xml:20731](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20731)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7905353278d3b083).

  <a id="reading-method-capi_7905353278d3b083"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramEnvParameterI4ivNV`](../../docs/core_catalog/bindings/image.lm2#L24303)

  **Форма вызова [`glProgramEnvParameterI4ivNV`](../../docs/core_catalog/bindings/image.lm2#L24303):**

  ```lm2
  image.gpu\sdl\glProgramEnvParameterI4ivNV(input_target input_index input_params)
  ```

  Источник: [SDL_opengl_glext.h:10496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10496) · [LMX adapter: image.lm2:24294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24294) · [gl.xml:20741](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20741)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7b72dcab04a2a32e).

  <a id="reading-method-capi_7b72dcab04a2a32e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramEnvParameterI4uiNV`](../../docs/core_catalog/bindings/image.lm2#L23697)

  **Форма вызова [`glProgramEnvParameterI4uiNV`](../../docs/core_catalog/bindings/image.lm2#L23697):**

  ```lm2
  image.gpu\sdl\glProgramEnvParameterI4uiNV(input_target input_index input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:10498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10498) · [LMX adapter: image.lm2:23686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23686) · [gl.xml:20747](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20747)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8cb451ddf5a6ce20).

  <a id="reading-method-capi_8cb451ddf5a6ce20"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramEnvParameterI4uivNV`](../../docs/core_catalog/bindings/image.lm2#L24356)

  **Форма вызова [`glProgramEnvParameterI4uivNV`](../../docs/core_catalog/bindings/image.lm2#L24356):**

  ```lm2
  image.gpu\sdl\glProgramEnvParameterI4uivNV(input_target input_index input_params)
  ```

  Источник: [SDL_opengl_glext.h:10499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10499) · [LMX adapter: image.lm2:24347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24347) · [gl.xml:20757](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20757)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_48a6d7755428e616).

  <a id="reading-method-capi_48a6d7755428e616"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramEnvParameters4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L23121)

  **Форма вызова [`glProgramEnvParameters4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L23121):**

  ```lm2
  image.gpu\sdl\glProgramEnvParameters4fvEXT(input_target input_index input_count input_params)
  ```

  Источник: [SDL_opengl_glext.h:7835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7835) · [LMX adapter: image.lm2:23110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23110) · [gl.xml:20763](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20763)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_669b82c4de4704be).

  <a id="reading-method-capi_669b82c4de4704be"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramEnvParametersI4ivNV`](../../docs/core_catalog/bindings/image.lm2#L23183)

  **Форма вызова [`glProgramEnvParametersI4ivNV`](../../docs/core_catalog/bindings/image.lm2#L23183):**

  ```lm2
  image.gpu\sdl\glProgramEnvParametersI4ivNV(input_target input_index input_count input_params)
  ```

  Источник: [SDL_opengl_glext.h:10497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10497) · [LMX adapter: image.lm2:23172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23172) · [gl.xml:20771](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20771)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c3f6307fa5d7e00c).

  <a id="reading-method-capi_c3f6307fa5d7e00c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramEnvParametersI4uivNV`](../../docs/core_catalog/bindings/image.lm2#L23240)

  **Форма вызова [`glProgramEnvParametersI4uivNV`](../../docs/core_catalog/bindings/image.lm2#L23240):**

  ```lm2
  image.gpu\sdl\glProgramEnvParametersI4uivNV(input_target input_index input_count input_params)
  ```

  Источник: [SDL_opengl_glext.h:10500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10500) · [LMX adapter: image.lm2:23229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23229) · [gl.xml:20778](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20778)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6f3ffa8ffedfd9d7).

  <a id="reading-method-capi_6f3ffa8ffedfd9d7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramLocalParameter4dARB`](../../docs/core_catalog/bindings/image.lm2#L22660)

  **Форма вызова [`glProgramLocalParameter4dARB`](../../docs/core_catalog/bindings/image.lm2#L22660):**

  ```lm2
  image.gpu\sdl\glProgramLocalParameter4dARB(input_target input_index input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:3585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3585) · [LMX adapter: image.lm2:22638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22638) · [gl.xml:20785](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20785)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b59b7d115a89281c).

  <a id="reading-method-capi_b59b7d115a89281c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramLocalParameter4dvARB`](../../docs/core_catalog/bindings/image.lm2#L24203)

  **Форма вызова [`glProgramLocalParameter4dvARB`](../../docs/core_catalog/bindings/image.lm2#L24203):**

  ```lm2
  image.gpu\sdl\glProgramLocalParameter4dvARB(input_target input_index input_params)
  ```

  Источник: [SDL_opengl_glext.h:3586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3586) · [LMX adapter: image.lm2:24187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24187) · [gl.xml:20795](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20795)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6f2e9c3e7b20f66c).

  <a id="reading-method-capi_6f2e9c3e7b20f66c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramLocalParameter4fARB`](../../docs/core_catalog/bindings/image.lm2#L22893)

  **Форма вызова [`glProgramLocalParameter4fARB`](../../docs/core_catalog/bindings/image.lm2#L22893):**

  ```lm2
  image.gpu\sdl\glProgramLocalParameter4fARB(input_target input_index input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:3587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3587) · [LMX adapter: image.lm2:22871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22871) · [gl.xml:20801](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20801)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2f55e9651d63d767).

  <a id="reading-method-capi_2f55e9651d63d767"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramLocalParameter4fvARB`](../../docs/core_catalog/bindings/image.lm2#L24263)

  **Форма вызова [`glProgramLocalParameter4fvARB`](../../docs/core_catalog/bindings/image.lm2#L24263):**

  ```lm2
  image.gpu\sdl\glProgramLocalParameter4fvARB(input_target input_index input_params)
  ```

  Источник: [SDL_opengl_glext.h:3588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3588) · [LMX adapter: image.lm2:24247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24247) · [gl.xml:20811](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20811)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c1d90ca0a254fe08).

  <a id="reading-method-capi_c1d90ca0a254fe08"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramLocalParameterI4iNV`](../../docs/core_catalog/bindings/image.lm2#L22930)

  **Форма вызова [`glProgramLocalParameterI4iNV`](../../docs/core_catalog/bindings/image.lm2#L22930):**

  ```lm2
  image.gpu\sdl\glProgramLocalParameterI4iNV(input_target input_index input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:10489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10489) · [LMX adapter: image.lm2:22908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22908) · [gl.xml:20817](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20817)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e07f6c681bd31599).

  <a id="reading-method-capi_e07f6c681bd31599"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramLocalParameterI4ivNV`](../../docs/core_catalog/bindings/image.lm2#L24310)

  **Форма вызова [`glProgramLocalParameterI4ivNV`](../../docs/core_catalog/bindings/image.lm2#L24310):**

  ```lm2
  image.gpu\sdl\glProgramLocalParameterI4ivNV(input_target input_index input_params)
  ```

  Источник: [SDL_opengl_glext.h:10490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10490) · [LMX adapter: image.lm2:24294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24294) · [gl.xml:20827](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20827)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_33411cd6da061005).

  <a id="reading-method-capi_33411cd6da061005"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramLocalParameterI4uiNV`](../../docs/core_catalog/bindings/image.lm2#L23707)

  **Форма вызова [`glProgramLocalParameterI4uiNV`](../../docs/core_catalog/bindings/image.lm2#L23707):**

  ```lm2
  image.gpu\sdl\glProgramLocalParameterI4uiNV(input_target input_index input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:10492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10492) · [LMX adapter: image.lm2:23686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23686) · [gl.xml:20833](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20833)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0b614625cf362ce5).

  <a id="reading-method-capi_0b614625cf362ce5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramLocalParameterI4uivNV`](../../docs/core_catalog/bindings/image.lm2#L24363)

  **Форма вызова [`glProgramLocalParameterI4uivNV`](../../docs/core_catalog/bindings/image.lm2#L24363):**

  ```lm2
  image.gpu\sdl\glProgramLocalParameterI4uivNV(input_target input_index input_params)
  ```

  Источник: [SDL_opengl_glext.h:10493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10493) · [LMX adapter: image.lm2:24347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24347) · [gl.xml:20843](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20843)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4e9fa8718d6c70f1).

  <a id="reading-method-capi_4e9fa8718d6c70f1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramLocalParameters4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L23129)

  **Форма вызова [`glProgramLocalParameters4fvEXT`](../../docs/core_catalog/bindings/image.lm2#L23129):**

  ```lm2
  image.gpu\sdl\glProgramLocalParameters4fvEXT(input_target input_index input_count input_params)
  ```

  Источник: [SDL_opengl_glext.h:7836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7836) · [LMX adapter: image.lm2:23110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23110) · [gl.xml:20849](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20849)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_592769f47d331058).

  <a id="reading-method-capi_592769f47d331058"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramLocalParametersI4ivNV`](../../docs/core_catalog/bindings/image.lm2#L23191)

  **Форма вызова [`glProgramLocalParametersI4ivNV`](../../docs/core_catalog/bindings/image.lm2#L23191):**

  ```lm2
  image.gpu\sdl\glProgramLocalParametersI4ivNV(input_target input_index input_count input_params)
  ```

  Источник: [SDL_opengl_glext.h:10491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10491) · [LMX adapter: image.lm2:23172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23172) · [gl.xml:20857](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20857)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_49fda52289f51480).

  <a id="reading-method-capi_49fda52289f51480"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramLocalParametersI4uivNV`](../../docs/core_catalog/bindings/image.lm2#L23248)

  **Форма вызова [`glProgramLocalParametersI4uivNV`](../../docs/core_catalog/bindings/image.lm2#L23248):**

  ```lm2
  image.gpu\sdl\glProgramLocalParametersI4uivNV(input_target input_index input_count input_params)
  ```

  Источник: [SDL_opengl_glext.h:10494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10494) · [LMX adapter: image.lm2:23229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23229) · [gl.xml:20864](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20864)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_21b2cc53e0c65606).

  <a id="reading-method-capi_21b2cc53e0c65606"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramNamedParameter4dNV`](../../docs/core_catalog/bindings/image.lm2#L39790)

  **Форма вызова [`glProgramNamedParameter4dNV`](../../docs/core_catalog/bindings/image.lm2#L39790):**

  ```lm2
  image.gpu\sdl\glProgramNamedParameter4dNV(input_id input_len input_name input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:10340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10340) · [LMX adapter: image.lm2:39776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39776) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8c987c84804eb62f).

  <a id="reading-method-capi_8c987c84804eb62f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramNamedParameter4dvNV`](../../docs/core_catalog/bindings/image.lm2#L39877)

  **Форма вызова [`glProgramNamedParameter4dvNV`](../../docs/core_catalog/bindings/image.lm2#L39877):**

  ```lm2
  image.gpu\sdl\glProgramNamedParameter4dvNV(input_id input_len input_name input_v)
  ```

  Источник: [SDL_opengl_glext.h:10341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10341) · [LMX adapter: image.lm2:39866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39866) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fea972996ab3e68a).

  <a id="reading-method-capi_fea972996ab3e68a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramNamedParameter4fNV`](../../docs/core_catalog/bindings/image.lm2#L39809)

  **Форма вызова [`glProgramNamedParameter4fNV`](../../docs/core_catalog/bindings/image.lm2#L39809):**

  ```lm2
  image.gpu\sdl\glProgramNamedParameter4fNV(input_id input_len input_name input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:10338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10338) · [LMX adapter: image.lm2:39795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39795) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ad06f994827f608e).

  <a id="reading-method-capi_ad06f994827f608e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramNamedParameter4fvNV`](../../docs/core_catalog/bindings/image.lm2#L39893)

  **Форма вызова [`glProgramNamedParameter4fvNV`](../../docs/core_catalog/bindings/image.lm2#L39893):**

  ```lm2
  image.gpu\sdl\glProgramNamedParameter4fvNV(input_id input_len input_name input_v)
  ```

  Источник: [SDL_opengl_glext.h:10339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10339) · [LMX adapter: image.lm2:39882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39882) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f2f379f578dcea36).

  <a id="reading-method-capi_f2f379f578dcea36"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramParameter4dNV`](../../docs/core_catalog/bindings/image.lm2#L22670)

  **Форма вызова [`glProgramParameter4dNV`](../../docs/core_catalog/bindings/image.lm2#L22670):**

  ```lm2
  image.gpu\sdl\glProgramParameter4dNV(input_target input_index input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:12098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12098) · [LMX adapter: image.lm2:22638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22638) · [gl.xml:20909](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20909)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6a09cbfa811abd79).

  <a id="reading-method-capi_6a09cbfa811abd79"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramParameter4dvNV`](../../docs/core_catalog/bindings/image.lm2#L24216)

  **Форма вызова [`glProgramParameter4dvNV`](../../docs/core_catalog/bindings/image.lm2#L24216):**

  ```lm2
  image.gpu\sdl\glProgramParameter4dvNV(input_target input_index input_v)
  ```

  <a id="worked-capi_742ba87155ecfb9d"></a>
  **Пример на LMX · `glProgramParameter4dvNV`**

  Посчитаем вызовы `glProgramParameter4dvNV` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image.gpu\sdl\glProgramParameter4dvNV(target index v)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl_glext.h:12099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12099) · [LMX adapter: image.lm2:24207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24207) · [gl.xml:20919](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20919)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_742ba87155ecfb9d).

  <a id="reading-method-capi_742ba87155ecfb9d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramParameter4fNV`](../../docs/core_catalog/bindings/image.lm2#L22903)

  **Форма вызова [`glProgramParameter4fNV`](../../docs/core_catalog/bindings/image.lm2#L22903):**

  ```lm2
  image.gpu\sdl\glProgramParameter4fNV(input_target input_index input_x input_y input_z input_w)
  ```

  Источник: [SDL_opengl_glext.h:12100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12100) · [LMX adapter: image.lm2:22871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22871) · [gl.xml:20926](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20926)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a7112013c246592a).

  <a id="reading-method-capi_a7112013c246592a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramParameter4fvNV`](../../docs/core_catalog/bindings/image.lm2#L24276)

  **Форма вызова [`glProgramParameter4fvNV`](../../docs/core_catalog/bindings/image.lm2#L24276):**

  ```lm2
  image.gpu\sdl\glProgramParameter4fvNV(input_target input_index input_v)
  ```

  Источник: [SDL_opengl_glext.h:12101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12101) · [LMX adapter: image.lm2:24267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24267) · [gl.xml:20936](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20936)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a13aab6cb378bffc).

  <a id="reading-method-capi_a13aab6cb378bffc"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramParameters4dvNV`](../../docs/core_catalog/bindings/image.lm2#L23105)

  **Форма вызова [`glProgramParameters4dvNV`](../../docs/core_catalog/bindings/image.lm2#L23105):**

  ```lm2
  image.gpu\sdl\glProgramParameters4dvNV(input_target input_index input_count input_v)
  ```

  Источник: [SDL_opengl_glext.h:12102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12102) · [LMX adapter: image.lm2:23094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23094) · [gl.xml:20963](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20963)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_df758fe60e85ba63).

  <a id="reading-method-capi_df758fe60e85ba63"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramParameters4fvNV`](../../docs/core_catalog/bindings/image.lm2#L23144)

  **Форма вызова [`glProgramParameters4fvNV`](../../docs/core_catalog/bindings/image.lm2#L23144):**

  ```lm2
  image.gpu\sdl\glProgramParameters4fvNV(input_target input_index input_count input_v)
  ```

  Источник: [SDL_opengl_glext.h:12103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12103) · [LMX adapter: image.lm2:23133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23133) · [gl.xml:20971](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20971)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_25b99c504ee22cf6).

  <a id="reading-method-capi_25b99c504ee22cf6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glProgramSubroutineParametersuivNV`](../../docs/core_catalog/bindings/image.lm2#L21979)

  **Форма вызова [`glProgramSubroutineParametersuivNV`](../../docs/core_catalog/bindings/image.lm2#L21979):**

  ```lm2
  image.gpu\sdl\glProgramSubroutineParametersuivNV(input_target input_count input_params)
  ```

  Источник: [SDL_opengl_glext.h:10521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10521) · [LMX adapter: image.lm2:21970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21970) · [gl.xml:20994](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20994)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8da2a9715ae8abe9).

  <a id="reading-method-capi_8da2a9715ae8abe9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-shaders-components"></a>
### Компоненты и перестановки значений

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `res`, `src`, `num` | Регистр результата, источник и индекс извлекаемой/вставляемой компоненты. |

- [`image.gpu\glExtractComponentEXT`](../../docs/core_catalog/bindings/image.lm2#L9603)

  **Форма вызова [`glExtractComponentEXT`](../../docs/core_catalog/bindings/image.lm2#L9603):**

  ```lm2
  image.gpu\sdl\glExtractComponentEXT(input_res input_src input_num)
  ```

  Источник: [SDL_opengl_glext.h:9296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9296) · [LMX adapter: image.lm2:9596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9596) · [gl.xml:12113](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12113)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_020f536b52fbcdc5).

  <a id="reading-method-capi_020f536b52fbcdc5"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glInsertComponentEXT`](../../docs/core_catalog/bindings/image.lm2#L9610)

  **Форма вызова [`glInsertComponentEXT`](../../docs/core_catalog/bindings/image.lm2#L9610):**

  ```lm2
  image.gpu\sdl\glInsertComponentEXT(input_res input_src input_num)
  ```

  <a id="worked-capi_5e47afd2f75c617d"></a>
  **Пример на LMX · `glInsertComponentEXT`**

  Посчитаем вызовы `glInsertComponentEXT` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image.gpu\sdl\glInsertComponentEXT(res src num)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl_glext.h:9295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9295) · [LMX adapter: image.lm2:9596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9596) · [gl.xml:16775](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16775)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5e47afd2f75c617d).

  <a id="reading-method-capi_5e47afd2f75c617d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-shaders-variants"></a>
### Константы и вариантные входы

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `id` | Идентификатор константы или variant-входа. |

- [`image.gpu\glDisableVariantClientStateEXT`](../../docs/core_catalog/bindings/image.lm2#L8977)

  **Форма вызова [`glDisableVariantClientStateEXT`](../../docs/core_catalog/bindings/image.lm2#L8977):**

  ```lm2
  image.gpu\sdl\glDisableVariantClientStateEXT(input_id)
  ```

  Источник: [SDL_opengl_glext.h:9310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9310) · [LMX adapter: image.lm2:8942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8942) · [gl.xml:11103](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11103)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_39a28209cf3a88f4).

  <a id="reading-method-capi_39a28209cf3a88f4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glEnableVariantClientStateEXT`](../../docs/core_catalog/bindings/image.lm2#L8982)

  **Форма вызова [`glEnableVariantClientStateEXT`](../../docs/core_catalog/bindings/image.lm2#L8982):**

  ```lm2
  image.gpu\sdl\glEnableVariantClientStateEXT(input_id)
  ```

  <a id="worked-capi_0a80a992c2882d10"></a>
  **Пример на LMX · `glEnableVariantClientStateEXT`**

  Вызовем `glEnableVariantClientStateEXT` только при изменении настроек.

  ```lm2
  if: settingsChanged
      image.gpu\sdl\glEnableVariantClientStateEXT(id)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  Источник: [SDL_opengl_glext.h:9309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9309) · [LMX adapter: image.lm2:8942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8942) · [gl.xml:11800](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11800)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0a80a992c2882d10).

  <a id="reading-method-capi_0a80a992c2882d10"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
