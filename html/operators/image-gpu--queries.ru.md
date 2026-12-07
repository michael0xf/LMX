# Запросы состояния и результатов

Запросы состояния и результатов — библиотеки SDL 3 и Sokol.

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\gpu`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Sokol | [Справка](../../docs/core_catalog/bindings/graphics_sokol.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L50695) | Окно приложения, ввод, графика и загрузка ресурсов. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L2277) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`image\gpu\glBeginConditionalRender`](../../docs/core_catalog/bindings/image.lm2#L28806)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glBeginConditionalRender(id := input_id; mode := input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1515)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a352f64d285bbe22).

- [`image\gpu\glBeginConditionalRenderNV`](../../docs/core_catalog/bindings/image.lm2#L28812)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glBeginConditionalRenderNV(id := input_id; mode := input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:10075](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10075)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_584a734106b0236a).

- [`image\gpu\glBeginConditionalRenderNVX`](../../docs/core_catalog/bindings/image.lm2#L6693)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glBeginConditionalRenderNVX(id := input_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9789](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9789)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_de699f34eff81c9e).

- [`image\gpu\glEndConditionalRender`](../../docs/core_catalog/bindings/image.lm2#L44163)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glEndConditionalRender()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_opengl_glext.h:1516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1516)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1477ea1b673c83ca).

- [`image\gpu\glEndConditionalRenderNV`](../../docs/core_catalog/bindings/image.lm2#L44168)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glEndConditionalRenderNV()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_opengl_glext.h:10076](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10076)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e1425cebcc27d767).

- [`image\gpu\glEndConditionalRenderNVX`](../../docs/core_catalog/bindings/image.lm2#L44173)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glEndConditionalRenderNVX()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_opengl_glext.h:9790](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9790)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9015068a910130a9).

<a id="family-queries-timestamps"></a>
### Временные метки и границы кадров

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `id`, `target` | Query и вид записываемой временной метки. BeginFrame/EndFrame расширения отмечают кадр без аргументов. |

- [`image\gpu\glFrameTerminatorGREMEDY`](../../docs/core_catalog/bindings/image.lm2#L44228)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glFrameTerminatorGREMEDY()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_opengl_glext.h:9392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9392)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_12bcdae4a7f90c5d).

- [`image\gpu\glQueryCounter`](../../docs/core_catalog/bindings/image.lm2#L28823)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glQueryCounter(id := input_id; target := input_target)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1884](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1884)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_09f62fe48ed27379).

- [`image\gpu\glQueryCounterEXT`](../../docs/core_catalog/bindings/image.lm2#L28834)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glQueryCounterEXT(id := input_id; target := input_target)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:1301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1301)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_304eabcb064aff79).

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

- [`image\gpu\glBeginPerfMonitorAMD`](../../docs/core_catalog/bindings/image.lm2#L7009)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glBeginPerfMonitorAMD(monitor := input_monitor)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5982](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5982)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_958f3447fbe8f0fc).

- [`image\gpu\glBeginPerfQueryINTEL`](../../docs/core_catalog/bindings/image.lm2#L7241)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glBeginPerfQueryINTEL(queryHandle := input_queryHandle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9646](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9646)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a4d1b1571e25271c).

- [`image\gpu\glCreatePerfQueryINTEL`](../../docs/core_catalog/bindings/image.lm2#L41074)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glCreatePerfQueryINTEL(queryId := input_queryId; queryHandle := input_queryHandle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9647](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9647)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a3a90baf0ea30f21).

- [`image\gpu\glDeletePerfMonitorsAMD`](../../docs/core_catalog/bindings/image.lm2#L27860)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glDeletePerfMonitorsAMD(n := input_n; monitors := input_monitors)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5980](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5980)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ff0d63e3433312ba).

- [`image\gpu\glDeletePerfQueryINTEL`](../../docs/core_catalog/bindings/image.lm2#L7246)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glDeletePerfQueryINTEL(queryHandle := input_queryHandle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9648)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_30fe5e0352fcdce6).

- [`image\gpu\glEndPerfMonitorAMD`](../../docs/core_catalog/bindings/image.lm2#L7014)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glEndPerfMonitorAMD(monitor := input_monitor)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5983)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_95c7859952e91c3b).

- [`image\gpu\glEndPerfQueryINTEL`](../../docs/core_catalog/bindings/image.lm2#L7251)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glEndPerfQueryINTEL(queryHandle := input_queryHandle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9649)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d7a97a15fe50c956).

- [`image\gpu\glGenPerfMonitorsAMD`](../../docs/core_catalog/bindings/image.lm2#L27866)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGenPerfMonitorsAMD(n := input_n; monitors := input_monitors)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5979](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5979)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c0c15ff4a8da7b3b).

- [`image\gpu\glGetFirstPerfQueryIdINTEL`](../../docs/core_catalog/bindings/image.lm2#L44492)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetFirstPerfQueryIdINTEL(queryId := input_queryId)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9650](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9650)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_935e63e3cc349c40).

- [`image\gpu\glGetInstrumentsSGIX`](../../docs/core_catalog/bindings/image.lm2#L44117)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetInstrumentsSGIX()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_opengl_glext.h:12755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12755)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_aefae7333b8ebd90).

- [`image\gpu\glGetNextPerfQueryIdINTEL`](../../docs/core_catalog/bindings/image.lm2#L41063)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetNextPerfQueryIdINTEL(queryId := input_queryId; nextQueryId := input_nextQueryId)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9651)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ef73f6a6693ea3bb).

- [`image\gpu\glGetPerfMonitorCounterDataAMD`](../../docs/core_catalog/bindings/image.lm2#L30836)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetPerfMonitorCounterDataAMD(monitor := input_monitor; pname := input_pname; dataSize := input_dataSize; data := input_data; bytesWritten := input_bytesWritten)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5984](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5984)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_32a96cbc8481d654).

- [`image\gpu\glGetPerfMonitorCounterInfoAMD`](../../docs/core_catalog/bindings/image.lm2#L38687)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetPerfMonitorCounterInfoAMD(group := input_group; counter := input_counter; pname := input_pname; data := input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5978](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5978)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8f9f968f3d1ffca3).

- [`image\gpu\glGetPerfMonitorCounterStringAMD`](../../docs/core_catalog/bindings/image.lm2#L39447)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetPerfMonitorCounterStringAMD(group := input_group; counter := input_counter; bufSize := input_bufSize; length := input_length; counterString := input_counterString)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5977)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bed1275f51ad0b59).

- [`image\gpu\glGetPerfMonitorCountersAMD`](../../docs/core_catalog/bindings/image.lm2#L41039)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetPerfMonitorCountersAMD(group := input_group; numCounters := input_numCounters; maxActiveCounters := input_maxActiveCounters; counterSize := input_counterSize; counters := input_counters)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5975](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5975)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6f90c6da301f84e7).

- [`image\gpu\glGetPerfMonitorGroupStringAMD`](../../docs/core_catalog/bindings/image.lm2#L37898)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetPerfMonitorGroupStringAMD(group := input_group; bufSize := input_bufSize; length := input_length; groupString := input_groupString)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5976](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5976)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_986d8047a39f9d40).

- [`image\gpu\glGetPerfMonitorGroupsAMD`](../../docs/core_catalog/bindings/image.lm2#L41613)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetPerfMonitorGroupsAMD(numGroups := input_numGroups; groupsSize := input_groupsSize; groups := input_groups)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5974](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5974)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c392084e0f059912).

- [`image\gpu\glGetPerfQueryDataINTEL`](../../docs/core_catalog/bindings/image.lm2#L39429)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetPerfQueryDataINTEL(queryHandle := input_queryHandle; flags := input_flags; dataSize := input_dataSize; data := input_data; bytesWritten := input_bytesWritten)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9653)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_6cb090e359336bd1).

- [`image\gpu\glGetPerfQueryIdByNameINTEL`](../../docs/core_catalog/bindings/image.lm2#L41587)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetPerfQueryIdByNameINTEL(queryName := input_queryName; queryId := input_queryId)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9654)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0c44d64e9b80c53d).

- [`image\gpu\glGetPerfQueryInfoINTEL`](../../docs/core_catalog/bindings/image.lm2#L40013)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetPerfQueryInfoINTEL(queryId := input_queryId; queryNameLength := input_queryNameLength; queryName := input_queryName; dataSize := input_dataSize; noCounters := input_noCounters; noInstances := input_noInstances; capsMask := input_capsMask)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:9655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L9655)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7b8480f8ea87fd22).

- [`image\gpu\glInstrumentsBufferSGIX`](../../docs/core_catalog/bindings/image.lm2#L27648)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glInstrumentsBufferSGIX(size := input_size; buffer := input_buffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:12756](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12756)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_283de22d6ecfa44f).

- [`image\gpu\glPollInstrumentsSGIX`](../../docs/core_catalog/bindings/image.lm2#L44458)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glPollInstrumentsSGIX(marker_p := input_marker_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:12757](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12757)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ff8a0b11f0b57220).

- [`image\gpu\glReadInstrumentsSGIX`](../../docs/core_catalog/bindings/image.lm2#L5639)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glReadInstrumentsSGIX(marker := input_marker)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:12758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12758)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1ba09f717640c72a).

- [`image\gpu\glSelectPerfMonitorCountersAMD`](../../docs/core_catalog/bindings/image.lm2#L28434)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glSelectPerfMonitorCountersAMD(monitor := input_monitor; enable := input_enable; group := input_group; numCounters := input_numCounters; counterList := input_counterList)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5981](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5981)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4e5fcf5080dfdc21).

- [`image\gpu\glStartInstrumentsSGIX`](../../docs/core_catalog/bindings/image.lm2#L44298)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glStartInstrumentsSGIX()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_opengl_glext.h:12759](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12759)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7ed05ac4bc0ddbf9).

- [`image\gpu\glStopInstrumentsSGIX`](../../docs/core_catalog/bindings/image.lm2#L5644)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glStopInstrumentsSGIX(marker := input_marker)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:12760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L12760)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_04c4c03042e24d42).

<a id="family-queries-lifetime"></a>
### Создание и удаление query

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `target` | Вид измерения, закрепляемый за создаваемым query. |
| `n`, `ids`, `id`, `tagIds` | Количество и массив идентификаторов query/тегов. Создание заполняет массив, удаление читает его. |

- [`image\gpu\glCreateQueries`](../../docs/core_catalog/bindings/image.lm2#L20554)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glCreateQueries(target := input_target; n := input_n; ids := input_ids)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3110)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5a676b15b6ec0b4c).

- [`image\gpu\glDeleteOcclusionQueriesNV`](../../docs/core_catalog/bindings/image.lm2#L27159)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glDeleteOcclusionQueriesNV(n := input_n; ids := input_ids)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:10780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10780)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cf59d4ee6a641a2d).

- [`image\gpu\glDeleteQueries`](../../docs/core_catalog/bindings/image.lm2#L27165)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glDeleteQueries(n := input_n; ids := input_ids)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:838](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L838)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7d23ebc0c56e703b).

- [`image\gpu\glDeleteQueriesARB`](../../docs/core_catalog/bindings/image.lm2#L27171)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glDeleteQueriesARB(n := input_n; ids := input_ids)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:4139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4139)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_67a646feb2528985).

- [`image\gpu\glDeleteQueriesEXT`](../../docs/core_catalog/bindings/image.lm2#L27194)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glDeleteQueriesEXT(n := input_n; ids := input_ids)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:1297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1297)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_8ffcff5d31d5ba69).

- [`image\gpu\glDeleteQueryResourceTagNV`](../../docs/core_catalog/bindings/image.lm2#L27025)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glDeleteQueryResourceTagNV(n := input_n; tagIds := input_tagIds)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11210)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d4f8edf4f880db8e).

- [`image\gpu\glGenOcclusionQueriesNV`](../../docs/core_catalog/bindings/image.lm2#L27792)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGenOcclusionQueriesNV(n := input_n; ids := input_ids)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:10779](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10779)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3a8d09652805b820).

- [`image\gpu\glGenQueries`](../../docs/core_catalog/bindings/image.lm2#L27798)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGenQueries(n := input_n; ids := input_ids)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:837](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L837)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1d43725530f00454).

- [`image\gpu\glGenQueriesARB`](../../docs/core_catalog/bindings/image.lm2#L27804)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGenQueriesARB(n := input_n; ids := input_ids)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:4138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4138)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_bf6e8caf375e8163).

- [`image\gpu\glGenQueriesEXT`](../../docs/core_catalog/bindings/image.lm2#L27827)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGenQueriesEXT(n := input_n; ids := input_ids)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:1296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1296)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b6afe8164aed4bc6).

- [`image\gpu\glGenQueryResourceTagNV`](../../docs/core_catalog/bindings/image.lm2#L27637)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGenQueryResourceTagNV(n := input_n; tagIds := input_tagIds)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11209)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2c970dc5ba08b6a0).

- [`image\gpu\glIsOcclusionQueryNV`](../../docs/core_catalog/bindings/image.lm2#L6659)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glIsOcclusionQueryNV(id := input_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:10781](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10781)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a56e5728184fdf27).

- [`image\gpu\glIsQuery`](../../docs/core_catalog/bindings/image.lm2#L6669)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glIsQuery(id := input_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:839](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L839)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ef89ccb8e442f1e3).

- [`image\gpu\glIsQueryARB`](../../docs/core_catalog/bindings/image.lm2#L6674)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glIsQueryARB(id := input_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:4140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4140)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_ee39751ed2cc461a).

- [`image\gpu\glIsQueryEXT`](../../docs/core_catalog/bindings/image.lm2#L6737)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glIsQueryEXT(id := input_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0291fc5a3a036e6b).

<a id="family-queries-measurement"></a>
### Начало и завершение измерения

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `target`, `id`, `index` | Вид измерения, query для его результата и индекс потока для индексируемых измерений. End закрывает активное измерение выбранного вида. |

- [`image\gpu\glBeginOcclusionQueryNV`](../../docs/core_catalog/bindings/image.lm2#L6698)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glBeginOcclusionQueryNV(id := input_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:10782](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10782)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_69b239b27bdfd442).

- [`image\gpu\glBeginQuery`](../../docs/core_catalog/bindings/image.lm2#L20825)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glBeginQuery(target := input_target; id := input_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L840)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2946a3754956e79d).

- [`image\gpu\glBeginQueryARB`](../../docs/core_catalog/bindings/image.lm2#L20831)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glBeginQueryARB(target := input_target; id := input_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:4141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4141)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fb0d13e81ddd6472).

- [`image\gpu\glBeginQueryEXT`](../../docs/core_catalog/bindings/image.lm2#L20860)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glBeginQueryEXT(target := input_target; id := input_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:1299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1299)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_80130c6187c27098).

- [`image\gpu\glBeginQueryIndexed`](../../docs/core_catalog/bindings/image.lm2#L21839)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glBeginQueryIndexed(target := input_target; index := input_index; id := input_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2098](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2098)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_87aa265c2f3caee2).

- [`image\gpu\glEndOcclusionQueryNV`](../../docs/core_catalog/bindings/image.lm2#L44183)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glEndOcclusionQueryNV()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SDL_opengl_glext.h:10783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10783)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f896a7798143cc90).

- [`image\gpu\glEndQuery`](../../docs/core_catalog/bindings/image.lm2#L3887)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glEndQuery(target := input_target)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:841](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L841)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_148a8f6561adc276).

- [`image\gpu\glEndQueryARB`](../../docs/core_catalog/bindings/image.lm2#L3892)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glEndQueryARB(target := input_target)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:4142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4142)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_180c13a707fb34e2).

- [`image\gpu\glEndQueryEXT`](../../docs/core_catalog/bindings/image.lm2#L3959)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glEndQueryEXT(target := input_target)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:1300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1300)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_fe32c7852bb3c8ff).

- [`image\gpu\glEndQueryIndexed`](../../docs/core_catalog/bindings/image.lm2#L20912)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glEndQueryIndexed(target := input_target; index := input_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2099)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2c1caaa0079ccb44).

<a id="family-queries-results"></a>
### Готовность и результат измерения

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `id`, `target`, `index`, `gpu` | Query/вид измерения, индекс потока и выбираемый GPU. |
| `pname`, `params` | Выбор результата либо признака готовности и выходное место для значения. |
| `buffer`, `offset` | Буфер GPU для результата и смещение результата в байтах. |

- [`image\gpu\glGetOcclusionQueryivNV`](../../docs/core_catalog/bindings/image.lm2#L32315)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetOcclusionQueryivNV(id := input_id; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:10784](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10784)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2cefe715b89b5cd4).

- [`image\gpu\glGetOcclusionQueryuivNV`](../../docs/core_catalog/bindings/image.lm2#L32763)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetOcclusionQueryuivNV(id := input_id; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:10785](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10785)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e386a51547322f9f).

- [`image\gpu\glGetQueryBufferObjecti64v`](../../docs/core_catalog/bindings/image.lm2#L38532)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetQueryBufferObjecti64v(id := input_id; buffer := input_buffer; pname := input_pname; offset := input_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3111)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_958024e94eae7738).

- [`image\gpu\glGetQueryBufferObjectiv`](../../docs/core_catalog/bindings/image.lm2#L38540)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetQueryBufferObjectiv(id := input_id; buffer := input_buffer; pname := input_pname; offset := input_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3112)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0227ae0d0dbeffc4).

- [`image\gpu\glGetQueryBufferObjectui64v`](../../docs/core_catalog/bindings/image.lm2#L38548)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetQueryBufferObjectui64v(id := input_id; buffer := input_buffer; pname := input_pname; offset := input_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3113)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_316c58cf0e239bc1).

- [`image\gpu\glGetQueryBufferObjectuiv`](../../docs/core_catalog/bindings/image.lm2#L38556)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetQueryBufferObjectuiv(id := input_id; buffer := input_buffer; pname := input_pname; offset := input_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:3114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L3114)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3a59074fd1577cb8).

- [`image\gpu\glGetQueryIndexediv`](../../docs/core_catalog/bindings/image.lm2#L21370)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetQueryIndexediv(target := input_target; index := input_index; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:2100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L2100)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_00de9c0818a2502e).

- [`image\gpu\glGetQueryObjecti64v`](../../docs/core_catalog/bindings/image.lm2#L32701)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetQueryObjecti64v(id := input_id; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1885](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1885)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_4e54387b6650cd83).

- [`image\gpu\glGetQueryObjecti64vEXT`](../../docs/core_catalog/bindings/image.lm2#L32708)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetQueryObjecti64vEXT(id := input_id; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:8992](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8992)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b735fd3d612b107a).

- [`image\gpu\glGetQueryObjectiv`](../../docs/core_catalog/bindings/image.lm2#L32329)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetQueryObjectiv(id := input_id; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:843](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L843)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_06c78cf87f6cdc85).

- [`image\gpu\glGetQueryObjectivARB`](../../docs/core_catalog/bindings/image.lm2#L32336)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetQueryObjectivARB(id := input_id; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:4144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4144)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_20985d72d4953a6f).

- [`image\gpu\glGetQueryObjectivEXT`](../../docs/core_catalog/bindings/image.lm2#L32356)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetQueryObjectivEXT(id := input_id; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:1303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1303)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b5dd087352404930).

- [`image\gpu\glGetQueryObjectui64v`](../../docs/core_catalog/bindings/image.lm2#L32883)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetQueryObjectui64v(id := input_id; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:1886](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L1886)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_dd631c85eb5925f1).

- [`image\gpu\glGetQueryObjectui64vEXT`](../../docs/core_catalog/bindings/image.lm2#L32890)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetQueryObjectui64vEXT(id := input_id; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:8993](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L8993)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_b71f670cf8a62d85).

- [`image\gpu\glGetQueryObjectuiv`](../../docs/core_catalog/bindings/image.lm2#L32770)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetQueryObjectuiv(id := input_id; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:844](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L844)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_229ebe16c1d64647).

- [`image\gpu\glGetQueryObjectuivARB`](../../docs/core_catalog/bindings/image.lm2#L32777)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetQueryObjectuivARB(id := input_id; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:4145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4145)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_38a77883db918d75).

- [`image\gpu\glGetQueryObjectuivEXT`](../../docs/core_catalog/bindings/image.lm2#L32790)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetQueryObjectuivEXT(id := input_id; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:1304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1304)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_695e4a2a7608c60c).

- [`image\gpu\glGetQueryiv`](../../docs/core_catalog/bindings/image.lm2#L16022)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetQueryiv(target := input_target; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:842](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L842)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_632c1c680bb0f1b4).

- [`image\gpu\glGetQueryivARB`](../../docs/core_catalog/bindings/image.lm2#L16029)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetQueryivARB(target := input_target; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:4143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L4143)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a1cca864317faa61).

- [`image\gpu\glGetQueryivEXT`](../../docs/core_catalog/bindings/image.lm2#L16118)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glGetQueryivEXT(target := input_target; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengles2_gl2ext.h:1302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengles2_gl2ext.h#L1302)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a032f9c1334c955a).

- [`image\gpu\glMulticastGetQueryObjecti64vNV`](../../docs/core_catalog/bindings/image.lm2#L38819)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glMulticastGetQueryObjecti64vNV(gpu := input_gpu; id := input_id; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:10457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10457)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_2aee12e54ff13439).

- [`image\gpu\glMulticastGetQueryObjectivNV`](../../docs/core_catalog/bindings/image.lm2#L38735)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glMulticastGetQueryObjectivNV(gpu := input_gpu; id := input_id; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:10455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10455)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_738df7317f13c77a).

- [`image\gpu\glMulticastGetQueryObjectui64vNV`](../../docs/core_catalog/bindings/image.lm2#L38866)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glMulticastGetQueryObjectui64vNV(gpu := input_gpu; id := input_id; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:10458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10458)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a5d47fcb58c0e9b3).

- [`image\gpu\glMulticastGetQueryObjectuivNV`](../../docs/core_catalog/bindings/image.lm2#L38850)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glMulticastGetQueryObjectuivNV(gpu := input_gpu; id := input_id; pname := input_pname; params := input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:10456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L10456)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_d7266dcb26ee5029).

<a id="family-queries-resource-state"></a>
### Состояние и описание ресурсов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `buf`, `cb`, `fb`, `img`, `pip`, `shd`, `smp`, `view` | Буфер, framebuffer, изображение, pipeline, shader, sampler или view, состояние которого читается. |
| `desc` | Описание, для которого вычисляются значения по умолчанию. |
| `fmt`, `width`, `height`, `row_align_bytes` | Формат пикселей, размеры изображения и требуемое выравнивание строк в байтах при расчёте pitch. |

- [`image\gpu\scb_query_cmdbuf_info`](../../docs/core_catalog/bindings/image.lm2#L51317)

  запросить свойства текущего командного buffer

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\scb_query_cmdbuf_info(cb := input_cb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_cmdbuf.h:444](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L444) · [sokol_cmdbuf.h:445](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L445)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_838140879eaa6e1a).

- [`image\gpu\scb_query_cmdbuf_state`](../../docs/core_catalog/bindings/image.lm2#L51327)

  состояние ресурса command buffer запроса (действительно, неудачно, недействительно)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\scb_query_cmdbuf_state(cb := input_cb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_cmdbuf.h:442](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L442) · [sokol_cmdbuf.h:443](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_cmdbuf.h#L443)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_7ecd18d74d578286).

- [`image\gpu\sfb_query_framebuffer_desc`](../../docs/core_catalog/bindings/image.lm2#L51378)

  запросить описание framebuffer с исправленными значениями по умолчанию

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sfb_query_framebuffer_desc(fb := input_fb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_framebuffer.h:553](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L553) · [sokol_framebuffer.h:554](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L554)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_46973499858fb29b).

- [`image\gpu\sfb_query_framebuffer_info`](../../docs/core_catalog/bindings/image.lm2#L51388)

  запросить текущие свойства фреймбуфера

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sfb_query_framebuffer_info(fb := input_fb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_framebuffer.h:551](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L551) · [sokol_framebuffer.h:552](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L552)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_a342b8e63fa0d465).

- [`image\gpu\sfb_query_framebuffer_state`](../../docs/core_catalog/bindings/image.lm2#L51398)

  запрос состояния ресурса framebuffer (действителен или недействителен)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sfb_query_framebuffer_state(fb := input_fb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_framebuffer.h:549](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L549) · [sokol_framebuffer.h:550](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/util/sokol_framebuffer.h#L550)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_037e1ee040cc35cc).

- [`image\gpu\sg_d3d11_query_buffer_info`](../../docs/core_catalog/bindings/image.lm2#L51496)

  D3D11: получить object ресурсов внутреннего buffer.

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_d3d11_query_buffer_info(buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6550](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6550) · [sokol_gfx.h:6551](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6551)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_50a0653fa3bea8e9).

- [`image\gpu\sg_d3d11_query_image_info`](../../docs/core_catalog/bindings/image.lm2#L51600)

  D3D11: получить внутренние object ресурсов изображения.

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_d3d11_query_image_info(img := input_img)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6552](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6552) · [sokol_gfx.h:6553](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6553)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_ca06fc0762145145).

- [`image\gpu\sg_d3d11_query_pipeline_info`](../../docs/core_catalog/bindings/image.lm2#L51752)

  D3D11: получить object ресурсов внутреннего конвейера.

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_d3d11_query_pipeline_info(pip := input_pip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6558](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6558) · [sokol_gfx.h:6559](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6559)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_fc6dbc9febb90a87).

- [`image\gpu\sg_d3d11_query_sampler_info`](../../docs/core_catalog/bindings/image.lm2#L51848)

  D3D11: получить внутренние object ресурсов сэмплера.

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_d3d11_query_sampler_info(smp := input_smp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6554](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6554) · [sokol_gfx.h:6555](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6555)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_afee6860332f9683).

- [`image\gpu\sg_d3d11_query_shader_info`](../../docs/core_catalog/bindings/image.lm2#L51939)

  D3D11: получить внутренние object ресурсов shader.

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_d3d11_query_shader_info(shd := input_shd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6556](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6556) · [sokol_gfx.h:6557](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6557)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_fc09662a54efe2c2).

- [`image\gpu\sg_d3d11_query_view_info`](../../docs/core_catalog/bindings/image.lm2#L52039)

  D3D11: получить object ресурсов внутреннего представления.

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_d3d11_query_view_info(view := input_view)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6560](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6560) · [sokol_gfx.h:6561](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6561)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_917a2c5203f338a0).

- [`image\gpu\sg_gl_query_buffer_info`](../../docs/core_catalog/bindings/image.lm2#L51506)

  GL: получить object ресурсов внутреннего buffer.

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_gl_query_buffer_info(buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6605](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6605) · [sokol_gfx.h:6606](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6606)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_40c4068eba976987).

- [`image\gpu\sg_gl_query_image_info`](../../docs/core_catalog/bindings/image.lm2#L51610)

  GL: получить внутренние object ресурсов изображения.

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_gl_query_image_info(img := input_img)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6607](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6607) · [sokol_gfx.h:6608](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6608)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_7638835bd159df24).

- [`image\gpu\sg_gl_query_sampler_info`](../../docs/core_catalog/bindings/image.lm2#L51858)

  GL: получить внутренние object ресурсов сэмплера.

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_gl_query_sampler_info(smp := input_smp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6609](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6609) · [sokol_gfx.h:6610](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6610)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_7f8b0113b465c04b).

- [`image\gpu\sg_gl_query_shader_info`](../../docs/core_catalog/bindings/image.lm2#L51949)

  GL: получить внутренние object ресурсов shader.

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_gl_query_shader_info(shd := input_shd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6611](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6611) · [sokol_gfx.h:6612](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6612)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_3788fdb4396a0267).

- [`image\gpu\sg_gl_query_view_info`](../../docs/core_catalog/bindings/image.lm2#L52049)

  GL: получить object ресурсов внутреннего представления.

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_gl_query_view_info(view := input_view)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6613](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6613) · [sokol_gfx.h:6614](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6614)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_e8b895ded74f4817).

- [`image\gpu\sg_mtl_query_buffer_info`](../../docs/core_catalog/bindings/image.lm2#L51516)

  Metal: получить внутренние object ресурсов buffer, созданные с помощью __bridge.

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_mtl_query_buffer_info(buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6571](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6571) · [sokol_gfx.h:6572](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6572)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_922b23adc829ee28).

- [`image\gpu\sg_mtl_query_image_info`](../../docs/core_catalog/bindings/image.lm2#L51656)

  Металл: получить внутренние object ресурсов изображения, преобразованные в __bridge.

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_mtl_query_image_info(img := input_img)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6573](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6573) · [sokol_gfx.h:6574](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6574)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_62c87473198c2377).

- [`image\gpu\sg_mtl_query_pipeline_info`](../../docs/core_catalog/bindings/image.lm2#L51762)

  Металл: получите внутренние object ресурсов трубопровода, отлитые из __bridge.

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_mtl_query_pipeline_info(pip := input_pip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6579](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6579) · [sokol_gfx.h:6580](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6580)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_e28a815c982cbce9).

- [`image\gpu\sg_mtl_query_sampler_info`](../../docs/core_catalog/bindings/image.lm2#L51868)

  Металл: получите внутренние object ресурсов сэмплера, созданные с помощью __bridge.

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_mtl_query_sampler_info(smp := input_smp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6575](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6575) · [sokol_gfx.h:6576](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6576)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_162617a4eb23ea01).

- [`image\gpu\sg_mtl_query_shader_info`](../../docs/core_catalog/bindings/image.lm2#L51959)

  Металл: получите внутренние object ресурсов shader, созданные с помощью __bridge.

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_mtl_query_shader_info(shd := input_shd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6577](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6577) · [sokol_gfx.h:6578](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6578)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_e6cf78e8b5912925).

- [`image\gpu\sg_query_backend`](../../docs/core_catalog/bindings/image.lm2#L54241)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_query_backend()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [sokol_gfx.h:6340](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6340)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_96ebffc685c00a9b).

- [`image\gpu\sg_query_buffer_defaults`](../../docs/core_catalog/bindings/image.lm2#L51009)

  получить структуру описания создания ресурса с заменой их значений по умолчанию

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_query_buffer_defaults(desc := input_desc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6368](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6368) · [sokol_gfx.h:6369](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6369)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_6e6b2b4dbcd182d7).

- [`image\gpu\sg_query_buffer_desc`](../../docs/core_catalog/bindings/image.lm2#L51467)

  получить структуры desc, соответствующие конкретному ресурсу (обратите внимание, что не все атрибуты создания могут быть предоставлены)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_query_buffer_desc(buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6361](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6361) · [sokol_gfx.h:6362](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6362)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_fa304bbf38b053dd).

- [`image\gpu\sg_query_buffer_info`](../../docs/core_catalog/bindings/image.lm2#L51477)

  получить информацию времени выполнения о ресурсе

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_query_buffer_info(buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6354](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6354) · [sokol_gfx.h:6355](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6355)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_61da51dc43fb38d9).

- [`image\gpu\sg_query_buffer_size`](../../docs/core_catalog/bindings/image.lm2#L51546)

  различные function запроса

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_query_buffer_size(buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6375](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6375) · [sokol_gfx.h:6376](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6376)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_5c8f02a8b41b6479).

- [`image\gpu\sg_query_buffer_state`](../../docs/core_catalog/bindings/image.lm2#L51526)

  получить текущее состояние ресурса (INITIAL, ALLOC, VALID, FAILED, INVALID)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_query_buffer_state(buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6347](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6347) · [sokol_gfx.h:6348](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6348)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_4a9c4aa72e703ed4).

- [`image\gpu\sg_query_buffer_usage`](../../docs/core_catalog/bindings/image.lm2#L51486)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_query_buffer_usage(buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6377](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6377)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_3fd68c8d618a2f18).

- [`image\gpu\sg_query_desc`](../../docs/core_catalog/bindings/image.lm2#L54259)

  получение информации

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_query_desc()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [sokol_gfx.h:6338](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6338) · [sokol_gfx.h:6339](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6339)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_9613dda770f3bdd6).

- [`image\gpu\sg_query_features`](../../docs/core_catalog/bindings/image.lm2#L54275)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_query_features()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [sokol_gfx.h:6341](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6341)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_913e3fbfef94c03a).

- [`image\gpu\sg_query_image_defaults`](../../docs/core_catalog/bindings/image.lm2#L51065)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_query_image_defaults(desc := input_desc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6370](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6370)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_b951bb50119e04fe).

- [`image\gpu\sg_query_image_desc`](../../docs/core_catalog/bindings/image.lm2#L51619)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_query_image_desc(img := input_img)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6363](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6363)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_e4947bc504af194f).

- [`image\gpu\sg_query_image_height`](../../docs/core_catalog/bindings/image.lm2#L51693)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_query_image_height(img := input_img)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6380](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6380)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_564f665e6e2ecc4a).

- [`image\gpu\sg_query_image_info`](../../docs/core_catalog/bindings/image.lm2#L51628)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_query_image_info(img := input_img)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6356](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6356)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_21c6f9d19c389527).

- [`image\gpu\sg_query_image_num_mipmaps`](../../docs/core_catalog/bindings/image.lm2#L51698)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_query_image_num_mipmaps(img := input_img)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6382](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6382)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_d1cebd2b262780ed).

- [`image\gpu\sg_query_image_num_slices`](../../docs/core_catalog/bindings/image.lm2#L51703)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_query_image_num_slices(img := input_img)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6381](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6381)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_933752c1400a4b03).

- [`image\gpu\sg_query_image_pixelformat`](../../docs/core_catalog/bindings/image.lm2#L51665)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_query_image_pixelformat(img := input_img)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6383](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6383)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_76696e2c84d4b194).

- [`image\gpu\sg_query_image_sample_count`](../../docs/core_catalog/bindings/image.lm2#L51708)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_query_image_sample_count(img := input_img)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6385](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6385)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_786b8c8ae07c9c6c).

- [`image\gpu\sg_query_image_state`](../../docs/core_catalog/bindings/image.lm2#L51674)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_query_image_state(img := input_img)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6349](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6349)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_065896f5dcd47084).

- [`image\gpu\sg_query_image_type`](../../docs/core_catalog/bindings/image.lm2#L51637)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_query_image_type(img := input_img)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6378](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6378)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_9d6bc21efdc59f13).

- [`image\gpu\sg_query_image_usage`](../../docs/core_catalog/bindings/image.lm2#L51646)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_query_image_usage(img := input_img)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6384](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6384)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_c0bed83970093b06).

- [`image\gpu\sg_query_image_width`](../../docs/core_catalog/bindings/image.lm2#L51713)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_query_image_width(img := input_img)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6379](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6379)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_31409ce0de6bd272).

- [`image\gpu\sg_query_limits`](../../docs/core_catalog/bindings/image.lm2#L54291)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_query_limits()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [sokol_gfx.h:6342](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6342)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_9bc61ae1ed089dff).

- [`image\gpu\sg_query_pass_state`](../../docs/core_catalog/bindings/image.lm2#L54299)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_query_pass_state()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [sokol_gfx.h:6346](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6346)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_061c11473983e06d).

- [`image\gpu\sg_query_pipeline_defaults`](../../docs/core_catalog/bindings/image.lm2#L51094)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_query_pipeline_defaults(desc := input_desc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6373](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6373)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_f2371f69f8d7835c).

- [`image\gpu\sg_query_pipeline_desc`](../../docs/core_catalog/bindings/image.lm2#L51771)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_query_pipeline_desc(pip := input_pip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6366](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6366)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_d8f6a556e966b528).

- [`image\gpu\sg_query_pipeline_info`](../../docs/core_catalog/bindings/image.lm2#L51780)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_query_pipeline_info(pip := input_pip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6359](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6359)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_900be839f7954ef4).

- [`image\gpu\sg_query_pipeline_state`](../../docs/core_catalog/bindings/image.lm2#L51789)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_query_pipeline_state(pip := input_pip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6352](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6352)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_eeb94ad81af68dff).

- [`image\gpu\sg_query_pixelformat`](../../docs/core_catalog/bindings/image.lm2#L51837)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_query_pixelformat(fmt := input_fmt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6343](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6343)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_fcd263ed2a9fb8d1).

- [`image\gpu\sg_query_row_pitch`](../../docs/core_catalog/bindings/image.lm2#L53327)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_query_row_pitch(fmt := input_fmt; width := input_width; row_align_bytes := input_row_align_bytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6344](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6344)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_7c32289d09b49221).

- [`image\gpu\sg_query_sampler_defaults`](../../docs/core_catalog/bindings/image.lm2#L51123)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_query_sampler_defaults(desc := input_desc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6371](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6371)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_c997d99414742128).

- [`image\gpu\sg_query_sampler_desc`](../../docs/core_catalog/bindings/image.lm2#L51886)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_query_sampler_desc(smp := input_smp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6364](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6364)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_2abd81d11c132762).

- [`image\gpu\sg_query_sampler_info`](../../docs/core_catalog/bindings/image.lm2#L51895)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_query_sampler_info(smp := input_smp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6357](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6357)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_f2ef24c365f1d6a2).

- [`image\gpu\sg_query_sampler_state`](../../docs/core_catalog/bindings/image.lm2#L51877)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_query_sampler_state(smp := input_smp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6350](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6350)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_80338e7d46326010).

- [`image\gpu\sg_query_shader_defaults`](../../docs/core_catalog/bindings/image.lm2#L51142)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_query_shader_defaults(desc := input_desc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6372](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6372)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_76f367949bbaf742).

- [`image\gpu\sg_query_shader_desc`](../../docs/core_catalog/bindings/image.lm2#L51977)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_query_shader_desc(shd := input_shd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6365](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6365)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_d0fff3c59ed04ae2).

- [`image\gpu\sg_query_shader_info`](../../docs/core_catalog/bindings/image.lm2#L51986)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_query_shader_info(shd := input_shd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6358](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6358)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_3a41ca370044b6e0).

- [`image\gpu\sg_query_shader_state`](../../docs/core_catalog/bindings/image.lm2#L51968)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_query_shader_state(shd := input_shd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6351](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6351)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_d7f5a8a008c9a185).

- [`image\gpu\sg_query_stats`](../../docs/core_catalog/bindings/image.lm2#L54331)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_query_stats()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [sokol_gfx.h:6426](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6426)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_eb5a4dfea3f81055).

- [`image\gpu\sg_query_surface_pitch`](../../docs/core_catalog/bindings/image.lm2#L53343)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_query_surface_pitch(fmt := input_fmt; width := input_width; height := input_height; row_align_bytes := input_row_align_bytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6345](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6345)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_bcce3b9a755db941).

- [`image\gpu\sg_query_view_buffer`](../../docs/core_catalog/bindings/image.lm2#L52029)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_query_view_buffer(view := input_view)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6388](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6388)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_2821b2e6acdc58e6).

- [`image\gpu\sg_query_view_defaults`](../../docs/core_catalog/bindings/image.lm2#L51171)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_query_view_defaults(desc := input_desc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6374](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6374)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_8104266ae14e5ce7).

- [`image\gpu\sg_query_view_desc`](../../docs/core_catalog/bindings/image.lm2#L52076)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_query_view_desc(view := input_view)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6367](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6367)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_354565194343c7fb).

- [`image\gpu\sg_query_view_image`](../../docs/core_catalog/bindings/image.lm2#L52058)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_query_view_image(view := input_view)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6387](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6387)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_f4f3db78824f8e54).

- [`image\gpu\sg_query_view_info`](../../docs/core_catalog/bindings/image.lm2#L52085)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_query_view_info(view := input_view)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6360](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6360)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_b2bb3e0e7a6c446c).

- [`image\gpu\sg_query_view_state`](../../docs/core_catalog/bindings/image.lm2#L52067)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_query_view_state(view := input_view)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6353](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6353)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_8b18b6daf69b9996).

- [`image\gpu\sg_query_view_type`](../../docs/core_catalog/bindings/image.lm2#L52094)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_query_view_type(view := input_view)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6386](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6386)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_6a915d035def106d).

- [`image\gpu\sg_wgpu_query_buffer_info`](../../docs/core_catalog/bindings/image.lm2#L51536)

  WebGPU: получить object ресурсов внутреннего buffer

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_wgpu_query_buffer_info(buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6592](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6592) · [sokol_gfx.h:6593](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6593)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_18305fb882b7ad49).

- [`image\gpu\sg_wgpu_query_image_info`](../../docs/core_catalog/bindings/image.lm2#L51684)

  WebGPU: получить внутренние object ресурсов изображения

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_wgpu_query_image_info(img := input_img)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6594](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6594) · [sokol_gfx.h:6595](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6595)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_4b55d9ca865250f0).

- [`image\gpu\sg_wgpu_query_pipeline_info`](../../docs/core_catalog/bindings/image.lm2#L51799)

  WebGPU: получение object ресурсов внутреннего конвейера

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_wgpu_query_pipeline_info(pip := input_pip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6600](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6600) · [sokol_gfx.h:6601](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6601)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_c0878d80c07b28f0).

- [`image\gpu\sg_wgpu_query_sampler_info`](../../docs/core_catalog/bindings/image.lm2#L51905)

  WebGPU: получить внутренние object ресурсов сэмплера

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_wgpu_query_sampler_info(smp := input_smp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6596](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6596) · [sokol_gfx.h:6597](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6597)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_3943318bf9880b17).

- [`image\gpu\sg_wgpu_query_shader_info`](../../docs/core_catalog/bindings/image.lm2#L51996)

  WebGPU: получить внутренние object ресурсов shader

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_wgpu_query_shader_info(shd := input_shd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6598](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6598) · [sokol_gfx.h:6599](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6599)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_40f5fd03c87f1157).

- [`image\gpu\sg_wgpu_query_view_info`](../../docs/core_catalog/bindings/image.lm2#L52104)

  WebGPU: получить object ресурсов внутреннего представления

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_wgpu_query_view_info(view := input_view)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [sokol_gfx.h:6602](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6602) · [sokol_gfx.h:6603](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6603)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_f0a3959dd25d13c2).

<a id="family-queries-settings"></a>
### Параметры и состояние query

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `id`, `object`, `target`, `queryType`, `pname` | Query/объект и выбранный вид измерения или свойство. |
| `param`, `buffer`, `count` | Выходное значение/массив и ёмкость массива. |
| `name`, `tagId`, `tagString` | Идентификатор/имя тега измерения и его строковое описание. |

- [`image\gpu\glQueryObjectParameteruiAMD`](../../docs/core_catalog/bindings/image.lm2#L21276)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glQueryObjectParameteruiAMD(target := input_target; id := input_id; pname := input_pname; param := input_param)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:5949](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L5949)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3f0f3c00411d6d55).

- [`image\gpu\glQueryResourceNV`](../../docs/core_catalog/bindings/image.lm2#L18761)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glQueryResourceNV(queryType := input_queryType; tagId := input_tagId; count := input_count; buffer := input_buffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11199)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9a6317bd97ea766e).

- [`image\gpu\glQueryResourceTagNV`](../../docs/core_catalog/bindings/image.lm2#L26442)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glQueryResourceTagNV(tagId := input_tagId; tagString := input_tagString)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:11211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L11211)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_62959aeffa71e016).

- [`image\gpu\glTestObjectAPPLE`](../../docs/core_catalog/bindings/image.lm2#L20780)

  **Форма вызова:**

  ```lm2
  image\gpu\sdl\glTestObjectAPPLE(object := input_object; name := input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_opengl_glext.h:6161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl_glext.h#L6161)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1d7faf29bd9b1386).

<a id="family-queries-statistics"></a>
### Включение сбора статистики

**Аргументы**

Аргументов нет: методы включают, отключают или проверяют сбор статистики кадров в текущем контексте Sokol.

- [`image\gpu\sg_disable_stats`](../../docs/core_catalog/bindings/image.lm2#L54597)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_disable_stats()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [sokol_gfx.h:6424](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6424)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_4ae8db1f0b6a6dd8).

- [`image\gpu\sg_enable_stats`](../../docs/core_catalog/bindings/image.lm2#L54603)

  фрейм и общая статистика

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_enable_stats()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [sokol_gfx.h:6422](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6422) · [sokol_gfx.h:6423](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6423)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_0f85543de587714e).

- [`image\gpu\sg_stats_enabled`](../../docs/core_catalog/bindings/image.lm2#L53972)

  **Форма вызова:**

  ```lm2
  image\gpu\sokol\sg_stats_enabled()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [sokol_gfx.h:6425](https://github.com/floooh/sokol/blob/09558a10085705e664eed01bdaf0a6cdadd960dd/sokol_gfx.h#L6425)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_sokol.ru.md#method-capi_51fd64087da44d49).

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
