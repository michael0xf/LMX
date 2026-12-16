# Запросы состояния и результатов

Запросы состояния и результатов — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `image.gpu`.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L54036) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2585) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-queries"></a>
## Запросы состояния и результатов

Query хранит результат измерения GPU, например число прошедших проверку отсчётов. Начало и конец query ограничивают измеряемую работу, а запрос готовности позволяет получить результат без преждевременного ожидания. Sokol также предоставляет отдельные запросы состояния ресурсов.

Например, query видимости может сначала измерить рисование простого ограничивающего объёма. Результат 0 означает, что ни один отсчёт не прошёл проверку; пару glBeginConditionalRender и glEndConditionalRender используют для условного рисования связанной геометрии.

<a id="family-queries-conditional"></a>
### Условное рисование

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `id` | Query, результат которого разрешает или подавляет последующие команды рисования. |
| `mode` | Режим ожидания результата и его интерпретации. End завершает условный участок без аргументов. |

- [`image.gpu\glBeginConditionalRender`](../../docs/core_catalog/bindings/image.lm2#L30557)

  **Форма вызова [`glBeginConditionalRender`](../../docs/core_catalog/bindings/image.lm2#L30557):**

  ```lm2
  image.gpu\sdl\glBeginConditionalRender(input_id input_mode)
  ```

  Источник: [SDL_opengl_glext.h:1515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1515) · [LMX adapter: image.lm2:30550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30550) · [gl.xml:7437](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7437)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a352f64d285bbe22).

  <a id="reading-method-capi_a352f64d285bbe22"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBeginConditionalRenderNV`](../../docs/core_catalog/bindings/image.lm2#L30563)

  **Форма вызова [`glBeginConditionalRenderNV`](../../docs/core_catalog/bindings/image.lm2#L30563):**

  ```lm2
  image.gpu\sdl\glBeginConditionalRenderNV(input_id input_mode)
  ```

  Источник: [SDL_opengl_glext.h:10075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10075) · [LMX adapter: image.lm2:30550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30550) · [gl.xml:7442](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7442)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_584a734106b0236a).

  <a id="reading-method-capi_584a734106b0236a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBeginConditionalRenderNVX`](../../docs/core_catalog/bindings/image.lm2#L8947)

  **Форма вызова [`glBeginConditionalRenderNVX`](../../docs/core_catalog/bindings/image.lm2#L8947):**

  ```lm2
  image.gpu\sdl\glBeginConditionalRenderNVX(input_id)
  ```

  <a id="worked-capi_de699f34eff81c9e"></a>
  **Пример на LMX · `glBeginConditionalRenderNVX`**

  Вызовем `glBeginConditionalRenderNVX` только при изменении настроек.

  ```lm2
  if: settingsChanged
      image.gpu\sdl\glBeginConditionalRenderNVX(id)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  Источник: [SDL_opengl_glext.h:9789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9789) · [LMX adapter: image.lm2:8942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8942) · [gl.xml:7449](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7449)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_de699f34eff81c9e).

  <a id="reading-method-capi_de699f34eff81c9e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glEndConditionalRender`](../../docs/core_catalog/bindings/image.lm2#L46027)

  **Форма вызова [`glEndConditionalRender`](../../docs/core_catalog/bindings/image.lm2#L46027):**

  ```lm2
  image.gpu\sdl\glEndConditionalRender()
  ```

  Источник: [SDL_opengl_glext.h:1516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1516) · [LMX adapter: image.lm2:45997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45997)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1477ea1b673c83ca).

  <a id="reading-method-capi_1477ea1b673c83ca"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glEndConditionalRenderNV`](../../docs/core_catalog/bindings/image.lm2#L46032)

  **Форма вызова [`glEndConditionalRenderNV`](../../docs/core_catalog/bindings/image.lm2#L46032):**

  ```lm2
  image.gpu\sdl\glEndConditionalRenderNV()
  ```

  Источник: [SDL_opengl_glext.h:10076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10076) · [LMX adapter: image.lm2:45997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45997)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e1425cebcc27d767).

  <a id="reading-method-capi_e1425cebcc27d767"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glEndConditionalRenderNVX`](../../docs/core_catalog/bindings/image.lm2#L46037)

  **Форма вызова [`glEndConditionalRenderNVX`](../../docs/core_catalog/bindings/image.lm2#L46037):**

  ```lm2
  image.gpu\sdl\glEndConditionalRenderNVX()
  ```

  Источник: [SDL_opengl_glext.h:9790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9790) · [LMX adapter: image.lm2:45997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45997)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9015068a910130a9).

  <a id="reading-method-capi_9015068a910130a9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-queries-timestamps"></a>
### Временные метки и границы кадров

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `id`, `target` | Query и вид записываемой временной метки. BeginFrame/EndFrame расширения отмечают кадр без аргументов. |

- [`image.gpu\glFrameTerminatorGREMEDY`](../../docs/core_catalog/bindings/image.lm2#L46092)

  **Форма вызова [`glFrameTerminatorGREMEDY`](../../docs/core_catalog/bindings/image.lm2#L46092):**

  ```lm2
  image.gpu\sdl\glFrameTerminatorGREMEDY()
  ```

  Источник: [SDL_opengl_glext.h:9392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9392) · [LMX adapter: image.lm2:45997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45997)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_12bcdae4a7f90c5d).

  <a id="reading-method-capi_12bcdae4a7f90c5d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glQueryCounter`](../../docs/core_catalog/bindings/image.lm2#L30574)

  **Форма вызова [`glQueryCounter`](../../docs/core_catalog/bindings/image.lm2#L30574):**

  ```lm2
  image.gpu\sdl\glQueryCounter(input_id input_target)
  ```

  <a id="worked-capi_09f62fe48ed27379"></a>
  **Пример на LMX · `glQueryCounter`**

  Посчитаем вызовы `glQueryCounter` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image.gpu\sdl\glQueryCounter(id target)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl_glext.h:1884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1884) · [LMX adapter: image.lm2:30567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30567) · [glQueryCounter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glQueryCounter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_09f62fe48ed27379).

  <a id="reading-method-capi_09f62fe48ed27379"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glQueryCounterEXT`](../../docs/core_catalog/bindings/image.lm2#L30585)

  **Форма вызова [`glQueryCounterEXT`](../../docs/core_catalog/bindings/image.lm2#L30585):**

  ```lm2
  image.gpu\sdl\glQueryCounterEXT(input_id input_target)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1301) · [LMX adapter: image.lm2:30578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30578) · [glQueryCounter.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glQueryCounter.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_304eabcb064aff79).

  <a id="reading-method-capi_304eabcb064aff79"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-queries-performance"></a>
### Счётчики производительности

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `monitor`, `monitors`, `queryId`, `queryHandle`, `group`, `groups`, `counter`, `counters`, `counterList` | Монитор/query, группа счётчиков и выбранные счётчики либо их массивы. |
| `n`, `numGroups`, `numCounters`, `noCounters`, `noInstances`, `counterSize`, `groupsSize`, `maxActiveCounters` | Количество объектов/счётчиков, ёмкости выходных списков и предел одновременно активных счётчиков. |
| `enable`, `flags`, `capsMask` | Включение выбранных счётчиков, флаги чтения и маска поддерживаемых возможностей. |
| `data`, `dataSize`, `size`, `bytesWritten`, `bufSize`, `buffer` | Буфер результатов, его ёмкость в байтах и фактическое число записанных байтов. |
| `counterString`, `groupString`, `queryName`, `queryNameLength`, `length`, `nextQueryId` | Названия счётчика/группы/query и ёмкость/длина строки; nextQueryId возвращает следующий query при перечислении. |
| `pname`, `marker`, `marker_p` | Свойство счётчика или маркер события, записываемый в поток измерений. |

- [`image.gpu\glBeginPerfMonitorAMD`](../../docs/core_catalog/bindings/image.lm2#L9257)

  **Форма вызова [`glBeginPerfMonitorAMD`](../../docs/core_catalog/bindings/image.lm2#L9257):**

  ```lm2
  image.gpu\sdl\glBeginPerfMonitorAMD(input_monitor)
  ```

  Источник: [SDL_opengl_glext.h:5982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5982) · [LMX adapter: image.lm2:9252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9252) · [gl.xml:7460](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7460)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_958f3447fbe8f0fc).

  <a id="reading-method-capi_958f3447fbe8f0fc"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBeginPerfQueryINTEL`](../../docs/core_catalog/bindings/image.lm2#L9477)

  **Форма вызова [`glBeginPerfQueryINTEL`](../../docs/core_catalog/bindings/image.lm2#L9477):**

  ```lm2
  image.gpu\sdl\glBeginPerfQueryINTEL(input_queryHandle)
  ```

  Источник: [SDL_opengl_glext.h:9646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9646) · [LMX adapter: image.lm2:9472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9472) · [gl.xml:7464](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7464)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a4d1b1571e25271c).

  <a id="reading-method-capi_a4d1b1571e25271c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glCreatePerfQueryINTEL`](../../docs/core_catalog/bindings/image.lm2#L41973)

  **Форма вызова [`glCreatePerfQueryINTEL`](../../docs/core_catalog/bindings/image.lm2#L41973):**

  ```lm2
  image.gpu\sdl\glCreatePerfQueryINTEL(input_queryId input_queryHandle)
  ```

  Источник: [SDL_opengl_glext.h:9647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9647) · [LMX adapter: image.lm2:41966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41966) · [gl.xml:10455](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10455)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a3a90baf0ea30f21).

  <a id="reading-method-capi_a3a90baf0ea30f21"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDeletePerfMonitorsAMD`](../../docs/core_catalog/bindings/image.lm2#L28990)

  **Форма вызова [`glDeletePerfMonitorsAMD`](../../docs/core_catalog/bindings/image.lm2#L28990):**

  ```lm2
  image.gpu\sdl\glDeletePerfMonitorsAMD(input_n input_monitors)
  ```

  Источник: [SDL_opengl_glext.h:5980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5980) · [LMX adapter: image.lm2:28983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28983) · [gl.xml:10800](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10800)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ff0d63e3433312ba).

  <a id="reading-method-capi_ff0d63e3433312ba"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDeletePerfQueryINTEL`](../../docs/core_catalog/bindings/image.lm2#L9482)

  **Форма вызова [`glDeletePerfQueryINTEL`](../../docs/core_catalog/bindings/image.lm2#L9482):**

  ```lm2
  image.gpu\sdl\glDeletePerfQueryINTEL(input_queryHandle)
  ```

  Источник: [SDL_opengl_glext.h:9648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9648) · [LMX adapter: image.lm2:9472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9472) · [gl.xml:10805](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10805)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_30fe5e0352fcdce6).

  <a id="reading-method-capi_30fe5e0352fcdce6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glEndPerfMonitorAMD`](../../docs/core_catalog/bindings/image.lm2#L9262)

  **Форма вызова [`glEndPerfMonitorAMD`](../../docs/core_catalog/bindings/image.lm2#L9262):**

  ```lm2
  image.gpu\sdl\glEndPerfMonitorAMD(input_monitor)
  ```

  Источник: [SDL_opengl_glext.h:5983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5983) · [LMX adapter: image.lm2:9252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9252) · [gl.xml:11882](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11882)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_95c7859952e91c3b).

  <a id="reading-method-capi_95c7859952e91c3b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glEndPerfQueryINTEL`](../../docs/core_catalog/bindings/image.lm2#L9487)

  **Форма вызова [`glEndPerfQueryINTEL`](../../docs/core_catalog/bindings/image.lm2#L9487):**

  ```lm2
  image.gpu\sdl\glEndPerfQueryINTEL(input_queryHandle)
  ```

  Источник: [SDL_opengl_glext.h:9649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9649) · [LMX adapter: image.lm2:9472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-9472) · [gl.xml:11886](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11886)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d7a97a15fe50c956).

  <a id="reading-method-capi_d7a97a15fe50c956"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGenPerfMonitorsAMD`](../../docs/core_catalog/bindings/image.lm2#L28996)

  **Форма вызова [`glGenPerfMonitorsAMD`](../../docs/core_catalog/bindings/image.lm2#L28996):**

  ```lm2
  image.gpu\sdl\glGenPerfMonitorsAMD(input_n input_monitors)
  ```

  Источник: [SDL_opengl_glext.h:5979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5979) · [LMX adapter: image.lm2:28983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28983) · [gl.xml:12885](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12885)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c0c15ff4a8da7b3b).

  <a id="reading-method-capi_c0c15ff4a8da7b3b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetFirstPerfQueryIdINTEL`](../../docs/core_catalog/bindings/image.lm2#L46367)

  **Форма вызова [`glGetFirstPerfQueryIdINTEL`](../../docs/core_catalog/bindings/image.lm2#L46367):**

  ```lm2
  image.gpu\sdl\glGetFirstPerfQueryIdINTEL(input_queryId)
  ```

  Источник: [SDL_opengl_glext.h:9650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9650) · [LMX adapter: image.lm2:46362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46362) · [gl.xml:13641](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L13641)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_935e63e3cc349c40).

  <a id="reading-method-capi_935e63e3cc349c40"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetInstrumentsSGIX`](../../docs/core_catalog/bindings/image.lm2#L45981)

  **Форма вызова [`glGetInstrumentsSGIX`](../../docs/core_catalog/bindings/image.lm2#L45981):**

  ```lm2
  image.gpu\sdl\glGetInstrumentsSGIX()
  ```

  Источник: [SDL_opengl_glext.h:12755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12755) · [LMX adapter: image.lm2:45976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45976)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_aefae7333b8ebd90).

  <a id="reading-method-capi_aefae7333b8ebd90"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetNextPerfQueryIdINTEL`](../../docs/core_catalog/bindings/image.lm2#L41962)

  **Форма вызова [`glGetNextPerfQueryIdINTEL`](../../docs/core_catalog/bindings/image.lm2#L41962):**

  ```lm2
  image.gpu\sdl\glGetNextPerfQueryIdINTEL(input_queryId input_nextQueryId)
  ```

  Источник: [SDL_opengl_glext.h:9651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9651) · [LMX adapter: image.lm2:41955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41955) · [gl.xml:14487](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14487)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ef73f6a6693ea3bb).

  <a id="reading-method-capi_ef73f6a6693ea3bb"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetPerfMonitorCounterDataAMD`](../../docs/core_catalog/bindings/image.lm2#L32570)

  **Форма вызова [`glGetPerfMonitorCounterDataAMD`](../../docs/core_catalog/bindings/image.lm2#L32570):**

  ```lm2
  image.gpu\sdl\glGetPerfMonitorCounterDataAMD(input_monitor input_pname input_dataSize input_data input_bytesWritten)
  ```

  Источник: [SDL_opengl_glext.h:5984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5984) · [LMX adapter: image.lm2:32557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-32557) · [gl.xml:14676](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14676)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_32a96cbc8481d654).

  <a id="reading-method-capi_32a96cbc8481d654"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetPerfMonitorCounterInfoAMD`](../../docs/core_catalog/bindings/image.lm2#L40575)

  **Форма вызова [`glGetPerfMonitorCounterInfoAMD`](../../docs/core_catalog/bindings/image.lm2#L40575):**

  ```lm2
  image.gpu\sdl\glGetPerfMonitorCounterInfoAMD(input_group input_counter input_pname input_data)
  ```

  <a id="worked-capi_8f9f968f3d1ffca3"></a>
  **Пример на LMX · `glGetPerfMonitorCounterInfoAMD`**

  Посчитаем вызовы `glGetPerfMonitorCounterInfoAMD` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image.gpu\sdl\glGetPerfMonitorCounterInfoAMD(group counter pname data)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl_glext.h:5978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5978) · [LMX adapter: image.lm2:40565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40565) · [gl.xml:14684](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14684)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8f9f968f3d1ffca3).

  <a id="reading-method-capi_8f9f968f3d1ffca3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetPerfMonitorCounterStringAMD`](../../docs/core_catalog/bindings/image.lm2#L41251)

  **Форма вызова [`glGetPerfMonitorCounterStringAMD`](../../docs/core_catalog/bindings/image.lm2#L41251):**

  ```lm2
  image.gpu\sdl\glGetPerfMonitorCounterStringAMD(input_group input_counter input_bufSize input_length input_counterString)
  ```

  Источник: [SDL_opengl_glext.h:5977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5977) · [LMX adapter: image.lm2:41239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41239) · [gl.xml:14691](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14691)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bed1275f51ad0b59).

  <a id="reading-method-capi_bed1275f51ad0b59"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetPerfMonitorCountersAMD`](../../docs/core_catalog/bindings/image.lm2#L41938)

  **Форма вызова [`glGetPerfMonitorCountersAMD`](../../docs/core_catalog/bindings/image.lm2#L41938):**

  ```lm2
  image.gpu\sdl\glGetPerfMonitorCountersAMD(input_group input_numCounters input_maxActiveCounters input_counterSize input_counters)
  ```

  Источник: [SDL_opengl_glext.h:5975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5975) · [LMX adapter: image.lm2:41926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41926) · [gl.xml:14699](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14699)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6f90c6da301f84e7).

  <a id="reading-method-capi_6f90c6da301f84e7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetPerfMonitorGroupStringAMD`](../../docs/core_catalog/bindings/image.lm2#L39204)

  **Форма вызова [`glGetPerfMonitorGroupStringAMD`](../../docs/core_catalog/bindings/image.lm2#L39204):**

  ```lm2
  image.gpu\sdl\glGetPerfMonitorGroupStringAMD(input_group input_bufSize input_length input_groupString)
  ```

  Источник: [SDL_opengl_glext.h:5976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5976) · [LMX adapter: image.lm2:39193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-39193) · [gl.xml:14707](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14707)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_986d8047a39f9d40).

  <a id="reading-method-capi_986d8047a39f9d40"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetPerfMonitorGroupsAMD`](../../docs/core_catalog/bindings/image.lm2#L43335)

  **Форма вызова [`glGetPerfMonitorGroupsAMD`](../../docs/core_catalog/bindings/image.lm2#L43335):**

  ```lm2
  image.gpu\sdl\glGetPerfMonitorGroupsAMD(input_numGroups input_groupsSize input_groups)
  ```

  Источник: [SDL_opengl_glext.h:5974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5974) · [LMX adapter: image.lm2:43326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43326) · [gl.xml:14714](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14714)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c392084e0f059912).

  <a id="reading-method-capi_c392084e0f059912"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetPerfQueryDataINTEL`](../../docs/core_catalog/bindings/image.lm2#L41383)

  **Форма вызова [`glGetPerfQueryDataINTEL`](../../docs/core_catalog/bindings/image.lm2#L41383):**

  ```lm2
  image.gpu\sdl\glGetPerfQueryDataINTEL(input_queryHandle input_flags input_dataSize input_data input_bytesWritten)
  ```

  Источник: [SDL_opengl_glext.h:9653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9653) · [LMX adapter: image.lm2:41371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41371) · [gl.xml:14720](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14720)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6cb090e359336bd1).

  <a id="reading-method-capi_6cb090e359336bd1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetPerfQueryIdByNameINTEL`](../../docs/core_catalog/bindings/image.lm2#L43309)

  **Форма вызова [`glGetPerfQueryIdByNameINTEL`](../../docs/core_catalog/bindings/image.lm2#L43309):**

  ```lm2
  image.gpu\sdl\glGetPerfQueryIdByNameINTEL(input_queryName input_queryId)
  ```

  Источник: [SDL_opengl_glext.h:9654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9654) · [LMX adapter: image.lm2:43302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-43302) · [gl.xml:14728](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14728)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0c44d64e9b80c53d).

  <a id="reading-method-capi_0c44d64e9b80c53d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetPerfQueryInfoINTEL`](../../docs/core_catalog/bindings/image.lm2#L41802)

  **Форма вызова [`glGetPerfQueryInfoINTEL`](../../docs/core_catalog/bindings/image.lm2#L41802):**

  ```lm2
  image.gpu\sdl\glGetPerfQueryInfoINTEL(input_queryId input_queryNameLength input_queryName input_dataSize input_noCounters input_noInstances input_capsMask)
  ```

  Источник: [SDL_opengl_glext.h:9655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-9655) · [LMX adapter: image.lm2:41789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-41789) · [gl.xml:14733](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14733)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7b8480f8ea87fd22).

  <a id="reading-method-capi_7b8480f8ea87fd22"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glInstrumentsBufferSGIX`](../../docs/core_catalog/bindings/image.lm2#L28778)

  **Форма вызова [`glInstrumentsBufferSGIX`](../../docs/core_catalog/bindings/image.lm2#L28778):**

  ```lm2
  image.gpu\sdl\glInstrumentsBufferSGIX(input_size input_buffer)
  ```

  Источник: [SDL_opengl_glext.h:12756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12756) · [LMX adapter: image.lm2:28771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28771) · [gl.xml:16786](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16786)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_283de22d6ecfa44f).

  <a id="reading-method-capi_283de22d6ecfa44f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glPollInstrumentsSGIX`](../../docs/core_catalog/bindings/image.lm2#L46333)

  **Форма вызова [`glPollInstrumentsSGIX`](../../docs/core_catalog/bindings/image.lm2#L46333):**

  ```lm2
  image.gpu\sdl\glPollInstrumentsSGIX(input_marker_p)
  ```

  Источник: [SDL_opengl_glext.h:12757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12757) · [LMX adapter: image.lm2:46328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-46328) · [gl.xml:20465](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L20465)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ff8a0b11f0b57220).

  <a id="reading-method-capi_ff8a0b11f0b57220"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glReadInstrumentsSGIX`](../../docs/core_catalog/bindings/image.lm2#L7838)

  **Форма вызова [`glReadInstrumentsSGIX`](../../docs/core_catalog/bindings/image.lm2#L7838):**

  ```lm2
  image.gpu\sdl\glReadInstrumentsSGIX(input_marker)
  ```

  Источник: [SDL_opengl_glext.h:12758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12758) · [LMX adapter: image.lm2:7833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7833) · [gl.xml:22355](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22355)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1ba09f717640c72a).

  <a id="reading-method-capi_1ba09f717640c72a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glSelectPerfMonitorCountersAMD`](../../docs/core_catalog/bindings/image.lm2#L30173)

  **Форма вызова [`glSelectPerfMonitorCountersAMD`](../../docs/core_catalog/bindings/image.lm2#L30173):**

  ```lm2
  image.gpu\sdl\glSelectPerfMonitorCountersAMD(input_monitor input_enable input_group input_numCounters input_counterList)
  ```

  Источник: [SDL_opengl_glext.h:5981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5981) · [LMX adapter: image.lm2:30160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-30160) · [gl.xml:23356](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23356)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4e5fcf5080dfdc21).

  <a id="reading-method-capi_4e5fcf5080dfdc21"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glStartInstrumentsSGIX`](../../docs/core_catalog/bindings/image.lm2#L46162)

  **Форма вызова [`glStartInstrumentsSGIX`](../../docs/core_catalog/bindings/image.lm2#L46162):**

  ```lm2
  image.gpu\sdl\glStartInstrumentsSGIX()
  ```

  Источник: [SDL_opengl_glext.h:12759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12759) · [LMX adapter: image.lm2:45997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45997)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7ed05ac4bc0ddbf9).

  <a id="reading-method-capi_7ed05ac4bc0ddbf9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glStopInstrumentsSGIX`](../../docs/core_catalog/bindings/image.lm2#L7843)

  **Форма вызова [`glStopInstrumentsSGIX`](../../docs/core_catalog/bindings/image.lm2#L7843):**

  ```lm2
  image.gpu\sdl\glStopInstrumentsSGIX(input_marker)
  ```

  Источник: [SDL_opengl_glext.h:12760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-12760) · [LMX adapter: image.lm2:7833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-7833) · [gl.xml:23740](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23740)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_04c4c03042e24d42).

  <a id="reading-method-capi_04c4c03042e24d42"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-queries-lifetime"></a>
### Создание и удаление query

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `target` | Вид измерения, закрепляемый за создаваемым query. |
| `n`, `ids`, `id`, `tagIds` | Количество и массив идентификаторов query/тегов. Создание заполняет массив, удаление читает его. |

- [`image.gpu\glCreateQueries`](../../docs/core_catalog/bindings/image.lm2#L21789)

  **Форма вызова [`glCreateQueries`](../../docs/core_catalog/bindings/image.lm2#L21789):**

  ```lm2
  image.gpu\sdl\glCreateQueries(input_target input_n input_ids)
  ```

  Источник: [SDL_opengl_glext.h:3110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3110) · [LMX adapter: image.lm2:21780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-21780) · [glCreateQueries.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glCreateQueries.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5a676b15b6ec0b4c).

  <a id="reading-method-capi_5a676b15b6ec0b4c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDeleteOcclusionQueriesNV`](../../docs/core_catalog/bindings/image.lm2#L29372)

  **Форма вызова [`glDeleteOcclusionQueriesNV`](../../docs/core_catalog/bindings/image.lm2#L29372):**

  ```lm2
  image.gpu\sdl\glDeleteOcclusionQueriesNV(input_n input_ids)
  ```

  Источник: [SDL_opengl_glext.h:10780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10780) · [LMX adapter: image.lm2:29365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29365) · [gl.xml:10790](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10790)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cf59d4ee6a641a2d).

  <a id="reading-method-capi_cf59d4ee6a641a2d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDeleteQueries`](../../docs/core_catalog/bindings/image.lm2#L29378)

  **Форма вызова [`glDeleteQueries`](../../docs/core_catalog/bindings/image.lm2#L29378):**

  ```lm2
  image.gpu\sdl\glDeleteQueries(input_n input_ids)
  ```

  Источник: [SDL_opengl_glext.h:838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-838) · [LMX adapter: image.lm2:29365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29365) · [glDeleteQueries.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteQueries.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7d23ebc0c56e703b).

  <a id="reading-method-capi_7d23ebc0c56e703b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDeleteQueriesARB`](../../docs/core_catalog/bindings/image.lm2#L29384)

  **Форма вызова [`glDeleteQueriesARB`](../../docs/core_catalog/bindings/image.lm2#L29384):**

  ```lm2
  image.gpu\sdl\glDeleteQueriesARB(input_n input_ids)
  ```

  Источник: [SDL_opengl_glext.h:4139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4139) · [LMX adapter: image.lm2:29365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29365) · [glDeleteQueries.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glDeleteQueries.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_67a646feb2528985).

  <a id="reading-method-capi_67a646feb2528985"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDeleteQueriesEXT`](../../docs/core_catalog/bindings/image.lm2#L29407)

  **Форма вызова [`glDeleteQueriesEXT`](../../docs/core_catalog/bindings/image.lm2#L29407):**

  ```lm2
  image.gpu\sdl\glDeleteQueriesEXT(input_n input_ids)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1297) · [LMX adapter: image.lm2:29400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29400) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8ffcff5d31d5ba69).

  <a id="reading-method-capi_8ffcff5d31d5ba69"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glDeleteQueryResourceTagNV`](../../docs/core_catalog/bindings/image.lm2#L29235)

  **Форма вызова [`glDeleteQueryResourceTagNV`](../../docs/core_catalog/bindings/image.lm2#L29235):**

  ```lm2
  image.gpu\sdl\glDeleteQueryResourceTagNV(input_n input_tagIds)
  ```

  Источник: [SDL_opengl_glext.h:11210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11210) · [LMX adapter: image.lm2:29228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-29228) · [gl.xml:10854](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L10854)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d4f8edf4f880db8e).

  <a id="reading-method-capi_d4f8edf4f880db8e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGenOcclusionQueriesNV`](../../docs/core_catalog/bindings/image.lm2#L28922)

  **Форма вызова [`glGenOcclusionQueriesNV`](../../docs/core_catalog/bindings/image.lm2#L28922):**

  ```lm2
  image.gpu\sdl\glGenOcclusionQueriesNV(input_n input_ids)
  ```

  Источник: [SDL_opengl_glext.h:10779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10779) · [LMX adapter: image.lm2:28909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28909) · [gl.xml:12876](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12876)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3a8d09652805b820).

  <a id="reading-method-capi_3a8d09652805b820"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGenQueries`](../../docs/core_catalog/bindings/image.lm2#L28928)

  **Форма вызова [`glGenQueries`](../../docs/core_catalog/bindings/image.lm2#L28928):**

  ```lm2
  image.gpu\sdl\glGenQueries(input_n input_ids)
  ```

  Источник: [SDL_opengl_glext.h:837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-837) · [LMX adapter: image.lm2:28909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28909) · [glGenQueries.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenQueries.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1d43725530f00454).

  <a id="reading-method-capi_1d43725530f00454"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGenQueriesARB`](../../docs/core_catalog/bindings/image.lm2#L28934)

  **Форма вызова [`glGenQueriesARB`](../../docs/core_catalog/bindings/image.lm2#L28934):**

  ```lm2
  image.gpu\sdl\glGenQueriesARB(input_n input_ids)
  ```

  Источник: [SDL_opengl_glext.h:4138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4138) · [LMX adapter: image.lm2:28909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28909) · [glGenQueries.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGenQueries.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bf6e8caf375e8163).

  <a id="reading-method-capi_bf6e8caf375e8163"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGenQueriesEXT`](../../docs/core_catalog/bindings/image.lm2#L28957)

  **Форма вызова [`glGenQueriesEXT`](../../docs/core_catalog/bindings/image.lm2#L28957):**

  ```lm2
  image.gpu\sdl\glGenQueriesEXT(input_n input_ids)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1296) · [LMX adapter: image.lm2:28950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28950) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b6afe8164aed4bc6).

  <a id="reading-method-capi_b6afe8164aed4bc6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGenQueryResourceTagNV`](../../docs/core_catalog/bindings/image.lm2#L28767)

  **Форма вызова [`glGenQueryResourceTagNV`](../../docs/core_catalog/bindings/image.lm2#L28767):**

  ```lm2
  image.gpu\sdl\glGenQueryResourceTagNV(input_n input_tagIds)
  ```

  Источник: [SDL_opengl_glext.h:11209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11209) · [LMX adapter: image.lm2:28760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28760) · [gl.xml:12930](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L12930)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2c970dc5ba08b6a0).

  <a id="reading-method-capi_2c970dc5ba08b6a0"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glIsOcclusionQueryNV`](../../docs/core_catalog/bindings/image.lm2#L8913)

  **Форма вызова [`glIsOcclusionQueryNV`](../../docs/core_catalog/bindings/image.lm2#L8913):**

  ```lm2
  image.gpu\sdl\glIsOcclusionQueryNV(input_id)
  ```

  Источник: [SDL_opengl_glext.h:10781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10781) · [LMX adapter: image.lm2:8908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8908) · [gl.xml:16978](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L16978)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a56e5728184fdf27).

  <a id="reading-method-capi_a56e5728184fdf27"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glIsQuery`](../../docs/core_catalog/bindings/image.lm2#L8923)

  **Форма вызова [`glIsQuery`](../../docs/core_catalog/bindings/image.lm2#L8923):**

  ```lm2
  image.gpu\sdl\glIsQuery(input_id)
  ```

  <a id="worked-capi_ef89ccb8e442f1e3"></a>
  **Пример на LMX · `glIsQuery`**

  Соберём входные данные для `glIsQuery` в одном описании метода.

  ```lm2
  ReadGlIsQuery:
      id :image.gpu\sdl\GLuint
      return: image.gpu\sdl\GLAPI_GLboolean_APIENTRY
      run:
          return: image.gpu\sdl\glIsQuery(id)
  ```

  При вызове `run` получим значение типа `GLAPI_GLboolean_APIENTRY`. Его можно передать следующему методу с таким же типом входа.

  Источник: [SDL_opengl_glext.h:839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-839) · [LMX adapter: image.lm2:8908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8908) · [glIsQuery.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsQuery.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ef89ccb8e442f1e3).

  <a id="reading-method-capi_ef89ccb8e442f1e3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glIsQueryARB`](../../docs/core_catalog/bindings/image.lm2#L8928)

  **Форма вызова [`glIsQueryARB`](../../docs/core_catalog/bindings/image.lm2#L8928):**

  ```lm2
  image.gpu\sdl\glIsQueryARB(input_id)
  ```

  Источник: [SDL_opengl_glext.h:4140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4140) · [LMX adapter: image.lm2:8908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8908) · [glIsQuery.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glIsQuery.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ee39751ed2cc461a).

  <a id="reading-method-capi_ee39751ed2cc461a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glIsQueryEXT`](../../docs/core_catalog/bindings/image.lm2#L8991)

  **Форма вызова [`glIsQueryEXT`](../../docs/core_catalog/bindings/image.lm2#L8991):**

  ```lm2
  image.gpu\sdl\glIsQueryEXT(input_id)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1298) · [LMX adapter: image.lm2:8986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8986) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0291fc5a3a036e6b).

  <a id="reading-method-capi_0291fc5a3a036e6b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-queries-measurement"></a>
### Начало и завершение измерения

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `target`, `id`, `index` | Вид измерения, query для его результата и индекс потока для индексируемых измерений. End закрывает активное измерение выбранного вида. |

- [`image.gpu\glBeginOcclusionQueryNV`](../../docs/core_catalog/bindings/image.lm2#L8952)

  **Форма вызова [`glBeginOcclusionQueryNV`](../../docs/core_catalog/bindings/image.lm2#L8952):**

  ```lm2
  image.gpu\sdl\glBeginOcclusionQueryNV(input_id)
  ```

  Источник: [SDL_opengl_glext.h:10782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10782) · [LMX adapter: image.lm2:8942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-8942) · [gl.xml:7456](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L7456)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_69b239b27bdfd442).

  <a id="reading-method-capi_69b239b27bdfd442"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBeginQuery`](../../docs/core_catalog/bindings/image.lm2#L22315)

  **Форма вызова [`glBeginQuery`](../../docs/core_catalog/bindings/image.lm2#L22315):**

  ```lm2
  image.gpu\sdl\glBeginQuery(input_target input_id)
  ```

  Источник: [SDL_opengl_glext.h:840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-840) · [LMX adapter: image.lm2:22307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22307) · [glBeginQuery.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glBeginQuery.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2946a3754956e79d).

  <a id="reading-method-capi_2946a3754956e79d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBeginQueryARB`](../../docs/core_catalog/bindings/image.lm2#L22322)

  **Форма вызова [`glBeginQueryARB`](../../docs/core_catalog/bindings/image.lm2#L22322):**

  ```lm2
  image.gpu\sdl\glBeginQueryARB(input_target input_id)
  ```

  Источник: [SDL_opengl_glext.h:4141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4141) · [LMX adapter: image.lm2:22307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22307) · [glBeginQuery.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glBeginQuery.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fb0d13e81ddd6472).

  <a id="reading-method-capi_fb0d13e81ddd6472"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBeginQueryEXT`](../../docs/core_catalog/bindings/image.lm2#L22352)

  **Форма вызова [`glBeginQueryEXT`](../../docs/core_catalog/bindings/image.lm2#L22352):**

  ```lm2
  image.gpu\sdl\glBeginQueryEXT(input_target input_id)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1299) · [LMX adapter: image.lm2:22345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22345) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_80130c6187c27098).

  <a id="reading-method-capi_80130c6187c27098"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glBeginQueryIndexed`](../../docs/core_catalog/bindings/image.lm2#L23337)

  **Форма вызова [`glBeginQueryIndexed`](../../docs/core_catalog/bindings/image.lm2#L23337):**

  ```lm2
  image.gpu\sdl\glBeginQueryIndexed(input_target input_index input_id)
  ```

  Источник: [SDL_opengl_glext.h:2098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2098) · [LMX adapter: image.lm2:23329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-23329) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_87aa265c2f3caee2).

  <a id="reading-method-capi_87aa265c2f3caee2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glEndOcclusionQueryNV`](../../docs/core_catalog/bindings/image.lm2#L46047)

  **Форма вызова [`glEndOcclusionQueryNV`](../../docs/core_catalog/bindings/image.lm2#L46047):**

  ```lm2
  image.gpu\sdl\glEndOcclusionQueryNV()
  ```

  Источник: [SDL_opengl_glext.h:10783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10783) · [LMX adapter: image.lm2:45997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-45997)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f896a7798143cc90).

  <a id="reading-method-capi_f896a7798143cc90"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glEndQuery`](../../docs/core_catalog/bindings/image.lm2#L6208)

  **Форма вызова [`glEndQuery`](../../docs/core_catalog/bindings/image.lm2#L6208):**

  ```lm2
  image.gpu\sdl\glEndQuery(input_target)
  ```

  <a id="worked-capi_148a8f6561adc276"></a>
  **Пример на LMX · `glEndQuery`**

  Посчитаем вызовы `glEndQuery` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image.gpu\sdl\glEndQuery(target)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl_glext.h:841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-841) · [LMX adapter: image.lm2:6202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6202) · [glBeginQuery.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glBeginQuery.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_148a8f6561adc276).

  <a id="reading-method-capi_148a8f6561adc276"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glEndQueryARB`](../../docs/core_catalog/bindings/image.lm2#L6214)

  **Форма вызова [`glEndQueryARB`](../../docs/core_catalog/bindings/image.lm2#L6214):**

  ```lm2
  image.gpu\sdl\glEndQueryARB(input_target)
  ```

  Источник: [SDL_opengl_glext.h:4142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4142) · [LMX adapter: image.lm2:6202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6202) · [glBeginQuery.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl2.1/glBeginQuery.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_180c13a707fb34e2).

  <a id="reading-method-capi_180c13a707fb34e2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glEndQueryEXT`](../../docs/core_catalog/bindings/image.lm2#L6286)

  **Форма вызова [`glEndQueryEXT`](../../docs/core_catalog/bindings/image.lm2#L6286):**

  ```lm2
  image.gpu\sdl\glEndQueryEXT(input_target)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1300) · [LMX adapter: image.lm2:6281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-6281) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fe32c7852bb3c8ff).

  <a id="reading-method-capi_fe32c7852bb3c8ff"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glEndQueryIndexed`](../../docs/core_catalog/bindings/image.lm2#L22404)

  **Форма вызова [`glEndQueryIndexed`](../../docs/core_catalog/bindings/image.lm2#L22404):**

  ```lm2
  image.gpu\sdl\glEndQueryIndexed(input_target input_index)
  ```

  Источник: [SDL_opengl_glext.h:2099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2099) · [LMX adapter: image.lm2:22373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22373) · [gl.xml:11904](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L11904)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2c1caaa0079ccb44).

  <a id="reading-method-capi_2c1caaa0079ccb44"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-queries-results"></a>
### Готовность и результат измерения

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `id`, `target`, `index`, `gpu` | Query/вид измерения, индекс потока и выбираемый GPU. |
| `pname`, `params` | Выбор результата либо признака готовности и выходное место для значения. |
| `buffer`, `offset` | Буфер GPU для результата и смещение результата в байтах. |

- [`image.gpu\glGetOcclusionQueryivNV`](../../docs/core_catalog/bindings/image.lm2#L33780)

  **Форма вызова [`glGetOcclusionQueryivNV`](../../docs/core_catalog/bindings/image.lm2#L33780):**

  ```lm2
  image.gpu\sdl\glGetOcclusionQueryivNV(input_id input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:10784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10784) · [LMX adapter: image.lm2:33771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33771) · [gl.xml:14563](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14563)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2cefe715b89b5cd4).

  <a id="reading-method-capi_2cefe715b89b5cd4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetOcclusionQueryuivNV`](../../docs/core_catalog/bindings/image.lm2#L34308)

  **Форма вызова [`glGetOcclusionQueryuivNV`](../../docs/core_catalog/bindings/image.lm2#L34308):**

  ```lm2
  image.gpu\sdl\glGetOcclusionQueryuivNV(input_id input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:10785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10785) · [LMX adapter: image.lm2:34299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34299) · [gl.xml:14569](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L14569)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e386a51547322f9f).

  <a id="reading-method-capi_e386a51547322f9f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetQueryBufferObjecti64v`](../../docs/core_catalog/bindings/image.lm2#L40480)

  **Форма вызова [`glGetQueryBufferObjecti64v`](../../docs/core_catalog/bindings/image.lm2#L40480):**

  ```lm2
  image.gpu\sdl\glGetQueryBufferObjecti64v(input_id input_buffer input_pname input_offset)
  ```

  Источник: [SDL_opengl_glext.h:3111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3111) · [LMX adapter: image.lm2:40468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40468) · [glGetQueryObject.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetQueryObject.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_958024e94eae7738).

  <a id="reading-method-capi_958024e94eae7738"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetQueryBufferObjectiv`](../../docs/core_catalog/bindings/image.lm2#L40490)

  **Форма вызова [`glGetQueryBufferObjectiv`](../../docs/core_catalog/bindings/image.lm2#L40490):**

  ```lm2
  image.gpu\sdl\glGetQueryBufferObjectiv(input_id input_buffer input_pname input_offset)
  ```

  Источник: [SDL_opengl_glext.h:3112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3112) · [LMX adapter: image.lm2:40468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40468) · [glGetQueryObject.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetQueryObject.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0227ae0d0dbeffc4).

  <a id="reading-method-capi_0227ae0d0dbeffc4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetQueryBufferObjectui64v`](../../docs/core_catalog/bindings/image.lm2#L40500)

  **Форма вызова [`glGetQueryBufferObjectui64v`](../../docs/core_catalog/bindings/image.lm2#L40500):**

  ```lm2
  image.gpu\sdl\glGetQueryBufferObjectui64v(input_id input_buffer input_pname input_offset)
  ```

  Источник: [SDL_opengl_glext.h:3113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3113) · [LMX adapter: image.lm2:40468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40468) · [glGetQueryObject.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetQueryObject.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_316c58cf0e239bc1).

  <a id="reading-method-capi_316c58cf0e239bc1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetQueryBufferObjectuiv`](../../docs/core_catalog/bindings/image.lm2#L40510)

  **Форма вызова [`glGetQueryBufferObjectuiv`](../../docs/core_catalog/bindings/image.lm2#L40510):**

  ```lm2
  image.gpu\sdl\glGetQueryBufferObjectuiv(input_id input_buffer input_pname input_offset)
  ```

  Источник: [SDL_opengl_glext.h:3114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-3114) · [LMX adapter: image.lm2:40468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40468) · [glGetQueryObject.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetQueryObject.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3a59074fd1577cb8).

  <a id="reading-method-capi_3a59074fd1577cb8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetQueryIndexediv`](../../docs/core_catalog/bindings/image.lm2#L22866)

  **Форма вызова [`glGetQueryIndexediv`](../../docs/core_catalog/bindings/image.lm2#L22866):**

  ```lm2
  image.gpu\sdl\glGetQueryIndexediv(input_target input_index input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:2100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-2100) · [LMX adapter: image.lm2:22844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22844) · [glGetQueryIndexed.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetQueryIndexed.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_00de9c0818a2502e).

  <a id="reading-method-capi_00de9c0818a2502e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetQueryObjecti64v`](../../docs/core_catalog/bindings/image.lm2#L34242)

  **Форма вызова [`glGetQueryObjecti64v`](../../docs/core_catalog/bindings/image.lm2#L34242):**

  ```lm2
  image.gpu\sdl\glGetQueryObjecti64v(input_id input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:1885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1885) · [LMX adapter: image.lm2:34229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34229) · [glGetQueryObject.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetQueryObject.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4e54387b6650cd83).

  <a id="reading-method-capi_4e54387b6650cd83"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetQueryObjecti64vEXT`](../../docs/core_catalog/bindings/image.lm2#L34253)

  **Форма вызова [`glGetQueryObjecti64vEXT`](../../docs/core_catalog/bindings/image.lm2#L34253):**

  ```lm2
  image.gpu\sdl\glGetQueryObjecti64vEXT(input_id input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:8992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8992) · [LMX adapter: image.lm2:34229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34229) · [glGetQueryObject.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetQueryObject.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b735fd3d612b107a).

  <a id="reading-method-capi_b735fd3d612b107a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetQueryObjectiv`](../../docs/core_catalog/bindings/image.lm2#L33798)

  **Форма вызова [`glGetQueryObjectiv`](../../docs/core_catalog/bindings/image.lm2#L33798):**

  ```lm2
  image.gpu\sdl\glGetQueryObjectiv(input_id input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-843) · [LMX adapter: image.lm2:33771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33771) · [glGetQueryObject.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetQueryObject.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_06c78cf87f6cdc85).

  <a id="reading-method-capi_06c78cf87f6cdc85"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetQueryObjectivARB`](../../docs/core_catalog/bindings/image.lm2#L33809)

  **Форма вызова [`glGetQueryObjectivARB`](../../docs/core_catalog/bindings/image.lm2#L33809):**

  ```lm2
  image.gpu\sdl\glGetQueryObjectivARB(input_id input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:4144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4144) · [LMX adapter: image.lm2:33771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33771) · [glGetQueryObject.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetQueryObject.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_20985d72d4953a6f).

  <a id="reading-method-capi_20985d72d4953a6f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetQueryObjectivEXT`](../../docs/core_catalog/bindings/image.lm2#L33833)

  **Форма вызова [`glGetQueryObjectivEXT`](../../docs/core_catalog/bindings/image.lm2#L33833):**

  ```lm2
  image.gpu\sdl\glGetQueryObjectivEXT(input_id input_pname input_params)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1303) · [LMX adapter: image.lm2:33820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-33820) · [glGetQueryObject.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetQueryObject.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b5dd087352404930).

  <a id="reading-method-capi_b5dd087352404930"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetQueryObjectui64v`](../../docs/core_catalog/bindings/image.lm2#L34465)

  **Форма вызова [`glGetQueryObjectui64v`](../../docs/core_catalog/bindings/image.lm2#L34465):**

  ```lm2
  image.gpu\sdl\glGetQueryObjectui64v(input_id input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:1886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-1886) · [LMX adapter: image.lm2:34452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34452) · [glGetQueryObject.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetQueryObject.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dd631c85eb5925f1).

  <a id="reading-method-capi_dd631c85eb5925f1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetQueryObjectui64vEXT`](../../docs/core_catalog/bindings/image.lm2#L34476)

  **Форма вызова [`glGetQueryObjectui64vEXT`](../../docs/core_catalog/bindings/image.lm2#L34476):**

  ```lm2
  image.gpu\sdl\glGetQueryObjectui64vEXT(input_id input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:8993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-8993) · [LMX adapter: image.lm2:34452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34452) · [glGetQueryObject.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetQueryObject.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b71f670cf8a62d85).

  <a id="reading-method-capi_b71f670cf8a62d85"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetQueryObjectuiv`](../../docs/core_catalog/bindings/image.lm2#L34319)

  **Форма вызова [`glGetQueryObjectuiv`](../../docs/core_catalog/bindings/image.lm2#L34319):**

  ```lm2
  image.gpu\sdl\glGetQueryObjectuiv(input_id input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-844) · [LMX adapter: image.lm2:34299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34299) · [glGetQueryObject.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetQueryObject.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_229ebe16c1d64647).

  <a id="reading-method-capi_229ebe16c1d64647"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetQueryObjectuivARB`](../../docs/core_catalog/bindings/image.lm2#L34330)

  **Форма вызова [`glGetQueryObjectuivARB`](../../docs/core_catalog/bindings/image.lm2#L34330):**

  ```lm2
  image.gpu\sdl\glGetQueryObjectuivARB(input_id input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:4145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4145) · [LMX adapter: image.lm2:34299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34299) · [glGetQueryObject.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetQueryObject.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_38a77883db918d75).

  <a id="reading-method-capi_38a77883db918d75"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetQueryObjectuivEXT`](../../docs/core_catalog/bindings/image.lm2#L34343)

  **Форма вызова [`glGetQueryObjectuivEXT`](../../docs/core_catalog/bindings/image.lm2#L34343):**

  ```lm2
  image.gpu\sdl\glGetQueryObjectuivEXT(input_id input_pname input_params)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1304) · [LMX adapter: image.lm2:34334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-34334) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_695e4a2a7608c60c).

  <a id="reading-method-capi_695e4a2a7608c60c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetQueryiv`](../../docs/core_catalog/bindings/image.lm2#L16511)

  **Форма вызова [`glGetQueryiv`](../../docs/core_catalog/bindings/image.lm2#L16511):**

  ```lm2
  image.gpu\sdl\glGetQueryiv(input_target input_pname input_params)
  ```

  <a id="worked-capi_632c1c680bb0f1b4"></a>
  **Пример на LMX · `glGetQueryiv`**

  Посчитаем вызовы `glGetQueryiv` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image.gpu\sdl\glGetQueryiv(target pname params)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SDL_opengl_glext.h:842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-842) · [LMX adapter: image.lm2:16401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16401) · [glGetQueryiv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetQueryiv.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_632c1c680bb0f1b4).

  <a id="reading-method-capi_632c1c680bb0f1b4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetQueryivARB`](../../docs/core_catalog/bindings/image.lm2#L16521)

  **Форма вызова [`glGetQueryivARB`](../../docs/core_catalog/bindings/image.lm2#L16521):**

  ```lm2
  image.gpu\sdl\glGetQueryivARB(input_target input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:4143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-4143) · [LMX adapter: image.lm2:16401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16401) · [glGetQueryiv.xml:1](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetQueryiv.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a1cca864317faa61).

  <a id="reading-method-capi_a1cca864317faa61"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glGetQueryivEXT`](../../docs/core_catalog/bindings/image.lm2#L16658)

  **Форма вызова [`glGetQueryivEXT`](../../docs/core_catalog/bindings/image.lm2#L16658):**

  ```lm2
  image.gpu\sdl\glGetQueryivEXT(input_target input_pname input_params)
  ```

  Источник: [SDL_opengles2_gl2ext.h:1302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengles2_gl2ext.h&lang=ru#line-1302) · [LMX adapter: image.lm2:16650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-16650) · [gl.xml:15187](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L15187)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a032f9c1334c955a).

  <a id="reading-method-capi_a032f9c1334c955a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMulticastGetQueryObjecti64vNV`](../../docs/core_catalog/bindings/image.lm2#L40705)

  **Форма вызова [`glMulticastGetQueryObjecti64vNV`](../../docs/core_catalog/bindings/image.lm2#L40705):**

  ```lm2
  image.gpu\sdl\glMulticastGetQueryObjecti64vNV(input_gpu input_id input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:10457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10457) · [LMX adapter: image.lm2:40695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40695) · [gl.xml:19241](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19241)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2aee12e54ff13439).

  <a id="reading-method-capi_2aee12e54ff13439"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMulticastGetQueryObjectivNV`](../../docs/core_catalog/bindings/image.lm2#L40620)

  **Форма вызова [`glMulticastGetQueryObjectivNV`](../../docs/core_catalog/bindings/image.lm2#L40620):**

  ```lm2
  image.gpu\sdl\glMulticastGetQueryObjectivNV(input_gpu input_id input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:10455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10455) · [LMX adapter: image.lm2:40610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40610) · [gl.xml:19248](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19248)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_738df7317f13c77a).

  <a id="reading-method-capi_738df7317f13c77a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMulticastGetQueryObjectui64vNV`](../../docs/core_catalog/bindings/image.lm2#L40755)

  **Форма вызова [`glMulticastGetQueryObjectui64vNV`](../../docs/core_catalog/bindings/image.lm2#L40755):**

  ```lm2
  image.gpu\sdl\glMulticastGetQueryObjectui64vNV(input_gpu input_id input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:10458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10458) · [LMX adapter: image.lm2:40745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40745) · [gl.xml:19255](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19255)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a5d47fcb58c0e9b3).

  <a id="reading-method-capi_a5d47fcb58c0e9b3"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glMulticastGetQueryObjectuivNV`](../../docs/core_catalog/bindings/image.lm2#L40740)

  **Форма вызова [`glMulticastGetQueryObjectuivNV`](../../docs/core_catalog/bindings/image.lm2#L40740):**

  ```lm2
  image.gpu\sdl\glMulticastGetQueryObjectuivNV(input_gpu input_id input_pname input_params)
  ```

  Источник: [SDL_opengl_glext.h:10456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-10456) · [LMX adapter: image.lm2:40730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-40730) · [gl.xml:19262](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L19262)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d7266dcb26ee5029).

  <a id="reading-method-capi_d7266dcb26ee5029"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-queries-resource-state"></a>
### Состояние и описание ресурсов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `buf`, `cb`, `fb`, `img`, `pip`, `shd`, `smp`, `view` | Буфер, framebuffer, изображение, pipeline, shader, sampler или view, состояние которого читается. |
| `desc` | Описание, для которого вычисляются значения по умолчанию. |
| `fmt`, `width`, `height`, `row_align_bytes` | Формат пикселей, размеры изображения и требуемое выравнивание строк в байтах при расчёте pitch. |

- [`image.gpu\scb_query_cmdbuf_info`](../../docs/core_catalog/bindings/image.lm2#L56911)

  запросить свойства текущего командного buffer

  **Форма вызова [`scb_query_cmdbuf_info`](../../docs/core_catalog/bindings/image.lm2#L56911):**

  ```lm2
  image.gpu\sokol\scb_query_cmdbuf_info(input_cb)
  ```

  **Реализация в заголовке:** [sokol_cmdbuf.h:1305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1305) · [LMX adapter: image.lm2:56905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56905)

  Источник: [sokol_cmdbuf.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-444) · [LMX adapter: image.lm2:56905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56905) · [sokol_cmdbuf.h:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-445) · [LMX adapter: image.lm2:56905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56905)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_838140879eaa6e1a).

  <a id="reading-method-capi_838140879eaa6e1a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\scb_query_cmdbuf_state`](../../docs/core_catalog/bindings/image.lm2#L56921)

  состояние ресурса command buffer запроса (действительно, неудачно, недействительно)

  **Форма вызова [`scb_query_cmdbuf_state`](../../docs/core_catalog/bindings/image.lm2#L56921):**

  ```lm2
  image.gpu\sokol\scb_query_cmdbuf_state(input_cb)
  ```

  **Реализация в заголовке:** [sokol_cmdbuf.h:1299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-1299) · [LMX adapter: image.lm2:56915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56915)

  Источник: [sokol_cmdbuf.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-442) · [LMX adapter: image.lm2:56915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56915) · [sokol_cmdbuf.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_cmdbuf.h&lang=ru#line-443) · [LMX adapter: image.lm2:56915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56915)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_7ecd18d74d578286).

  <a id="reading-method-capi_7ecd18d74d578286"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sfb_query_framebuffer_desc`](../../docs/core_catalog/bindings/image.lm2#L56972)

  запросить описание framebuffer с исправленными значениями по умолчанию

  **Форма вызова [`sfb_query_framebuffer_desc`](../../docs/core_catalog/bindings/image.lm2#L56972):**

  ```lm2
  image.gpu\sokol\sfb_query_framebuffer_desc(input_fb)
  ```

  **Реализация в заголовке:** [sokol_framebuffer.h:5594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-5594) · [LMX adapter: image.lm2:56966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56966)

  Источник: [sokol_framebuffer.h:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-553) · [LMX adapter: image.lm2:56966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56966) · [sokol_framebuffer.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-554) · [LMX adapter: image.lm2:56966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56966)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_46973499858fb29b).

  <a id="reading-method-capi_46973499858fb29b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sfb_query_framebuffer_info`](../../docs/core_catalog/bindings/image.lm2#L56982)

  запросить текущие свойства фреймбуфера

  **Форма вызова [`sfb_query_framebuffer_info`](../../docs/core_catalog/bindings/image.lm2#L56982):**

  ```lm2
  image.gpu\sokol\sfb_query_framebuffer_info(input_fb)
  ```

  **Реализация в заголовке:** [sokol_framebuffer.h:5560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-5560) · [LMX adapter: image.lm2:56976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56976)

  Источник: [sokol_framebuffer.h:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-551) · [LMX adapter: image.lm2:56976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56976) · [sokol_framebuffer.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-552) · [LMX adapter: image.lm2:56976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56976)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_a342b8e63fa0d465).

  <a id="reading-method-capi_a342b8e63fa0d465"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sfb_query_framebuffer_state`](../../docs/core_catalog/bindings/image.lm2#L56992)

  запрос состояния ресурса framebuffer (действителен или недействителен)

  **Форма вызова [`sfb_query_framebuffer_state`](../../docs/core_catalog/bindings/image.lm2#L56992):**

  ```lm2
  image.gpu\sokol\sfb_query_framebuffer_state(input_fb)
  ```

  **Реализация в заголовке:** [sokol_framebuffer.h:5554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-5554) · [LMX adapter: image.lm2:56986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56986)

  Источник: [sokol_framebuffer.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-549) · [LMX adapter: image.lm2:56986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56986) · [sokol_framebuffer.h:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Futil%2Fsokol_framebuffer.h&lang=ru#line-550) · [LMX adapter: image.lm2:56986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56986)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_037e1ee040cc35cc).

  <a id="reading-method-capi_037e1ee040cc35cc"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_d3d11_query_buffer_info`](../../docs/core_catalog/bindings/image.lm2#L57090)

  D3D11: получить object ресурсов внутреннего buffer.

  **Форма вызова [`sg_d3d11_query_buffer_info`](../../docs/core_catalog/bindings/image.lm2#L57090):**

  ```lm2
  image.gpu\sokol\sg_d3d11_query_buffer_info(input_buf)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30564) · [LMX adapter: image.lm2:57084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57084)

  Источник: [sokol_gfx.h:6550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6550) · [LMX adapter: image.lm2:57084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57084) · [sokol_gfx.h:6551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6551) · [LMX adapter: image.lm2:57084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57084)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_50a0653fa3bea8e9).

  <a id="reading-method-capi_50a0653fa3bea8e9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_d3d11_query_image_info`](../../docs/core_catalog/bindings/image.lm2#L57223)

  D3D11: получить внутренние object ресурсов изображения.

  **Форма вызова [`sg_d3d11_query_image_info`](../../docs/core_catalog/bindings/image.lm2#L57223):**

  ```lm2
  image.gpu\sokol\sg_d3d11_query_image_info(input_img)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30578) · [LMX adapter: image.lm2:57217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57217)

  Источник: [sokol_gfx.h:6552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6552) · [LMX adapter: image.lm2:57217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57217) · [sokol_gfx.h:6553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6553) · [LMX adapter: image.lm2:57217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57217)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_ca06fc0762145145).

  <a id="reading-method-capi_ca06fc0762145145"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_d3d11_query_pipeline_info`](../../docs/core_catalog/bindings/image.lm2#L57346)

  D3D11: получить object ресурсов внутреннего конвейера.

  **Форма вызова [`sg_d3d11_query_pipeline_info`](../../docs/core_catalog/bindings/image.lm2#L57346):**

  ```lm2
  image.gpu\sokol\sg_d3d11_query_pipeline_info(input_pip)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30626) · [LMX adapter: image.lm2:57340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57340)

  Источник: [sokol_gfx.h:6558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6558) · [LMX adapter: image.lm2:57340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57340) · [sokol_gfx.h:6559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6559) · [LMX adapter: image.lm2:57340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57340)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_fc6dbc9febb90a87).

  <a id="reading-method-capi_fc6dbc9febb90a87"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_d3d11_query_sampler_info`](../../docs/core_catalog/bindings/image.lm2#L57442)

  D3D11: получить внутренние object ресурсов сэмплера.

  **Форма вызова [`sg_d3d11_query_sampler_info`](../../docs/core_catalog/bindings/image.lm2#L57442):**

  ```lm2
  image.gpu\sokol\sg_d3d11_query_sampler_info(input_smp)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30594) · [LMX adapter: image.lm2:57436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57436)

  Источник: [sokol_gfx.h:6554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6554) · [LMX adapter: image.lm2:57436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57436) · [sokol_gfx.h:6555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6555) · [LMX adapter: image.lm2:57436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57436)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_afee6860332f9683).

  <a id="reading-method-capi_afee6860332f9683"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_d3d11_query_shader_info`](../../docs/core_catalog/bindings/image.lm2#L57533)

  D3D11: получить внутренние object ресурсов shader.

  **Форма вызова [`sg_d3d11_query_shader_info`](../../docs/core_catalog/bindings/image.lm2#L57533):**

  ```lm2
  image.gpu\sokol\sg_d3d11_query_shader_info(input_shd)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30608) · [LMX adapter: image.lm2:57527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57527)

  Источник: [sokol_gfx.h:6556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6556) · [LMX adapter: image.lm2:57527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57527) · [sokol_gfx.h:6557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6557) · [LMX adapter: image.lm2:57527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57527)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_fc09662a54efe2c2).

  <a id="reading-method-capi_fc09662a54efe2c2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_d3d11_query_view_info`](../../docs/core_catalog/bindings/image.lm2#L57633)

  D3D11: получить object ресурсов внутреннего представления.

  **Форма вызова [`sg_d3d11_query_view_info`](../../docs/core_catalog/bindings/image.lm2#L57633):**

  ```lm2
  image.gpu\sokol\sg_d3d11_query_view_info(input_view)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30643) · [LMX adapter: image.lm2:57627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57627)

  Источник: [sokol_gfx.h:6560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6560) · [LMX adapter: image.lm2:57627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57627) · [sokol_gfx.h:6561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6561) · [LMX adapter: image.lm2:57627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57627)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_917a2c5203f338a0).

  <a id="reading-method-capi_917a2c5203f338a0"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_gl_query_buffer_info`](../../docs/core_catalog/bindings/image.lm2#L57100)

  GL: получить object ресурсов внутреннего buffer.

  **Форма вызова [`sg_gl_query_buffer_info`](../../docs/core_catalog/bindings/image.lm2#L57100):**

  ```lm2
  image.gpu\sokol\sg_gl_query_buffer_info(input_buf)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30937) · [LMX adapter: image.lm2:57094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57094)

  Источник: [sokol_gfx.h:6605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6605) · [LMX adapter: image.lm2:57094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57094) · [sokol_gfx.h:6606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6606) · [LMX adapter: image.lm2:57094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57094)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_40c4068eba976987).

  <a id="reading-method-capi_40c4068eba976987"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_gl_query_image_info`](../../docs/core_catalog/bindings/image.lm2#L57233)

  GL: получить внутренние object ресурсов изображения.

  **Форма вызова [`sg_gl_query_image_info`](../../docs/core_catalog/bindings/image.lm2#L57233):**

  ```lm2
  image.gpu\sokol\sg_gl_query_image_info(input_img)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30954) · [LMX adapter: image.lm2:57227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57227)

  Источник: [sokol_gfx.h:6607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6607) · [LMX adapter: image.lm2:57227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57227) · [sokol_gfx.h:6608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6608) · [LMX adapter: image.lm2:57227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57227)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_7638835bd159df24).

  <a id="reading-method-capi_7638835bd159df24"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_gl_query_sampler_info`](../../docs/core_catalog/bindings/image.lm2#L57452)

  GL: получить внутренние object ресурсов сэмплера.

  **Форма вызова [`sg_gl_query_sampler_info`](../../docs/core_catalog/bindings/image.lm2#L57452):**

  ```lm2
  image.gpu\sokol\sg_gl_query_sampler_info(input_smp)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30972) · [LMX adapter: image.lm2:57446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57446)

  Источник: [sokol_gfx.h:6609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6609) · [LMX adapter: image.lm2:57446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57446) · [sokol_gfx.h:6610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6610) · [LMX adapter: image.lm2:57446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57446)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_7f8b0113b465c04b).

  <a id="reading-method-capi_7f8b0113b465c04b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_gl_query_shader_info`](../../docs/core_catalog/bindings/image.lm2#L57543)

  GL: получить внутренние object ресурсов shader.

  **Форма вызова [`sg_gl_query_shader_info`](../../docs/core_catalog/bindings/image.lm2#L57543):**

  ```lm2
  image.gpu\sokol\sg_gl_query_shader_info(input_shd)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30986) · [LMX adapter: image.lm2:57537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57537)

  Источник: [sokol_gfx.h:6611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6611) · [LMX adapter: image.lm2:57537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57537) · [sokol_gfx.h:6612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6612) · [LMX adapter: image.lm2:57537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57537)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_3788fdb4396a0267).

  <a id="reading-method-capi_3788fdb4396a0267"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_gl_query_view_info`](../../docs/core_catalog/bindings/image.lm2#L57643)

  GL: получить object ресурсов внутреннего представления.

  **Форма вызова [`sg_gl_query_view_info`](../../docs/core_catalog/bindings/image.lm2#L57643):**

  ```lm2
  image.gpu\sokol\sg_gl_query_view_info(input_view)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:31000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-31000) · [LMX adapter: image.lm2:57637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57637)

  Источник: [sokol_gfx.h:6613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6613) · [LMX adapter: image.lm2:57637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57637) · [sokol_gfx.h:6614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6614) · [LMX adapter: image.lm2:57637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57637)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_e8b895ded74f4817).

  <a id="reading-method-capi_e8b895ded74f4817"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_mtl_query_buffer_info`](../../docs/core_catalog/bindings/image.lm2#L57110)

  Metal: получить внутренние object ресурсов buffer, созданные с помощью __bridge.

  **Форма вызова [`sg_mtl_query_buffer_info`](../../docs/core_catalog/bindings/image.lm2#L57110):**

  ```lm2
  image.gpu\sokol\sg_mtl_query_buffer_info(input_buf)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30708) · [LMX adapter: image.lm2:57104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57104)

  Источник: [sokol_gfx.h:6571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6571) · [LMX adapter: image.lm2:57104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57104) · [sokol_gfx.h:6572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6572) · [LMX adapter: image.lm2:57104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57104)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_922b23adc829ee28).

  <a id="reading-method-capi_922b23adc829ee28"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_mtl_query_image_info`](../../docs/core_catalog/bindings/image.lm2#L57279)

  Металл: получить внутренние object ресурсов изображения, преобразованные в __bridge.

  **Форма вызова [`sg_mtl_query_image_info`](../../docs/core_catalog/bindings/image.lm2#L57279):**

  ```lm2
  image.gpu\sokol\sg_mtl_query_image_info(input_img)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30727) · [LMX adapter: image.lm2:57273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57273)

  Источник: [sokol_gfx.h:6573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6573) · [LMX adapter: image.lm2:57273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57273) · [sokol_gfx.h:6574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6574) · [LMX adapter: image.lm2:57273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57273)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_62c87473198c2377).

  <a id="reading-method-capi_62c87473198c2377"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_mtl_query_pipeline_info`](../../docs/core_catalog/bindings/image.lm2#L57356)

  Металл: получите внутренние object ресурсов трубопровода, отлитые из __bridge.

  **Форма вызова [`sg_mtl_query_pipeline_info`](../../docs/core_catalog/bindings/image.lm2#L57356):**

  ```lm2
  image.gpu\sokol\sg_mtl_query_pipeline_info(input_pip)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30791) · [LMX adapter: image.lm2:57350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57350)

  Источник: [sokol_gfx.h:6579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6579) · [LMX adapter: image.lm2:57350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57350) · [sokol_gfx.h:6580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6580) · [LMX adapter: image.lm2:57350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57350)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_e28a815c982cbce9).

  <a id="reading-method-capi_e28a815c982cbce9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_mtl_query_sampler_info`](../../docs/core_catalog/bindings/image.lm2#L57462)

  Металл: получите внутренние object ресурсов сэмплера, созданные с помощью __bridge.

  **Форма вызова [`sg_mtl_query_sampler_info`](../../docs/core_catalog/bindings/image.lm2#L57462):**

  ```lm2
  image.gpu\sokol\sg_mtl_query_sampler_info(input_smp)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30746) · [LMX adapter: image.lm2:57456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57456)

  Источник: [sokol_gfx.h:6575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6575) · [LMX adapter: image.lm2:57456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57456) · [sokol_gfx.h:6576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6576) · [LMX adapter: image.lm2:57456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57456)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_162617a4eb23ea01).

  <a id="reading-method-capi_162617a4eb23ea01"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_mtl_query_shader_info`](../../docs/core_catalog/bindings/image.lm2#L57553)

  Металл: получите внутренние object ресурсов shader, созданные с помощью __bridge.

  **Форма вызова [`sg_mtl_query_shader_info`](../../docs/core_catalog/bindings/image.lm2#L57553):**

  ```lm2
  image.gpu\sokol\sg_mtl_query_shader_info(input_shd)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30762) · [LMX adapter: image.lm2:57547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57547)

  Источник: [sokol_gfx.h:6577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6577) · [LMX adapter: image.lm2:57547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57547) · [sokol_gfx.h:6578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6578) · [LMX adapter: image.lm2:57547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57547)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_e6cf78e8b5912925).

  <a id="reading-method-capi_e6cf78e8b5912925"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_query_backend`](../../docs/core_catalog/bindings/image.lm2#L56034)

  **Форма вызова [`sg_query_backend`](../../docs/core_catalog/bindings/image.lm2#L56034):**

  ```lm2
  image.gpu\sokol\sg_query_backend()
  ```

  **Реализация в заголовке:** [sokol_gfx.h:28827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28827) · [LMX adapter: image.lm2:56022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56022)

  Источник: [sokol_gfx.h:6340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6340) · [LMX adapter: image.lm2:56022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56022)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_96ebffc685c00a9b).

  <a id="reading-method-capi_96ebffc685c00a9b"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_query_buffer_defaults`](../../docs/core_catalog/bindings/image.lm2#L56585)

  получить структуру описания создания ресурса с заменой их значений по умолчанию

  **Форма вызова [`sg_query_buffer_defaults`](../../docs/core_catalog/bindings/image.lm2#L56585):**

  ```lm2
  image.gpu\sokol\sg_query_buffer_defaults(input_desc)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30518) · [LMX adapter: image.lm2:56579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56579)

  Источник: [sokol_gfx.h:6368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6368) · [LMX adapter: image.lm2:56579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56579) · [sokol_gfx.h:6369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6369) · [LMX adapter: image.lm2:56579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56579)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_6e6b2b4dbcd182d7).

  <a id="reading-method-capi_6e6b2b4dbcd182d7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_query_buffer_desc`](../../docs/core_catalog/bindings/image.lm2#L57061)

  получить структуры desc, соответствующие конкретному ресурсу (обратите внимание, что не все атрибуты создания могут быть предоставлены)

  **Форма вызова [`sg_query_buffer_desc`](../../docs/core_catalog/bindings/image.lm2#L57061):**

  ```lm2
  image.gpu\sokol\sg_query_buffer_desc(input_buf)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30229) · [LMX adapter: image.lm2:57055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57055)

  Источник: [sokol_gfx.h:6361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6361) · [LMX adapter: image.lm2:57055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57055) · [sokol_gfx.h:6362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6362) · [LMX adapter: image.lm2:57055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57055)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_fa304bbf38b053dd).

  <a id="reading-method-capi_fa304bbf38b053dd"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_query_buffer_info`](../../docs/core_catalog/bindings/image.lm2#L57071)

  получить информацию времени выполнения о ресурсе

  **Форма вызова [`sg_query_buffer_info`](../../docs/core_catalog/bindings/image.lm2#L57071):**

  ```lm2
  image.gpu\sokol\sg_query_buffer_info(input_buf)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30143) · [LMX adapter: image.lm2:57065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57065)

  Источник: [sokol_gfx.h:6354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6354) · [LMX adapter: image.lm2:57065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57065) · [sokol_gfx.h:6355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6355) · [LMX adapter: image.lm2:57065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57065)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_61da51dc43fb38d9).

  <a id="reading-method-capi_61da51dc43fb38d9"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_query_buffer_size`](../../docs/core_catalog/bindings/image.lm2#L57140)

  различные function запроса

  **Форма вызова [`sg_query_buffer_size`](../../docs/core_catalog/bindings/image.lm2#L57140):**

  ```lm2
  image.gpu\sokol\sg_query_buffer_size(input_buf)
  ```

  <a id="worked-capi_5c8f02a8b41b6479"></a>
  **Пример на LMX · `sg_query_buffer_size`**

  Сравним результат `sg_query_buffer_size` с порогом 16, включая саму границу.

  ```lm2
  measured :size_t image.gpu\sokol\sg_query_buffer_size(buf)
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация в заголовке:** [sokol_gfx.h:30240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30240) · [LMX adapter: image.lm2:57134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57134)

  Источник: [sokol_gfx.h:6375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6375) · [LMX adapter: image.lm2:57134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57134) · [sokol_gfx.h:6376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6376) · [LMX adapter: image.lm2:57134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57134)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_5c8f02a8b41b6479).

  <a id="reading-method-capi_5c8f02a8b41b6479"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_query_buffer_state`](../../docs/core_catalog/bindings/image.lm2#L57120)

  получить текущее состояние ресурса (INITIAL, ALLOC, VALID, FAILED, INVALID)

  **Форма вызова [`sg_query_buffer_state`](../../docs/core_catalog/bindings/image.lm2#L57120):**

  ```lm2
  image.gpu\sokol\sg_query_buffer_state(input_buf)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29293) · [LMX adapter: image.lm2:57114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57114)

  Источник: [sokol_gfx.h:6347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6347) · [LMX adapter: image.lm2:57114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57114) · [sokol_gfx.h:6348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6348) · [LMX adapter: image.lm2:57114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57114)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_4a9c4aa72e703ed4).

  <a id="reading-method-capi_4a9c4aa72e703ed4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_query_buffer_usage`](../../docs/core_catalog/bindings/image.lm2#L57080)

  **Форма вызова [`sg_query_buffer_usage`](../../docs/core_catalog/bindings/image.lm2#L57080):**

  ```lm2
  image.gpu\sokol\sg_query_buffer_usage(input_buf)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30249) · [LMX adapter: image.lm2:57075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57075)

  Источник: [sokol_gfx.h:6377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6377) · [LMX adapter: image.lm2:57075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57075)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_3fd68c8d618a2f18).

  <a id="reading-method-capi_3fd68c8d618a2f18"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_query_desc`](../../docs/core_catalog/bindings/image.lm2#L56052)

  получение информации

  **Форма вызова [`sg_query_desc`](../../docs/core_catalog/bindings/image.lm2#L56052):**

  ```lm2
  image.gpu\sokol\sg_query_desc()
  ```

  **Реализация в заголовке:** [sokol_gfx.h:28822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28822) · [LMX adapter: image.lm2:56046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56046)

  Источник: [sokol_gfx.h:6338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6338) · [LMX adapter: image.lm2:56046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56046) · [sokol_gfx.h:6339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6339) · [LMX adapter: image.lm2:56046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56046)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_9613dda770f3bdd6).

  <a id="reading-method-capi_9613dda770f3bdd6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_query_features`](../../docs/core_catalog/bindings/image.lm2#L56068)

  **Форма вызова [`sg_query_features`](../../docs/core_catalog/bindings/image.lm2#L56068):**

  ```lm2
  image.gpu\sokol\sg_query_features()
  ```

  **Реализация в заголовке:** [sokol_gfx.h:28832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28832) · [LMX adapter: image.lm2:56063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56063)

  Источник: [sokol_gfx.h:6341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6341) · [LMX adapter: image.lm2:56063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56063)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_913e3fbfef94c03a).

  <a id="reading-method-capi_913e3fbfef94c03a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_query_image_defaults`](../../docs/core_catalog/bindings/image.lm2#L56645)

  **Форма вызова [`sg_query_image_defaults`](../../docs/core_catalog/bindings/image.lm2#L56645):**

  ```lm2
  image.gpu\sokol\sg_query_image_defaults(input_desc)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30523) · [LMX adapter: image.lm2:56640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56640)

  Источник: [sokol_gfx.h:6370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6370) · [LMX adapter: image.lm2:56640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56640)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_b951bb50119e04fe).

  <a id="reading-method-capi_b951bb50119e04fe"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_query_image_desc`](../../docs/core_catalog/bindings/image.lm2#L57242)

  **Форма вызова [`sg_query_image_desc`](../../docs/core_catalog/bindings/image.lm2#L57242):**

  ```lm2
  image.gpu\sokol\sg_query_image_desc(input_img)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30259) · [LMX adapter: image.lm2:57237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57237)

  Источник: [sokol_gfx.h:6363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6363) · [LMX adapter: image.lm2:57237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57237)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_e4947bc504af194f).

  <a id="reading-method-capi_e4947bc504af194f"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_query_image_height`](../../docs/core_catalog/bindings/image.lm2#L57193)

  **Форма вызова [`sg_query_image_height`](../../docs/core_catalog/bindings/image.lm2#L57193):**

  ```lm2
  image.gpu\sokol\sg_query_image_height(input_img)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30294) · [LMX adapter: image.lm2:57188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57188)

  Источник: [sokol_gfx.h:6380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6380) · [LMX adapter: image.lm2:57188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57188)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_564f665e6e2ecc4a).

  <a id="reading-method-capi_564f665e6e2ecc4a"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_query_image_info`](../../docs/core_catalog/bindings/image.lm2#L57251)

  **Форма вызова [`sg_query_image_info`](../../docs/core_catalog/bindings/image.lm2#L57251):**

  ```lm2
  image.gpu\sokol\sg_query_image_info(input_img)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30162) · [LMX adapter: image.lm2:57246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57246)

  Источник: [sokol_gfx.h:6356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6356) · [LMX adapter: image.lm2:57246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57246)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_21c6f9d19c389527).

  <a id="reading-method-capi_21c6f9d19c389527"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_query_image_num_mipmaps`](../../docs/core_catalog/bindings/image.lm2#L57198)

  **Форма вызова [`sg_query_image_num_mipmaps`](../../docs/core_catalog/bindings/image.lm2#L57198):**

  ```lm2
  image.gpu\sokol\sg_query_image_num_mipmaps(input_img)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30312) · [LMX adapter: image.lm2:57188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57188)

  Источник: [sokol_gfx.h:6382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6382) · [LMX adapter: image.lm2:57188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57188)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_d1cebd2b262780ed).

  <a id="reading-method-capi_d1cebd2b262780ed"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_query_image_num_slices`](../../docs/core_catalog/bindings/image.lm2#L57203)

  **Форма вызова [`sg_query_image_num_slices`](../../docs/core_catalog/bindings/image.lm2#L57203):**

  ```lm2
  image.gpu\sokol\sg_query_image_num_slices(input_img)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30303) · [LMX adapter: image.lm2:57188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57188)

  Источник: [sokol_gfx.h:6381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6381) · [LMX adapter: image.lm2:57188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57188)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_933752c1400a4b03).

  <a id="reading-method-capi_933752c1400a4b03"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_query_image_pixelformat`](../../docs/core_catalog/bindings/image.lm2#L57288)

  **Форма вызова [`sg_query_image_pixelformat`](../../docs/core_catalog/bindings/image.lm2#L57288):**

  ```lm2
  image.gpu\sokol\sg_query_image_pixelformat(input_img)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30321) · [LMX adapter: image.lm2:57283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57283)

  Источник: [sokol_gfx.h:6383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6383) · [LMX adapter: image.lm2:57283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57283)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_76696e2c84d4b194).

  <a id="reading-method-capi_76696e2c84d4b194"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_query_image_sample_count`](../../docs/core_catalog/bindings/image.lm2#L57208)

  **Форма вызова [`sg_query_image_sample_count`](../../docs/core_catalog/bindings/image.lm2#L57208):**

  ```lm2
  image.gpu\sokol\sg_query_image_sample_count(input_img)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30340) · [LMX adapter: image.lm2:57188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57188)

  Источник: [sokol_gfx.h:6385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6385) · [LMX adapter: image.lm2:57188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57188)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_786b8c8ae07c9c6c).

  <a id="reading-method-capi_786b8c8ae07c9c6c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_query_image_state`](../../docs/core_catalog/bindings/image.lm2#L57297)

  **Форма вызова [`sg_query_image_state`](../../docs/core_catalog/bindings/image.lm2#L57297):**

  ```lm2
  image.gpu\sokol\sg_query_image_state(input_img)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29300) · [LMX adapter: image.lm2:57292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57292)

  Источник: [sokol_gfx.h:6349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6349) · [LMX adapter: image.lm2:57292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57292)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_065896f5dcd47084).

  <a id="reading-method-capi_065896f5dcd47084"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_query_image_type`](../../docs/core_catalog/bindings/image.lm2#L57260)

  **Форма вызова [`sg_query_image_type`](../../docs/core_catalog/bindings/image.lm2#L57260):**

  ```lm2
  image.gpu\sokol\sg_query_image_type(input_img)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30276) · [LMX adapter: image.lm2:57255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57255)

  Источник: [sokol_gfx.h:6378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6378) · [LMX adapter: image.lm2:57255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57255)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_9d6bc21efdc59f13).

  <a id="reading-method-capi_9d6bc21efdc59f13"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_query_image_usage`](../../docs/core_catalog/bindings/image.lm2#L57269)

  **Форма вызова [`sg_query_image_usage`](../../docs/core_catalog/bindings/image.lm2#L57269):**

  ```lm2
  image.gpu\sokol\sg_query_image_usage(input_img)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30330) · [LMX adapter: image.lm2:57264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57264)

  Источник: [sokol_gfx.h:6384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6384) · [LMX adapter: image.lm2:57264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57264)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_c0bed83970093b06).

  <a id="reading-method-capi_c0bed83970093b06"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_query_image_width`](../../docs/core_catalog/bindings/image.lm2#L57213)

  **Форма вызова [`sg_query_image_width`](../../docs/core_catalog/bindings/image.lm2#L57213):**

  ```lm2
  image.gpu\sokol\sg_query_image_width(input_img)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30285) · [LMX adapter: image.lm2:57188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57188)

  Источник: [sokol_gfx.h:6379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6379) · [LMX adapter: image.lm2:57188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57188)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_31409ce0de6bd272).

  <a id="reading-method-capi_31409ce0de6bd272"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_query_limits`](../../docs/core_catalog/bindings/image.lm2#L56084)

  **Форма вызова [`sg_query_limits`](../../docs/core_catalog/bindings/image.lm2#L56084):**

  ```lm2
  image.gpu\sokol\sg_query_limits()
  ```

  **Реализация в заголовке:** [sokol_gfx.h:28837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28837) · [LMX adapter: image.lm2:56079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56079)

  Источник: [sokol_gfx.h:6342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6342) · [LMX adapter: image.lm2:56079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56079)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_9bc61ae1ed089dff).

  <a id="reading-method-capi_9bc61ae1ed089dff"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_query_pass_state`](../../docs/core_catalog/bindings/image.lm2#L56092)

  **Форма вызова [`sg_query_pass_state`](../../docs/core_catalog/bindings/image.lm2#L56092):**

  ```lm2
  image.gpu\sokol\sg_query_pass_state()
  ```

  **Реализация в заголовке:** [sokol_gfx.h:28879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28879) · [LMX adapter: image.lm2:56087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56087)

  Источник: [sokol_gfx.h:6346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6346) · [LMX adapter: image.lm2:56087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56087)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_061c11473983e06d).

  <a id="reading-method-capi_061c11473983e06d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_query_pipeline_defaults`](../../docs/core_catalog/bindings/image.lm2#L56674)

  **Форма вызова [`sg_query_pipeline_defaults`](../../docs/core_catalog/bindings/image.lm2#L56674):**

  ```lm2
  image.gpu\sokol\sg_query_pipeline_defaults(input_desc)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30538) · [LMX adapter: image.lm2:56669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56669)

  Источник: [sokol_gfx.h:6373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6373) · [LMX adapter: image.lm2:56669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56669)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_f2371f69f8d7835c).

  <a id="reading-method-capi_f2371f69f8d7835c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_query_pipeline_desc`](../../docs/core_catalog/bindings/image.lm2#L57365)

  **Форма вызова [`sg_query_pipeline_desc`](../../docs/core_catalog/bindings/image.lm2#L57365):**

  ```lm2
  image.gpu\sokol\sg_query_pipeline_desc(input_pip)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30449) · [LMX adapter: image.lm2:57360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57360)

  Источник: [sokol_gfx.h:6366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6366) · [LMX adapter: image.lm2:57360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57360)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_d8f6a556e966b528).

  <a id="reading-method-capi_d8f6a556e966b528"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_query_pipeline_info`](../../docs/core_catalog/bindings/image.lm2#L57374)

  **Форма вызова [`sg_query_pipeline_info`](../../docs/core_catalog/bindings/image.lm2#L57374):**

  ```lm2
  image.gpu\sokol\sg_query_pipeline_info(input_pip)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30205) · [LMX adapter: image.lm2:57369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57369)

  Источник: [sokol_gfx.h:6359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6359) · [LMX adapter: image.lm2:57369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57369)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_900be839f7954ef4).

  <a id="reading-method-capi_900be839f7954ef4"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_query_pipeline_state`](../../docs/core_catalog/bindings/image.lm2#L57383)

  **Форма вызова [`sg_query_pipeline_state`](../../docs/core_catalog/bindings/image.lm2#L57383):**

  ```lm2
  image.gpu\sokol\sg_query_pipeline_state(input_pip)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29321) · [LMX adapter: image.lm2:57378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57378)

  Источник: [sokol_gfx.h:6352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6352) · [LMX adapter: image.lm2:57378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57378)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_eeb94ad81af68dff).

  <a id="reading-method-capi_eeb94ad81af68dff"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_query_pixelformat`](../../docs/core_catalog/bindings/image.lm2#L57431)

  **Форма вызова [`sg_query_pixelformat`](../../docs/core_catalog/bindings/image.lm2#L57431):**

  ```lm2
  image.gpu\sokol\sg_query_pixelformat(input_fmt)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:28842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28842) · [LMX adapter: image.lm2:57426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57426)

  Источник: [sokol_gfx.h:6343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6343) · [LMX adapter: image.lm2:57426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57426) · [sokol_gfx.h:6343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6343) · [LMX adapter: image.lm2:57426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57426)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_fcd263ed2a9fb8d1).

  <a id="reading-method-capi_fcd263ed2a9fb8d1"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_query_row_pitch`](../../docs/core_catalog/bindings/image.lm2#L55406)

  **Форма вызова [`sg_query_row_pitch`](../../docs/core_catalog/bindings/image.lm2#L55406):**

  ```lm2
  image.gpu\sokol\sg_query_row_pitch(input_fmt input_width input_row_align_bytes)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:28863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28863) · [LMX adapter: image.lm2:55398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55398)

  Источник: [sokol_gfx.h:6344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6344) · [LMX adapter: image.lm2:55398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55398) · [sokol_gfx.h:6344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6344) · [LMX adapter: image.lm2:55398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55398)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_7c32289d09b49221).

  <a id="reading-method-capi_7c32289d09b49221"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_query_sampler_defaults`](../../docs/core_catalog/bindings/image.lm2#L56703)

  **Форма вызова [`sg_query_sampler_defaults`](../../docs/core_catalog/bindings/image.lm2#L56703):**

  ```lm2
  image.gpu\sokol\sg_query_sampler_defaults(input_desc)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30528) · [LMX adapter: image.lm2:56698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56698)

  Источник: [sokol_gfx.h:6371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6371) · [LMX adapter: image.lm2:56698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56698)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_c997d99414742128).

  <a id="reading-method-capi_c997d99414742128"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_query_sampler_desc`](../../docs/core_catalog/bindings/image.lm2#L57480)

  **Форма вызова [`sg_query_sampler_desc`](../../docs/core_catalog/bindings/image.lm2#L57480):**

  ```lm2
  image.gpu\sokol\sg_query_sampler_desc(input_smp)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30381) · [LMX adapter: image.lm2:57475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57475)

  Источник: [sokol_gfx.h:6364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6364) · [LMX adapter: image.lm2:57475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57475)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_2abd81d11c132762).

  <a id="reading-method-capi_2abd81d11c132762"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_query_sampler_info`](../../docs/core_catalog/bindings/image.lm2#L57489)

  **Форма вызова [`sg_query_sampler_info`](../../docs/core_catalog/bindings/image.lm2#L57489):**

  ```lm2
  image.gpu\sokol\sg_query_sampler_info(input_smp)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30181) · [LMX adapter: image.lm2:57484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57484)

  Источник: [sokol_gfx.h:6357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6357) · [LMX adapter: image.lm2:57484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57484)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_f2ef24c365f1d6a2).

  <a id="reading-method-capi_f2ef24c365f1d6a2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_query_sampler_state`](../../docs/core_catalog/bindings/image.lm2#L57471)

  **Форма вызова [`sg_query_sampler_state`](../../docs/core_catalog/bindings/image.lm2#L57471):**

  ```lm2
  image.gpu\sokol\sg_query_sampler_state(input_smp)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29307) · [LMX adapter: image.lm2:57466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57466)

  Источник: [sokol_gfx.h:6350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6350) · [LMX adapter: image.lm2:57466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57466)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_80338e7d46326010).

  <a id="reading-method-capi_80338e7d46326010"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_query_shader_defaults`](../../docs/core_catalog/bindings/image.lm2#L56722)

  **Форма вызова [`sg_query_shader_defaults`](../../docs/core_catalog/bindings/image.lm2#L56722):**

  ```lm2
  image.gpu\sokol\sg_query_shader_defaults(input_desc)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30533) · [LMX adapter: image.lm2:56717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56717)

  Источник: [sokol_gfx.h:6372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6372) · [LMX adapter: image.lm2:56717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56717)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_76f367949bbaf742).

  <a id="reading-method-capi_76f367949bbaf742"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_query_shader_desc`](../../docs/core_catalog/bindings/image.lm2#L57571)

  **Форма вызова [`sg_query_shader_desc`](../../docs/core_catalog/bindings/image.lm2#L57571):**

  ```lm2
  image.gpu\sokol\sg_query_shader_desc(input_shd)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30401) · [LMX adapter: image.lm2:57566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57566)

  Источник: [sokol_gfx.h:6365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6365) · [LMX adapter: image.lm2:57566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57566)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_d0fff3c59ed04ae2).

  <a id="reading-method-capi_d0fff3c59ed04ae2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_query_shader_info`](../../docs/core_catalog/bindings/image.lm2#L57580)

  **Форма вызова [`sg_query_shader_info`](../../docs/core_catalog/bindings/image.lm2#L57580):**

  ```lm2
  image.gpu\sokol\sg_query_shader_info(input_shd)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30193) · [LMX adapter: image.lm2:57575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57575)

  Источник: [sokol_gfx.h:6358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6358) · [LMX adapter: image.lm2:57575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57575)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_3a41ca370044b6e0).

  <a id="reading-method-capi_3a41ca370044b6e0"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_query_shader_state`](../../docs/core_catalog/bindings/image.lm2#L57562)

  **Форма вызова [`sg_query_shader_state`](../../docs/core_catalog/bindings/image.lm2#L57562):**

  ```lm2
  image.gpu\sokol\sg_query_shader_state(input_shd)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29314) · [LMX adapter: image.lm2:57557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57557)

  Источник: [sokol_gfx.h:6351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6351) · [LMX adapter: image.lm2:57557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57557)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_d7f5a8a008c9a185).

  <a id="reading-method-capi_d7f5a8a008c9a185"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_query_stats`](../../docs/core_catalog/bindings/image.lm2#L56124)

  **Форма вызова [`sg_query_stats`](../../docs/core_catalog/bindings/image.lm2#L56124):**

  ```lm2
  image.gpu\sokol\sg_query_stats()
  ```

  **Реализация в заголовке:** [sokol_gfx.h:28890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28890) · [LMX adapter: image.lm2:56119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56119)

  Источник: [sokol_gfx.h:6426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6426) · [LMX adapter: image.lm2:56119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56119)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_eb5a4dfea3f81055).

  <a id="reading-method-capi_eb5a4dfea3f81055"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_query_surface_pitch`](../../docs/core_catalog/bindings/image.lm2#L55420)

  **Форма вызова [`sg_query_surface_pitch`](../../docs/core_catalog/bindings/image.lm2#L55420):**

  ```lm2
  image.gpu\sokol\sg_query_surface_pitch(input_fmt input_width input_height input_row_align_bytes)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:28871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-28871) · [LMX adapter: image.lm2:55411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55411)

  Источник: [sokol_gfx.h:6345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6345) · [LMX adapter: image.lm2:55411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55411) · [sokol_gfx.h:6345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6345) · [LMX adapter: image.lm2:55411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55411)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_bcce3b9a755db941).

  <a id="reading-method-capi_bcce3b9a755db941"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_query_view_buffer`](../../docs/core_catalog/bindings/image.lm2#L57623)

  **Форма вызова [`sg_query_view_buffer`](../../docs/core_catalog/bindings/image.lm2#L57623):**

  ```lm2
  image.gpu\sokol\sg_query_view_buffer(input_view)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30371) · [LMX adapter: image.lm2:57618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57618)

  Источник: [sokol_gfx.h:6388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6388) · [LMX adapter: image.lm2:57618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57618)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_2821b2e6acdc58e6).

  <a id="reading-method-capi_2821b2e6acdc58e6"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_query_view_defaults`](../../docs/core_catalog/bindings/image.lm2#L56751)

  **Форма вызова [`sg_query_view_defaults`](../../docs/core_catalog/bindings/image.lm2#L56751):**

  ```lm2
  image.gpu\sokol\sg_query_view_defaults(input_desc)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30543) · [LMX adapter: image.lm2:56746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56746)

  Источник: [sokol_gfx.h:6374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6374) · [LMX adapter: image.lm2:56746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56746)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_8104266ae14e5ce7).

  <a id="reading-method-capi_8104266ae14e5ce7"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_query_view_desc`](../../docs/core_catalog/bindings/image.lm2#L57670)

  **Форма вызова [`sg_query_view_desc`](../../docs/core_catalog/bindings/image.lm2#L57670):**

  ```lm2
  image.gpu\sokol\sg_query_view_desc(input_view)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30474) · [LMX adapter: image.lm2:57665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57665)

  Источник: [sokol_gfx.h:6367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6367) · [LMX adapter: image.lm2:57665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57665)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_354565194343c7fb).

  <a id="reading-method-capi_354565194343c7fb"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_query_view_image`](../../docs/core_catalog/bindings/image.lm2#L57652)

  **Форма вызова [`sg_query_view_image`](../../docs/core_catalog/bindings/image.lm2#L57652):**

  ```lm2
  image.gpu\sokol\sg_query_view_image(input_view)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30360) · [LMX adapter: image.lm2:57647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57647)

  Источник: [sokol_gfx.h:6387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6387) · [LMX adapter: image.lm2:57647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57647)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_f4f3db78824f8e54).

  <a id="reading-method-capi_f4f3db78824f8e54"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_query_view_info`](../../docs/core_catalog/bindings/image.lm2#L57679)

  **Форма вызова [`sg_query_view_info`](../../docs/core_catalog/bindings/image.lm2#L57679):**

  ```lm2
  image.gpu\sokol\sg_query_view_info(input_view)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30217) · [LMX adapter: image.lm2:57674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57674)

  Источник: [sokol_gfx.h:6360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6360) · [LMX adapter: image.lm2:57674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57674)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_b2bb3e0e7a6c446c).

  <a id="reading-method-capi_b2bb3e0e7a6c446c"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_query_view_state`](../../docs/core_catalog/bindings/image.lm2#L57661)

  **Форма вызова [`sg_query_view_state`](../../docs/core_catalog/bindings/image.lm2#L57661):**

  ```lm2
  image.gpu\sokol\sg_query_view_state(input_view)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:29328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-29328) · [LMX adapter: image.lm2:57656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57656)

  Источник: [sokol_gfx.h:6353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6353) · [LMX adapter: image.lm2:57656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57656)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_8b18b6daf69b9996).

  <a id="reading-method-capi_8b18b6daf69b9996"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_query_view_type`](../../docs/core_catalog/bindings/image.lm2#L57688)

  **Форма вызова [`sg_query_view_type`](../../docs/core_catalog/bindings/image.lm2#L57688):**

  ```lm2
  image.gpu\sokol\sg_query_view_type(input_view)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30349) · [LMX adapter: image.lm2:57683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57683)

  Источник: [sokol_gfx.h:6386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6386) · [LMX adapter: image.lm2:57683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57683)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_6a915d035def106d).

  <a id="reading-method-capi_6a915d035def106d"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_wgpu_query_buffer_info`](../../docs/core_catalog/bindings/image.lm2#L57130)

  WebGPU: получить object ресурсов внутреннего buffer

  **Форма вызова [`sg_wgpu_query_buffer_info`](../../docs/core_catalog/bindings/image.lm2#L57130):**

  ```lm2
  image.gpu\sokol\sg_wgpu_query_buffer_info(input_buf)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30850) · [LMX adapter: image.lm2:57124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57124)

  Источник: [sokol_gfx.h:6592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6592) · [LMX adapter: image.lm2:57124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57124) · [sokol_gfx.h:6593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6593) · [LMX adapter: image.lm2:57124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57124)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_18305fb882b7ad49).

  <a id="reading-method-capi_18305fb882b7ad49"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_wgpu_query_image_info`](../../docs/core_catalog/bindings/image.lm2#L57307)

  WebGPU: получить внутренние object ресурсов изображения

  **Форма вызова [`sg_wgpu_query_image_info`](../../docs/core_catalog/bindings/image.lm2#L57307):**

  ```lm2
  image.gpu\sokol\sg_wgpu_query_image_info(input_img)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30864) · [LMX adapter: image.lm2:57301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57301)

  Источник: [sokol_gfx.h:6594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6594) · [LMX adapter: image.lm2:57301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57301) · [sokol_gfx.h:6595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6595) · [LMX adapter: image.lm2:57301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57301)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_4b55d9ca865250f0).

  <a id="reading-method-capi_4b55d9ca865250f0"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_wgpu_query_pipeline_info`](../../docs/core_catalog/bindings/image.lm2#L57393)

  WebGPU: получение object ресурсов внутреннего конвейера

  **Форма вызова [`sg_wgpu_query_pipeline_info`](../../docs/core_catalog/bindings/image.lm2#L57393):**

  ```lm2
  image.gpu\sokol\sg_wgpu_query_pipeline_info(input_pip)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30908) · [LMX adapter: image.lm2:57387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57387)

  Источник: [sokol_gfx.h:6600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6600) · [LMX adapter: image.lm2:57387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57387) · [sokol_gfx.h:6601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6601) · [LMX adapter: image.lm2:57387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57387)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_c0878d80c07b28f0).

  <a id="reading-method-capi_c0878d80c07b28f0"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_wgpu_query_sampler_info`](../../docs/core_catalog/bindings/image.lm2#L57499)

  WebGPU: получить внутренние object ресурсов сэмплера

  **Форма вызова [`sg_wgpu_query_sampler_info`](../../docs/core_catalog/bindings/image.lm2#L57499):**

  ```lm2
  image.gpu\sokol\sg_wgpu_query_sampler_info(input_smp)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30878) · [LMX adapter: image.lm2:57493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57493)

  Источник: [sokol_gfx.h:6596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6596) · [LMX adapter: image.lm2:57493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57493) · [sokol_gfx.h:6597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6597) · [LMX adapter: image.lm2:57493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57493)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_3943318bf9880b17).

  <a id="reading-method-capi_3943318bf9880b17"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_wgpu_query_shader_info`](../../docs/core_catalog/bindings/image.lm2#L57590)

  WebGPU: получить внутренние object ресурсов shader

  **Форма вызова [`sg_wgpu_query_shader_info`](../../docs/core_catalog/bindings/image.lm2#L57590):**

  ```lm2
  image.gpu\sokol\sg_wgpu_query_shader_info(input_shd)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30892) · [LMX adapter: image.lm2:57584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57584)

  Источник: [sokol_gfx.h:6598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6598) · [LMX adapter: image.lm2:57584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57584) · [sokol_gfx.h:6599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6599) · [LMX adapter: image.lm2:57584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57584)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_40f5fd03c87f1157).

  <a id="reading-method-capi_40f5fd03c87f1157"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_wgpu_query_view_info`](../../docs/core_catalog/bindings/image.lm2#L57698)

  WebGPU: получить object ресурсов внутреннего представления

  **Форма вызова [`sg_wgpu_query_view_info`](../../docs/core_catalog/bindings/image.lm2#L57698):**

  ```lm2
  image.gpu\sokol\sg_wgpu_query_view_info(input_view)
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30923) · [LMX adapter: image.lm2:57692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57692)

  Источник: [sokol_gfx.h:6602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6602) · [LMX adapter: image.lm2:57692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57692) · [sokol_gfx.h:6603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6603) · [LMX adapter: image.lm2:57692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-57692)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_f0a3959dd25d13c2).

  <a id="reading-method-capi_f0a3959dd25d13c2"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-queries-settings"></a>
### Параметры и состояние query

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `id`, `object`, `target`, `queryType`, `pname` | Query/объект и выбранный вид измерения или свойство. |
| `param`, `buffer`, `count` | Выходное значение/массив и ёмкость массива. |
| `name`, `tagId`, `tagString` | Идентификатор/имя тега измерения и его строковое описание. |

- [`image.gpu\glQueryObjectParameteruiAMD`](../../docs/core_catalog/bindings/image.lm2#L22769)

  **Форма вызова [`glQueryObjectParameteruiAMD`](../../docs/core_catalog/bindings/image.lm2#L22769):**

  ```lm2
  image.gpu\sdl\glQueryObjectParameteruiAMD(input_target input_id input_pname input_param)
  ```

  Источник: [SDL_opengl_glext.h:5949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-5949) · [LMX adapter: image.lm2:22758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22758) · [gl.xml:1](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3f0f3c00411d6d55).

  <a id="reading-method-capi_3f0f3c00411d6d55"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glQueryResourceNV`](../../docs/core_catalog/bindings/image.lm2#L20101)

  **Форма вызова [`glQueryResourceNV`](../../docs/core_catalog/bindings/image.lm2#L20101):**

  ```lm2
  image.gpu\sdl\glQueryResourceNV(input_queryType input_tagId input_count input_buffer)
  ```

  Источник: [SDL_opengl_glext.h:11199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11199) · [LMX adapter: image.lm2:20090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-20090) · [gl.xml:22150](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22150)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9a6317bd97ea766e).

  <a id="reading-method-capi_9a6317bd97ea766e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glQueryResourceTagNV`](../../docs/core_catalog/bindings/image.lm2#L28189)

  **Форма вызова [`glQueryResourceTagNV`](../../docs/core_catalog/bindings/image.lm2#L28189):**

  ```lm2
  image.gpu\sdl\glQueryResourceTagNV(input_tagId input_tagString)
  ```

  Источник: [SDL_opengl_glext.h:11211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-11211) · [LMX adapter: image.lm2:28182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-28182) · [gl.xml:22157](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L22157)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_62959aeffa71e016).

  <a id="reading-method-capi_62959aeffa71e016"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\glTestObjectAPPLE`](../../docs/core_catalog/bindings/image.lm2#L22267)

  **Форма вызова [`glTestObjectAPPLE`](../../docs/core_catalog/bindings/image.lm2#L22267):**

  ```lm2
  image.gpu\sdl\glTestObjectAPPLE(input_object input_name)
  ```

  <a id="worked-capi_1d7faf29bd9b1386"></a>
  **Пример на LMX · `glTestObjectAPPLE`**

  Соберём входные данные для `glTestObjectAPPLE` в одном описании метода.

  ```lm2
  ReadGlTestObjectAPPLE:
      object :image.gpu\sdl\GLenum
      name :image.gpu\sdl\GLuint
      return: image.gpu\sdl\GLAPI_GLboolean_APIENTRY
      run:
          return: image.gpu\sdl\glTestObjectAPPLE(object name)
  ```

  При вызове `run` получим значение типа `GLAPI_GLboolean_APIENTRY`. Его можно передать следующему методу с таким же типом входа.

  Источник: [SDL_opengl_glext.h:6161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_opengl_glext.h&lang=ru#line-6161) · [LMX adapter: image.lm2:22260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-22260) · [gl.xml:23854](https://github.com/KhronosGroup/OpenGL-Registry/blob/6af574a14089ccfee87efe230ebcdd8742859813/xml/gl.xml#L23854)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1d7faf29bd9b1386).

  <a id="reading-method-capi_1d7faf29bd9b1386"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

<a id="family-queries-statistics"></a>
### Включение сбора статистики

**Аргументы**

Аргументов нет: методы включают, отключают или проверяют сбор статистики кадров в текущем контексте Sokol.

- [`image.gpu\sg_disable_stats`](../../docs/core_catalog/bindings/image.lm2#L56277)

  **Форма вызова [`sg_disable_stats`](../../docs/core_catalog/bindings/image.lm2#L56277):**

  ```lm2
  image.gpu\sokol\sg_disable_stats()
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30134) · [LMX adapter: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

  Источник: [sokol_gfx.h:6424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6424) · [LMX adapter: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_4ae8db1f0b6a6dd8).

  <a id="reading-method-capi_4ae8db1f0b6a6dd8"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_enable_stats`](../../docs/core_catalog/bindings/image.lm2#L56283)

  фрейм и общая статистика

  **Форма вызова [`sg_enable_stats`](../../docs/core_catalog/bindings/image.lm2#L56283):**

  ```lm2
  image.gpu\sokol\sg_enable_stats()
  ```

  **Реализация в заголовке:** [sokol_gfx.h:30129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30129) · [LMX adapter: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

  Источник: [sokol_gfx.h:6422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6422) · [LMX adapter: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186) · [sokol_gfx.h:6423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6423) · [LMX adapter: image.lm2:56186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-56186)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_0f85543de587714e).

  <a id="reading-method-capi_0f85543de587714e"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

- [`image.gpu\sg_stats_enabled`](../../docs/core_catalog/bindings/image.lm2#L55894)

  **Форма вызова [`sg_stats_enabled`](../../docs/core_catalog/bindings/image.lm2#L55894):**

  ```lm2
  image.gpu\sokol\sg_stats_enabled()
  ```

  <a id="worked-capi_51fd64087da44d49"></a>
  **Пример на LMX · `sg_stats_enabled`**

  Сохраним ответ `sg_stats_enabled` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool image.gpu\sokol\sg_stats_enabled()
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация в заголовке:** [sokol_gfx.h:30139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-30139) · [LMX adapter: image.lm2:55830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55830)

  Источник: [sokol_gfx.h:6425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsokol%2Fsokol_gfx.h&lang=ru#line-6425) · [LMX adapter: image.lm2:55830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-55830)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_51fd64087da44d49).

  <a id="reading-method-capi_51fd64087da44d49"></a>

  [По теме: Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
