# Рисование и dispatch — 1

Рисование и dispatch — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L54962) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L2661) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-drawing"></a>
## Рисование и dispatch

Команда рисования использует подготовленные вершины, программу, ресурсы и состояние. Индексные формы читают порядок вершин из отдельного буфера; indirect-формы получают параметры команды из памяти. Dispatch запускает вычислительные группы.

Обычный метод LMX вычисляет число групп при groupSize > 0. Для 1000 элементов при размере группы 64 получается 16 групп; шейдер обрабатывает только индексы меньше count.

```lmx
DispatchSize:
    size_t: count := 1000, groupSize := 64
    return: size_t
    groups:
        size_t: full := count / groupSize
        if: count % groupSize != 0
            return: full + 1
        return: full
```

<a id="family-drawing-pipeline"></a>
### Подготовка pipeline

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `device`, `renderer`, `window` | Устройство, renderer, окно или дисплей, которому принадлежит ресурс. Передавайте ресурс вместе с создавшим его устройством. |
| `pip`, `graphics_pipeline`, `compute_pipeline` | Pipeline с графическими или вычислительными стадиями. |
| `createinfo`, `state` | Описание создаваемого pipeline и его состояние. |
| `cb`, `render_pass`, `compute_pass` | Контекст/командный буфер либо проход, в котором pipeline станет текущим. |
| `surface`, `blendMode`, `srcColorFactor`, `dstColorFactor`, `colorOperation`, `srcAlphaFactor`, `dstAlphaFactor`, `alphaOperation` | Поверхность/режим смешивания, коэффициенты источника и назначения и операции отдельно для цвета и alpha. |

- [`image\gpu\BindGPUComputePipeline`](../../docs/core_catalog/bindings/image.lm2#L44153)

  Привязывает вычислительный конвейер к command buffer для использования при диспетчеризации вычислений.

  **Форма вызова [`SDL_BindGPUComputePipeline`](../../docs/core_catalog/bindings/image.lm2#L44153):**

  ```lm2
  image\gpu\sdl\BindGPUComputePipeline(input_compute_pass input_compute_pipeline)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gpu.c:2550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-2550)

  Источник: [SDL_gpu.h:3710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3710) · [Адаптер LMX: image.lm2:44146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44146) · [SDL_gpu.h:3718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3718) · [Адаптер LMX: image.lm2:44146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44146)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a329bca2e240315c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_BindGPUComputePipeline](https://wiki.libsdl.org/SDL3/SDL_BindGPUComputePipeline) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\BindGPUGraphicsPipeline`](../../docs/core_catalog/bindings/image.lm2#L44873)

  Привязывает графический конвейер к проходу рендеринга, который будет использоваться при рендеринге.

  **Форма вызова [`SDL_BindGPUGraphicsPipeline`](../../docs/core_catalog/bindings/image.lm2#L44873):**

  ```lm2
  image\gpu\sdl\BindGPUGraphicsPipeline(input_render_pass input_graphics_pipeline)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Графический конвейер должен быть привязан перед выполнением любых вызовов отрисовки.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gpu.c:1915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-1915)

  Источник: [SDL_gpu.h:3290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3290) · [Адаптер LMX: image.lm2:44866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44866) · [SDL_gpu.h:3300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3300) · [Адаптер LMX: image.lm2:44866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44866)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dafcf23fd0edd8a5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_BindGPUGraphicsPipeline](https://wiki.libsdl.org/SDL3/SDL_BindGPUGraphicsPipeline) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\ComposeCustomBlendMode`](../../docs/core_catalog/bindings/image.lm2#L43583)

  Создайте собственный режим наложения для рендереров.

  **Результат:** SDL_BlendMode, который представляет выбранные факторы и операции.

  **Форма вызова [`SDL_ComposeCustomBlendMode`](../../docs/core_catalog/bindings/image.lm2#L43583):**

  ```lm2
  image\gpu\sdl\ComposeCustomBlendMode(input_srcColorFactor input_dstColorFactor input_colorOperation input_srcAlphaFactor input_dstAlphaFactor input_alphaOperation)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function SDL_SetRenderDrawBlendMode и SDL_SetTextureBlendMode принимают SDL_BlendMode, возвращаемый этой function, если средство визуализации поддерживает его.

  Режим наложения управляет тем, как пиксели из операции рисования (источника) объединяются с пикселями из render target (назначения). Сначала компоненты пикселей источника и назначения умножаются на их коэффициенты смешивания. Затем операция смешивания принимает два продукта и вычисляет результат, который будет сохранен в render target.

  В псевдокоде это будет выглядеть так:

  ```c
  dstRGB = colorOperation(srcRGB * srcColorFactor, dstRGB * dstColorFactor);
  dstA = alphaOperation(srcA * srcAlphaFactor, dstA * dstAlphaFactor);
  ```

  Где function `colorOperation(src, dst)` и `alphaOperation(src, dst)` могут возвращать одно из следующих значений:

  - `src + dst`
  - `src - dst`
  - `dst - src`
  - `min(src, dst)`
  - `max(src, dst)`

  Красный, зеленый и синий компоненты всегда умножаются на первый, второй и третий компоненты SDL_BlendFactor соответственно. Четвертый компонент не используется.

  Альфа-компонент всегда умножается на четвертый компонент SDL_BlendFactor. Остальные компоненты не используются в расчете альфа.

  Поддержка этих режимов наложения различается для каждого средства рендеринга. Чтобы проверить, поддерживается ли конкретный SDL_BlendMode, создайте средство рендеринга и передайте его SDL_SetRenderDrawBlendMode или SDL_SetTextureBlendMode. Они вернутся с ошибкой, если режим наложения не поддерживается.

  В этом списке описана поддержка пользовательских режимов наложения для каждого средства рендеринга.
  Все средства рендеринга поддерживают четыре режима наложения, перечисленные в перечислении SDL_BlendMode.

  - **direct3d**: поддерживает все операции со всеми факторами. Однако некоторые факторы приводят к неожиданным результатам с `SDL_BLENDOPERATION_MINIMUM` и `SDL_BLENDOPERATION_MAXIMUM`.
  - **direct3d11**: то же, что и Direct3D 9.
  - **opengl**: поддерживает работу `SDL_BLENDOPERATION_ADD` со всеми факторами. Версии OpenGL 1.1, 1.2,  и 1.3 здесь работают неправильно.
  - **opengles2**: поддерживает операции `SDL_BLENDOPERATION_ADD`,
  `SDL_BLENDOPERATION_SUBTRACT`, `SDL_BLENDOPERATION_REV_SUBTRACT`
   со всеми факторами.
  - **psp**: нет поддержки пользовательского режима наложения.
  - **программное обеспечение**: нет поддержки пользовательского режима наложения.

  Некоторые средства визуализации не предоставляют альфа-компонент для render target по умолчанию. Факторы `SDL_BLENDFACTOR_DST_ALPHA` и `SDL_BLENDFACTOR_ONE_MINUS_DST_ALPHA` в этом случае не действуют.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetRenderDrawBlendMode
  са: SDL_GetRenderDrawBlendMode
  са: SDL_SetTextureBlendMode
  са: SDL_GetTextureBlendMode

  </details>

  **Реализация C:** [SDL_render.c:5819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-5819)

  Источник: [SDL_blendmode.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_blendmode.h&lang=ru#line-102) · [Адаптер LMX: image.lm2:43563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43563) · [SDL_blendmode.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_blendmode.h&lang=ru#line-189) · [Адаптер LMX: image.lm2:43563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43563)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_31d7a6304a957cc9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ComposeCustomBlendMode](https://wiki.libsdl.org/SDL3/SDL_ComposeCustomBlendMode) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\CreateGPUComputePipeline`](../../docs/core_catalog/bindings/image.lm2#L44616)

  Создает object конвейера для использования в рабочем процессе вычислений.

  **Результат:** object вычислительного конвейера в случае успеха или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_CreateGPUComputePipeline`](../../docs/core_catalog/bindings/image.lm2#L44616):**

  ```lm2
  image\gpu\sdl\CreateGPUComputePipeline(input_device input_createinfo)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  binding ресурсов shader должны быть созданы в определенном порядке в зависимости от format shader.

  Для shader SPIR-V используйте следующие наборы ресурсов:

  - 0: выборочные texture, за которыми следуют texture для хранения read-only, а затем buffer для хранения read-only.
  - 1: texture storage read-write, за которыми следуют buffer хранения read-write.
  - 2: унифицированные buffer.

  Для shader DXBC и DXIL используйте следующий порядок регистров:

  - (t[n], space0): выборочные texture, за которыми следуют texture для хранения read-only, а затем buffer для хранения read-only.
  - (u[n], space1): texture read-write, за которыми следуют buffer read-write.
  - (b[n], space2): унифицированные buffer

  Для MSL/metallib используйте следующий порядок:

  - [[buffer]]: унифицированные buffer, за которыми следуют buffer хранения read-only, за которыми следуют buffer хранения read-write.
  - [[texture]]: выборочные texture, за которыми следуют texture для хранения read-only, а затем texture для хранения read-write.

  Существуют дополнительные свойства, которые можно предоставить с помощью `props`. Вот поддерживаемые свойства:

  - `SDL_PROP_GPU_COMPUTEPIPELINE_CREATE_NAME_STRING`: имя, которое может отображаться в инструментах отладки.

  Создание государства

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_BindGPUComputePipeline
  са: SDL_ReleaseGPUComputePipeline

  </details>

  **Реализация C:** [SDL_gpu.c:967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-967)

  Источник: [SDL_gpu.c:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-965) · [SDL_gpu.h:2600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2600) · [Адаптер LMX: image.lm2:44606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44606)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_98931cfc2fb697bc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_CreateGPUComputePipeline](https://wiki.libsdl.org/SDL3/SDL_CreateGPUComputePipeline) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\CreateGPUGraphicsPipeline`](../../docs/core_catalog/bindings/image.lm2#L44631)

  Создает object конвейера для использования в рабочем процессе обработки графики.

  **Результат:** object графического конвейера в случае успеха или NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_CreateGPUGraphicsPipeline`](../../docs/core_catalog/bindings/image.lm2#L44631):**

  ```lm2
  image\gpu\sdl\CreateGPUGraphicsPipeline(input_device input_createinfo)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Существуют дополнительные свойства, которые можно предоставить через `props`. Вот поддерживаемые свойства:

  - `SDL_PROP_GPU_GRAPHICSPIPELINE_CREATE_NAME_STRING`: имя, которое может отображаться в инструментах отладки.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateGPUShader
  са: SDL_BindGPUGraphicsPipeline
  са: SDL_ReleaseGPUGraphicsPipeline

  </details>

  **Реализация C:** [SDL_gpu.c:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-1030)

  Источник: [SDL_gpu.h:2651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2651) · [Адаптер LMX: image.lm2:44621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44621) · [SDL_gpu.h:2672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-2672) · [Адаптер LMX: image.lm2:44621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44621)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_01e880068bbc22fc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_CreateGPUGraphicsPipeline](https://wiki.libsdl.org/SDL3/SDL_CreateGPUGraphicsPipeline) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\CreateGPURenderState`](../../docs/core_catalog/bindings/image.lm2#L45658)

  Создайте собственное состояние рендеринга GPU.

  **Результат:** пользовательское состояние рендеринга GPU или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_CreateGPURenderState`](../../docs/core_catalog/bindings/image.lm2#L45658):**

  ```lm2
  image\gpu\sdl\CreateGPURenderState(input_renderer input_createinfo)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  потокобезопасность: эту function следует вызывать в thread, создавшем средство визуализации.

  с: Эта function доступна с SDL 3.4.0.

  sa: SDL_SetGPURenderStateFragmentUniforms
  са: SDL_SetGPURenderState
  са: SDL_DestroyGPURenderState

  </details>

  **Реализация C:** [SDL_render.c:6088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-6088)

  Источник: [SDL_render.h:2957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2957) · [Адаптер LMX: image.lm2:45649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45649) · [SDL_render.h:2974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2974) · [Адаптер LMX: image.lm2:45649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45649)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_797faf7c0e7fcfe3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_CreateGPURenderState](https://wiki.libsdl.org/SDL3/SDL_CreateGPURenderState) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\CreateGPURenderer`](../../docs/core_catalog/bindings/image.lm2#L44526)

  Создайте 2D-context рендеринга GPU.

  **Результат:** действительный context рендеринга или NULL, если произошла ошибка; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_CreateGPURenderer`](../../docs/core_catalog/bindings/image.lm2#L44526):**

  ```lm2
  image\gpu\sdl\CreateGPURenderer(input_device input_window)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Используемое устройство GPU передается в качестве parameter. Если это NULL, то устройство будет создано обычным образом и его можно будет получить с помощью SDL_GetGPURendererDevice().

  Используемое окно передается в качестве parameter. Если это NULL, то это станет закадровым рендерером. В этом случае вам следует вызвать SDL_SetRenderTarget(), чтобы настроить рендеринг texture, а затем обычно вызвать SDL_RenderPresent(), чтобы завершить отрисовку frame.

  потокобезопасность: если эта function вызывается с действительным устройством GPU, ее следует вызывать в thread, создавшем устройство. Если эта function вызывается с допустимым окном, ее следует вызывать в thread, создавшем окно.

  с: Эта function доступна с SDL 3.4.0.

  sa: SDL_CreateRendererWithProperties
  са: SDL_GetGPURendererDevice
  са: SDL_CreateGPUShader
  са: SDL_CreateGPURenderState
  са: SDL_SetGPURenderState

  </details>

  **Реализация C:** [SDL_render.c:1292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-1292)

  Источник: [SDL_render.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-355) · [Адаптер LMX: image.lm2:44517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44517) · [SDL_render.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-387) · [Адаптер LMX: image.lm2:44517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44517)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7c22752d63b18f3e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_CreateGPURenderer](https://wiki.libsdl.org/SDL3/SDL_CreateGPURenderer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\CreateSoftwareRenderer`](../../docs/core_catalog/bindings/image.lm2#L47158)

  Создайте context программной 2D-рендеринга для поверхности.

  **Результат:** действительный context рендеринга или NULL, если произошла ошибка; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_CreateSoftwareRenderer`](../../docs/core_catalog/bindings/image.lm2#L47158):**

  ```lm2
  image\gpu\sdl\CreateSoftwareRenderer(input_surface)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Два других API, которые можно использовать для создания SDL_Renderer:
  SDL_CreateRenderer()  и SDL_CreateWindowAndRenderer(). Они могут _also_ создать программный рендерер, но они предназначены для использования с SDL_Window в качестве конечного пункта назначения, а не с SDL_Surface.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_DestroyRenderer

  </details>

  **Реализация C:** [SDL_render.c:1318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-1318)

  Источник: [SDL_render.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-402) · [Адаптер LMX: image.lm2:47151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47151) · [SDL_render.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-421) · [Адаптер LMX: image.lm2:47151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47151)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_116d5ff31221aec2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_CreateSoftwareRenderer](https://wiki.libsdl.org/SDL3/SDL_CreateSoftwareRenderer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\DestroyGPURenderState`](../../docs/core_catalog/bindings/image.lm2#L47021)

  Уничтожить пользовательское состояние рендеринга GPU.

  **Форма вызова [`SDL_DestroyGPURenderState`](../../docs/core_catalog/bindings/image.lm2#L47021):**

  ```lm2
  image\gpu\sdl\DestroyGPURenderState(input_state)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  потокобезопасность: эту function следует вызывать в thread, создавшем средство визуализации.

  с: Эта function доступна с SDL 3.4.0.

  sa: SDL_CreateGPURenderState

  </details>

  **Реализация C:** [SDL_render.c:6201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-6201)

  Источник: [SDL_render.h:3014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-3014) · [Адаптер LMX: image.lm2:47016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47016) · [SDL_render.h:3026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-3026) · [Адаптер LMX: image.lm2:47016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47016)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_419aa822bc3c27a4).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_DestroyGPURenderState](https://wiki.libsdl.org/SDL3/SDL_DestroyGPURenderState) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetRenderDrawBlendMode`](../../docs/core_catalog/bindings/image.lm2#L45217)

  Получите режим наложения, используемый для операций рисования.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetRenderDrawBlendMode`](../../docs/core_catalog/bindings/image.lm2#L45217):**

  ```lm2
  image\gpu\sdl\GetRenderDrawBlendMode(input_renderer input_blendMode)
  ```

  <a id="worked-capi_cbcc1d6bf4bf0137"></a>
  **Пример на LMX · `SDL_GetRenderDrawBlendMode`**

  Сохраним ответ `GetRenderDrawBlendMode` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := image\gpu\sdl\GetRenderDrawBlendMode(renderer blendMode)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetRenderDrawBlendMode

  </details>

  **Реализация C:** [SDL_render.c:3509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-3509)

  Источник: [SDL_render.h:2080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2080) · [Адаптер LMX: image.lm2:45208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45208) · [SDL_render.h:2094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2094) · [Адаптер LMX: image.lm2:45208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45208)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cbcc1d6bf4bf0137).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetRenderDrawBlendMode](https://wiki.libsdl.org/SDL3/SDL_GetRenderDrawBlendMode) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\ReleaseGPUComputePipeline`](../../docs/core_catalog/bindings/image.lm2#L44355)

  Освобождает данный вычислительный конвейер, как только это становится безопасным.

  **Форма вызова [`SDL_ReleaseGPUComputePipeline`](../../docs/core_catalog/bindings/image.lm2#L44355):**

  ```lm2
  image\gpu\sdl\ReleaseGPUComputePipeline(input_device input_compute_pipeline)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вы не должны ссылаться на вычислительный конвейер после вызова этой function.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gpu.c:1612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-1612)

  Источник: [SDL_gpu.h:3109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3109) · [Адаптер LMX: image.lm2:44348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44348) · [SDL_gpu.h:3119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3119) · [Адаптер LMX: image.lm2:44348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44348)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d70a645179df108b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_ReleaseGPUComputePipeline](https://wiki.libsdl.org/SDL3/SDL_ReleaseGPUComputePipeline) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\ReleaseGPUGraphicsPipeline`](../../docs/core_catalog/bindings/image.lm2#L44392)

  Освобождает данный графический конвейер, как только это становится безопасным.

  **Форма вызова [`SDL_ReleaseGPUGraphicsPipeline`](../../docs/core_catalog/bindings/image.lm2#L44392):**

  ```lm2
  image\gpu\sdl\ReleaseGPUGraphicsPipeline(input_device input_graphics_pipeline)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вы не должны ссылаться на графический конвейер после вызова этой function.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gpu.c:1627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-1627)

  Источник: [SDL_gpu.h:3137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3137) · [Адаптер LMX: image.lm2:44385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44385) · [SDL_gpu.h:3147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3147) · [Адаптер LMX: image.lm2:44385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44385)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f9453807d0e53675).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_ReleaseGPUGraphicsPipeline](https://wiki.libsdl.org/SDL3/SDL_ReleaseGPUGraphicsPipeline) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\SetGPURenderState`](../../docs/core_catalog/bindings/image.lm2#L45260)

  Установите собственное состояние рендеринга GPU.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetGPURenderState`](../../docs/core_catalog/bindings/image.lm2#L45260):**

  ```lm2
  image\gpu\sdl\SetGPURenderState(input_renderer input_state)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function устанавливает пользовательское состояние рендеринга GPU для последующих вызовов отрисовки. Это позволяет использовать собственные shader с рендерером GPU.

  потокобезопасность: эту function следует вызывать в thread, создавшем средство визуализации.

  с: Эта function доступна с SDL 3.4.0..

  </details>

  **Реализация C:** [SDL_render.c:6193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-6193)

  Источник: [SDL_render.h:2996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2996) · [Адаптер LMX: image.lm2:45251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45251) · [SDL_render.h:3012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-3012) · [Адаптер LMX: image.lm2:45251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45251)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_730d24bee84cf094).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_SetGPURenderState](https://wiki.libsdl.org/SDL3/SDL_SetGPURenderState) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\SetRenderDrawBlendMode`](../../docs/core_catalog/bindings/image.lm2#L44943)

  Установите режим наложения, используемый для операций рисования.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetRenderDrawBlendMode`](../../docs/core_catalog/bindings/image.lm2#L44943):**

  ```lm2
  image\gpu\sdl\SetRenderDrawBlendMode(input_renderer input_blendMode)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Этот режим наложения используется для любого рисунка, не использующего texture.

  Если режим наложения не поддерживается, выбирается ближайший поддерживаемый режим.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetRenderDrawBlendMode
  са: SDL_SetTextureBlendMode

  </details>

  **Реализация C:** [SDL_render.c:3493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-3493)

  Источник: [SDL_render.h:2059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2059) · [Адаптер LMX: image.lm2:44934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44934) · [SDL_render.h:2078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2078) · [Адаптер LMX: image.lm2:44934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44934)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cd481606f1aacdda).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetRenderDrawBlendMode](https://wiki.libsdl.org/SDL3/SDL_SetRenderDrawBlendMode) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\scb_apply_pipeline`](../../docs/core_catalog/bindings/image.lm2#L56206)

  записать команду применить конвейер

  **Форма вызова [`scb_apply_pipeline`](../../docs/core_catalog/bindings/image.lm2#L56206):**

  ```lm2
  image\gpu\sokol\scb_apply_pipeline(input_cb input_pip)
  ```

  **Реализация в заголовке:** [sokol_cmdbuf.h:1363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1363) · [Адаптер LMX: image.lm2:56199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56199)

  Источник: [sokol_cmdbuf.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-425) · [Адаптер LMX: image.lm2:56199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56199) · [sokol_cmdbuf.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-426) · [Адаптер LMX: image.lm2:56199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56199)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_ea490dac4c73e808).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

<a id="family-drawing-compute"></a>
### Вычисления и копирование

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `command_buffer`, `cb`, `compute_pass`, `copy_pass` | Командный буфер или открытый вычислительный/копирующий проход. |
| `num_groups_x`, `num_groups_y`, `num_groups_z`, `groupcount_x`, `groupcount_y`, `groupcount_z` | Количество рабочих групп по каждой оси. |
| `group_size_x`, `group_size_y`, `group_size_z` | Число потоков внутри рабочей группы по каждой оси. |
| `storage_buffer_bindings`, `storage_texture_bindings`, `num_storage_buffer_bindings`, `num_storage_texture_bindings` | Доступные вычислению storage-буферы/текстуры и количество привязок каждого вида. |
| `buf`, `buffer`, `indirect`, `offset` | Буфер indirect-команды и её байтовое смещение. При indirect размеры запуска читаются из этого буфера. |

- [`image\gpu\BeginGPUComputePass`](../../docs/core_catalog/bindings/image.lm2#L44065)

  Начинает вычислительный проход в командном buffer.

  **Результат:** handle вычислительного прохода.

  **Форма вызова [`SDL_BeginGPUComputePass`](../../docs/core_catalog/bindings/image.lm2#L44065):**

  ```lm2
  image\gpu\sdl\BeginGPUComputePass(input_command_buffer input_storage_texture_bindings input_num_storage_texture_bindings input_storage_buffer_bindings input_num_storage_buffer_bindings)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Проход вычислений определяется набором подресурсов texture и buffer, в которые могут записываться вычислительные конвейеры. Эти texture и buffer должны быть созданы с помощью bit COMPUTE_STORAGE_WRITE или bit COMPUTE_STORAGE_SIMULTANEOUS_READ_WRITE. Если вы не создаете texture с помощью COMPUTE_STORAGE_SIMULTANEOUS_READ_WRITE, вы не должны читать texture на этапе вычислений. Все операции, связанные с вычислительными конвейерами, должны выполняться внутри compute pass. Вы не должны начинать другую
  проход вычислений, проход рендеринга или проход копирования перед завершением прохода вычислений.

  Важное примечание VERY. Чтение и запись в ходе вычислений не синхронизируются неявно. Это означает, что вы можете вызвать гонки данных как при чтении, так и при записи региона ресурса в ходе вычислений или при многократной записи в регион ресурса. Если ваша вычислительная работа зависит от чтения завершенного вывода предыдущей отправки, вы должны завершить
  текущий этап вычислений и начните новый, прежде чем вы сможете безопасно получить доступ к данным. В противном случае вы получите неожиданные результаты. Чтение и запись texture за один и тот же проход вычислений поддерживаются только определенными texture format. Обязательно проверьте поддержку format!

  Вычислить проход

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_EndGPUComputePass

  </details>

  **Реализация C:** [SDL_gpu.c:2471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-2471)

  Источник: [SDL_gpu.c:2469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-2469) · [SDL_gpu.h:3666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3666) · [Адаптер LMX: image.lm2:44048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44048)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1859d46de2527696).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_BeginGPUComputePass](https://wiki.libsdl.org/SDL3/SDL_BeginGPUComputePass) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\BeginGPUCopyPass`](../../docs/core_catalog/bindings/image.lm2#L46882)

  Начинает копирование командного buffer.

  **Результат:** handle передачи копирования.

  **Форма вызова [`SDL_BeginGPUCopyPass`](../../docs/core_catalog/bindings/image.lm2#L46882):**

  ```lm2
  image\gpu\sdl\BeginGPUCopyPass(input_command_buffer)
  ```

  <a id="worked-capi_d90731f649409bd1"></a>
  **Пример на LMX · `SDL_BeginGPUCopyPass`**

  Сохраним адрес, возвращённый `BeginGPUCopyPass`, и проверим его перед обращением к данным.

  ```lm2
  @image\gpu\sdl\SDL_GPUCopyPass: address := image\gpu\sdl\BeginGPUCopyPass(command_buffer)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Все операции, связанные с копированием в buffer или texture или из них, выполняются внутри прохода копирования. Вы не должны начинать другой проход копирования, проход рендеринга или вычисления до завершения прохода копирования.

  Копировать пропуск

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_EndGPUCopyPass

  </details>

  **Реализация C:** [SDL_gpu.c:2800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-2800)

  Источник: [SDL_gpu.c:2798](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-2798) · [SDL_gpu.h:3899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3899) · [Адаптер LMX: image.lm2:46875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46875)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d90731f649409bd1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_BeginGPUCopyPass](https://wiki.libsdl.org/SDL3/SDL_BeginGPUCopyPass) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\DispatchGPUCompute`](../../docs/core_catalog/bindings/image.lm2#L44079)

  Отправляет вычислительную работу.

  **Форма вызова [`SDL_DispatchGPUCompute`](../../docs/core_catalog/bindings/image.lm2#L44079):**

  ```lm2
  image\gpu\sdl\DispatchGPUCompute(input_compute_pass input_groupcount_x input_groupcount_y input_groupcount_z)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Не следует вызывать эту function до binding вычислительного конвейера.

  Важное примечание VERY. Если вы выполняете отправку несколько раз в ходе вычисления, и отправки записывают в одну и ту же область ресурсов, что и друг друга, нет никакой гарантии, в каком порядке будут происходить записи. Если порядок записи имеет значение, необходимо завершить этап вычислений и начать следующий.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gpu.c:2687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-2687)

  Источник: [SDL_gpu.h:3801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3801) · [Адаптер LMX: image.lm2:44070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44070) · [SDL_gpu.h:3821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3821) · [Адаптер LMX: image.lm2:44070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44070)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2477de2acc97b65f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_DispatchGPUCompute](https://wiki.libsdl.org/SDL3/SDL_DispatchGPUCompute) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\DispatchGPUComputeIndirect`](../../docs/core_catalog/bindings/image.lm2#L44141)

  Диспетчеры вычисляют работу с parameter, установленными из buffer.

  **Форма вызова [`SDL_DispatchGPUComputeIndirect`](../../docs/core_catalog/bindings/image.lm2#L44141):**

  ```lm2
  image\gpu\sdl\DispatchGPUComputeIndirect(input_compute_pass input_buffer input_offset)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Расположение buffer должно соответствовать расположению SDL_GPUIndirectDispatchCommand. Не следует вызывать эту function до binding вычислительного конвейера.

  Важное примечание VERY. Если вы выполняете отправку несколько раз в ходе вычислительного прохода, и отправки записывают в одну и ту же область ресурсов, что и друг друга, нет никакой гарантии, в каком порядке будут происходить записи. Если порядок записи имеет значение, необходимо завершить этап вычислений и начать следующий.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gpu.c:2711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-2711)

  Источник: [SDL_gpu.h:3827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3827) · [Адаптер LMX: image.lm2:44132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44132) · [SDL_gpu.h:3845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3845) · [Адаптер LMX: image.lm2:44132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44132)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7e3b793b21005251).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_DispatchGPUComputeIndirect](https://wiki.libsdl.org/SDL3/SDL_DispatchGPUComputeIndirect) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\EndGPUComputePass`](../../docs/core_catalog/bindings/image.lm2#L46914)

  Завершает текущий проход вычислений.

  **Форма вызова [`SDL_EndGPUComputePass`](../../docs/core_catalog/bindings/image.lm2#L46914):**

  ```lm2
  image\gpu\sdl\EndGPUComputePass(input_compute_pass)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Все связанные состояния вычислений в command buffer не установлены. handle вычислительного прохода теперь недействителен.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gpu.c:2733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-2733)

  Источник: [SDL_gpu.h:3850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3850) · [Адаптер LMX: image.lm2:46909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46909) · [SDL_gpu.h:3860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3860) · [Адаптер LMX: image.lm2:46909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46909)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_05e243aac2bb2de4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_EndGPUComputePass](https://wiki.libsdl.org/SDL3/SDL_EndGPUComputePass) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\EndGPUCopyPass`](../../docs/core_catalog/bindings/image.lm2#L46924)

  Завершает текущий проход копирования.

  **Форма вызова [`SDL_EndGPUCopyPass`](../../docs/core_catalog/bindings/image.lm2#L46924):**

  ```lm2
  image\gpu\sdl\EndGPUCopyPass(input_copy_pass)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_gpu.c:3066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-3066)

  Источник: [SDL_gpu.h:4046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4046) · [Адаптер LMX: image.lm2:46919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46919) · [SDL_gpu.h:4053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4053) · [Адаптер LMX: image.lm2:46919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46919)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0566003ee097a55b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_EndGPUCopyPass](https://wiki.libsdl.org/SDL3/SDL_EndGPUCopyPass) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDispatchCompute`](../../docs/core_catalog/bindings/image.lm2#L8790)

  **Форма вызова [`glDispatchCompute`](../../docs/core_catalog/bindings/image.lm2#L8790):**

  ```lm2
  image\gpu\sdl\glDispatchCompute(input_num_groups_x input_num_groups_y input_num_groups_z)
  ```

  Источник: [SDL_opengl_glext.h:2771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2771) · [Адаптер LMX: image.lm2:8783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8783) · [glDispatchCompute.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDispatchCompute.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f747831927ba386c).

  **По теме:** [DevDocs: glDispatchCompute](https://devdocs.io/opengl~4/gldispatchcompute.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDispatchComputeGroupSizeARB`](../../docs/core_catalog/bindings/image.lm2#L8779)

  **Форма вызова [`glDispatchComputeGroupSizeARB`](../../docs/core_catalog/bindings/image.lm2#L8779):**

  ```lm2
  image\gpu\sdl\glDispatchComputeGroupSizeARB(input_num_groups_x input_num_groups_y input_num_groups_z input_group_size_x input_group_size_y input_group_size_z)
  ```

  Источник: [SDL_opengl_glext.h:3314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3314) · [Адаптер LMX: image.lm2:8769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8769) · [gl.xml:11171](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11171)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5054e3ecf4b7caa4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDispatchComputeIndirect`](../../docs/core_catalog/bindings/image.lm2#L7505)

  **Форма вызова [`glDispatchComputeIndirect`](../../docs/core_catalog/bindings/image.lm2#L7505):**

  ```lm2
  image\gpu\sdl\glDispatchComputeIndirect(input_indirect)
  ```

  Источник: [SDL_opengl_glext.h:2772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2772) · [Адаптер LMX: image.lm2:7499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7499) · [glDispatchComputeIndirect.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDispatchComputeIndirect.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b09c78f5ad88500b).

  **По теме:** [DevDocs: glDispatchComputeIndirect](https://devdocs.io/opengl~4/gldispatchcomputeindirect.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\scb_dispatch`](../../docs/core_catalog/bindings/image.lm2#L56102)

  записать команду отправки

  **Форма вызова [`scb_dispatch`](../../docs/core_catalog/bindings/image.lm2#L56102):**

  ```lm2
  image\gpu\sokol\scb_dispatch(input_cb input_num_groups_x input_num_groups_y input_num_groups_z)
  ```

  **Реализация в заголовке:** [sokol_cmdbuf.h:1425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1425) · [Адаптер LMX: image.lm2:56093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56093)

  Источник: [sokol_cmdbuf.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-437) · [Адаптер LMX: image.lm2:56093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56093) · [sokol_cmdbuf.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-438) · [Адаптер LMX: image.lm2:56093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56093)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_5829eee1bfbab247).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\scb_dispatch_indirect`](../../docs/core_catalog/bindings/image.lm2#L56186)

  record косвенной команды отправки

  **Форма вызова [`scb_dispatch_indirect`](../../docs/core_catalog/bindings/image.lm2#L56186):**

  ```lm2
  image\gpu\sokol\scb_dispatch_indirect(input_cb input_buf input_offset)
  ```

  **Реализация в заголовке:** [sokol_cmdbuf.h:1435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1435) · [Адаптер LMX: image.lm2:56177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56177)

  Источник: [sokol_cmdbuf.h:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-439) · [Адаптер LMX: image.lm2:56177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56177) · [sokol_cmdbuf.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-440) · [Адаптер LMX: image.lm2:56177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56177)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_861e61afa6a4304e).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

<a id="family-drawing-indirect"></a>
### Indirect-команды

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `buf`, `cb`, `indirect`, `offset` | Командный буфер и адрес/смещение массива indirect-команд в байтах. |
| `mode`, `type` | Вид графического примитива и тип индексов. |
| `drawcount`, `drawCount`, `maxdrawcount`, `maxDrawCount`, `primcount`, `stride` | Число команд или адрес счётчика команд, его верхняя граница и байтовый шаг записей. В вариантах *IndirectCount drawcount — смещение счётчика в parameter-buffer. |
| `vertexBufferCount` | Число описаний vertex-buffer, включённых в каждую bindless-команду. |

- [`image\gpu\glDrawArraysIndirect`](../../docs/core_catalog/bindings/image.lm2#L24890)

  **Форма вызова [`glDrawArraysIndirect`](../../docs/core_catalog/bindings/image.lm2#L24890):**

  ```lm2
  image\gpu\sdl\glDrawArraysIndirect(input_mode input_indirect)
  ```

  Источник: [SDL_opengl_glext.h:2060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2060) · [Адаптер LMX: image.lm2:24880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24880) · [glDrawArraysIndirect.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawArraysIndirect.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7d77067557d9a5fe).

  **По теме:** [DevDocs: glDrawArraysIndirect](https://devdocs.io/opengl~4/gldrawarraysindirect.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawElementsIndirect`](../../docs/core_catalog/bindings/image.lm2#L16243)

  **Форма вызова [`glDrawElementsIndirect`](../../docs/core_catalog/bindings/image.lm2#L16243):**

  ```lm2
  image\gpu\sdl\glDrawElementsIndirect(input_mode input_type input_indirect)
  ```

  Источник: [SDL_opengl_glext.h:2061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2061) · [Адаптер LMX: image.lm2:16232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16232) · [glDrawElementsIndirect.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawElementsIndirect.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_15ea07a6de45f501).

  **По теме:** [DevDocs: glDrawElementsIndirect](https://devdocs.io/opengl~4/gldrawelementsindirect.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawMeshTasksIndirectNV`](../../docs/core_catalog/bindings/image.lm2#L7510)

  **Форма вызова [`glDrawMeshTasksIndirectNV`](../../docs/core_catalog/bindings/image.lm2#L7510):**

  ```lm2
  image\gpu\sdl\glDrawMeshTasksIndirectNV(input_indirect)
  ```

  Источник: [SDL_opengl_glext.h:10750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10750) · [Адаптер LMX: image.lm2:7499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7499) · [gl.xml:11518](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11518)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_39474b4a099bf621).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiDrawArraysIndirect`](../../docs/core_catalog/bindings/image.lm2#L24993)

  **Форма вызова [`glMultiDrawArraysIndirect`](../../docs/core_catalog/bindings/image.lm2#L24993):**

  ```lm2
  image\gpu\sdl\glMultiDrawArraysIndirect(input_mode input_indirect input_drawcount input_stride)
  ```

  Источник: [SDL_opengl_glext.h:2783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2783) · [Адаптер LMX: image.lm2:24980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24980) · [glMultiDrawArraysIndirect.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMultiDrawArraysIndirect.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_094ee51bf337d178).

  **По теме:** [DevDocs: glMultiDrawArraysIndirect](https://devdocs.io/opengl~4/glmultidrawarraysindirect.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiDrawArraysIndirectAMD`](../../docs/core_catalog/bindings/image.lm2#L25027)

  **Форма вызова [`glMultiDrawArraysIndirectAMD`](../../docs/core_catalog/bindings/image.lm2#L25027):**

  ```lm2
  image\gpu\sdl\glMultiDrawArraysIndirectAMD(input_mode input_indirect input_primcount input_stride)
  ```

  Источник: [SDL_opengl_glext.h:5917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5917) · [Адаптер LMX: image.lm2:25014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25014) · [glMultiDrawArraysIndirect.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMultiDrawArraysIndirect.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dccac308c69e4d1e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiDrawArraysIndirectBindlessCountNV`](../../docs/core_catalog/bindings/image.lm2#L25064)

  **Форма вызова [`glMultiDrawArraysIndirectBindlessCountNV`](../../docs/core_catalog/bindings/image.lm2#L25064):**

  ```lm2
  image\gpu\sdl\glMultiDrawArraysIndirectBindlessCountNV(input_mode input_indirect input_drawCount input_maxDrawCount input_stride input_vertexBufferCount)
  ```

  Источник: [SDL_opengl_glext.h:9877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9877) · [Адаптер LMX: image.lm2:25050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25050) · [gl.xml:18092](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L18092)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_244a47749d806936).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiDrawArraysIndirectBindlessNV`](../../docs/core_catalog/bindings/image.lm2#L25045)

  **Форма вызова [`glMultiDrawArraysIndirectBindlessNV`](../../docs/core_catalog/bindings/image.lm2#L25045):**

  ```lm2
  image\gpu\sdl\glMultiDrawArraysIndirectBindlessNV(input_mode input_indirect input_drawCount input_stride input_vertexBufferCount)
  ```

  Источник: [SDL_opengl_glext.h:9867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9867) · [Адаптер LMX: image.lm2:25032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-25032) · [gl.xml:18101](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L18101)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_030499f90065fbdf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiDrawArraysIndirectCount`](../../docs/core_catalog/bindings/image.lm2#L24961)

  **Форма вызова [`glMultiDrawArraysIndirectCount`](../../docs/core_catalog/bindings/image.lm2#L24961):**

  ```lm2
  image\gpu\sdl\glMultiDrawArraysIndirectCount(input_mode input_indirect input_drawcount input_maxdrawcount input_stride)
  ```

  Источник: [SDL_opengl_glext.h:3172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3172) · [Адаптер LMX: image.lm2:24944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24944) · [glMultiDrawArraysIndirectCount.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMultiDrawArraysIndirectCount.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8767d8b14bcfaca8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiDrawArraysIndirectCountARB`](../../docs/core_catalog/bindings/image.lm2#L24975)

  **Форма вызова [`glMultiDrawArraysIndirectCountARB`](../../docs/core_catalog/bindings/image.lm2#L24975):**

  ```lm2
  image\gpu\sdl\glMultiDrawArraysIndirectCountARB(input_mode input_indirect input_drawcount input_maxdrawcount input_stride)
  ```

  Источник: [SDL_opengl_glext.h:3908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3908) · [Адаптер LMX: image.lm2:24944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24944) · [glMultiDrawArraysIndirectCount.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMultiDrawArraysIndirectCount.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c25cdfbc1f179eb2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiDrawArraysIndirectEXT`](../../docs/core_catalog/bindings/image.lm2#L25010)

  **Форма вызова [`glMultiDrawArraysIndirectEXT`](../../docs/core_catalog/bindings/image.lm2#L25010):**

  ```lm2
  image\gpu\sdl\glMultiDrawArraysIndirectEXT(input_mode input_indirect input_drawcount input_stride)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1630) · [Адаптер LMX: image.lm2:24997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24997) · [glMultiDrawArraysIndirect.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMultiDrawArraysIndirect.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_94738f09eb815003).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiDrawElementsIndirect`](../../docs/core_catalog/bindings/image.lm2#L16303)

  **Форма вызова [`glMultiDrawElementsIndirect`](../../docs/core_catalog/bindings/image.lm2#L16303):**

  ```lm2
  image\gpu\sdl\glMultiDrawElementsIndirect(input_mode input_type input_indirect input_drawcount input_stride)
  ```

  Источник: [SDL_opengl_glext.h:2784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2784) · [Адаптер LMX: image.lm2:16288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16288) · [glMultiDrawElementsIndirect.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMultiDrawElementsIndirect.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d140e4269d6d1a88).

  **По теме:** [DevDocs: glMultiDrawElementsIndirect](https://devdocs.io/opengl~4/glmultidrawelementsindirect.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiDrawElementsIndirectAMD`](../../docs/core_catalog/bindings/image.lm2#L16341)

  **Форма вызова [`glMultiDrawElementsIndirectAMD`](../../docs/core_catalog/bindings/image.lm2#L16341):**

  ```lm2
  image\gpu\sdl\glMultiDrawElementsIndirectAMD(input_mode input_type input_indirect input_primcount input_stride)
  ```

  Источник: [SDL_opengl_glext.h:5918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5918) · [Адаптер LMX: image.lm2:16326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16326) · [glMultiDrawElementsIndirect.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMultiDrawElementsIndirect.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ccbf9ec18515fc70).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiDrawElementsIndirectBindlessCountNV`](../../docs/core_catalog/bindings/image.lm2#L16380)

  **Форма вызова [`glMultiDrawElementsIndirectBindlessCountNV`](../../docs/core_catalog/bindings/image.lm2#L16380):**

  ```lm2
  image\gpu\sdl\glMultiDrawElementsIndirectBindlessCountNV(input_mode input_type input_indirect input_drawCount input_maxDrawCount input_stride input_vertexBufferCount)
  ```

  Источник: [SDL_opengl_glext.h:9878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9878) · [Адаптер LMX: image.lm2:16365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16365) · [gl.xml:18194](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L18194)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_54c22e7f2783aa8e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiDrawElementsIndirectBindlessNV`](../../docs/core_catalog/bindings/image.lm2#L16360)

  **Форма вызова [`glMultiDrawElementsIndirectBindlessNV`](../../docs/core_catalog/bindings/image.lm2#L16360):**

  ```lm2
  image\gpu\sdl\glMultiDrawElementsIndirectBindlessNV(input_mode input_type input_indirect input_drawCount input_stride input_vertexBufferCount)
  ```

  Источник: [SDL_opengl_glext.h:9868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9868) · [Адаптер LMX: image.lm2:16346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16346) · [gl.xml:18204](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L18204)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_721eb6da5f114d8c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiDrawElementsIndirectCount`](../../docs/core_catalog/bindings/image.lm2#L16267)

  **Форма вызова [`glMultiDrawElementsIndirectCount`](../../docs/core_catalog/bindings/image.lm2#L16267):**

  ```lm2
  image\gpu\sdl\glMultiDrawElementsIndirectCount(input_mode input_type input_indirect input_drawcount input_maxdrawcount input_stride)
  ```

  Источник: [SDL_opengl_glext.h:3173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3173) · [Адаптер LMX: image.lm2:16248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16248) · [glMultiDrawElementsIndirectCount.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMultiDrawElementsIndirectCount.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_aaa29d681206e9c6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiDrawElementsIndirectCountARB`](../../docs/core_catalog/bindings/image.lm2#L16283)

  **Форма вызова [`glMultiDrawElementsIndirectCountARB`](../../docs/core_catalog/bindings/image.lm2#L16283):**

  ```lm2
  image\gpu\sdl\glMultiDrawElementsIndirectCountARB(input_mode input_type input_indirect input_drawcount input_maxdrawcount input_stride)
  ```

  Источник: [SDL_opengl_glext.h:3909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3909) · [Адаптер LMX: image.lm2:16248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16248) · [glMultiDrawElementsIndirectCount.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMultiDrawElementsIndirectCount.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_792f385f718d161b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiDrawElementsIndirectEXT`](../../docs/core_catalog/bindings/image.lm2#L16322)

  **Форма вызова [`glMultiDrawElementsIndirectEXT`](../../docs/core_catalog/bindings/image.lm2#L16322):**

  ```lm2
  image\gpu\sdl\glMultiDrawElementsIndirectEXT(input_mode input_type input_indirect input_drawcount input_stride)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1631) · [Адаптер LMX: image.lm2:16307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16307) · [glMultiDrawElementsIndirect.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMultiDrawElementsIndirect.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_323cf07a2ce4cfcd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiDrawMeshTasksIndirectCountNV`](../../docs/core_catalog/bindings/image.lm2#L28867)

  **Форма вызова [`glMultiDrawMeshTasksIndirectCountNV`](../../docs/core_catalog/bindings/image.lm2#L28867):**

  ```lm2
  image\gpu\sdl\glMultiDrawMeshTasksIndirectCountNV(input_indirect input_drawcount input_maxdrawcount input_stride)
  ```

  <a id="worked-capi_51832bbad143ef43"></a>
  **Пример на LMX · `glMultiDrawMeshTasksIndirectCountNV`**

  Посчитаем вызовы `glMultiDrawMeshTasksIndirectCountNV` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\gpu\sdl\glMultiDrawMeshTasksIndirectCountNV(indirect drawcount maxdrawcount stride)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl_glext.h:10752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10752) · [Адаптер LMX: image.lm2:28858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28858) · [gl.xml:18260](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L18260)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_51832bbad143ef43).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiDrawMeshTasksIndirectNV`](../../docs/core_catalog/bindings/image.lm2#L28880)

  **Форма вызова [`glMultiDrawMeshTasksIndirectNV`](../../docs/core_catalog/bindings/image.lm2#L28880):**

  ```lm2
  image\gpu\sdl\glMultiDrawMeshTasksIndirectNV(input_indirect input_drawcount input_stride)
  ```

  Источник: [SDL_opengl_glext.h:10751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10751) · [Адаптер LMX: image.lm2:28872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28872) · [gl.xml:18247](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L18247)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_00311fbcbe36792f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\scb_draw_indirect`](../../docs/core_catalog/bindings/image.lm2#L56194)

  record косвенной команды рисования

  **Форма вызова [`scb_draw_indirect`](../../docs/core_catalog/bindings/image.lm2#L56194):**

  ```lm2
  image\gpu\sokol\scb_draw_indirect(input_cb input_buf input_offset)
  ```

  **Реализация в заголовке:** [sokol_cmdbuf.h:1415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1415) · [Адаптер LMX: image.lm2:56177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56177)

  Источник: [sokol_cmdbuf.h:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-435) · [Адаптер LMX: image.lm2:56177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56177) · [sokol_cmdbuf.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-436) · [Адаптер LMX: image.lm2:56177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56177)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_f369882713cd681c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

<a id="family-drawing-geometry"></a>
### Геометрия и рисование

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `device`, `renderer` | Устройство, renderer, окно или дисплей, которому принадлежит ресурс. Передавайте ресурс вместе с создавшим его устройством. |
| `render_pass`, `cb` | Графический проход/контекст или командный буфер и слой рисования. |
| `mode`, `primitiveMode`, `first`, `base_element`, `num_elements`, `count`, `num_vertices`, `num_indices` | Вид примитива, начало и число вершин/индексов. |
| `base_vertex`, `base_instance`, `baseinstance`, `num_instances`, `instancecount` | Смещение индексов вершин, первый экземпляр и число экземпляров. |
| `indices`, `type`, `size_indices`, `start`, `end` | Массив индексов, ширина/тип индекса и диапазон используемых индексов. |
| `vertices`, `points`, `rect`, `rects`, `xy`, `uv`, `color`, `xy_stride`, `uv_stride`, `color_stride`, `texture` | Геометрия, цвет и текстурные координаты. В SDL_RenderGeometryRaw шаги массивов задаются в байтах; texture выбирает изображение. |
| `x`, `y`, `x1`, `x2`, `y1`, `y2`, `w`, `h`, `width`, `height`, `scale`, `scaleX`, `scaleY` | Координаты, размеры и масштаб рисуемой области. |
| `r`, `g`, `b`, `a`, `red`, `green`, `blue`, `alpha`, `blend_constants`, `sfactor`, `dfactor`, `sfactorAlpha`, `sfactorRGB`, `dfactorAlpha`, `dfactorRGB`, `srcAlpha`, `srcRGB`, `dstAlpha`, `dstRGB`, `modeAlpha`, `modeRGB` | Цвет/константы смешивания, коэффициенты источника/назначения и операции отдельно для RGB и alpha. |
| `buf`, `buffer`, `indirects`, `drawcount`, `primcount`, `modestride`, `sizes`, `size`, `list`, `segment`, `states`, `fbos`, `event` | Буфер или массив пакетных команд, их количество/шаг и состояния framebuffer; event получает маркер завершения расширения. |
| `src`, `dst`, `pixels`, `format`, `pname`, `value`, `mask`, `preserveMask` | Источник/назначение пикселей, формат, выбранное состояние и маски очистки/сохранения; s задаёт общее масштабирование в Sokol. |

- [`image\gpu\ConvertEventToRenderCoordinates`](../../docs/core_catalog/bindings/image.lm2#L45232)

  Преобразуйте координаты в событии для визуализации координат.

  **Результат:** true, если событие преобразуется или не требует преобразования, или false в случае сбоя; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_ConvertEventToRenderCoordinates`](../../docs/core_catalog/bindings/image.lm2#L45232):**

  ```lm2
  image\gpu\sdl\ConvertEventToRenderCoordinates(input_renderer input_event)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При этом учитывается несколько состояний:

  - Размеры окна.
  - Настройки логического представления (SDL_SetRenderLogicalPresentation)
  - Весы (SDL_SetRenderScale)
  - Окно просмотра (SDL_SetRenderViewport)

  С помощью этой function преобразуются различные type событий: мышь, касание, перо и т. д.

  Координаты касания преобразуются из нормализованных координат в окне в ненормализованные координаты рендеринга.

  Относительные координаты мыши (field событий xrel и yrel) преобразуются в _also_. Приложения, которым не требуется преобразование этих field, должны использовать SDL_RenderCoordinatesFromWindow() для конкретных field событий вместо преобразования всей structure событий.

  После преобразования координаты могут находиться за пределами области рендеринга.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_RenderCoordinatesFromWindow

  </details>

  **Реализация C:** [SDL_render.c:3103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-3103)

  Источник: [SDL_render.h:1685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1685) · [Адаптер LMX: image.lm2:45222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45222) · [SDL_render.h:1719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1719) · [Адаптер LMX: image.lm2:45222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45222)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7ba449c693f80aea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ConvertEventToRenderCoordinates](https://wiki.libsdl.org/SDL3/SDL_ConvertEventToRenderCoordinates) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GDKSuspendGPU`](../../docs/core_catalog/bindings/image.lm2#L47001)

  Вызовите это, чтобы приостановить работу GPU на Xbox при получении события SDL_EVENT_DID_ENTER_BACKGROUND.

  **Форма вызова [`SDL_GDKSuspendGPU`](../../docs/core_catalog/bindings/image.lm2#L47001):**

  ```lm2
  image\gpu\sdl\GDKSuspendGPU(input_device)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Не вызывайте никаких function SDL_GPU после вызова этой function! Это также необходимо вызвать перед вызовом SDL_GDKSuspendComplete.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_AddEventWatch

  </details>

  **Реализация C — варианты исходников:** [SDL_core_unsupported.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fcore%2FSDL_core_unsupported.c&lang=ru#line-64) · [SDL_gpu_d3d12.c:9677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2Fd3d12%2FSDL_gpu_d3d12.c&lang=ru#line-9677)

  Источник: [SDL_gpu.h:4600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4600) · [Адаптер LMX: image.lm2:46984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46984) · [SDL_gpu.h:4613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-4613) · [Адаптер LMX: image.lm2:46984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46984)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0ac05a24fc3b3962).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_GDKSuspendGPU](https://wiki.libsdl.org/SDL3/SDL_GDKSuspendGPU) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetCurrentRenderOutputSize`](../../docs/core_catalog/bindings/image.lm2#L45772)

  Получите текущий выходной размер в пикселях context рендеринга.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetCurrentRenderOutputSize`](../../docs/core_catalog/bindings/image.lm2#L45772):**

  ```lm2
  image\gpu\sdl\GetCurrentRenderOutputSize(input_renderer input_w input_h)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если цель рендеринга активна, это вернет размер цели рендеринга в пикселях, в противном случае вернет значение SDL_GetRenderOutputSize().

  Независимо от цели рендеринга или нет, выходные данные будут корректироваться в соответствии с текущим состоянием логического представления, определяемым SDL_SetRenderLogicalPresentation().

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetRenderOutputSize

  </details>

  **Реализация C:** [SDL_render.c:1388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-1388)

  Источник: [SDL_render.h:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-602) · [Адаптер LMX: image.lm2:45762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45762) · [SDL_render.h:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-623) · [Адаптер LMX: image.lm2:45762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45762)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1abcc04effd913d3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetCurrentRenderOutputSize](https://wiki.libsdl.org/SDL3/SDL_GetCurrentRenderOutputSize) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetRenderClipRect`](../../docs/core_catalog/bindings/image.lm2#L45275)

  Получите прямоугольник клипа для текущей цели.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetRenderClipRect`](../../docs/core_catalog/bindings/image.lm2#L45275):**

  ```lm2
  image\gpu\sdl\GetRenderClipRect(input_renderer input_rect)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Каждая render target имеет свой собственный прямоугольник обрезки. Эта function получает клипрект для текущей render target.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_RenderClipEnabled
  са: SDL_SetRenderClipRect

  </details>

  **Реализация C:** [SDL_render.c:3311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-3311)

  Источник: [SDL_render.h:1833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1833) · [Адаптер LMX: image.lm2:45265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45265) · [SDL_render.h:1852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1852) · [Адаптер LMX: image.lm2:45265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45265)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b9691106eb58b8ba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetRenderClipRect](https://wiki.libsdl.org/SDL3/SDL_GetRenderClipRect) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetRenderColorScale`](../../docs/core_catalog/bindings/image.lm2#L45710)

  Получите цветовую шкалу, используемую для операций рендеринга.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetRenderColorScale`](../../docs/core_catalog/bindings/image.lm2#L45710):**

  ```lm2
  image\gpu\sdl\GetRenderColorScale(input_renderer input_scale)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetRenderColorScale

  </details>

  **Реализация C:** [SDL_render.c:3479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-3479)

  Источник: [SDL_render.h:2043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2043) · [Адаптер LMX: image.lm2:45701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45701) · [SDL_render.h:2057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2057) · [Адаптер LMX: image.lm2:45701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45701)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7ce10d34b1cebac5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetRenderColorScale](https://wiki.libsdl.org/SDL3/SDL_GetRenderColorScale) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetRenderDrawColor`](../../docs/core_catalog/bindings/image.lm2#L45571)

  Получите цвет, используемый для операций рисования (Rect, Line и Clear).

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetRenderDrawColor`](../../docs/core_catalog/bindings/image.lm2#L45571):**

  ```lm2
  image\gpu\sdl\GetRenderDrawColor(input_renderer input_r input_g input_b input_a)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetRenderDrawColorFloat
  са: SDL_SetRenderDrawColor

  </details>

  **Реализация C:** [SDL_render.c:3399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-3399)

  Источник: [SDL_render.h:1971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1971) · [Адаптер LMX: image.lm2:45558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45558) · [SDL_render.h:1993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1993) · [Адаптер LMX: image.lm2:45558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45558)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_457aeb40bb450170).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetRenderDrawColor](https://wiki.libsdl.org/SDL3/SDL_GetRenderDrawColor) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetRenderDrawColorFloat`](../../docs/core_catalog/bindings/image.lm2#L45742)

  Получите цвет, используемый для операций рисования (Rect, Line и Clear).

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetRenderDrawColorFloat`](../../docs/core_catalog/bindings/image.lm2#L45742):**

  ```lm2
  image\gpu\sdl\GetRenderDrawColorFloat(input_renderer input_r input_g input_b input_a)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetRenderDrawColorFloat
  са: SDL_GetRenderDrawColor

  </details>

  **Реализация C:** [SDL_render.c:3434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-3434)

  Источник: [SDL_render.h:1995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1995) · [Адаптер LMX: image.lm2:45730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45730) · [SDL_render.h:2017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2017) · [Адаптер LMX: image.lm2:45730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45730)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_58926cf3a1321564).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetRenderDrawColorFloat](https://wiki.libsdl.org/SDL3/SDL_GetRenderDrawColorFloat) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetRenderLogicalPresentation`](../../docs/core_catalog/bindings/image.lm2#L45798)

  Получите независимое от устройства разрешение и режим презентации для рендеринга.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetRenderLogicalPresentation`](../../docs/core_catalog/bindings/image.lm2#L45798):**

  ```lm2
  image\gpu\sdl\GetRenderLogicalPresentation(input_renderer input_w input_h input_mode)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function получает ширину и высоту вывода логического рендеринга или 0, если логическое разрешение не включено.

  Каждая render target имеет свое собственное логическое состояние представления. Эта function получает состояние текущей render target.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetRenderLogicalPresentation

  </details>

  **Реализация C:** [SDL_render.c:2986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-2986)

  Источник: [SDL_render.h:1578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1578) · [Адаптер LMX: image.lm2:45786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45786) · [SDL_render.h:1601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1601) · [Адаптер LMX: image.lm2:45786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45786)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_528d6645fb103e49).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetRenderLogicalPresentation](https://wiki.libsdl.org/SDL3/SDL_GetRenderLogicalPresentation) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetRenderLogicalPresentationRect`](../../docs/core_catalog/bindings/image.lm2#L45246)

  Получите окончательный прямоугольник презентации для рендеринга.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetRenderLogicalPresentationRect`](../../docs/core_catalog/bindings/image.lm2#L45246):**

  ```lm2
  image\gpu\sdl\GetRenderLogicalPresentationRect(input_renderer input_rect)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function возвращает рассчитанный прямоугольник, используемый для логического представления, в зависимости от режима представления и размера вывода. Если логическое представление отключено, оно заполнит прямоугольник выходным размером в пикселях.

  Каждая render target имеет свое собственное логическое состояние представления. Эта function получает прямоугольник для текущей render target.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetRenderLogicalPresentation

  </details>

  **Реализация C:** [SDL_render.c:3006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-3006)

  Источник: [SDL_render.h:1603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1603) · [Адаптер LMX: image.lm2:45237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45237) · [SDL_render.h:1626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1626) · [Адаптер LMX: image.lm2:45237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45237)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0c80dab99127f451).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetRenderLogicalPresentationRect](https://wiki.libsdl.org/SDL3/SDL_GetRenderLogicalPresentationRect) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetRenderOutputSize`](../../docs/core_catalog/bindings/image.lm2#L45781)

  Получите выходной размер в пикселях context рендеринга.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetRenderOutputSize`](../../docs/core_catalog/bindings/image.lm2#L45781):**

  ```lm2
  image\gpu\sdl\GetRenderOutputSize(input_renderer input_w input_h)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это возвращает истинный выходной размер в пикселях, игнорируя любые render target или логический размер и представление.

  Для выходного размера текущей render target с логическими настройками размера используйте вместо этого SDL_GetCurrentRenderOutputSize().

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetCurrentRenderOutputSize

  </details>

  **Реализация C:** [SDL_render.c:1367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-1367)

  Источник: [SDL_render.h:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-579) · [Адаптер LMX: image.lm2:45762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45762) · [SDL_render.h:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-600) · [Адаптер LMX: image.lm2:45762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45762)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_55b400568e81987c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetRenderOutputSize](https://wiki.libsdl.org/SDL3/SDL_GetRenderOutputSize) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetRenderSafeArea`](../../docs/core_catalog/bindings/image.lm2#L45283)

  Получите безопасную область для рендеринга в текущем окне просмотра.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetRenderSafeArea`](../../docs/core_catalog/bindings/image.lm2#L45283):**

  ```lm2
  image\gpu\sdl\GetRenderSafeArea(input_renderer input_rect)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  На некоторых устройствах части экрана частично затемнены или неинтерактивны, возможно, из-за экранных элементов управления, изогнутых краев, вырезов камеры, переразвертки TV и т. д. Эта function определяет область текущего окна просмотра, в которой безопасно разместить интерактивный контент. Вам следует продолжить рендеринг остальной части объекта рендеринга, но он не должен содержать визуально важного или интерактивного контента.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_render.c:3247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-3247)

  Источник: [SDL_render.h:1790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1790) · [Адаптер LMX: image.lm2:45265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45265) · [SDL_render.h:1810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1810) · [Адаптер LMX: image.lm2:45265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45265)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f4f8ea5909269fa4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetRenderSafeArea](https://wiki.libsdl.org/SDL3/SDL_GetRenderSafeArea) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetRenderScale`](../../docs/core_catalog/bindings/image.lm2#L45725)

  Получите масштаб чертежа для текущей цели.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetRenderScale`](../../docs/core_catalog/bindings/image.lm2#L45725):**

  ```lm2
  image\gpu\sdl\GetRenderScale(input_renderer input_scaleX input_scaleY)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Каждая render target имеет свой собственный масштаб. Эта function получает масштаб текущей render target.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetRenderScale

  </details>

  **Реализация C:** [SDL_render.c:3356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-3356)

  Источник: [SDL_render.h:1901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1901) · [Адаптер LMX: image.lm2:45715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45715) · [SDL_render.h:1919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1919) · [Адаптер LMX: image.lm2:45715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45715)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7595d02f449c26cc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetRenderScale](https://wiki.libsdl.org/SDL3/SDL_GetRenderScale) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\GetRenderViewport`](../../docs/core_catalog/bindings/image.lm2#L45291)

  Получите область рисования для текущей цели.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_GetRenderViewport`](../../docs/core_catalog/bindings/image.lm2#L45291):**

  ```lm2
  image\gpu\sdl\GetRenderViewport(input_renderer input_rect)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Каждая render target имеет собственное окно просмотра. Эта function получает viewport для текущей render target.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_RenderViewportSet
  са: SDL_SetRenderViewport

  </details>

  **Реализация C:** [SDL_render.c:3191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-3191)

  Источник: [SDL_render.h:1748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1748) · [Адаптер LMX: image.lm2:45265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45265) · [SDL_render.h:1766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1766) · [Адаптер LMX: image.lm2:45265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45265)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_163dcc119c790aa9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetRenderViewport](https://wiki.libsdl.org/SDL3/SDL_GetRenderViewport) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\RenderClear`](../../docs/core_catalog/bindings/image.lm2#L47062)

  Очистите текущую цель рендеринга с помощью цвета рисования.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_RenderClear`](../../docs/core_catalog/bindings/image.lm2#L47062):**

  ```lm2
  image\gpu\sdl\RenderClear(input_renderer)
  ```

  <a id="worked-capi_5f5015589b2b37a7"></a>
  **Пример на LMX · `SDL_RenderClear`**

  Сохраним ответ `RenderClear` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := image\gpu\sdl\RenderClear(renderer)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function очищает всю цель рендеринга, игнорируя viewport и прямоугольник клипа. Обратите внимание, что очистка также установит/заполнит все пиксели цели рендеринга текущим цветом отрисовки рендерера, поэтому обязательно вызывайте SDL_SetRenderDrawColor() при необходимости.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_SetRenderDrawColor

  </details>

  **Реализация C:** [SDL_render.c:3523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-3523)

  Источник: [SDL_render.h:2096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2096) · [Адаптер LMX: image.lm2:47048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47048) · [SDL_render.h:2114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2114) · [Адаптер LMX: image.lm2:47048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47048)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5f5015589b2b37a7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RenderClear](https://wiki.libsdl.org/SDL3/SDL_RenderClear) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\RenderClipEnabled`](../../docs/core_catalog/bindings/image.lm2#L47069)

  Узнайте, включено ли отсечение для данной render target.

  **Результат:** true, если отсечение включено, или false, если нет; вызовите SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_RenderClipEnabled`](../../docs/core_catalog/bindings/image.lm2#L47069):**

  ```lm2
  image\gpu\sdl\RenderClipEnabled(input_renderer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Каждая render target имеет свой собственный прямоугольник обрезки. Эта function проверяет клипрект для текущей render target.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetRenderClipRect
  са: SDL_SetRenderClipRect

  </details>

  **Реализация C:** [SDL_render.c:3325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-3325)

  Источник: [SDL_render.h:1854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1854) · [Адаптер LMX: image.lm2:47048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47048) · [SDL_render.h:1871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1871) · [Адаптер LMX: image.lm2:47048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47048)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_245b8362e2d334e1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RenderClipEnabled](https://wiki.libsdl.org/SDL3/SDL_RenderClipEnabled) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\RenderFillRect`](../../docs/core_catalog/bindings/image.lm2#L45610)

  Заполните прямоугольник на текущей цели рендеринга цветом рисования с точностью до субпикселя.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_RenderFillRect`](../../docs/core_catalog/bindings/image.lm2#L45610):**

  ```lm2
  image\gpu\sdl\RenderFillRect(input_renderer input_rect)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_RenderFillRects

  </details>

  **Реализация C:** [SDL_render.c:3966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-3966)

  Источник: [SDL_render.h:2222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2222) · [Адаптер LMX: image.lm2:45601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45601) · [SDL_render.h:2238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2238) · [Адаптер LMX: image.lm2:45601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45601)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_af7deef024b00754).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RenderFillRect](https://wiki.libsdl.org/SDL3/SDL_RenderFillRect) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\RenderFillRects`](../../docs/core_catalog/bindings/image.lm2#L45635)

  Заполните некоторое количество прямоугольников на текущей цели рендеринга цветом рисования с точностью до субпикселя.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_RenderFillRects`](../../docs/core_catalog/bindings/image.lm2#L45635):**

  ```lm2
  image\gpu\sdl\RenderFillRects(input_renderer input_rects input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_RenderFillRect

  </details>

  **Реализация C:** [SDL_render.c:3980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-3980)

  Источник: [SDL_render.h:2240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2240) · [Адаптер LMX: image.lm2:45624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45624) · [SDL_render.h:2256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2256) · [Адаптер LMX: image.lm2:45624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45624)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_65a70a6db68165e5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RenderFillRects](https://wiki.libsdl.org/SDL3/SDL_RenderFillRects) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\RenderGeometry`](../../docs/core_catalog/bindings/image.lm2#L45553)

  Отобразить список треугольников, при необходимости используя texture и index, в array vertex. Цветовая и альфа-модуляция выполняется для каждой vertex (SDL_SetTextureColorMod и SDL_SetTextureAlphaMod игнорируются).

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_RenderGeometry`](../../docs/core_catalog/bindings/image.lm2#L45553):**

  ```lm2
  image\gpu\sdl\RenderGeometry(input_renderer input_texture input_vertices input_num_vertices input_indices input_num_indices)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_RenderGeometryRaw
  са: SDL_SetRenderTextureAddressMode

  </details>

  **Реализация C:** [SDL_render.c:4826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-4826)

  Источник: [SDL_render.h:2441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2441) · [Адаптер LMX: image.lm2:45534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45534) · [SDL_render.h:2464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2464) · [Адаптер LMX: image.lm2:45534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45534)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_39c68d2be158e107).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RenderGeometry](https://wiki.libsdl.org/SDL3/SDL_RenderGeometry) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\RenderGeometryRaw`](../../docs/core_catalog/bindings/image.lm2#L45386)

  Отобразить список треугольников, при необходимости используя texture и index в array vertex. Цветовая и альфа-модуляция выполняется для каждой vertex (SDL_SetTextureColorMod и SDL_SetTextureAlphaMod игнорируются).

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_RenderGeometryRaw`](../../docs/core_catalog/bindings/image.lm2#L45386):**

  ```lm2
  image\gpu\sdl\RenderGeometryRaw(input_renderer input_texture input_xy input_xy_stride input_color input_color_stride input_uv input_uv_stride input_num_vertices input_indices input_num_indices input_size_indices)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_RenderGeometry
  са: SDL_SetRenderTextureAddressMode

  </details>

  **Реализация C:** [SDL_render.c:5233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-5233)

  Источник: [SDL_render.h:2469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2469) · [Адаптер LMX: image.lm2:45357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45357) · [SDL_render.h:2497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2497) · [Адаптер LMX: image.lm2:45357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45357)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7a953c0c422111bb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RenderGeometryRaw](https://wiki.libsdl.org/SDL3/SDL_RenderGeometryRaw) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\RenderLine`](../../docs/core_catalog/bindings/image.lm2#L45137)

  Нарисуйте линию на текущей цели рендеринга с точностью до субпикселя.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_RenderLine`](../../docs/core_catalog/bindings/image.lm2#L45137):**

  ```lm2
  image\gpu\sdl\RenderLine(input_renderer input_x1 input_y1 input_x2 input_y2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_RenderLines

  </details>

  **Реализация C:** [SDL_render.c:3594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-3594)

  Источник: [SDL_render.h:2150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2150) · [Адаптер LMX: image.lm2:45125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45125) · [SDL_render.h:2167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2167) · [Адаптер LMX: image.lm2:45125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45125)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1dd211b9cee5f7ff).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RenderLine](https://wiki.libsdl.org/SDL3/SDL_RenderLine) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\RenderLines`](../../docs/core_catalog/bindings/image.lm2#L45587)

  Нарисуйте серию соединенных линий на текущей цели рендеринга с точностью до субпикселя.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_RenderLines`](../../docs/core_catalog/bindings/image.lm2#L45587):**

  ```lm2
  image\gpu\sdl\RenderLines(input_renderer input_points input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_RenderLine

  </details>

  **Реализация C:** [SDL_render.c:3771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-3771)

  Источник: [SDL_render.h:2169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2169) · [Адаптер LMX: image.lm2:45576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45576) · [SDL_render.h:2185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2185) · [Адаптер LMX: image.lm2:45576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45576)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a854676e1ea552a2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RenderLines](https://wiki.libsdl.org/SDL3/SDL_RenderLines) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\RenderPoint`](../../docs/core_catalog/bindings/image.lm2#L45086)

  Нарисуйте точку на текущей цели рендеринга с точностью до субпикселя.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_RenderPoint`](../../docs/core_catalog/bindings/image.lm2#L45086):**

  ```lm2
  image\gpu\sdl\RenderPoint(input_renderer input_x input_y)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_RenderPoints

  </details>

  **Реализация C:** [SDL_render.c:3530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-3530)

  Источник: [SDL_render.h:2116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2116) · [Адаптер LMX: image.lm2:45076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45076) · [SDL_render.h:2131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2131) · [Адаптер LMX: image.lm2:45076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45076)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ee1a43c65010a925).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RenderPoint](https://wiki.libsdl.org/SDL3/SDL_RenderPoint) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\RenderPoints`](../../docs/core_catalog/bindings/image.lm2#L45596)

  Нарисуйте несколько точек на текущей цели рендеринга с точностью до субпикселя.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_RenderPoints`](../../docs/core_catalog/bindings/image.lm2#L45596):**

  ```lm2
  image\gpu\sdl\RenderPoints(input_renderer input_points input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_RenderPoint

  </details>

  **Реализация C:** [SDL_render.c:3571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-3571)

  Источник: [SDL_render.h:2133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2133) · [Адаптер LMX: image.lm2:45576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45576) · [SDL_render.h:2148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2148) · [Адаптер LMX: image.lm2:45576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45576)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d63ead0fb24d334f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RenderPoints](https://wiki.libsdl.org/SDL3/SDL_RenderPoints) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\RenderPresent`](../../docs/core_catalog/bindings/image.lm2#L47076)

  Обновите экран с помощью любого рендеринга, выполненного с момента предыдущего вызова.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_RenderPresent`](../../docs/core_catalog/bindings/image.lm2#L47076):**

  ```lm2
  image\gpu\sdl\RenderPresent(input_renderer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function рендеринга SDL работают с обратным буфером; то есть вызов function рендеринга, такой как SDL_RenderLine(), не выводит строку напрямую на экран, а обновляет обратный буфер. Таким образом, вы составляете всю сцену и *представляете* составленный задний буфер на экране как целостную картину.

  Таким образом, при использовании рендеринга SDL API выполняется весь рисунок, предназначенный для frame, а затем вызывается эта function один раз для каждого frame, чтобы представить окончательный рисунок пользователю.

  Обратный буфер следует считать недействительным после каждого присутствия; не предполагайте, что предыдущее содержимое будет существовать между frame. Настоятельно рекомендуется вызывать SDL_RenderClear() для инициализации обратного буфера перед началом отрисовки каждого нового frame, даже если вы планируете перезаписать каждый пиксель.

  Обратите внимание, что в случае рендеринга в texture - нет необходимости** вызывать `SDL_RenderPresent` после отрисовки необходимых object в texture, и этого делать не следует; после этого вам потребуется только вернуть цель рендеринга на значение по умолчанию с помощью `SDL_SetRenderTarget(renderer, NULL)`, поскольку texture сами по себе не имеют понятия обратных буферов. Вызов SDL_RenderPresent во время рендеринга texture завершится неудачно.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_CreateRenderer
  са: SDL_RenderClear
  са: SDL_RenderFillRect
  са: SDL_RenderFillRects
  са: SDL_RenderLine
  са: SDL_RenderLines
  са: SDL_RenderPoint
  са: SDL_RenderPoints
  са: SDL_RenderRect
  са: SDL_RenderRects
  са: SDL_SetRenderDrawBlendMode
  са: SDL_SetRenderDrawColor

  </details>

  **Реализация C:** [SDL_render.c:5512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-5512)

  Источник: [SDL_render.h:2574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2574) · [Адаптер LMX: image.lm2:47048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47048) · [SDL_render.h:2621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2621) · [Адаптер LMX: image.lm2:47048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47048)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_71bf0b916f555e07).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RenderPresent](https://wiki.libsdl.org/SDL3/SDL_RenderPresent) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\RenderReadPixels`](../../docs/core_catalog/bindings/image.lm2#L45696)

  Считайте пиксели из текущей цели рендеринга.

  **Результат:** новый SDL_Surface в случае успеха или NULL в случае неудачи; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_RenderReadPixels`](../../docs/core_catalog/bindings/image.lm2#L45696):**

  ```lm2
  image\gpu\sdl\RenderReadPixels(input_renderer input_rect)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращенная поверхность содержит пиксели внутри желаемой области, обрезанные до текущего окна просмотра, и ее следует освободить с помощью SDL_DestroySurface().

  Обратите внимание, что это возвращает фактические пиксели на экране, поэтому, если вы используете логическое представление, вам следует использовать SDL_GetRenderLogicalPresentationRect(), чтобы получить область, содержащую ваш контент.

  **предупреждение**: это очень медленная операция, и ее не следует использовать часто. Если вы используете это в основной цели рендеринга, его следует вызывать после рендеринга и перед SDL_RenderPresent().

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_render.c:5411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-5411)

  Источник: [SDL_render.h:2547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2547) · [Адаптер LMX: image.lm2:45686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45686) · [SDL_render.h:2572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2572) · [Адаптер LMX: image.lm2:45686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45686)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_786e62beec887a27).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RenderReadPixels](https://wiki.libsdl.org/SDL3/SDL_RenderReadPixels) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\RenderRect`](../../docs/core_catalog/bindings/image.lm2#L45619)

  Нарисуйте прямоугольник на текущей цели рендеринга с точностью до субпикселя.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_RenderRect`](../../docs/core_catalog/bindings/image.lm2#L45619):**

  ```lm2
  image\gpu\sdl\RenderRect(input_renderer input_rect)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_RenderRects

  </details>

  **Реализация C:** [SDL_render.c:3918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-3918)

  Источник: [SDL_render.h:2187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2187) · [Адаптер LMX: image.lm2:45601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45601) · [SDL_render.h:2202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2202) · [Адаптер LMX: image.lm2:45601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45601)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_127f55de09bb7b69).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RenderRect](https://wiki.libsdl.org/SDL3/SDL_RenderRect) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\RenderRects`](../../docs/core_catalog/bindings/image.lm2#L45644)

  Нарисуйте некоторое количество прямоугольников на текущей цели рендеринга с точностью до субпикселя.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_RenderRects`](../../docs/core_catalog/bindings/image.lm2#L45644):**

  ```lm2
  image\gpu\sdl\RenderRects(input_renderer input_rects input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_RenderRect

  </details>

  **Реализация C:** [SDL_render.c:3944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-3944)

  Источник: [SDL_render.h:2204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2204) · [Адаптер LMX: image.lm2:45624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45624) · [SDL_render.h:2220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2220) · [Адаптер LMX: image.lm2:45624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45624)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a296e612b0e7834a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RenderRects](https://wiki.libsdl.org/SDL3/SDL_RenderRects) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\RenderViewportSet`](../../docs/core_catalog/bindings/image.lm2#L47084)

  Возвращает информацию о том, был ли явный прямоугольник установлен в качестве viewport.

  **Результат:** true, если viewport была установлена на определенный прямоугольник, или false, если для нее было установлено значение NULL (вся цель).

  **Форма вызова [`SDL_RenderViewportSet`](../../docs/core_catalog/bindings/image.lm2#L47084):**

  ```lm2
  image\gpu\sdl\RenderViewportSet(input_renderer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это полезно, если вы сохраняете и восстанавливаете viewport и хотите знать, следует ли восстанавливать определенный прямоугольник или NULL.

  Каждая render target имеет собственное окно просмотра. Эта function проверяет viewport для текущей render target.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetRenderViewport
  са: SDL_SetRenderViewport

  </details>

  **Реализация C:** [SDL_render.c:3217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-3217)

  Источник: [SDL_render.h:1768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1768) · [Адаптер LMX: image.lm2:47048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47048) · [SDL_render.h:1788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1788) · [Адаптер LMX: image.lm2:47048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47048)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_28ae216473758db6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_RenderViewportSet](https://wiki.libsdl.org/SDL3/SDL_RenderViewportSet) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\SetGPUBlendConstants`](../../docs/core_catalog/bindings/image.lm2#L44700)

  Устанавливает текущие константы смешивания в командном buffer.

  **Форма вызова [`SDL_SetGPUBlendConstants`](../../docs/core_catalog/bindings/image.lm2#L44700):**

  ```lm2
  image\gpu\sdl\SetGPUBlendConstants(input_render_pass input_blend_constants)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GPU_BLENDFACTOR_CONSTANT_COLOR
  са: SDL_GPU_BLENDFACTOR_ONE_MINUS_CONSTANT_COLOR

  </details>

  **Реализация C:** [SDL_gpu.c:1994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fgpu%2FSDL_gpu.c&lang=ru#line-1994)

  Источник: [SDL_gpu.h:3328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3328) · [Адаптер LMX: image.lm2:44693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44693) · [SDL_gpu.h:3339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_gpu.h&lang=ru#line-3339) · [Адаптер LMX: image.lm2:44693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-44693)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bb04739acf726feb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Документация: SDL_SetGPUBlendConstants](https://wiki.libsdl.org/SDL3/SDL_SetGPUBlendConstants) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\SetRenderClipRect`](../../docs/core_catalog/bindings/image.lm2#L45673)

  Установите прямоугольник клипа для рендеринга по указанной цели.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetRenderClipRect`](../../docs/core_catalog/bindings/image.lm2#L45673):**

  ```lm2
  image\gpu\sdl\SetRenderClipRect(input_renderer input_rect)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Каждая render target имеет свой собственный прямоугольник обрезки. Эта function устанавливает клипрект для текущей render target.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetRenderClipRect
  са: SDL_RenderClipEnabled

  </details>

  **Реализация C:** [SDL_render.c:3294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-3294)

  Источник: [SDL_render.h:1812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1812) · [Адаптер LMX: image.lm2:45663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45663) · [SDL_render.h:1831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1831) · [Адаптер LMX: image.lm2:45663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45663)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_07671f0d536d2c0b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetRenderClipRect](https://wiki.libsdl.org/SDL3/SDL_SetRenderClipRect) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\SetRenderColorScale`](../../docs/core_catalog/bindings/image.lm2#L45057)

  Установите цветовую шкалу, используемую для операций рендеринга.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetRenderColorScale`](../../docs/core_catalog/bindings/image.lm2#L45057):**

  ```lm2
  image\gpu\sdl\SetRenderColorScale(input_renderer input_scale)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цветовая шкала — это дополнительная шкала, умноженная на значение цвета пикселя при рендеринге. Это можно использовать для регулировки яркости цветов во время рендеринга HDR или изменения яркости видео HDR при воспроизведении на дисплее SDR.

  Цветовая шкала не влияет на альфа-канал, а только на яркость цвета.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetRenderColorScale

  </details>

  **Реализация C:** [SDL_render.c:3470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-3470)

  Источник: [SDL_render.h:2019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2019) · [Адаптер LMX: image.lm2:45048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45048) · [SDL_render.h:2041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-2041) · [Адаптер LMX: image.lm2:45048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45048)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e727afd1bec83a5f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetRenderColorScale](https://wiki.libsdl.org/SDL3/SDL_SetRenderColorScale) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\SetRenderDrawColor`](../../docs/core_catalog/bindings/image.lm2#L45043)

  Установите цвет, используемый для операций рисования.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetRenderDrawColor`](../../docs/core_catalog/bindings/image.lm2#L45043):**

  ```lm2
  image\gpu\sdl\SetRenderDrawColor(input_renderer input_r input_g input_b input_a)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите цвет для рисования или заливки прямоугольников, линий и точек, а также для SDL_RenderClear().

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetRenderDrawColor
  са: SDL_SetRenderDrawColorFloat

  </details>

  **Реализация C:** [SDL_render.c:3378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-3378)

  Источник: [SDL_render.h:1921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1921) · [Адаптер LMX: image.lm2:45030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45030) · [SDL_render.h:1944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1944) · [Адаптер LMX: image.lm2:45030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45030)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_688c0d210e621a2f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetRenderDrawColor](https://wiki.libsdl.org/SDL3/SDL_SetRenderDrawColor) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\SetRenderDrawColorFloat`](../../docs/core_catalog/bindings/image.lm2#L45121)

  Установите цвет, используемый для операций рисования (Прямоугольник, Линия и Очистить).

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetRenderDrawColorFloat`](../../docs/core_catalog/bindings/image.lm2#L45121):**

  ```lm2
  image\gpu\sdl\SetRenderDrawColorFloat(input_renderer input_r input_g input_b input_a)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите цвет для рисования или заливки прямоугольников, линий и точек, а также для SDL_RenderClear().

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetRenderDrawColorFloat
  са: SDL_SetRenderDrawColor

  </details>

  **Реализация C:** [SDL_render.c:3388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-3388)

  Источник: [SDL_render.h:1946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1946) · [Адаптер LMX: image.lm2:45108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45108) · [SDL_render.h:1969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1969) · [Адаптер LMX: image.lm2:45108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45108)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4a78237babd3b9da).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetRenderDrawColorFloat](https://wiki.libsdl.org/SDL3/SDL_SetRenderDrawColorFloat) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\SetRenderLogicalPresentation`](../../docs/core_catalog/bindings/image.lm2#L45203)

  Установите независимое от устройства разрешение и режим представления для рендеринга.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetRenderLogicalPresentation`](../../docs/core_catalog/bindings/image.lm2#L45203):**

  ```lm2
  image\gpu\sdl\SetRenderLogicalPresentation(input_renderer input_w input_h input_mode)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function устанавливает ширину и высоту вывода логического рендеринга.
  Средство рендеринга будет действовать так, как будто текущая render target всегда имеет запрошенные размеры, при необходимости масштабируясь до фактического разрешения.

  Это может быть полезно для игр, которые ожидают фиксированного размера, но хотели бы масштабировать вывод до любого доступного значения, независимо от того, как пользователь изменяет размер окна или имеет ли дисплей высоту DPI.

  Логическое представление может использоваться как с целевыми texture рендеринга, так и с окном рендеринга; состояние уникально для каждой render target, и эта function устанавливает состояние для текущей render target. Может оказаться полезным нарисовать texture, соответствующую размерам окна с включенным логическим представлением, а затем нарисовать эту texture по всему окну с отключенным логическим представлением. Однако будьте осторожны и не визуализируйте оба с включенным логическим представлением, так как это может привести к появлению double-почтового ящика и т. д.

  Вы можете отключить логические координаты, установив режим SDL_LOGICAL_PRESENTATION_DISABLED, и в этом случае вы получите полное разрешение в пикселях render target; безопасно переключать логическое представление во время рендеринга frame: возможно, большая часть рендеринга выполняется с определенными размерами, но чтобы шрифты выглядели четкими, приложение отключает логическое представление, например, при рисовании текста.

  Вы можете преобразовать координаты события в координаты рендеринга с помощью SDL_ConvertEventToRenderCoordinates().

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_ConvertEventToRenderCoordinates
  са: SDL_GetRenderLogicalPresentation
  са: SDL_GetRenderLogicalPresentationRect

  </details>

  **Реализация C:** [SDL_render.c:2967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-2967)

  Источник: [SDL_render.h:1531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1531) · [Адаптер LMX: image.lm2:45191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45191) · [SDL_render.h:1576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1576) · [Адаптер LMX: image.lm2:45191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45191)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_896f86f556f4a237).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetRenderLogicalPresentation](https://wiki.libsdl.org/SDL3/SDL_SetRenderLogicalPresentation) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\SetRenderScale`](../../docs/core_catalog/bindings/image.lm2#L45072)

  Установите масштаб рисования для рендеринга текущей цели.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetRenderScale`](../../docs/core_catalog/bindings/image.lm2#L45072):**

  ```lm2
  image\gpu\sdl\SetRenderScale(input_renderer input_scaleX input_scaleY)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Координаты чертежа масштабируются с помощью коэффициентов масштабирования x/y, прежде чем они будут использованы средством визуализации. Это позволяет рисовать независимо от разрешения с единой системой координат.

  Если это приводит к масштабированию или рисованию субпикселей серверной частью рендеринга, это будет обработано с использованием соответствующих подсказок по качеству. Для достижения наилучших результатов используйте integer коэффициенты масштабирования.

  Каждая render target имеет свой собственный масштаб. Эта function устанавливает масштаб для текущей render target.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetRenderScale

  </details>

  **Реализация C:** [SDL_render.c:3331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-3331)

  Источник: [SDL_render.h:1873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1873) · [Адаптер LMX: image.lm2:45062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45062) · [SDL_render.h:1899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1899) · [Адаптер LMX: image.lm2:45062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45062)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c20c8f828c268127).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetRenderScale](https://wiki.libsdl.org/SDL3/SDL_SetRenderScale) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\SetRenderViewport`](../../docs/core_catalog/bindings/image.lm2#L45682)

  Установите область рисования для рендеринга на текущей цели.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetRenderViewport`](../../docs/core_catalog/bindings/image.lm2#L45682):**

  ```lm2
  image\gpu\sdl\SetRenderViewport(input_renderer input_rect)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Рисунок будет привязан к этой области (отдельно от обрезки, выполненной с помощью SDL_SetRenderClipRect), а верхний левый угол области станет координатным (0, 0)  для будущих команд рисования.

  Ширина и высота области должны быть >= 0.

  Каждая render target имеет собственное окно просмотра. Эта function устанавливает viewport для текущей render target.

  Вызывайте функцию только из главного потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_GetRenderViewport
  са: SDL_RenderViewportSet

  </details>

  **Реализация C:** [SDL_render.c:3172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Frender%2FSDL_render.c&lang=ru#line-3172)

  Источник: [SDL_render.h:1721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1721) · [Адаптер LMX: image.lm2:45663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45663) · [SDL_render.h:1746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_render.h&lang=ru#line-1746) · [Адаптер LMX: image.lm2:45663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45663)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ac30ddd64f47122b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SetRenderViewport](https://wiki.libsdl.org/SDL3/SDL_SetRenderViewport) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBlendColor`](../../docs/core_catalog/bindings/image.lm2#L4286)

  **Форма вызова [`glBlendColor`](../../docs/core_catalog/bindings/image.lm2#L4286):**

  ```lm2
  image\gpu\sdl\glBlendColor(input_red input_green input_blue input_alpha)
  ```

  Источник: [SDL_opengl.h:2406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2406) · [Адаптер LMX: image.lm2:4278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4278) · [glBlendColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8ceed88383f761a9).

  **По теме:** [DevDocs: glBlendColor](https://devdocs.io/opengl~4/glblendcolor.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBlendColorEXT`](../../docs/core_catalog/bindings/image.lm2#L6294)

  **Форма вызова [`glBlendColorEXT`](../../docs/core_catalog/bindings/image.lm2#L6294):**

  ```lm2
  image\gpu\sdl\glBlendColorEXT(input_red input_green input_blue input_alpha)
  ```

  Источник: [SDL_opengl_glext.h:6828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6828) · [Адаптер LMX: image.lm2:6286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6286) · [glBlendColor.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendColor.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1efeb7edc8ef1159).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBlendColorxOES`](../../docs/core_catalog/bindings/image.lm2#L5769)

  **Форма вызова [`glBlendColorxOES`](../../docs/core_catalog/bindings/image.lm2#L5769):**

  ```lm2
  image\gpu\sdl\glBlendColorxOES(input_red input_green input_blue input_alpha)
  ```

  Источник: [SDL_opengl_glext.h:5562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5562) · [Адаптер LMX: image.lm2:5757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5757) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0f70312c10aaa150).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBlendEquation`](../../docs/core_catalog/bindings/image.lm2#L5075)

  **Форма вызова [`glBlendEquation`](../../docs/core_catalog/bindings/image.lm2#L5075):**

  ```lm2
  image\gpu\sdl\glBlendEquation(input_mode)
  ```

  Источник: [SDL_opengl.h:2404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2404) · [Адаптер LMX: image.lm2:5061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5061) · [glBlendEquation.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendEquation.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6268153d6e70d5be).

  **По теме:** [DevDocs: glBlendEquation](https://devdocs.io/opengl~4/glblendequation.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBlendEquationEXT`](../../docs/core_catalog/bindings/image.lm2#L5017)

  **Форма вызова [`glBlendEquationEXT`](../../docs/core_catalog/bindings/image.lm2#L5017):**

  ```lm2
  image\gpu\sdl\glBlendEquationEXT(input_mode)
  ```

  Источник: [SDL_opengl_glext.h:6866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6866) · [Адаптер LMX: image.lm2:5001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5001) · [glBlendEquation.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendEquation.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fb5cf5963902f6bd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBlendEquationIndexedAMD`](../../docs/core_catalog/bindings/image.lm2#L30879)

  **Форма вызова [`glBlendEquationIndexedAMD`](../../docs/core_catalog/bindings/image.lm2#L30879):**

  ```lm2
  image\gpu\sdl\glBlendEquationIndexedAMD(input_buf input_mode)
  ```

  Источник: [SDL_opengl_glext.h:5739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5739) · [Адаптер LMX: image.lm2:30870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30870) · [glBlendEquation.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendEquation.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_af874ddcd9c9b40a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBlendEquationSeparate`](../../docs/core_catalog/bindings/image.lm2#L4978)

  **Форма вызова [`glBlendEquationSeparate`](../../docs/core_catalog/bindings/image.lm2#L4978):**

  ```lm2
  image\gpu\sdl\glBlendEquationSeparate(input_modeRGB input_modeAlpha)
  ```

  Источник: [SDL_opengl_glext.h:1040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1040) · [Адаптер LMX: image.lm2:4969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4969) · [glBlendEquationSeparate.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendEquationSeparate.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_54fd33f750f3c638).

  **По теме:** [DevDocs: glBlendEquationSeparate](https://devdocs.io/opengl~4/glblendequationseparate.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBlendEquationSeparateEXT`](../../docs/core_catalog/bindings/image.lm2#L4987)

  **Форма вызова [`glBlendEquationSeparateEXT`](../../docs/core_catalog/bindings/image.lm2#L4987):**

  ```lm2
  image\gpu\sdl\glBlendEquationSeparateEXT(input_modeRGB input_modeAlpha)
  ```

  Источник: [SDL_opengl_glext.h:6838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6838) · [Адаптер LMX: image.lm2:4969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4969) · [glBlendEquationSeparate.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendEquationSeparate.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_92cb66ab91b4dc91).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBlendEquationSeparateIndexedAMD`](../../docs/core_catalog/bindings/image.lm2#L31293)

  **Форма вызова [`glBlendEquationSeparateIndexedAMD`](../../docs/core_catalog/bindings/image.lm2#L31293):**

  ```lm2
  image\gpu\sdl\glBlendEquationSeparateIndexedAMD(input_buf input_modeRGB input_modeAlpha)
  ```

  Источник: [SDL_opengl_glext.h:5740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5740) · [Адаптер LMX: image.lm2:31281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31281) · [glBlendEquationSeparate.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendEquationSeparate.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3bc0437933e068c0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBlendEquationSeparatei`](../../docs/core_catalog/bindings/image.lm2#L31304)

  **Форма вызова [`glBlendEquationSeparatei`](../../docs/core_catalog/bindings/image.lm2#L31304):**

  ```lm2
  image\gpu\sdl\glBlendEquationSeparatei(input_buf input_modeRGB input_modeAlpha)
  ```

  Источник: [SDL_opengl_glext.h:2057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2057) · [Адаптер LMX: image.lm2:31281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31281) · [glBlendEquationSeparate.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendEquationSeparate.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c2207c9a76255336).

  **По теме:** [DevDocs: glBlendEquationSeparatei](https://devdocs.io/opengl~4/glblendequationseparate.xhtml#glBlendEquationSeparatei) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBlendEquationSeparateiARB`](../../docs/core_catalog/bindings/image.lm2#L31315)

  **Форма вызова [`glBlendEquationSeparateiARB`](../../docs/core_catalog/bindings/image.lm2#L31315):**

  ```lm2
  image\gpu\sdl\glBlendEquationSeparateiARB(input_buf input_modeRGB input_modeAlpha)
  ```

  Источник: [SDL_opengl_glext.h:3433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3433) · [Адаптер LMX: image.lm2:31281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31281) · [glBlendEquationSeparate.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendEquationSeparate.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0430d57996625b48).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBlendEquationSeparateiEXT`](../../docs/core_catalog/bindings/image.lm2#L31331)

  **Форма вызова [`glBlendEquationSeparateiEXT`](../../docs/core_catalog/bindings/image.lm2#L31331):**

  ```lm2
  image\gpu\sdl\glBlendEquationSeparateiEXT(input_buf input_modeRGB input_modeAlpha)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1367) · [Адаптер LMX: image.lm2:31319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31319) · [glBlendEquationSeparate.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendEquationSeparate.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c822fefd5c2d1409).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBlendEquationSeparateiOES`](../../docs/core_catalog/bindings/image.lm2#L31342)

  **Форма вызова [`glBlendEquationSeparateiOES`](../../docs/core_catalog/bindings/image.lm2#L31342):**

  ```lm2
  image\gpu\sdl\glBlendEquationSeparateiOES(input_buf input_modeRGB input_modeAlpha)
  ```

  Источник: [SDL_opengles2_gl2ext.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-321) · [Адаптер LMX: image.lm2:31319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31319) · [glBlendEquationSeparate.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendEquationSeparate.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_426c9c8d7e6c5188).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBlendEquationi`](../../docs/core_catalog/bindings/image.lm2#L30887)

  **Форма вызова [`glBlendEquationi`](../../docs/core_catalog/bindings/image.lm2#L30887):**

  ```lm2
  image\gpu\sdl\glBlendEquationi(input_buf input_mode)
  ```

  Источник: [SDL_opengl_glext.h:2056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2056) · [Адаптер LMX: image.lm2:30870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30870) · [glBlendEquation.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendEquation.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3a11798d79c60cfe).

  **По теме:** [DevDocs: glBlendEquationi](https://devdocs.io/opengl~4/glblendequation.xhtml#glBlendEquationi) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBlendEquationiARB`](../../docs/core_catalog/bindings/image.lm2#L30895)

  **Форма вызова [`glBlendEquationiARB`](../../docs/core_catalog/bindings/image.lm2#L30895):**

  ```lm2
  image\gpu\sdl\glBlendEquationiARB(input_buf input_mode)
  ```

  Источник: [SDL_opengl_glext.h:3432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3432) · [Адаптер LMX: image.lm2:30870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30870) · [glBlendEquation.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendEquation.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5b1a491f32f9a846).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBlendEquationiEXT`](../../docs/core_catalog/bindings/image.lm2#L30908)

  **Форма вызова [`glBlendEquationiEXT`](../../docs/core_catalog/bindings/image.lm2#L30908):**

  ```lm2
  image\gpu\sdl\glBlendEquationiEXT(input_buf input_mode)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1366) · [Адаптер LMX: image.lm2:30899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30899) · [glBlendEquation.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendEquation.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6c22962e654b932f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBlendEquationiOES`](../../docs/core_catalog/bindings/image.lm2#L30916)

  **Форма вызова [`glBlendEquationiOES`](../../docs/core_catalog/bindings/image.lm2#L30916):**

  ```lm2
  image\gpu\sdl\glBlendEquationiOES(input_buf input_mode)
  ```

  Источник: [SDL_opengles2_gl2ext.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-320) · [Адаптер LMX: image.lm2:30899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30899) · [glBlendEquation.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendEquation.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_38c7258b148b481d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBlendFunc`](../../docs/core_catalog/bindings/image.lm2#L5308)

  **Форма вызова [`glBlendFunc`](../../docs/core_catalog/bindings/image.lm2#L5308):**

  ```lm2
  image\gpu\sdl\glBlendFunc(input_sfactor input_dfactor)
  ```

  Источник: [SDL_opengl.h:799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-799) · [Адаптер LMX: image.lm2:5297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5297) · [glBlendFunc.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendFunc.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_346b3c72226689f1).

  **По теме:** [DevDocs: glBlendFunc](https://devdocs.io/opengl~4/glblendfunc.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBlendFuncIndexedAMD`](../../docs/core_catalog/bindings/image.lm2#L31359)

  **Форма вызова [`glBlendFuncIndexedAMD`](../../docs/core_catalog/bindings/image.lm2#L31359):**

  ```lm2
  image\gpu\sdl\glBlendFuncIndexedAMD(input_buf input_src input_dst)
  ```

  Источник: [SDL_opengl_glext.h:5737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5737) · [Адаптер LMX: image.lm2:31346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31346) · [glBlendFunc.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendFunc.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_896a6be266c82a7a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBlendFuncSeparate`](../../docs/core_catalog/bindings/image.lm2#L5269)

  **Форма вызова [`glBlendFuncSeparate`](../../docs/core_catalog/bindings/image.lm2#L5269):**

  ```lm2
  image\gpu\sdl\glBlendFuncSeparate(input_sfactorRGB input_dfactorRGB input_sfactorAlpha input_dfactorAlpha)
  ```

  Источник: [SDL_opengl_glext.h:713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-713) · [Адаптер LMX: image.lm2:5257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5257) · [glBlendFuncSeparate.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendFuncSeparate.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5f8d7cf1599a7447).

  **По теме:** [DevDocs: glBlendFuncSeparate](https://devdocs.io/opengl~4/glblendfuncseparate.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBlendFuncSeparateEXT`](../../docs/core_catalog/bindings/image.lm2#L5281)

  **Форма вызова [`glBlendFuncSeparateEXT`](../../docs/core_catalog/bindings/image.lm2#L5281):**

  ```lm2
  image\gpu\sdl\glBlendFuncSeparateEXT(input_sfactorRGB input_dfactorRGB input_sfactorAlpha input_dfactorAlpha)
  ```

  Источник: [SDL_opengl_glext.h:6850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6850) · [Адаптер LMX: image.lm2:5257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5257) · [glBlendFuncSeparate.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendFuncSeparate.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_33de194b53b3ca33).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBlendFuncSeparateINGR`](../../docs/core_catalog/bindings/image.lm2#L5293)

  **Форма вызова [`glBlendFuncSeparateINGR`](../../docs/core_catalog/bindings/image.lm2#L5293):**

  ```lm2
  image\gpu\sdl\glBlendFuncSeparateINGR(input_sfactorRGB input_dfactorRGB input_sfactorAlpha input_dfactorAlpha)
  ```

  Источник: [SDL_opengl_glext.h:9535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9535) · [Адаптер LMX: image.lm2:5257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5257) · [glBlendFuncSeparate.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendFuncSeparate.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e21a73fdb9a1bb37).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBlendFuncSeparateIndexedAMD`](../../docs/core_catalog/bindings/image.lm2#L31431)

  **Форма вызова [`glBlendFuncSeparateIndexedAMD`](../../docs/core_catalog/bindings/image.lm2#L31431):**

  ```lm2
  image\gpu\sdl\glBlendFuncSeparateIndexedAMD(input_buf input_srcRGB input_dstRGB input_srcAlpha input_dstAlpha)
  ```

  Источник: [SDL_opengl_glext.h:5738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5738) · [Адаптер LMX: image.lm2:31417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31417) · [glBlendFuncSeparate.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendFuncSeparate.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_de77c0781eb433c7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBlendFuncSeparatei`](../../docs/core_catalog/bindings/image.lm2#L31444)

  **Форма вызова [`glBlendFuncSeparatei`](../../docs/core_catalog/bindings/image.lm2#L31444):**

  ```lm2
  image\gpu\sdl\glBlendFuncSeparatei(input_buf input_srcRGB input_dstRGB input_srcAlpha input_dstAlpha)
  ```

  Источник: [SDL_opengl_glext.h:2059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2059) · [Адаптер LMX: image.lm2:31417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31417) · [glBlendFuncSeparate.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendFuncSeparate.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7df3cd110cbdde00).

  **По теме:** [DevDocs: glBlendFuncSeparatei](https://devdocs.io/opengl~4/glblendfuncseparate.xhtml#glBlendFuncSeparatei) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBlendFuncSeparateiARB`](../../docs/core_catalog/bindings/image.lm2#L31457)

  **Форма вызова [`glBlendFuncSeparateiARB`](../../docs/core_catalog/bindings/image.lm2#L31457):**

  ```lm2
  image\gpu\sdl\glBlendFuncSeparateiARB(input_buf input_srcRGB input_dstRGB input_srcAlpha input_dstAlpha)
  ```

  Источник: [SDL_opengl_glext.h:3435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3435) · [Адаптер LMX: image.lm2:31417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31417) · [glBlendFuncSeparate.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendFuncSeparate.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_09a8097d8471eb15).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBlendFuncSeparateiEXT`](../../docs/core_catalog/bindings/image.lm2#L31475)

  **Форма вызова [`glBlendFuncSeparateiEXT`](../../docs/core_catalog/bindings/image.lm2#L31475):**

  ```lm2
  image\gpu\sdl\glBlendFuncSeparateiEXT(input_buf input_srcRGB input_dstRGB input_srcAlpha input_dstAlpha)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1369) · [Адаптер LMX: image.lm2:31461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31461) · [glBlendFuncSeparate.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendFuncSeparate.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6c5712d2d4cccdbd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBlendFuncSeparateiOES`](../../docs/core_catalog/bindings/image.lm2#L31488)

  **Форма вызова [`glBlendFuncSeparateiOES`](../../docs/core_catalog/bindings/image.lm2#L31488):**

  ```lm2
  image\gpu\sdl\glBlendFuncSeparateiOES(input_buf input_srcRGB input_dstRGB input_srcAlpha input_dstAlpha)
  ```

  Источник: [SDL_opengles2_gl2ext.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-323) · [Адаптер LMX: image.lm2:31461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31461) · [glBlendFuncSeparate.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendFuncSeparate.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3d0c3e6176d797e8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBlendFunci`](../../docs/core_catalog/bindings/image.lm2#L31371)

  **Форма вызова [`glBlendFunci`](../../docs/core_catalog/bindings/image.lm2#L31371):**

  ```lm2
  image\gpu\sdl\glBlendFunci(input_buf input_src input_dst)
  ```

  Источник: [SDL_opengl_glext.h:2058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2058) · [Адаптер LMX: image.lm2:31346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31346) · [glBlendFunc.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendFunc.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_19202b353762abb7).

  **По теме:** [DevDocs: glBlendFunci](https://devdocs.io/opengl~4/glblendfunc.xhtml#glBlendFunci) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBlendFunciARB`](../../docs/core_catalog/bindings/image.lm2#L31383)

  **Форма вызова [`glBlendFunciARB`](../../docs/core_catalog/bindings/image.lm2#L31383):**

  ```lm2
  image\gpu\sdl\glBlendFunciARB(input_buf input_src input_dst)
  ```

  Источник: [SDL_opengl_glext.h:3434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3434) · [Адаптер LMX: image.lm2:31346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31346) · [glBlendFunc.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendFunc.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4fbfd96527f746ed).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBlendFunciEXT`](../../docs/core_catalog/bindings/image.lm2#L31400)

  **Форма вызова [`glBlendFunciEXT`](../../docs/core_catalog/bindings/image.lm2#L31400):**

  ```lm2
  image\gpu\sdl\glBlendFunciEXT(input_buf input_src input_dst)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1368) · [Адаптер LMX: image.lm2:31387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31387) · [glBlendFunc.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendFunc.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ea67082d7da57bf3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBlendFunciOES`](../../docs/core_catalog/bindings/image.lm2#L31412)

  **Форма вызова [`glBlendFunciOES`](../../docs/core_catalog/bindings/image.lm2#L31412):**

  ```lm2
  image\gpu\sdl\glBlendFunciOES(input_buf input_src input_dst)
  ```

  Источник: [SDL_opengles2_gl2ext.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-322) · [Адаптер LMX: image.lm2:31387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31387) · [glBlendFunc.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glBlendFunc.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7d8861b40ee7a66f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBlendParameteriNV`](../../docs/core_catalog/bindings/image.lm2#L18706)

  **Форма вызова [`glBlendParameteriNV`](../../docs/core_catalog/bindings/image.lm2#L18706):**

  ```lm2
  image\gpu\sdl\glBlendParameteriNV(input_pname input_value)
  ```

  Источник: [SDL_opengl_glext.h:9968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9968) · [Адаптер LMX: image.lm2:18699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-18699) · [gl.xml:8188](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L8188)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7573478e9b14eee9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawArrays`](../../docs/core_catalog/bindings/image.lm2#L20376)

  **Форма вызова [`glDrawArrays`](../../docs/core_catalog/bindings/image.lm2#L20376):**

  ```lm2
  image\gpu\sdl\glDrawArrays(input_mode input_first input_count)
  ```

  Источник: [SDL_opengl.h:1184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1184) · [Адаптер LMX: image.lm2:20365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20365) · [glDrawArrays.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawArrays.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_59286f5ba0257334).

  **По теме:** [DevDocs: glDrawArrays](https://devdocs.io/opengl~4/gldrawarrays.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawArraysEXT`](../../docs/core_catalog/bindings/image.lm2#L20354)

  **Форма вызова [`glDrawArraysEXT`](../../docs/core_catalog/bindings/image.lm2#L20354):**

  ```lm2
  image\gpu\sdl\glDrawArraysEXT(input_mode input_first input_count)
  ```

  Источник: [SDL_opengl_glext.h:9078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9078) · [Адаптер LMX: image.lm2:20343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20343) · [glDrawArrays.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawArrays.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2909af86ef4da471).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawArraysInstanced`](../../docs/core_catalog/bindings/image.lm2#L20393)

  **Форма вызова [`glDrawArraysInstanced`](../../docs/core_catalog/bindings/image.lm2#L20393):**

  ```lm2
  image\gpu\sdl\glDrawArraysInstanced(input_mode input_first input_count input_instancecount)
  ```

  Источник: [SDL_opengl_glext.h:1665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1665) · [Адаптер LMX: image.lm2:20381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20381) · [glDrawArraysInstanced.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawArraysInstanced.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_683f447b8e6815c8).

  **По теме:** [DevDocs: glDrawArraysInstanced](https://devdocs.io/opengl~4/gldrawarraysinstanced.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawArraysInstancedANGLE`](../../docs/core_catalog/bindings/image.lm2#L20425)

  **Форма вызова [`glDrawArraysInstancedANGLE`](../../docs/core_catalog/bindings/image.lm2#L20425):**

  ```lm2
  image\gpu\sdl\glDrawArraysInstancedANGLE(input_mode input_first input_count input_primcount)
  ```

  Источник: [SDL_opengles2_gl2ext.h:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-895) · [Адаптер LMX: image.lm2:20413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20413) · [glDrawArraysInstanced.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawArraysInstanced.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5ae501736908c655).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawArraysInstancedARB`](../../docs/core_catalog/bindings/image.lm2#L20409)

  **Форма вызова [`glDrawArraysInstancedARB`](../../docs/core_catalog/bindings/image.lm2#L20409):**

  ```lm2
  image\gpu\sdl\glDrawArraysInstancedARB(input_mode input_first input_count input_primcount)
  ```

  Источник: [SDL_opengl_glext.h:3452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3452) · [Адаптер LMX: image.lm2:20397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20397) · [glDrawArraysInstanced.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawArraysInstanced.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_56b89758f7a37230).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawArraysInstancedBaseInstance`](../../docs/core_catalog/bindings/image.lm2#L20484)

  **Форма вызова [`glDrawArraysInstancedBaseInstance`](../../docs/core_catalog/bindings/image.lm2#L20484):**

  ```lm2
  image\gpu\sdl\glDrawArraysInstancedBaseInstance(input_mode input_first input_count input_instancecount input_baseinstance)
  ```

  Источник: [SDL_opengl_glext.h:2448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2448) · [Адаптер LMX: image.lm2:20470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20470) · [glDrawArraysInstancedBaseInstance.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawArraysInstancedBaseInstance.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_88ac860215b69535).

  **По теме:** [DevDocs: glDrawArraysInstancedBaseInstance](https://devdocs.io/opengl~4/gldrawarraysinstancedbaseinstance.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawArraysInstancedBaseInstanceEXT`](../../docs/core_catalog/bindings/image.lm2#L20502)

  **Форма вызова [`glDrawArraysInstancedBaseInstanceEXT`](../../docs/core_catalog/bindings/image.lm2#L20502):**

  ```lm2
  image\gpu\sdl\glDrawArraysInstancedBaseInstanceEXT(input_mode input_first input_count input_instancecount input_baseinstance)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1114) · [Адаптер LMX: image.lm2:20488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20488) · [glDrawArraysInstancedBaseInstance.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawArraysInstancedBaseInstance.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d8ed13d1d824688c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawArraysInstancedEXT`](../../docs/core_catalog/bindings/image.lm2#L20465)

  **Форма вызова [`glDrawArraysInstancedEXT`](../../docs/core_catalog/bindings/image.lm2#L20465):**

  ```lm2
  image\gpu\sdl\glDrawArraysInstancedEXT(input_mode input_start input_count input_primcount)
  ```

  Источник: [SDL_opengl_glext.h:7626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7626) · [Адаптер LMX: image.lm2:20453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20453) · [glDrawArraysInstanced.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawArraysInstanced.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6e6c223ee4837229).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawArraysInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L20435)

  **Форма вызова [`glDrawArraysInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L20435):**

  ```lm2
  image\gpu\sdl\glDrawArraysInstancedNV(input_mode input_first input_count input_primcount)
  ```

  Источник: [SDL_opengles2_gl2ext.h:2803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-2803) · [Адаптер LMX: image.lm2:20413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20413) · [glDrawArraysInstanced.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawArraysInstanced.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e6e9e43e345c370f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawCommandsAddressNV`](../../docs/core_catalog/bindings/image.lm2#L26496)

  **Форма вызова [`glDrawCommandsAddressNV`](../../docs/core_catalog/bindings/image.lm2#L26496):**

  ```lm2
  image\gpu\sdl\glDrawCommandsAddressNV(input_primitiveMode input_indirects input_sizes input_count)
  ```

  Источник: [SDL_opengl_glext.h:10043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10043) · [Адаптер LMX: image.lm2:26484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26484) · [gl.xml:11301](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11301)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5c0577a8a38b4c5c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawCommandsNV`](../../docs/core_catalog/bindings/image.lm2#L24814)

  **Форма вызова [`glDrawCommandsNV`](../../docs/core_catalog/bindings/image.lm2#L24814):**

  ```lm2
  image\gpu\sdl\glDrawCommandsNV(input_primitiveMode input_buffer input_indirects input_sizes input_count)
  ```

  Источник: [SDL_opengl_glext.h:10042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10042) · [Адаптер LMX: image.lm2:24800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24800) · [gl.xml:11308](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11308)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_88756a650581d509).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawCommandsStatesAddressNV`](../../docs/core_catalog/bindings/image.lm2#L46246)

  **Форма вызова [`glDrawCommandsStatesAddressNV`](../../docs/core_catalog/bindings/image.lm2#L46246):**

  ```lm2
  image\gpu\sdl\glDrawCommandsStatesAddressNV(input_indirects input_sizes input_states input_fbos input_count)
  ```

  Источник: [SDL_opengl_glext.h:10045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10045) · [Адаптер LMX: image.lm2:46233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46233) · [gl.xml:11316](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11316)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0640e5b34fe01cdb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawCommandsStatesNV`](../../docs/core_catalog/bindings/image.lm2#L43137)

  **Форма вызова [`glDrawCommandsStatesNV`](../../docs/core_catalog/bindings/image.lm2#L43137):**

  ```lm2
  image\gpu\sdl\glDrawCommandsStatesNV(input_buffer input_indirects input_sizes input_states input_fbos input_count)
  ```

  Источник: [SDL_opengl_glext.h:10044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10044) · [Адаптер LMX: image.lm2:43122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43122) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5d4b15066f8696ea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawElementArrayAPPLE`](../../docs/core_catalog/bindings/image.lm2#L20361)

  **Форма вызова [`glDrawElementArrayAPPLE`](../../docs/core_catalog/bindings/image.lm2#L20361):**

  ```lm2
  image\gpu\sdl\glDrawElementArrayAPPLE(input_mode input_first input_count)
  ```

  Источник: [SDL_opengl_glext.h:6135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6135) · [Адаптер LMX: image.lm2:20343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20343) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_edb36c9ba16311c5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawElementArrayATI`](../../docs/core_catalog/bindings/image.lm2#L21172)

  **Форма вызова [`glDrawElementArrayATI`](../../docs/core_catalog/bindings/image.lm2#L21172):**

  ```lm2
  image\gpu\sdl\glDrawElementArrayATI(input_mode input_count)
  ```

  Источник: [SDL_opengl_glext.h:6356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6356) · [Адаптер LMX: image.lm2:21165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21165) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1b715c9453708b15).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawElements`](../../docs/core_catalog/bindings/image.lm2#L21962)

  **Форма вызова [`glDrawElements`](../../docs/core_catalog/bindings/image.lm2#L21962):**

  ```lm2
  image\gpu\sdl\glDrawElements(input_mode input_count input_type input_indices)
  ```

  Источник: [SDL_opengl.h:1186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1186) · [Адаптер LMX: image.lm2:21947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21947) · [glDrawElements.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawElements.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0fdd31632ea2019b).

  **По теме:** [DevDocs: glDrawElements](https://devdocs.io/opengl~4/gldrawelements.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawElementsInstanced`](../../docs/core_catalog/bindings/image.lm2#L21710)

  **Форма вызова [`glDrawElementsInstanced`](../../docs/core_catalog/bindings/image.lm2#L21710):**

  ```lm2
  image\gpu\sdl\glDrawElementsInstanced(input_mode input_count input_type input_indices input_instancecount)
  ```

  Источник: [SDL_opengl_glext.h:1666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1666) · [Адаптер LMX: image.lm2:21693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21693) · [glDrawElementsInstanced.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawElementsInstanced.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9cdde73012f4dc4a).

  **По теме:** [DevDocs: glDrawElementsInstanced](https://devdocs.io/opengl~4/gldrawelementsinstanced.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawElementsInstancedANGLE`](../../docs/core_catalog/bindings/image.lm2#L21765)

  **Форма вызова [`glDrawElementsInstancedANGLE`](../../docs/core_catalog/bindings/image.lm2#L21765):**

  ```lm2
  image\gpu\sdl\glDrawElementsInstancedANGLE(input_mode input_count input_type input_indices input_primcount)
  ```

  Источник: [SDL_opengles2_gl2ext.h:896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-896) · [Адаптер LMX: image.lm2:21748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21748) · [glDrawElementsInstanced.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawElementsInstanced.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4e69231e4acbbbd5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawElementsInstancedARB`](../../docs/core_catalog/bindings/image.lm2#L21731)

  **Форма вызова [`glDrawElementsInstancedARB`](../../docs/core_catalog/bindings/image.lm2#L21731):**

  ```lm2
  image\gpu\sdl\glDrawElementsInstancedARB(input_mode input_count input_type input_indices input_primcount)
  ```

  Источник: [SDL_opengl_glext.h:3453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3453) · [Адаптер LMX: image.lm2:21714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21714) · [glDrawElementsInstanced.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawElementsInstanced.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f62f49ef8018873a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawElementsInstancedBaseInstance`](../../docs/core_catalog/bindings/image.lm2#L21894)

  **Форма вызова [`glDrawElementsInstancedBaseInstance`](../../docs/core_catalog/bindings/image.lm2#L21894):**

  ```lm2
  image\gpu\sdl\glDrawElementsInstancedBaseInstance(input_mode input_count input_type input_indices input_instancecount input_baseinstance)
  ```

  Источник: [SDL_opengl_glext.h:2449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2449) · [Адаптер LMX: image.lm2:21875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21875) · [glDrawElementsInstancedBaseInstance.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawElementsInstancedBaseInstance.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_208e0bd28215c6f4).

  **По теме:** [DevDocs: glDrawElementsInstancedBaseInstance](https://devdocs.io/opengl~4/gldrawelementsinstancedbaseinstance.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawElementsInstancedBaseInstanceEXT`](../../docs/core_catalog/bindings/image.lm2#L21917)

  **Форма вызова [`glDrawElementsInstancedBaseInstanceEXT`](../../docs/core_catalog/bindings/image.lm2#L21917):**

  ```lm2
  image\gpu\sdl\glDrawElementsInstancedBaseInstanceEXT(input_mode input_count input_type input_indices input_instancecount input_baseinstance)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1115) · [Адаптер LMX: image.lm2:21898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21898) · [glDrawElementsInstancedBaseInstance.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawElementsInstancedBaseInstance.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d62194d4b9dde20a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawElementsInstancedEXT`](../../docs/core_catalog/bindings/image.lm2#L21744)

  **Форма вызова [`glDrawElementsInstancedEXT`](../../docs/core_catalog/bindings/image.lm2#L21744):**

  ```lm2
  image\gpu\sdl\glDrawElementsInstancedEXT(input_mode input_count input_type input_indices input_primcount)
  ```

  Источник: [SDL_opengl_glext.h:7627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7627) · [Адаптер LMX: image.lm2:21714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21714) · [glDrawElementsInstanced.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawElementsInstanced.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d1515e2a0138870e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawElementsInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L21778)

  **Форма вызова [`glDrawElementsInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L21778):**

  ```lm2
  image\gpu\sdl\glDrawElementsInstancedNV(input_mode input_count input_type input_indices input_primcount)
  ```

  Источник: [SDL_opengles2_gl2ext.h:2804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-2804) · [Адаптер LMX: image.lm2:21748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21748) · [glDrawElementsInstanced.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawElementsInstanced.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ba896273987c2549).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawMeshArraysSUN`](../../docs/core_catalog/bindings/image.lm2#L20449)

  **Форма вызова [`glDrawMeshArraysSUN`](../../docs/core_catalog/bindings/image.lm2#L20449):**

  ```lm2
  image\gpu\sdl\glDrawMeshArraysSUN(input_mode input_first input_count input_width)
  ```

  Источник: [SDL_opengl_glext.h:13066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-13066) · [Адаптер LMX: image.lm2:20439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20439) · [gl.xml:11496](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11496)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fa247da8e66e3ea7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawMeshTasksNV`](../../docs/core_catalog/bindings/image.lm2#L8379)

  **Форма вызова [`glDrawMeshTasksNV`](../../docs/core_catalog/bindings/image.lm2#L8379):**

  ```lm2
  image\gpu\sdl\glDrawMeshTasksNV(input_first input_count)
  ```

  Источник: [SDL_opengl_glext.h:10749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10749) · [Адаптер LMX: image.lm2:8373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8373) · [gl.xml:11509](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11509)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_319b6e1aea083334).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawPixels`](../../docs/core_catalog/bindings/image.lm2#L29080)

  **Форма вызова [`glDrawPixels`](../../docs/core_catalog/bindings/image.lm2#L29080):**

  ```lm2
  image\gpu\sdl\glDrawPixels(input_width input_height input_format input_type input_pixels)
  ```

  Источник: [SDL_opengl.h:1259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1259) · [Адаптер LMX: image.lm2:29062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29062) · [glDrawPixels.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glDrawPixels.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_95f5fefb570102de).

  **По теме:** [DevDocs: glDrawPixels](https://devdocs.io/opengl~2.1/gldrawpixels.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawRangeElementArrayAPPLE`](../../docs/core_catalog/bindings/image.lm2#L23876)

  **Форма вызова [`glDrawRangeElementArrayAPPLE`](../../docs/core_catalog/bindings/image.lm2#L23876):**

  ```lm2
  image\gpu\sdl\glDrawRangeElementArrayAPPLE(input_mode input_start input_end input_first input_count)
  ```

  Источник: [SDL_opengl_glext.h:6136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6136) · [Адаптер LMX: image.lm2:23864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23864) · [gl.xml:11532](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11532)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5491c7ca60a35ebc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawRangeElementArrayATI`](../../docs/core_catalog/bindings/image.lm2#L23972)

  **Форма вызова [`glDrawRangeElementArrayATI`](../../docs/core_catalog/bindings/image.lm2#L23972):**

  ```lm2
  image\gpu\sdl\glDrawRangeElementArrayATI(input_mode input_start input_end input_count)
  ```

  Источник: [SDL_opengl_glext.h:6357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6357) · [Адаптер LMX: image.lm2:23962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23962) · [gl.xml:11540](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11540)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8ad6e0502d831d7e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawRangeElements`](../../docs/core_catalog/bindings/image.lm2#L24071)

  OpenGL 1.2

  **Форма вызова [`glDrawRangeElements`](../../docs/core_catalog/bindings/image.lm2#L24071):**

  ```lm2
  image\gpu\sdl\glDrawRangeElements(input_mode input_start input_end input_count input_type input_indices)
  ```

  Источник: [SDL_opengl.h:2186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2186) · [Адаптер LMX: image.lm2:24052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24052) · [SDL_opengl.h:2234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-2234) · [Адаптер LMX: image.lm2:24052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24052)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_009b928f4be1ca96).

  **По теме:** [DevDocs: glDrawRangeElements](https://devdocs.io/opengl~4/gldrawrangeelements.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDrawRangeElementsEXT`](../../docs/core_catalog/bindings/image.lm2#L23995)

  **Форма вызова [`glDrawRangeElementsEXT`](../../docs/core_catalog/bindings/image.lm2#L23995):**

  ```lm2
  image\gpu\sdl\glDrawRangeElementsEXT(input_mode input_start input_end input_count input_type input_indices)
  ```

  Источник: [SDL_opengl_glext.h:7637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-7637) · [Адаптер LMX: image.lm2:23977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23977) · [glDrawRangeElements.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDrawRangeElements.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1d73f4fd524a5762).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEndList`](../../docs/core_catalog/bindings/image.lm2#L46685)

  **Форма вызова [`glEndList`](../../docs/core_catalog/bindings/image.lm2#L46685):**

  ```lm2
  image\gpu\sdl\glEndList()
  ```

  Источник: [SDL_opengl.h:954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-954) · [Адаптер LMX: image.lm2:46675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46675)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2b446bb25dd0c917).

  **По теме:** [DevDocs: glEndList](https://devdocs.io/opengl~2.1/glendlist.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glEndTilingQCOM`](../../docs/core_catalog/bindings/image.lm2#L3923)

  **Форма вызова [`glEndTilingQCOM`](../../docs/core_catalog/bindings/image.lm2#L3923):**

  ```lm2
  image\gpu\sdl\glEndTilingQCOM(input_preserveMask)
  ```

  Источник: [SDL_opengles2_gl2ext.h:4015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-4015) · [Адаптер LMX: image.lm2:3918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-3918) · [gl.xml:11909](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11909)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4862f162b739d8b7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glListDrawCommandsStatesClientNV`](../../docs/core_catalog/bindings/image.lm2#L42269)

  **Форма вызова [`glListDrawCommandsStatesClientNV`](../../docs/core_catalog/bindings/image.lm2#L42269):**

  ```lm2
  image\gpu\sdl\glListDrawCommandsStatesClientNV(input_list input_segment input_indirects input_sizes input_states input_fbos input_count)
  ```

  Источник: [SDL_opengl_glext.h:10049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10049) · [Адаптер LMX: image.lm2:42253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42253) · [gl.xml:17302](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L17302)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9765c609d9235860).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiDrawArrays`](../../docs/core_catalog/bindings/image.lm2#L26169)

  **Форма вызова [`glMultiDrawArrays`](../../docs/core_catalog/bindings/image.lm2#L26169):**

  ```lm2
  image\gpu\sdl\glMultiDrawArrays(input_mode input_first input_count input_drawcount)
  ```

  Источник: [SDL_opengl_glext.h:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-714) · [Адаптер LMX: image.lm2:26156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26156) · [glMultiDrawArrays.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMultiDrawArrays.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a41d9c7988207cbd).

  **По теме:** [DevDocs: glMultiDrawArrays](https://devdocs.io/opengl~4/glmultidrawarrays.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiDrawArraysEXT`](../../docs/core_catalog/bindings/image.lm2#L26186)

  **Форма вызова [`glMultiDrawArraysEXT`](../../docs/core_catalog/bindings/image.lm2#L26186):**

  ```lm2
  image\gpu\sdl\glMultiDrawArraysEXT(input_mode input_first input_count input_primcount)
  ```

  Источник: [SDL_opengl_glext.h:8133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8133) · [Адаптер LMX: image.lm2:26173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26173) · [glMultiDrawArrays.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMultiDrawArrays.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_45bbfe82752b0646).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiDrawElementArrayAPPLE`](../../docs/core_catalog/bindings/image.lm2#L26194)

  **Форма вызова [`glMultiDrawElementArrayAPPLE`](../../docs/core_catalog/bindings/image.lm2#L26194):**

  ```lm2
  image\gpu\sdl\glMultiDrawElementArrayAPPLE(input_mode input_first input_count input_primcount)
  ```

  Источник: [SDL_opengl_glext.h:6137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6137) · [Адаптер LMX: image.lm2:26173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26173) · [gl.xml:18134](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L18134)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ceb4c45fa517bdb4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiDrawElements`](../../docs/core_catalog/bindings/image.lm2#L26329)

  **Форма вызова [`glMultiDrawElements`](../../docs/core_catalog/bindings/image.lm2#L26329):**

  ```lm2
  image\gpu\sdl\glMultiDrawElements(input_mode input_count input_type input_indices input_drawcount)
  ```

  Источник: [SDL_opengl_glext.h:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-715) · [Адаптер LMX: image.lm2:26312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26312) · [glMultiDrawElements.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMultiDrawElements.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9a4e5eedb2ec478f).

  **По теме:** [DevDocs: glMultiDrawElements](https://devdocs.io/opengl~4/glmultidrawelements.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiDrawElementsEXT`](../../docs/core_catalog/bindings/image.lm2#L26350)

  **Форма вызова [`glMultiDrawElementsEXT`](../../docs/core_catalog/bindings/image.lm2#L26350):**

  ```lm2
  image\gpu\sdl\glMultiDrawElementsEXT(input_mode input_count input_type input_indices input_primcount)
  ```

  Источник: [SDL_opengl_glext.h:8134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8134) · [Адаптер LMX: image.lm2:26333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-26333) · [glMultiDrawElements.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMultiDrawElements.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8565a185ef6fc258).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiDrawRangeElementArrayAPPLE`](../../docs/core_catalog/bindings/image.lm2#L24342)

  **Форма вызова [`glMultiDrawRangeElementArrayAPPLE`](../../docs/core_catalog/bindings/image.lm2#L24342):**

  ```lm2
  image\gpu\sdl\glMultiDrawRangeElementArrayAPPLE(input_mode input_start input_end input_first input_count input_primcount)
  ```

  Источник: [SDL_opengl_glext.h:6138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6138) · [Адаптер LMX: image.lm2:24328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24328) · [gl.xml:18267](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L18267)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4cc0158027edc4b7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiModeDrawArraysIBM`](../../docs/core_catalog/bindings/image.lm2#L46176)

  **Форма вызова [`glMultiModeDrawArraysIBM`](../../docs/core_catalog/bindings/image.lm2#L46176):**

  ```lm2
  image\gpu\sdl\glMultiModeDrawArraysIBM(input_mode input_first input_count input_primcount input_modestride)
  ```

  Источник: [SDL_opengl_glext.h:9468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9468) · [Адаптер LMX: image.lm2:46163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46163) · [gl.xml:18276](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L18276)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_12d1d83aa3c9d67c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glMultiModeDrawElementsIBM`](../../docs/core_catalog/bindings/image.lm2#L46196)

  **Форма вызова [`glMultiModeDrawElementsIBM`](../../docs/core_catalog/bindings/image.lm2#L46196):**

  ```lm2
  image\gpu\sdl\glMultiModeDrawElementsIBM(input_mode input_count input_type input_indices input_primcount input_modestride)
  ```

  Источник: [SDL_opengl_glext.h:9469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9469) · [Адаптер LMX: image.lm2:46181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46181) · [gl.xml:18284](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L18284)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_614759353eccd1ec).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPointSize`](../../docs/core_catalog/bindings/image.lm2#L6441)

  **Форма вызова [`glPointSize`](../../docs/core_catalog/bindings/image.lm2#L6441):**

  ```lm2
  image\gpu\sdl\glPointSize(input_size)
  ```

  Источник: [SDL_opengl.h:807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-807) · [Адаптер LMX: image.lm2:6436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6436) · [glPointSize.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glPointSize.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a6a42775013c7db1).

  **По теме:** [DevDocs: glPointSize](https://devdocs.io/opengl~4/glpointsize.xhtml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPointSizexOES`](../../docs/core_catalog/bindings/image.lm2#L5830)

  **Форма вызова [`glPointSizexOES`](../../docs/core_catalog/bindings/image.lm2#L5830):**

  ```lm2
  image\gpu\sdl\glPointSizexOES(input_size)
  ```

  Источник: [SDL_opengl_glext.h:5551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5551) · [Адаптер LMX: image.lm2:5825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5825) · [gl.xml:20457](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20457)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9b679549703364d4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRenderGpuMaskNV`](../../docs/core_catalog/bindings/image.lm2#L3888)

  **Форма вызова [`glRenderGpuMaskNV`](../../docs/core_catalog/bindings/image.lm2#L3888):**

  ```lm2
  image\gpu\sdl\glRenderGpuMaskNV(input_mask)
  ```

  Источник: [SDL_opengl_glext.h:10447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10447) · [Адаптер LMX: image.lm2:3863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-3863) · [gl.xml:22505](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22505)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9511d0edd8ff9a0c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\scb_draw`](../../docs/core_catalog/bindings/image.lm2#L56089)

  команда рисования record

  **Форма вызова [`scb_draw`](../../docs/core_catalog/bindings/image.lm2#L56089):**

  ```lm2
  image\gpu\sokol\scb_draw(input_cb input_base_element input_num_elements input_num_instances)
  ```

  **Реализация в заголовке:** [sokol_cmdbuf.h:1395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1395) · [Адаптер LMX: image.lm2:56080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56080)

  Источник: [sokol_cmdbuf.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-431) · [Адаптер LMX: image.lm2:56080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56080) · [sokol_cmdbuf.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-432) · [Адаптер LMX: image.lm2:56080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56080)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_f90d8b9bff619402).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\scb_draw_ex`](../../docs/core_catalog/bindings/image.lm2#L56118)

  записать команду draw-ex

  **Форма вызова [`scb_draw_ex`](../../docs/core_catalog/bindings/image.lm2#L56118):**

  ```lm2
  image\gpu\sokol\scb_draw_ex(input_cb input_base_element input_num_elements input_num_instances input_base_vertex input_base_instance)
  ```

  **Реализация в заголовке:** [sokol_cmdbuf.h:1405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1405) · [Адаптер LMX: image.lm2:56107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56107)

  Источник: [sokol_cmdbuf.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-433) · [Адаптер LMX: image.lm2:56107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56107) · [sokol_cmdbuf.h:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-434) · [Адаптер LMX: image.lm2:56107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56107)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_a199630b026537eb).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\glEnd`](../../docs/core_catalog/bindings/image.lm2#L46680)

  **Форма вызова [`glEnd`](../../docs/core_catalog/bindings/image.lm2#L46680):**

  ```lm2
  image\gpu\sdl\glEnd()
  ```

  Источник: [SDL_opengl.h:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-970) · [Адаптер LMX: image.lm2:46675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46675)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6820990c5491039b).

  **По теме:** [DevDocs: glEnd](https://devdocs.io/opengl~2.1/glbegin.xml#glEnd) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-drawing-state"></a>
### Параметры команды

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `ustride`, `vstride`, `packed` | У GetMapControlPointsNV — шаги выходных контрольных точек в байтах и выбор плотного размещения через packed. |
| `cb`, `listener` | Командный буфер и обработчик уведомления о завершении commit. |
| `x`, `y`, `x1`, `x2`, `y1`, `y2`, `width`, `height`, `origin_top_left` | Координаты/размеры прямоугольника и положение начала координат. |
| `path`, `firstPathName`, `paths`, `pathBase`, `pathNameType`, `pathListMode`, `numPaths` | Путь или список путей, формат их имён, базовое смещение и число путей. |
| `commands`, `coords`, `points`, `type` | Команды пути и координаты, представление компонентов или упакованное значение. |
| `numSegments`, `startSegment`, `segments`, `dashArray`, `n`, `range`, `list`, `lists`, `base` | Диапазон сегментов пути, массив штрихов либо список display-list и его длина/база. |
| `metricQueryMask`, `metrics`, `stride`, `returnedSpacing`, `advanceScale`, `kerningScale`, `transformType` | Маска метрик глифов, выходные метрики с байтовым шагом и интервалы размещения; коэффициенты задают advance и kerning. |
| `target`, `pname`, `param`, `params`, `value`, `mask`, `index`, `color`, `mode`, `factor`, `units`, `v1`, `v2` | Выбранное свойство команды/пути и его значение; маски/цвет задают рисование, u/v-параметры — сетку evaluator. |

- [`image\gpu\glCallCommandListNV`](../../docs/core_catalog/bindings/image.lm2#L8671)

  **Форма вызова [`glCallCommandListNV`](../../docs/core_catalog/bindings/image.lm2#L8671):**

  ```lm2
  image\gpu\sdl\glCallCommandListNV(input_list)
  ```

  Источник: [SDL_opengl_glext.h:10052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10052) · [Адаптер LMX: image.lm2:8666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8666) · [gl.xml:8387](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L8387)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7cd1a92a1f72d563).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCallList`](../../docs/core_catalog/bindings/image.lm2#L8685)

  **Форма вызова [`glCallList`](../../docs/core_catalog/bindings/image.lm2#L8685):**

  ```lm2
  image\gpu\sdl\glCallList(input_list)
  ```

  Источник: [SDL_opengl.h:956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-956) · [Адаптер LMX: image.lm2:8680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8680) · [glCallList.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glCallList.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e0a00d93def57617).

  **По теме:** [DevDocs: glCallList](https://devdocs.io/opengl~2.1/glcalllist.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCallLists`](../../docs/core_catalog/bindings/image.lm2#L29057)

  **Форма вызова [`glCallLists`](../../docs/core_catalog/bindings/image.lm2#L29057):**

  ```lm2
  image\gpu\sdl\glCallLists(input_n input_type input_lists)
  ```

  Источник: [SDL_opengl.h:958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-958) · [Адаптер LMX: image.lm2:29046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29046) · [glCallLists.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glCallLists.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d13ebff04b0c870e).

  **По теме:** [DevDocs: glCallLists](https://devdocs.io/opengl~2.1/glcalllists.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCommandListSegmentsNV`](../../docs/core_catalog/bindings/image.lm2#L8643)

  **Форма вызова [`glCommandListSegmentsNV`](../../docs/core_catalog/bindings/image.lm2#L8643):**

  ```lm2
  image\gpu\sdl\glCommandListSegmentsNV(input_list input_segments)
  ```

  Источник: [SDL_opengl_glext.h:10050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10050) · [Адаптер LMX: image.lm2:8637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8637) · [gl.xml:9381](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9381)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6706165f9d758658).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCompileCommandListNV`](../../docs/core_catalog/bindings/image.lm2#L8676)

  **Форма вызова [`glCompileCommandListNV`](../../docs/core_catalog/bindings/image.lm2#L8676):**

  ```lm2
  image\gpu\sdl\glCompileCommandListNV(input_list)
  ```

  Источник: [SDL_opengl_glext.h:10051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10051) · [Адаптер LMX: image.lm2:8666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8666) · [gl.xml:9386](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L9386)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8717f0a7867dacf0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCreateCommandListsNV`](../../docs/core_catalog/bindings/image.lm2#L29453)

  **Форма вызова [`glCreateCommandListsNV`](../../docs/core_catalog/bindings/image.lm2#L29453):**

  ```lm2
  image\gpu\sdl\glCreateCommandListsNV(input_n input_lists)
  ```

  Источник: [SDL_opengl_glext.h:10046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10046) · [Адаптер LMX: image.lm2:29446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29446) · [gl.xml:10440](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10440)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d48808fcc9c1ff1b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteCommandListsNV`](../../docs/core_catalog/bindings/image.lm2#L29903)

  **Форма вызова [`glDeleteCommandListsNV`](../../docs/core_catalog/bindings/image.lm2#L29903):**

  ```lm2
  image\gpu\sdl\glDeleteCommandListsNV(input_n input_lists)
  ```

  Источник: [SDL_opengl_glext.h:10047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10047) · [Адаптер LMX: image.lm2:29896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29896) · [gl.xml:10726](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10726)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_98e90789cc6597bd).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeleteLists`](../../docs/core_catalog/bindings/image.lm2#L39184)

  **Форма вызова [`glDeleteLists`](../../docs/core_catalog/bindings/image.lm2#L39184):**

  ```lm2
  image\gpu\sdl\glDeleteLists(input_list input_range)
  ```

  Источник: [SDL_opengl.h:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-948) · [Адаптер LMX: image.lm2:39177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39177) · [glDeleteLists.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glDeleteLists.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_03b0a0cff6164f1d).

  **По теме:** [DevDocs: glDeleteLists](https://devdocs.io/opengl~2.1/gldeletelists.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenLists`](../../docs/core_catalog/bindings/image.lm2#L7842)

  **Форма вызова [`glGenLists`](../../docs/core_catalog/bindings/image.lm2#L7842):**

  ```lm2
  image\gpu\sdl\glGenLists(input_range)
  ```

  Источник: [SDL_opengl.h:950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-950) · [Адаптер LMX: image.lm2:7837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7837) · [glGenLists.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glGenLists.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9b7618430520505f).

  **По теме:** [DevDocs: glGenLists](https://devdocs.io/opengl~2.1/glgenlists.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetListParameterfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L34127)

  **Форма вызова [`glGetListParameterfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L34127):**

  ```lm2
  image\gpu\sdl\glGetListParameterfvSGIX(input_list input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12784) · [Адаптер LMX: image.lm2:34118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34118) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_11b3749857569e28).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetListParameterivSGIX`](../../docs/core_catalog/bindings/image.lm2#L34426)

  **Форма вызова [`glGetListParameterivSGIX`](../../docs/core_catalog/bindings/image.lm2#L34426):**

  ```lm2
  image\gpu\sdl\glGetListParameterivSGIX(input_list input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12785) · [Адаптер LMX: image.lm2:34417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34417) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a5eaca6f8dbf5646).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetMapControlPointsNV`](../../docs/core_catalog/bindings/image.lm2#L23213)

  **Форма вызова [`glGetMapControlPointsNV`](../../docs/core_catalog/bindings/image.lm2#L23213):**

  ```lm2
  image\gpu\sdl\glGetMapControlPointsNV(input_target input_index input_type input_ustride input_vstride input_packed input_points)
  ```

  Источник: [SDL_opengl_glext.h:10228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10228) · [Адаптер LMX: image.lm2:23196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23196) · [gl.xml:14090](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14090)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8cd759fafef03681).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetPathColorGenfvNV`](../../docs/core_catalog/bindings/image.lm2#L16519)

  **Форма вызова [`glGetPathColorGenfvNV`](../../docs/core_catalog/bindings/image.lm2#L16519):**

  ```lm2
  image\gpu\sdl\glGetPathColorGenfvNV(input_color input_pname input_value)
  ```

  Источник: [SDL_opengl_glext.h:11107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11107) · [Адаптер LMX: image.lm2:16511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16511) · [gl.xml:14575](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14575)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d67e4951bfdf2330).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetPathColorGenivNV`](../../docs/core_catalog/bindings/image.lm2#L16815)

  **Форма вызова [`glGetPathColorGenivNV`](../../docs/core_catalog/bindings/image.lm2#L16815):**

  ```lm2
  image\gpu\sdl\glGetPathColorGenivNV(input_color input_pname input_value)
  ```

  Источник: [SDL_opengl_glext.h:11106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11106) · [Адаптер LMX: image.lm2:16807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16807) · [gl.xml:14581](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14581)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2302aa31e21c54e6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetPathCommandsNV`](../../docs/core_catalog/bindings/image.lm2#L42435)

  **Форма вызова [`glGetPathCommandsNV`](../../docs/core_catalog/bindings/image.lm2#L42435):**

  ```lm2
  image\gpu\sdl\glGetPathCommandsNV(input_path input_commands)
  ```

  Источник: [SDL_opengl_glext.h:11078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11078) · [Адаптер LMX: image.lm2:42428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42428) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_885fa58adbda5f2e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetPathCoordsNV`](../../docs/core_catalog/bindings/image.lm2#L42395)

  **Форма вызова [`glGetPathCoordsNV`](../../docs/core_catalog/bindings/image.lm2#L42395):**

  ```lm2
  image\gpu\sdl\glGetPathCoordsNV(input_path input_coords)
  ```

  Источник: [SDL_opengl_glext.h:11079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11079) · [Адаптер LMX: image.lm2:42388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42388) · [gl.xml:14592](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14592)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ef7914f836be3fce).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetPathDashArrayNV`](../../docs/core_catalog/bindings/image.lm2#L42406)

  **Форма вызова [`glGetPathDashArrayNV`](../../docs/core_catalog/bindings/image.lm2#L42406):**

  ```lm2
  image\gpu\sdl\glGetPathDashArrayNV(input_path input_dashArray)
  ```

  Источник: [SDL_opengl_glext.h:11080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11080) · [Адаптер LMX: image.lm2:42399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-42399) · [gl.xml:14597](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14597)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7172ab2cace5149e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetPathLengthNV`](../../docs/core_catalog/bindings/image.lm2#L39483)

  **Форма вызова [`glGetPathLengthNV`](../../docs/core_catalog/bindings/image.lm2#L39483):**

  ```lm2
  image\gpu\sdl\glGetPathLengthNV(input_path input_startSegment input_numSegments)
  ```

  Источник: [SDL_opengl_glext.h:11086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11086) · [Адаптер LMX: image.lm2:39475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39475) · [gl.xml:14602](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14602)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e07a8045d780ed4d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetPathMetricRangeNV`](../../docs/core_catalog/bindings/image.lm2#L12614)

  **Форма вызова [`glGetPathMetricRangeNV`](../../docs/core_catalog/bindings/image.lm2#L12614):**

  ```lm2
  image\gpu\sdl\glGetPathMetricRangeNV(input_metricQueryMask input_firstPathName input_numPaths input_stride input_metrics)
  ```

  Источник: [SDL_opengl_glext.h:11082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11082) · [Адаптер LMX: image.lm2:12602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12602) · [gl.xml:14608](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14608)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_aa6dc8af4bef0607).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetPathMetricsNV`](../../docs/core_catalog/bindings/image.lm2#L12570)

  **Форма вызова [`glGetPathMetricsNV`](../../docs/core_catalog/bindings/image.lm2#L12570):**

  ```lm2
  image\gpu\sdl\glGetPathMetricsNV(input_metricQueryMask input_numPaths input_pathNameType input_paths input_pathBase input_stride input_metrics)
  ```

  Источник: [SDL_opengl_glext.h:11081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11081) · [Адаптер LMX: image.lm2:12553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-12553) · [gl.xml:14616](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14616)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1fbfc4dc295db64f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetPathParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L34140)

  **Форма вызова [`glGetPathParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L34140):**

  ```lm2
  image\gpu\sdl\glGetPathParameterfvNV(input_path input_pname input_value)
  ```

  Источник: [SDL_opengl_glext.h:11077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11077) · [Адаптер LMX: image.lm2:34131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34131) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3032c23dd446a848).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetPathParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L34452)

  **Форма вызова [`glGetPathParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L34452):**

  ```lm2
  image\gpu\sdl\glGetPathParameterivNV(input_path input_pname input_value)
  ```

  Источник: [SDL_opengl_glext.h:11076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11076) · [Адаптер LMX: image.lm2:34443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34443) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dbff78785901b84d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGetPathSpacingNV`](../../docs/core_catalog/bindings/image.lm2#L21942)

  **Форма вызова [`glGetPathSpacingNV`](../../docs/core_catalog/bindings/image.lm2#L21942):**

  ```lm2
  image\gpu\sdl\glGetPathSpacingNV(input_pathListMode input_numPaths input_pathNameType input_paths input_pathBase input_advanceScale input_kerningScale input_transformType input_returnedSpacing)
  ```

  Источник: [SDL_opengl_glext.h:11083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11083) · [Адаптер LMX: image.lm2:21922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21922) · [gl.xml:14638](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14638)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5dd04fb17e791df3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsCommandListNV`](../../docs/core_catalog/bindings/image.lm2#L8652)

  **Форма вызова [`glIsCommandListNV`](../../docs/core_catalog/bindings/image.lm2#L8652):**

  ```lm2
  image\gpu\sdl\glIsCommandListNV(input_list)
  ```

  Источник: [SDL_opengl_glext.h:10048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10048) · [Адаптер LMX: image.lm2:8647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8647) · [gl.xml:16880](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16880)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5642a942b52ddadf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsList`](../../docs/core_catalog/bindings/image.lm2#L8662)

  Отображать списки

  **Форма вызова [`glIsList`](../../docs/core_catalog/bindings/image.lm2#L8662):**

  ```lm2
  image\gpu\sdl\glIsList(input_list)
  ```

  Источник: [SDL_opengl.h:942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-942) · [Адаптер LMX: image.lm2:8656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8656) · [SDL_opengl.h:946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-946) · [Адаптер LMX: image.lm2:8656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8656)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7a2cbf4a8ba4ba37).

  **По теме:** [DevDocs: glIsList](https://devdocs.io/opengl~2.1/glislist.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsPathNV`](../../docs/core_catalog/bindings/image.lm2#L8799)

  **Форма вызова [`glIsPathNV`](../../docs/core_catalog/bindings/image.lm2#L8799):**

  ```lm2
  image\gpu\sdl\glIsPathNV(input_path)
  ```

  Источник: [SDL_opengl_glext.h:11048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11048) · [Адаптер LMX: image.lm2:8794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8794)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8affa66f7a91493a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsPointInFillPathNV`](../../docs/core_catalog/bindings/image.lm2#L41341)

  **Форма вызова [`glIsPointInFillPathNV`](../../docs/core_catalog/bindings/image.lm2#L41341):**

  ```lm2
  image\gpu\sdl\glIsPointInFillPathNV(input_path input_mask input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:11084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11084) · [Адаптер LMX: image.lm2:41332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41332) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c2156234959e6e70).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glIsPointInStrokePathNV`](../../docs/core_catalog/bindings/image.lm2#L35554)

  **Форма вызова [`glIsPointInStrokePathNV`](../../docs/core_catalog/bindings/image.lm2#L35554):**

  ```lm2
  image\gpu\sdl\glIsPointInStrokePathNV(input_path input_x input_y)
  ```

  Источник: [SDL_opengl_glext.h:11085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11085) · [Адаптер LMX: image.lm2:35546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35546) · [gl.xml:16993](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16993)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_21d4ac4179e1404e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glListBase`](../../docs/core_catalog/bindings/image.lm2#L8194)

  **Форма вызова [`glListBase`](../../docs/core_catalog/bindings/image.lm2#L8194):**

  ```lm2
  image\gpu\sdl\glListBase(input_base)
  ```

  Источник: [SDL_opengl.h:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-961) · [Адаптер LMX: image.lm2:8188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8188) · [glListBase.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glListBase.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5574862756bd1c14).

  **По теме:** [DevDocs: glListBase](https://devdocs.io/opengl~2.1/gllistbase.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glListParameterfSGIX`](../../docs/core_catalog/bindings/image.lm2#L31900)

  **Форма вызова [`glListParameterfSGIX`](../../docs/core_catalog/bindings/image.lm2#L31900):**

  ```lm2
  image\gpu\sdl\glListParameterfSGIX(input_list input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:12786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12786) · [Адаптер LMX: image.lm2:31891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31891) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_508dddba2c6813a3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glListParameterfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L35112)

  **Форма вызова [`glListParameterfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L35112):**

  ```lm2
  image\gpu\sdl\glListParameterfvSGIX(input_list input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12787) · [Адаптер LMX: image.lm2:35103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35103) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f0e0f33bbc36b6f8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glListParameteriSGIX`](../../docs/core_catalog/bindings/image.lm2#L31993)

  **Форма вызова [`glListParameteriSGIX`](../../docs/core_catalog/bindings/image.lm2#L31993):**

  ```lm2
  image\gpu\sdl\glListParameteriSGIX(input_list input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:12788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12788) · [Адаптер LMX: image.lm2:31984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31984) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2e69f55f7ee68a66).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glListParameterivSGIX`](../../docs/core_catalog/bindings/image.lm2#L35174)

  **Форма вызова [`glListParameterivSGIX`](../../docs/core_catalog/bindings/image.lm2#L35174):**

  ```lm2
  image\gpu\sdl\glListParameterivSGIX(input_list input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:12789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12789) · [Адаптер LMX: image.lm2:35165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35165) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d10eaf7c812af1bf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glNewList`](../../docs/core_catalog/bindings/image.lm2#L31109)

  **Форма вызова [`glNewList`](../../docs/core_catalog/bindings/image.lm2#L31109):**

  ```lm2
  image\gpu\sdl\glNewList(input_list input_mode)
  ```

  Источник: [SDL_opengl.h:952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-952) · [Адаптер LMX: image.lm2:31102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31102) · [glNewList.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glNewList.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_397eba0a797425c0).

  **По теме:** [DevDocs: glNewList](https://devdocs.io/opengl~2.1/glnewlist.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPathStencilDepthOffsetNV`](../../docs/core_catalog/bindings/image.lm2#L6122)

  **Форма вызова [`glPathStencilDepthOffsetNV`](../../docs/core_catalog/bindings/image.lm2#L6122):**

  ```lm2
  image\gpu\sdl\glPathStencilDepthOffsetNV(input_factor input_units)
  ```

  Источник: [SDL_opengl_glext.h:11066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11066) · [Адаптер LMX: image.lm2:6116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6116) · [gl.xml:20152](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20152)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7d2f896635a20791).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRectd`](../../docs/core_catalog/bindings/image.lm2#L4557)

  **Форма вызова [`glRectd`](../../docs/core_catalog/bindings/image.lm2#L4557):**

  ```lm2
  image\gpu\sdl\glRectd(input_x1 input_y1 input_x2 input_y2)
  ```

  Источник: [SDL_opengl.h:1147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1147) · [Адаптер LMX: image.lm2:4549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4549) · [glRect.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRect.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_22a5591aae4fcc0e).

  **По теме:** [DevDocs: glRectd](https://devdocs.io/opengl~2.1/glrect.xml#glRectd) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRectdv`](../../docs/core_catalog/bindings/image.lm2#L47456)

  **Форма вызова [`glRectdv`](../../docs/core_catalog/bindings/image.lm2#L47456):**

  ```lm2
  image\gpu\sdl\glRectdv(input_v1 input_v2)
  ```

  Источник: [SDL_opengl.h:1153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1153) · [Адаптер LMX: image.lm2:47450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47450) · [glRect.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRect.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b3ec3f2b09da3cc6).

  **По теме:** [DevDocs: glRectdv](https://devdocs.io/opengl~2.1/glrect.xml#glRectdv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRectf`](../../docs/core_catalog/bindings/image.lm2#L6624)

  **Форма вызова [`glRectf`](../../docs/core_catalog/bindings/image.lm2#L6624):**

  ```lm2
  image\gpu\sdl\glRectf(input_x1 input_y1 input_x2 input_y2)
  ```

  Источник: [SDL_opengl.h:1148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1148) · [Адаптер LMX: image.lm2:6616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6616) · [glRect.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRect.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_376a08a2f0d040cc).

  **По теме:** [DevDocs: glRectf](https://devdocs.io/opengl~2.1/glrect.xml#glRectf) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRectfv`](../../docs/core_catalog/bindings/image.lm2#L47909)

  **Форма вызова [`glRectfv`](../../docs/core_catalog/bindings/image.lm2#L47909):**

  ```lm2
  image\gpu\sdl\glRectfv(input_v1 input_v2)
  ```

  Источник: [SDL_opengl.h:1154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1154) · [Адаптер LMX: image.lm2:47903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47903) · [glRect.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRect.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_073f02f87062c824).

  **По теме:** [DevDocs: glRectfv](https://devdocs.io/opengl~2.1/glrect.xml#glRectfv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRecti`](../../docs/core_catalog/bindings/image.lm2#L7348)

  **Форма вызова [`glRecti`](../../docs/core_catalog/bindings/image.lm2#L7348):**

  ```lm2
  image\gpu\sdl\glRecti(input_x1 input_y1 input_x2 input_y2)
  ```

  Источник: [SDL_opengl.h:1149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1149) · [Адаптер LMX: image.lm2:7340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7340) · [glRect.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRect.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6c23b14e1a6ec6b1).

  **По теме:** [DevDocs: glRecti](https://devdocs.io/opengl~2.1/glrect.xml#glRecti) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRectiv`](../../docs/core_catalog/bindings/image.lm2#L48164)

  **Форма вызова [`glRectiv`](../../docs/core_catalog/bindings/image.lm2#L48164):**

  ```lm2
  image\gpu\sdl\glRectiv(input_v1 input_v2)
  ```

  Источник: [SDL_opengl.h:1155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1155) · [Адаптер LMX: image.lm2:48158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48158) · [glRect.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRect.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9b05d5aa99566c1b).

  **По теме:** [DevDocs: glRectiv](https://devdocs.io/opengl~2.1/glrect.xml#glRectiv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRects`](../../docs/core_catalog/bindings/image.lm2#L7684)

  **Форма вызова [`glRects`](../../docs/core_catalog/bindings/image.lm2#L7684):**

  ```lm2
  image\gpu\sdl\glRects(input_x1 input_y1 input_x2 input_y2)
  ```

  Источник: [SDL_opengl.h:1150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1150) · [Адаптер LMX: image.lm2:7676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7676) · [glRect.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRect.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_06960e8a850a500a).

  **По теме:** [DevDocs: glRects](https://devdocs.io/opengl~2.1/glrect.xml#glRects) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRectsv`](../../docs/core_catalog/bindings/image.lm2#L48332)

  **Форма вызова [`glRectsv`](../../docs/core_catalog/bindings/image.lm2#L48332):**

  ```lm2
  image\gpu\sdl\glRectsv(input_v1 input_v2)
  ```

  Источник: [SDL_opengl.h:1156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1156) · [Адаптер LMX: image.lm2:48326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-48326) · [glRect.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glRect.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_683f49bda8124db5).

  **По теме:** [DevDocs: glRectsv](https://devdocs.io/opengl~2.1/glrect.xml#glRectsv) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRectxOES`](../../docs/core_catalog/bindings/image.lm2#L5912)

  **Форма вызова [`glRectxOES`](../../docs/core_catalog/bindings/image.lm2#L5912):**

  ```lm2
  image\gpu\sdl\glRectxOES(input_x1 input_y1 input_x2 input_y2)
  ```

  Источник: [SDL_opengl_glext.h:5610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5610) · [Адаптер LMX: image.lm2:5904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5904) · [gl.xml:22480](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22480)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4d365abc27eca38c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glRectxvOES`](../../docs/core_catalog/bindings/image.lm2#L47737)

  **Форма вызова [`glRectxvOES`](../../docs/core_catalog/bindings/image.lm2#L47737):**

  ```lm2
  image\gpu\sdl\glRectxvOES(input_v1 input_v2)
  ```

  Источник: [SDL_opengl_glext.h:5611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5611) · [Адаптер LMX: image.lm2:47731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-47731) · [gl.xml:22487](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22487)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_08ac5c0b401e8bcf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\scb_apply_scissor_rect`](../../docs/core_catalog/bindings/image.lm2#L56135)

  записать команду apply-scissor-rect (integer вариант)

  **Форма вызова [`scb_apply_scissor_rect`](../../docs/core_catalog/bindings/image.lm2#L56135):**

  ```lm2
  image\gpu\sokol\scb_apply_scissor_rect(input_cb input_x input_y input_width input_height input_origin_top_left)
  ```

  **Реализация в заголовке:** [sokol_cmdbuf.h:1342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1342) · [Адаптер LMX: image.lm2:56123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56123)

  Источник: [sokol_cmdbuf.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-421) · [Адаптер LMX: image.lm2:56123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56123) · [sokol_cmdbuf.h:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-422) · [Адаптер LMX: image.lm2:56123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56123)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_e42221d3c491d903).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\scb_apply_scissor_rectf`](../../docs/core_catalog/bindings/image.lm2#L56064)

  записать команду apply-scissor-rect (вариант float)

  **Форма вызова [`scb_apply_scissor_rectf`](../../docs/core_catalog/bindings/image.lm2#L56064):**

  ```lm2
  image\gpu\sokol\scb_apply_scissor_rectf(input_cb input_x input_y input_width input_height input_origin_top_left)
  ```

  **Реализация в заголовке:** [sokol_cmdbuf.h:1352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1352) · [Адаптер LMX: image.lm2:56052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56052)

  Источник: [sokol_cmdbuf.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-423) · [Адаптер LMX: image.lm2:56052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56052) · [sokol_cmdbuf.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-424) · [Адаптер LMX: image.lm2:56052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56052)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_9bf32404a33fb0b5).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: sokol](https://github.com/floooh/sokol)

- [`image\gpu\sg_add_commit_listener`](../../docs/core_catalog/bindings/image.lm2#L58571)

  **Форма вызова [`sg_add_commit_listener`](../../docs/core_catalog/bindings/image.lm2#L58571):**

  ```lm2
  image\gpu\sokol\sg_add_commit_listener(input_listener)
  ```

  <a id="worked-capi_b1cea3acbd560b9f"></a>
  **Пример на LMX · `sg_add_commit_listener`**

  Сохраним ответ `sg_add_commit_listener` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := image\gpu\sokol\sg_add_commit_listener(listener)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация в заголовке:** [sokol_gfx.h:30119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30119) · [Адаптер LMX: image.lm2:58566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58566)

  Источник: [sokol_gfx.h:6293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6293) · [Адаптер LMX: image.lm2:58566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58566) · [sokol_gfx.h:6293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6293) · [Адаптер LMX: image.lm2:58566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58566)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_b1cea3acbd560b9f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Graphics pipeline (англ.)](https://en.wikipedia.org/wiki/Graphics_pipeline) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: sokol_gfx.h:6293 (sokol: sg_add_commit_listener)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6293) · [Адаптер LMX: image.lm2:58566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-58566)

<a id="family-drawing-paths"></a>
### Векторные пути, заливка и обводка

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `path`, `paths`, `pathA`, `pathB`, `srcPath`, `resultPath`, `firstPathName`, `pathBase`, `pathNameType`, `numPaths` | Идентификаторы входных путей, путь результата и список путей с числом/базой. |
| `commands`, `numCommands`, `coords`, `numCoords`, `coordType`, `pathString`, `length`, `format` | Команды и координаты пути с количеством либо текстовое описание пути с длиной и форматом. |
| `commandStart`, `commandsToDelete`, `coordStart` | Начальные позиции заменяемых команд/координат и число удаляемых команд. |
| `fontTarget`, `fontName`, `fontStyle`, `emScale`, `firstGlyph`, `firstGlyphIndex`, `numGlyphs`, `charcodes`, `type`, `handleMissingGlyphs`, `pathParameterTemplate`, `baseAndCount` | Источник шрифта, начертание и масштаб, коды/индексы глифов и число глифов; шаблон задаёт параметры путей, baseAndCount возвращает созданный диапазон. |
| `fillMode`, `coverMode`, `mask`, `func`, `ref`, `reference` | Правила заливки/покрытия и stencil-проверки: функция, опорное значение и маска битов. |
| `transformType`, `transformValues`, `weight`, `weights`, `coeffs`, `genMode`, `color`, `colorFormat` | Тип/коэффициенты преобразования, веса интерполяции путей и генерация цвета. |
| `dashArray`, `dashCount`, `pname`, `value`, `range` | Массив длин штрихов и промежутков, его длина и выбранное свойство пути. |
| `startSegment`, `numSegments`, `distance`, `x`, `y`, `tangentX`, `tangentY` | Диапазон сегментов и расстояние вдоль пути; выходные координаты точки и касательной. |

- [`image\gpu\glCopyPathNV`](../../docs/core_catalog/bindings/image.lm2#L9109)

  **Форма вызова [`glCopyPathNV`](../../docs/core_catalog/bindings/image.lm2#L9109):**

  ```lm2
  image\gpu\sdl\glCopyPathNV(input_resultPath input_srcPath)
  ```

  Источник: [SDL_opengl_glext.h:11057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11057) · [Адаптер LMX: image.lm2:9103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9103) · [gl.xml:10144](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10144)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_345169ae050b2f58).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCoverFillPathInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L28901)

  **Форма вызова [`glCoverFillPathInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L28901):**

  ```lm2
  image\gpu\sdl\glCoverFillPathInstancedNV(input_numPaths input_pathNameType input_paths input_pathBase input_coverMode input_transformType input_transformValues)
  ```

  Источник: [SDL_opengl_glext.h:11074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11074) · [Адаптер LMX: image.lm2:28885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28885) · [gl.xml:10388](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10388)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5c449cdd77e9e159).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCoverFillPathNV`](../../docs/core_catalog/bindings/image.lm2#L31131)

  **Форма вызова [`glCoverFillPathNV`](../../docs/core_catalog/bindings/image.lm2#L31131):**

  ```lm2
  image\gpu\sdl\glCoverFillPathNV(input_path input_coverMode)
  ```

  Источник: [SDL_opengl_glext.h:11072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11072) · [Адаптер LMX: image.lm2:31124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31124) · [gl.xml:10398](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10398)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fae2769eb42c96f9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCoverStrokePathInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L28912)

  **Форма вызова [`glCoverStrokePathInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L28912):**

  ```lm2
  image\gpu\sdl\glCoverStrokePathInstancedNV(input_numPaths input_pathNameType input_paths input_pathBase input_coverMode input_transformType input_transformValues)
  ```

  Источник: [SDL_opengl_glext.h:11075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11075) · [Адаптер LMX: image.lm2:28885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28885) · [gl.xml:10403](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10403)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_45ad25913a3f94bf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glCoverStrokePathNV`](../../docs/core_catalog/bindings/image.lm2#L31137)

  **Форма вызова [`glCoverStrokePathNV`](../../docs/core_catalog/bindings/image.lm2#L31137):**

  ```lm2
  image\gpu\sdl\glCoverStrokePathNV(input_path input_coverMode)
  ```

  Источник: [SDL_opengl_glext.h:11073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11073) · [Адаптер LMX: image.lm2:31124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31124) · [gl.xml:10413](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10413)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ed61655ddcc67382).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glDeletePathsNV`](../../docs/core_catalog/bindings/image.lm2#L39206)

  **Форма вызова [`glDeletePathsNV`](../../docs/core_catalog/bindings/image.lm2#L39206):**

  ```lm2
  image\gpu\sdl\glDeletePathsNV(input_path input_range)
  ```

  Источник: [SDL_opengl_glext.h:11047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11047) · [Адаптер LMX: image.lm2:39199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39199) · [gl.xml:10795](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10795)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5986aa1b071b984d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glGenPathsNV`](../../docs/core_catalog/bindings/image.lm2#L7833)

  **Форма вызова [`glGenPathsNV`](../../docs/core_catalog/bindings/image.lm2#L7833):**

  ```lm2
  image\gpu\sdl\glGenPathsNV(input_range)
  ```

  Источник: [SDL_opengl_glext.h:11046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11046) · [Адаптер LMX: image.lm2:7823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7823) · [gl.xml:12881](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12881)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ebc07f12a2510fa9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glInterpolatePathsNV`](../../docs/core_catalog/bindings/image.lm2#L41993)

  **Форма вызова [`glInterpolatePathsNV`](../../docs/core_catalog/bindings/image.lm2#L41993):**

  ```lm2
  image\gpu\sdl\glInterpolatePathsNV(input_resultPath input_pathA input_pathB input_weight)
  ```

  Источник: [SDL_opengl_glext.h:11058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11058) · [Адаптер LMX: image.lm2:41984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41984) · [gl.xml:16798](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16798)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4196b1525006826b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPathColorGenNV`](../../docs/core_catalog/bindings/image.lm2#L14151)

  **Форма вызова [`glPathColorGenNV`](../../docs/core_catalog/bindings/image.lm2#L14151):**

  ```lm2
  image\gpu\sdl\glPathColorGenNV(input_color input_genMode input_colorFormat input_coeffs)
  ```

  Источник: [SDL_opengl_glext.h:11103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11103) · [Адаптер LMX: image.lm2:14141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-14141) · [gl.xml:20034](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20034)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e2701896441a2fdf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPathCommandsNV`](../../docs/core_catalog/bindings/image.lm2#L40314)

  **Форма вызова [`glPathCommandsNV`](../../docs/core_catalog/bindings/image.lm2#L40314):**

  ```lm2
  image\gpu\sdl\glPathCommandsNV(input_path input_numCommands input_commands input_numCoords input_coordType input_coords)
  ```

  Источник: [SDL_opengl_glext.h:11049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11049) · [Адаптер LMX: image.lm2:40299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40299) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6991e6b158263154).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPathCoordsNV`](../../docs/core_catalog/bindings/image.lm2#L39470)

  **Форма вызова [`glPathCoordsNV`](../../docs/core_catalog/bindings/image.lm2#L39470):**

  ```lm2
  image\gpu\sdl\glPathCoordsNV(input_path input_numCoords input_coordType input_coords)
  ```

  Источник: [SDL_opengl_glext.h:11050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11050) · [Адаптер LMX: image.lm2:39459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39459) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_92e1f64fcf4746e2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPathCoverDepthFuncNV`](../../docs/core_catalog/bindings/image.lm2#L4936)

  **Форма вызова [`glPathCoverDepthFuncNV`](../../docs/core_catalog/bindings/image.lm2#L4936):**

  ```lm2
  image\gpu\sdl\glPathCoverDepthFuncNV(input_func)
  ```

  <a id="worked-capi_1bb250291dccaae7"></a>
  **Пример на LMX · `glPathCoverDepthFuncNV`**

  Посчитаем вызовы `glPathCoverDepthFuncNV` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\gpu\sdl\glPathCoverDepthFuncNV(func)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl_glext.h:11071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11071) · [Адаптер LMX: image.lm2:4931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4931) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1bb250291dccaae7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPathDashArrayNV`](../../docs/core_catalog/bindings/image.lm2#L40112)

  **Форма вызова [`glPathDashArrayNV`](../../docs/core_catalog/bindings/image.lm2#L40112):**

  ```lm2
  image\gpu\sdl\glPathDashArrayNV(input_path input_dashCount input_dashArray)
  ```

  Источник: [SDL_opengl_glext.h:11064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11064) · [Адаптер LMX: image.lm2:40103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40103) · [gl.xml:20061](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20061)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_01a23f6cbe31712d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPathFogGenNV`](../../docs/core_catalog/bindings/image.lm2#L4955)

  **Форма вызова [`glPathFogGenNV`](../../docs/core_catalog/bindings/image.lm2#L4955):**

  ```lm2
  image\gpu\sdl\glPathFogGenNV(input_genMode)
  ```

  Источник: [SDL_opengl_glext.h:11105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11105) · [Адаптер LMX: image.lm2:4950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-4950) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8ce28dbf3717af26).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPathGlyphIndexArrayNV`](../../docs/core_catalog/bindings/image.lm2#L33862)

  **Форма вызова [`glPathGlyphIndexArrayNV`](../../docs/core_catalog/bindings/image.lm2#L33862):**

  ```lm2
  image\gpu\sdl\glPathGlyphIndexArrayNV(input_firstPathName input_fontTarget input_fontName input_fontStyle input_firstGlyphIndex input_numGlyphs input_pathParameterTemplate input_emScale)
  ```

  Источник: [SDL_opengl_glext.h:11099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11099) · [Адаптер LMX: image.lm2:33843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33843) · [gl.xml:20071](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20071)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a0cf0124a3551ee0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPathGlyphIndexRangeNV`](../../docs/core_catalog/bindings/image.lm2#L24939)

  **Форма вызова [`glPathGlyphIndexRangeNV`](../../docs/core_catalog/bindings/image.lm2#L24939):**

  ```lm2
  image\gpu\sdl\glPathGlyphIndexRangeNV(input_fontTarget input_fontName input_fontStyle input_pathParameterTemplate input_emScale input_baseAndCount)
  ```

  Источник: [SDL_opengl_glext.h:11098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11098) · [Адаптер LMX: image.lm2:24924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-24924) · [gl.xml:20082](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20082)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6bd9edbbfdf8868a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPathGlyphRangeNV`](../../docs/core_catalog/bindings/image.lm2#L33838)

  **Форма вызова [`glPathGlyphRangeNV`](../../docs/core_catalog/bindings/image.lm2#L33838):**

  ```lm2
  image\gpu\sdl\glPathGlyphRangeNV(input_firstPathName input_fontTarget input_fontName input_fontStyle input_firstGlyph input_numGlyphs input_handleMissingGlyphs input_pathParameterTemplate input_emScale)
  ```

  Источник: [SDL_opengl_glext.h:11055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11055) · [Адаптер LMX: image.lm2:33817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33817) · [gl.xml:20091](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20091)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_73b2cdf42b853ed7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPathGlyphsNV`](../../docs/core_catalog/bindings/image.lm2#L33812)

  **Форма вызова [`glPathGlyphsNV`](../../docs/core_catalog/bindings/image.lm2#L33812):**

  ```lm2
  image\gpu\sdl\glPathGlyphsNV(input_firstPathName input_fontTarget input_fontName input_fontStyle input_numGlyphs input_type input_charcodes input_handleMissingGlyphs input_pathParameterTemplate input_emScale)
  ```

  Источник: [SDL_opengl_glext.h:11054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11054) · [Адаптер LMX: image.lm2:33789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33789) · [gl.xml:20103](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20103)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c27c3458c8f43034).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPathParameterfNV`](../../docs/core_catalog/bindings/image.lm2#L31913)

  **Форма вызова [`glPathParameterfNV`](../../docs/core_catalog/bindings/image.lm2#L31913):**

  ```lm2
  image\gpu\sdl\glPathParameterfNV(input_path input_pname input_value)
  ```

  Источник: [SDL_opengl_glext.h:11063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11063) · [Адаптер LMX: image.lm2:31904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31904) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a210df12e358ba31).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPathParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L35125)

  **Форма вызова [`glPathParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L35125):**

  ```lm2
  image\gpu\sdl\glPathParameterfvNV(input_path input_pname input_value)
  ```

  Источник: [SDL_opengl_glext.h:11062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11062) · [Адаптер LMX: image.lm2:35116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35116) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7ed34aa2110ac34f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPathParameteriNV`](../../docs/core_catalog/bindings/image.lm2#L32006)

  **Форма вызова [`glPathParameteriNV`](../../docs/core_catalog/bindings/image.lm2#L32006):**

  ```lm2
  image\gpu\sdl\glPathParameteriNV(input_path input_pname input_value)
  ```

  Источник: [SDL_opengl_glext.h:11061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11061) · [Адаптер LMX: image.lm2:31997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-31997) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c87da902134f3abc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPathParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L35200)

  **Форма вызова [`glPathParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L35200):**

  ```lm2
  image\gpu\sdl\glPathParameterivNV(input_path input_pname input_value)
  ```

  Источник: [SDL_opengl_glext.h:11060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11060) · [Адаптер LMX: image.lm2:35191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-35191) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8088381a519f93d9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPathStencilFuncNV`](../../docs/core_catalog/bindings/image.lm2#L20553)

  **Форма вызова [`glPathStencilFuncNV`](../../docs/core_catalog/bindings/image.lm2#L20553):**

  ```lm2
  image\gpu\sdl\glPathStencilFuncNV(input_func input_ref input_mask)
  ```

  Источник: [SDL_opengl_glext.h:11065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11065) · [Адаптер LMX: image.lm2:20544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20544) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_941fd9d5e535536c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPathStringNV`](../../docs/core_catalog/bindings/image.lm2#L33037)

  **Форма вызова [`glPathStringNV`](../../docs/core_catalog/bindings/image.lm2#L33037):**

  ```lm2
  image\gpu\sdl\glPathStringNV(input_path input_format input_length input_pathString)
  ```

  Источник: [SDL_opengl_glext.h:11053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11053) · [Адаптер LMX: image.lm2:33026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33026) · [gl.xml:20163](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20163)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0df260315cf4ad30).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPathSubCommandsNV`](../../docs/core_catalog/bindings/image.lm2#L39577)

  **Форма вызова [`glPathSubCommandsNV`](../../docs/core_catalog/bindings/image.lm2#L39577):**

  ```lm2
  image\gpu\sdl\glPathSubCommandsNV(input_path input_commandStart input_commandsToDelete input_numCommands input_commands input_numCoords input_coordType input_coords)
  ```

  Источник: [SDL_opengl_glext.h:11051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11051) · [Адаптер LMX: image.lm2:39560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39560) · [gl.xml:20170](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20170)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dc58e911d513109b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPathSubCoordsNV`](../../docs/core_catalog/bindings/image.lm2#L39535)

  **Форма вызова [`glPathSubCoordsNV`](../../docs/core_catalog/bindings/image.lm2#L39535):**

  ```lm2
  image\gpu\sdl\glPathSubCoordsNV(input_path input_coordStart input_numCoords input_coordType input_coords)
  ```

  Источник: [SDL_opengl_glext.h:11052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11052) · [Адаптер LMX: image.lm2:39523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39523) · [gl.xml:20181](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20181)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0c2f5b42144fc26d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glPointAlongPathNV`](../../docs/core_catalog/bindings/image.lm2#L39555)

  **Форма вызова [`glPointAlongPathNV`](../../docs/core_catalog/bindings/image.lm2#L39555):**

  ```lm2
  image\gpu\sdl\glPointAlongPathNV(input_path input_startSegment input_numSegments input_distance input_x input_y input_tangentX input_tangentY)
  ```

  Источник: [SDL_opengl_glext.h:11087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11087) · [Адаптер LMX: image.lm2:39540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39540) · [gl.xml:20335](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20335)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_647a7abfeea74262).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glStencilFillPathInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L28961)

  **Форма вызова [`glStencilFillPathInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L28961):**

  ```lm2
  image\gpu\sdl\glStencilFillPathInstancedNV(input_numPaths input_pathNameType input_paths input_pathBase input_fillMode input_mask input_transformType input_transformValues)
  ```

  Источник: [SDL_opengl_glext.h:11069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11069) · [Адаптер LMX: image.lm2:28942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28942) · [gl.xml:23610](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23610)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6b558294f6774d6a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glStencilFillPathNV`](../../docs/core_catalog/bindings/image.lm2#L33115)

  **Форма вызова [`glStencilFillPathNV`](../../docs/core_catalog/bindings/image.lm2#L33115):**

  ```lm2
  image\gpu\sdl\glStencilFillPathNV(input_path input_fillMode input_mask)
  ```

  Источник: [SDL_opengl_glext.h:11067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11067) · [Адаптер LMX: image.lm2:33106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33106) · [gl.xml:23621](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23621)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c6cc0b1781acefae).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glStencilStrokePathInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L29010)

  **Форма вызова [`glStencilStrokePathInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L29010):**

  ```lm2
  image\gpu\sdl\glStencilStrokePathInstancedNV(input_numPaths input_pathNameType input_paths input_pathBase input_reference input_mask input_transformType input_transformValues)
  ```

  Источник: [SDL_opengl_glext.h:11070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11070) · [Адаптер LMX: image.lm2:28991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28991) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e475588808697aac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glStencilStrokePathNV`](../../docs/core_catalog/bindings/image.lm2#L38479)

  **Форма вызова [`glStencilStrokePathNV`](../../docs/core_catalog/bindings/image.lm2#L38479):**

  ```lm2
  image\gpu\sdl\glStencilStrokePathNV(input_path input_reference input_mask)
  ```

  Источник: [SDL_opengl_glext.h:11068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11068) · [Адаптер LMX: image.lm2:38470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38470) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_740ef99d972fba09).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glStencilThenCoverFillPathInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L28937)

  **Форма вызова [`glStencilThenCoverFillPathInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L28937):**

  ```lm2
  image\gpu\sdl\glStencilThenCoverFillPathInstancedNV(input_numPaths input_pathNameType input_paths input_pathBase input_fillMode input_mask input_coverMode input_transformType input_transformValues)
  ```

  Источник: [SDL_opengl_glext.h:11096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11096) · [Адаптер LMX: image.lm2:28917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28917) · [gl.xml:23702](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23702)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_60539c511cfc245f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glStencilThenCoverFillPathNV`](../../docs/core_catalog/bindings/image.lm2#L33176)

  **Форма вызова [`glStencilThenCoverFillPathNV`](../../docs/core_catalog/bindings/image.lm2#L33176):**

  ```lm2
  image\gpu\sdl\glStencilThenCoverFillPathNV(input_path input_fillMode input_mask input_coverMode)
  ```

  Источник: [SDL_opengl_glext.h:11094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11094) · [Адаптер LMX: image.lm2:33165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33165) · [gl.xml:23714](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23714)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e41330c2d1335075).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glStencilThenCoverStrokePathInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L28986)

  **Форма вызова [`glStencilThenCoverStrokePathInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L28986):**

  ```lm2
  image\gpu\sdl\glStencilThenCoverStrokePathInstancedNV(input_numPaths input_pathNameType input_paths input_pathBase input_reference input_mask input_coverMode input_transformType input_transformValues)
  ```

  Источник: [SDL_opengl_glext.h:11097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11097) · [Адаптер LMX: image.lm2:28966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28966) · [gl.xml:23721](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23721)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0f1303afb2577e38).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glStencilThenCoverStrokePathNV`](../../docs/core_catalog/bindings/image.lm2#L38698)

  **Форма вызова [`glStencilThenCoverStrokePathNV`](../../docs/core_catalog/bindings/image.lm2#L38698):**

  ```lm2
  image\gpu\sdl\glStencilThenCoverStrokePathNV(input_path input_reference input_mask input_coverMode)
  ```

  Источник: [SDL_opengl_glext.h:11095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11095) · [Адаптер LMX: image.lm2:38687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-38687) · [gl.xml:23733](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23733)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ec229f0259fcc95a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glTransformPathNV`](../../docs/core_catalog/bindings/image.lm2#L41270)

  **Форма вызова [`glTransformPathNV`](../../docs/core_catalog/bindings/image.lm2#L41270):**

  ```lm2
  image\gpu\sdl\glTransformPathNV(input_resultPath input_srcPath input_transformType input_transformValues)
  ```

  Источник: [SDL_opengl_glext.h:11059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11059) · [Адаптер LMX: image.lm2:41260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41260) · [gl.xml:25739](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L25739)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b8cb1a41e573031f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glWeightPathsNV`](../../docs/core_catalog/bindings/image.lm2#L40450)

  **Форма вызова [`glWeightPathsNV`](../../docs/core_catalog/bindings/image.lm2#L40450):**

  ```lm2
  image\gpu\sdl\glWeightPathsNV(input_resultPath input_numPaths input_paths input_weights)
  ```

  Источник: [SDL_opengl_glext.h:11056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11056) · [Адаптер LMX: image.lm2:40439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40439) · [gl.xml:29264](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L29264)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e6da1dea0dcf2f08).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-drawing-bitmap"></a>
### Монохромные растры

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `bitmap`, `width`, `height` | Битовая маска изображения и её размеры в пикселях. |
| `xorig`, `yorig`, `xmove`, `ymove` | Положение начала bitmap относительно растровой позиции и сдвиг позиции после рисования. |

- [`image\gpu\glBitmap`](../../docs/core_catalog/bindings/image.lm2#L29120)

  **Форма вызова [`glBitmap`](../../docs/core_catalog/bindings/image.lm2#L29120):**

  ```lm2
  image\gpu\sdl\glBitmap(input_width input_height input_xorig input_yorig input_xmove input_ymove input_bitmap)
  ```

  <a id="worked-capi_1d94a0686aca08bc"></a>
  **Пример на LMX · `glBitmap`**

  Посчитаем вызовы `glBitmap` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\gpu\sdl\glBitmap(width height xorig yorig xmove ymove bitmap)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl.h:1249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-1249) · [Адаптер LMX: image.lm2:29103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29103) · [glBitmap.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glBitmap.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1d94a0686aca08bc).

  **По теме:** [DevDocs: glBitmap](https://devdocs.io/opengl~2.1/glbitmap.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\gpu\glBitmapxOES`](../../docs/core_catalog/bindings/image.lm2#L29098)

  **Форма вызова [`glBitmapxOES`](../../docs/core_catalog/bindings/image.lm2#L29098):**

  ```lm2
  image\gpu\sdl\glBitmapxOES(input_width input_height input_xorig input_yorig input_xmove input_ymove input_bitmap)
  ```

  Источник: [SDL_opengl_glext.h:5561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5561) · [Адаптер LMX: image.lm2:29085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29085) · [gl.xml:7930](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7930)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_584882b7e6881f52).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

<a id="family-drawing-begin"></a>
### Начало записи примитива

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `mode` | Вид примитива, вершины которого будут записаны между Begin и End. |

- [`image\gpu\glBegin`](../../docs/core_catalog/bindings/image.lm2#L5069)

  function рисования

  **Форма вызова [`glBegin`](../../docs/core_catalog/bindings/image.lm2#L5069):**

  ```lm2
  image\gpu\sdl\glBegin(input_mode)
  ```

  <a id="worked-capi_ab59d4d052d2b9bf"></a>
  **Пример на LMX · `glBegin`**

  Вызовем `glBegin` только при изменении настроек.

  ```lm2
  if: settingsChanged
      image\gpu\sdl\glBegin(mode)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  Источник: [SDL_opengl.h:964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-964) · [Адаптер LMX: image.lm2:5061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5061) · [SDL_opengl.h:968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl.h&lang=ru#line-968) · [Адаптер LMX: image.lm2:5061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-5061)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ab59d4d052d2b9bf).

  **По теме:** [DevDocs: glBegin](https://devdocs.io/opengl~2.1/glbegin.xml) · [Википедия: OpenGL](https://ru.wikipedia.org/wiki/OpenGL) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
