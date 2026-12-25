# Фильтры и эффекты

Фильтры и эффекты — библиотека miniaudio.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `audio`.

Фильтр подготавливается из частоты дискретизации и своих коэффициентов или частотных параметров. Затем один объект обрабатывает последовательные блоки PCM, сохраняя историю между ними. Для включения в граф обработки используются соответствующие варианты узлов.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L39572) | Создание аудиоустройств и обработка PCM с явным владением. |

<a id="purpose-filters"></a>
## Фильтры и эффекты


<a id="family-audio-biquad"></a>
### Секции biquad

| Аргументы | Назначение и использование |
| --- | --- |
| `pBQ`, `pNode` | Состояние фильтра/задержки либо соответствующий узел графа; хранит историю между блоками. |
| `pFramesIn`, `pFramesOut` | Входные и выходные PCM-данные; буферы готовят под формат, число каналов и запрошенное число кадров или отсчётов. |
| `frameCount`, `channels`, `format` | Размер блока в PCM-кадрах, число каналов, формат отсчёта и частота в Hz. |
| `b0`, `b1`, `b2`, `a0`, `a1`, `a2` | Коэффициенты числителя `b` и знаменателя `a` секции biquad; `order` — порядок составного фильтра. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` задаёт настройки. `pAllocationCallbacks` управляет выделением памяти; в вариантах с готовым heap размер сначала получают через `pHeapSizeInBytes`. |

- [`audio.ma_biquad_clear_cache`](../../docs/core_catalog/bindings/audio.lm2#L50955)

  **Форма вызова [`ma_biquad_clear_cache`](../../docs/core_catalog/bindings/audio.lm2#L50955):**

  ```lm2
  audio.miniaudio\ma_biquad_clear_cache(input_pBQ)
  ```

  **Реализация в заголовке:** [miniaudio.h:47541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-47541) · [LMX adapter: audio.lm2:50949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50949)

  Источник: [miniaudio.h:4638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4638) · [LMX adapter: audio.lm2:50949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50949) · [miniaudio.h:4631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4631) · [LMX adapter: audio.lm2:50949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50949)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f190cee45e725c6a).

  <a id="reading-method-capi_f190cee45e725c6a"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_biquad_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40155)

  **Форма вызова [`ma_biquad_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40155):**

  ```lm2
  audio.miniaudio\ma_biquad_config_init(input_format input_channels input_b0 input_b1 input_b2 input_a0 input_a1 input_a2)
  ```

  **Реализация в заголовке:** [miniaudio.h:47352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-47352) · [LMX adapter: audio.lm2:40135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40135)

  Источник: [miniaudio.h:4614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4614) · [LMX adapter: audio.lm2:40135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40135) · [miniaudio.h:47352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-47352) · [LMX adapter: audio.lm2:40135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40135)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_9ae59c92f9b3fbdf).

  <a id="reading-method-capi_9ae59c92f9b3fbdf"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_biquad_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L41546)

  **Форма вызова [`ma_biquad_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L41546):**

  ```lm2
  audio.miniaudio\ma_biquad_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  <a id="worked-capi_00dc8acd6a19de15"></a>
  **Пример на LMX · `ma_biquad_get_heap_size`**

  Секция фильтра второго порядка хранит по два промежуточных значения на канал. Проверим запас 32 байта для стерео.

  ```lm2
  BiquadBudget:
      const: stereo :@audio.miniaudio\ma_biquad_config
      return: int
      run:
          bytes :size_t 0
          status :audio.miniaudio\ma_result audio.miniaudio\ma_biquad_get_heap_size(stereo, @bytes)
          if: status != 0
              return: 0
          return: bytes <= 32
  ```

  Функция учитывает размер коэффициентов и выравнивание памяти. Только после успешного расчёта сравним размер с запасом.

  **Реализация в заголовке:** [miniaudio.h:47407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-47407) · [LMX adapter: audio.lm2:41537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41537)

  Источник: [miniaudio.h:4633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4633) · [LMX adapter: audio.lm2:41537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41537) · [miniaudio.h:4612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4612) · [LMX adapter: audio.lm2:41537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41537)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_00dc8acd6a19de15).

  <a id="reading-method-capi_00dc8acd6a19de15"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_biquad_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L49783)

  **Форма вызова [`ma_biquad_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L49783):**

  ```lm2
  audio.miniaudio\ma_biquad_get_latency(input_pBQ)
  ```

  **Реализация в заголовке:** [miniaudio.h:47658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-47658) · [LMX adapter: audio.lm2:49777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49777)

  Источник: [miniaudio.h:4640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4640) · [LMX adapter: audio.lm2:49777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49777) · [miniaudio.h:4631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4631) · [LMX adapter: audio.lm2:49777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49777)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f72720af97c3ea74).

  <a id="reading-method-capi_f72720af97c3ea74"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_biquad_init`](../../docs/core_catalog/bindings/audio.lm2#L41505)

  **Форма вызова [`ma_biquad_init`](../../docs/core_catalog/bindings/audio.lm2#L41505):**

  ```lm2
  audio.miniaudio\ma_biquad_init(input_pConfig input_pAllocationCallbacks input_pBQ)
  ```

  **Реализация в заголовке:** [miniaudio.h:47453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-47453) · [LMX adapter: audio.lm2:41493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41493)

  Источник: [miniaudio.h:4635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4635) · [LMX adapter: audio.lm2:41493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41493) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [LMX adapter: audio.lm2:41493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41493)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_0f513f45b1a8576a).

  <a id="reading-method-capi_0f513f45b1a8576a"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_biquad_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L41488)

  **Форма вызова [`ma_biquad_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L41488):**

  ```lm2
  audio.miniaudio\ma_biquad_init_preallocated(input_pConfig input_pHeap input_pBQ)
  ```

  **Реализация в заголовке:** [miniaudio.h:47428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-47428) · [LMX adapter: audio.lm2:41476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41476)

  Источник: [miniaudio.h:4634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4634) · [LMX adapter: audio.lm2:41476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41476) · [miniaudio.h:4631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4631) · [LMX adapter: audio.lm2:41476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41476)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8b20adc3a45235d3).

  <a id="reading-method-capi_8b20adc3a45235d3"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_biquad_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40662)

  **Форма вызова [`ma_biquad_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40662):**

  ```lm2
  audio.miniaudio\ma_biquad_node_config_init(input_channels input_b0 input_b1 input_b2 input_a0 input_a1 input_a2)
  ```

  **Реализация в заголовке:** [miniaudio.h:75926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-75926) · [LMX adapter: audio.lm2:40644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40644)

  Источник: [miniaudio.h:10921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10921) · [LMX adapter: audio.lm2:40644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40644) · [miniaudio.h:75926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-75926) · [LMX adapter: audio.lm2:40644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40644)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_fcf04d087deddb30).

  <a id="reading-method-capi_fcf04d087deddb30"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_biquad_node_init`](../../docs/core_catalog/bindings/audio.lm2#L46196)

  **Форма вызова [`ma_biquad_node_init`](../../docs/core_catalog/bindings/audio.lm2#L46196):**

  ```lm2
  audio.miniaudio\ma_biquad_node_init(input_pNodeGraph input_pConfig input_pAllocationCallbacks input_pNode)
  ```

  **Реализация в заголовке:** [miniaudio.h:75955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-75955) · [LMX adapter: audio.lm2:46181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46181)

  Источник: [miniaudio.h:10930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10930) · [LMX adapter: audio.lm2:46181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46181) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [LMX adapter: audio.lm2:46181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46181)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_c9db99963fa67328).

  <a id="reading-method-capi_c9db99963fa67328"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_biquad_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L41532)

  **Форма вызова [`ma_biquad_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L41532):**

  ```lm2
  audio.miniaudio\ma_biquad_node_reinit(input_pConfig input_pNode)
  ```

  **Реализация в заголовке:** [miniaudio.h:75992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-75992) · [LMX adapter: audio.lm2:41524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41524)

  Источник: [miniaudio.h:10931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10931) · [LMX adapter: audio.lm2:41524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41524) · [miniaudio.h:4612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4612) · [LMX adapter: audio.lm2:41524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41524)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_162bc97e6f77eb65).

  <a id="reading-method-capi_162bc97e6f77eb65"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_biquad_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L44023)

  **Форма вызова [`ma_biquad_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L44023):**

  ```lm2
  audio.miniaudio\ma_biquad_node_uninit(input_pNode input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [miniaudio.h:76001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-76001) · [LMX adapter: audio.lm2:44016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44016)

  Источник: [miniaudio.h:10932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10932) · [LMX adapter: audio.lm2:44016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44016) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [LMX adapter: audio.lm2:44016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44016)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5eb27ebac3e4f443).

  <a id="reading-method-capi_5eb27ebac3e4f443"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_biquad_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44042)

  **Форма вызова [`ma_biquad_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44042):**

  ```lm2
  audio.miniaudio\ma_biquad_process_pcm_frames(input_pBQ input_pFramesOut input_pFramesIn input_frameCount)
  ```

  **Реализация в заголовке:** [miniaudio.h:47622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-47622) · [LMX adapter: audio.lm2:44028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44028)

  Источник: [miniaudio.h:4639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4639) · [LMX adapter: audio.lm2:44028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44028) · [miniaudio.h:47622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-47622) · [LMX adapter: audio.lm2:44028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44028)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_49bb00bc440ee8ea).

  <a id="reading-method-capi_49bb00bc440ee8ea"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_biquad_reinit`](../../docs/core_catalog/bindings/audio.lm2#L41519)

  **Форма вызова [`ma_biquad_reinit`](../../docs/core_catalog/bindings/audio.lm2#L41519):**

  ```lm2
  audio.miniaudio\ma_biquad_reinit(input_pConfig input_pBQ)
  ```

  **Реализация в заголовке:** [miniaudio.h:47494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-47494) · [LMX adapter: audio.lm2:41510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41510)

  Источник: [miniaudio.h:4637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4637) · [LMX adapter: audio.lm2:41510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41510) · [miniaudio.h:4631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4631) · [LMX adapter: audio.lm2:41510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41510)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_7aa9208c1931da4d).

  <a id="reading-method-capi_7aa9208c1931da4d"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_biquad_uninit`](../../docs/core_catalog/bindings/audio.lm2#L44055)

  **Форма вызова [`ma_biquad_uninit`](../../docs/core_catalog/bindings/audio.lm2#L44055):**

  ```lm2
  audio.miniaudio\ma_biquad_uninit(input_pBQ input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [miniaudio.h:47483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-47483) · [LMX adapter: audio.lm2:44047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44047)

  Источник: [miniaudio.h:4636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4636) · [LMX adapter: audio.lm2:44047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44047) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [LMX adapter: audio.lm2:44047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44047)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_961238758ece64ca).

  <a id="reading-method-capi_961238758ece64ca"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

<a id="family-audio-bandpass"></a>
### Полосовые фильтры

| Аргументы | Назначение и использование |
| --- | --- |
| `pBPF`, `pNode` | Состояние фильтра/задержки либо соответствующий узел графа; хранит историю между блоками. |
| `pFramesIn`, `pFramesOut` | Входные и выходные PCM-данные; буферы готовят под формат, число каналов и запрошенное число кадров или отсчётов. |
| `frameCount`, `channels`, `format`, `sampleRate` | Размер блока в PCM-кадрах, число каналов, формат отсчёта и частота в Hz. |
| `cutoffFrequency`, `q` | Частота среза/центра в Hz, усиление в dB, добротность `q` либо наклон полки. |
| `order` | Коэффициенты числителя `b` и знаменателя `a` секции biquad; `order` — порядок составного фильтра. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` задаёт настройки. `pAllocationCallbacks` управляет выделением памяти; в вариантах с готовым heap размер сначала получают через `pHeapSizeInBytes`. |

- [`audio.ma_bpf2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40243)

  **Форма вызова [`ma_bpf2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40243):**

  ```lm2
  audio.miniaudio\ma_bpf2_config_init(input_format input_channels input_sampleRate input_cutoffFrequency input_q)
  ```

  **Реализация в заголовке:** [miniaudio.h:49384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-49384) · [LMX adapter: audio.lm2:40232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40232)

  Источник: [miniaudio.h:4832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4832) · [LMX adapter: audio.lm2:40232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40232) · [miniaudio.h:49384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-49384) · [LMX adapter: audio.lm2:40232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40232)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_c4bcccb63fed64b2).

  <a id="reading-method-capi_c4bcccb63fed64b2"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_bpf2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L41608)

  **Форма вызова [`ma_bpf2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L41608):**

  ```lm2
  audio.miniaudio\ma_bpf2_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  **Реализация в заголовке:** [miniaudio.h:49434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-49434) · [LMX adapter: audio.lm2:41599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41599)

  Источник: [miniaudio.h:4839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4839) · [LMX adapter: audio.lm2:41599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41599) · [miniaudio.h:49434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-49434) · [LMX adapter: audio.lm2:41599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41599)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_29b7723d7c9ca523).

  <a id="reading-method-capi_29b7723d7c9ca523"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_bpf2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L49805)

  **Форма вызова [`ma_bpf2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L49805):**

  ```lm2
  audio.miniaudio\ma_bpf2_get_latency(input_pBPF)
  ```

  **Реализация в заголовке:** [miniaudio.h:49542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-49542) · [LMX adapter: audio.lm2:49799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49799)

  Источник: [miniaudio.h:4845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4845) · [LMX adapter: audio.lm2:49799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49799) · [miniaudio.h:49542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-49542) · [LMX adapter: audio.lm2:49799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49799)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_fa3165b137ca57cf).

  <a id="reading-method-capi_fa3165b137ca57cf"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_bpf2_init`](../../docs/core_catalog/bindings/audio.lm2#L41580)

  **Форма вызова [`ma_bpf2_init`](../../docs/core_catalog/bindings/audio.lm2#L41580):**

  ```lm2
  audio.miniaudio\ma_bpf2_init(input_pConfig input_pAllocationCallbacks input_pBPF)
  ```

  **Реализация в заголовке:** [miniaudio.h:49466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-49466) · [LMX adapter: audio.lm2:41568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41568)

  Источник: [miniaudio.h:4841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4841) · [LMX adapter: audio.lm2:41568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41568) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [LMX adapter: audio.lm2:41568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41568)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_83162cc1413d97a4).

  <a id="reading-method-capi_83162cc1413d97a4"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_bpf2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L41563)

  **Форма вызова [`ma_bpf2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L41563):**

  ```lm2
  audio.miniaudio\ma_bpf2_init_preallocated(input_pConfig input_pHeap input_pBPF)
  ```

  **Реализация в заголовке:** [miniaudio.h:49442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-49442) · [LMX adapter: audio.lm2:41551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41551)

  Источник: [miniaudio.h:4840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4840) · [LMX adapter: audio.lm2:41551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41551) · [miniaudio.h:49442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-49442) · [LMX adapter: audio.lm2:41551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41551)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_cf5e601e5e9c7a86).

  <a id="reading-method-capi_cf5e601e5e9c7a86"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_bpf2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44074)

  **Форма вызова [`ma_bpf2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44074):**

  ```lm2
  audio.miniaudio\ma_bpf2_process_pcm_frames(input_pBPF input_pFramesOut input_pFramesIn input_frameCount)
  ```

  **Реализация в заголовке:** [miniaudio.h:49533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-49533) · [LMX adapter: audio.lm2:44060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44060)

  Источник: [miniaudio.h:4844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4844) · [LMX adapter: audio.lm2:44060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44060) · [miniaudio.h:49533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-49533) · [LMX adapter: audio.lm2:44060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44060)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8ef36fa34aa47095).

  <a id="reading-method-capi_8ef36fa34aa47095"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_bpf2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L41594)

  **Форма вызова [`ma_bpf2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L41594):**

  ```lm2
  audio.miniaudio\ma_bpf2_reinit(input_pConfig input_pBPF)
  ```

  **Реализация в заголовке:** [miniaudio.h:49505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-49505) · [LMX adapter: audio.lm2:41585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41585)

  Источник: [miniaudio.h:4843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4843) · [LMX adapter: audio.lm2:41585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41585) · [miniaudio.h:49505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-49505) · [LMX adapter: audio.lm2:41585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41585)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_0b5bf6b3b777e4d9).

  <a id="reading-method-capi_0b5bf6b3b777e4d9"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_bpf2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L44087)

  **Форма вызова [`ma_bpf2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L44087):**

  ```lm2
  audio.miniaudio\ma_bpf2_uninit(input_pBPF input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [miniaudio.h:49496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-49496) · [LMX adapter: audio.lm2:44079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44079)

  Источник: [miniaudio.h:4842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4842) · [LMX adapter: audio.lm2:44079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44079) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [LMX adapter: audio.lm2:44079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44079)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_35019335c3a49ad7).

  <a id="reading-method-capi_35019335c3a49ad7"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_bpf_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40370)

  **Форма вызова [`ma_bpf_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40370):**

  ```lm2
  audio.miniaudio\ma_bpf_config_init(input_format input_channels input_sampleRate input_cutoffFrequency input_order)
  ```

  **Реализация в заголовке:** [miniaudio.h:49552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-49552) · [LMX adapter: audio.lm2:40358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40358)

  Источник: [miniaudio.h:4857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4857) · [LMX adapter: audio.lm2:40358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40358) · [miniaudio.h:49552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-49552) · [LMX adapter: audio.lm2:40358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40358)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_dc93f3fe4703e2ab).

  <a id="reading-method-capi_dc93f3fe4703e2ab"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_bpf_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L41683)

  **Форма вызова [`ma_bpf_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L41683):**

  ```lm2
  audio.miniaudio\ma_bpf_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  <a id="worked-capi_626020283f98994d"></a>
  **Пример на LMX · `ma_bpf_get_heap_size`**

  Для записи речи настроим полосовой фильтр второго порядка с частотой 1000 Гц. Проверим, хватит ли 256 байтов рабочей памяти.

  ```lm2
  VoiceBand:
      const: speech :@audio.miniaudio\ma_bpf_config
      return: int
      run:
          bytes :size_t 0
          status :audio.miniaudio\ma_result audio.miniaudio\ma_bpf_get_heap_size(speech, @bytes)
          if: status != 0
              return: 0
          return: bytes <= 256
  ```

  При изменении порядка фильтра размер запрашивают заново, поскольку меняется число секций.

  **Реализация в заголовке:** [miniaudio.h:49711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-49711) · [LMX adapter: audio.lm2:41674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41674)

  Источник: [miniaudio.h:4871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4871) · [LMX adapter: audio.lm2:41674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41674) · [miniaudio.h:49711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-49711) · [LMX adapter: audio.lm2:41674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41674)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_626020283f98994d).

  <a id="reading-method-capi_626020283f98994d"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_bpf_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L49794)

  **Форма вызова [`ma_bpf_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L49794):**

  ```lm2
  audio.miniaudio\ma_bpf_get_latency(input_pBPF)
  ```

  **Реализация в заголовке:** [miniaudio.h:49855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-49855) · [LMX adapter: audio.lm2:49788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49788)

  Источник: [miniaudio.h:4877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4877) · [LMX adapter: audio.lm2:49788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49788) · [miniaudio.h:49855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-49855) · [LMX adapter: audio.lm2:49788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49788)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_312d4682c2af5533).

  <a id="reading-method-capi_312d4682c2af5533"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_bpf_init`](../../docs/core_catalog/bindings/audio.lm2#L41642)

  **Форма вызова [`ma_bpf_init`](../../docs/core_catalog/bindings/audio.lm2#L41642):**

  ```lm2
  audio.miniaudio\ma_bpf_init(input_pConfig input_pAllocationCallbacks input_pBPF)
  ```

  **Реализация в заголовке:** [miniaudio.h:49743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-49743) · [LMX adapter: audio.lm2:41630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41630)

  Источник: [miniaudio.h:4873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4873) · [LMX adapter: audio.lm2:41630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41630) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [LMX adapter: audio.lm2:41630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41630)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_25479c63174e30dd).

  <a id="reading-method-capi_25479c63174e30dd"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_bpf_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L41625)

  **Форма вызова [`ma_bpf_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L41625):**

  ```lm2
  audio.miniaudio\ma_bpf_init_preallocated(input_pConfig input_pHeap input_pBPF)
  ```

  **Реализация в заголовке:** [miniaudio.h:49732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-49732) · [LMX adapter: audio.lm2:41613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41613)

  Источник: [miniaudio.h:4872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4872) · [LMX adapter: audio.lm2:41613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41613) · [miniaudio.h:49732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-49732) · [LMX adapter: audio.lm2:41613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41613)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_d49e250402c439e7).

  <a id="reading-method-capi_d49e250402c439e7"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_bpf_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40734)

  **Форма вызова [`ma_bpf_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40734):**

  ```lm2
  audio.miniaudio\ma_bpf_node_config_init(input_channels input_sampleRate input_cutoffFrequency input_order)
  ```

  **Реализация в заголовке:** [miniaudio.h:76207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-76207) · [LMX adapter: audio.lm2:40724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40724)

  Источник: [miniaudio.h:10990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10990) · [LMX adapter: audio.lm2:40724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40724) · [miniaudio.h:76207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-76207) · [LMX adapter: audio.lm2:40724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40724)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5b0a7c19d8d1ebc4).

  <a id="reading-method-capi_5b0a7c19d8d1ebc4"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_bpf_node_init`](../../docs/core_catalog/bindings/audio.lm2#L46216)

  **Форма вызова [`ma_bpf_node_init`](../../docs/core_catalog/bindings/audio.lm2#L46216):**

  ```lm2
  audio.miniaudio\ma_bpf_node_init(input_pNodeGraph input_pConfig input_pAllocationCallbacks input_pNode)
  ```

  **Реализация в заголовке:** [miniaudio.h:76236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-76236) · [LMX adapter: audio.lm2:46201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46201)

  Источник: [miniaudio.h:10999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10999) · [LMX adapter: audio.lm2:46201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46201) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [LMX adapter: audio.lm2:46201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46201)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_bd1deb05a517ba40).

  <a id="reading-method-capi_bd1deb05a517ba40"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_bpf_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L41669)

  **Форма вызова [`ma_bpf_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L41669):**

  ```lm2
  audio.miniaudio\ma_bpf_node_reinit(input_pConfig input_pNode)
  ```

  **Реализация в заголовке:** [miniaudio.h:76273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-76273) · [LMX adapter: audio.lm2:41661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41661)

  Источник: [miniaudio.h:11000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11000) · [LMX adapter: audio.lm2:41661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41661) · [miniaudio.h:76273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-76273) · [LMX adapter: audio.lm2:41661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41661)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_cd61181a663cb752).

  <a id="reading-method-capi_cd61181a663cb752"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_bpf_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L44099)

  **Форма вызова [`ma_bpf_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L44099):**

  ```lm2
  audio.miniaudio\ma_bpf_node_uninit(input_pNode input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [miniaudio.h:76284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-76284) · [LMX adapter: audio.lm2:44092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44092)

  Источник: [miniaudio.h:11001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11001) · [LMX adapter: audio.lm2:44092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44092) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [LMX adapter: audio.lm2:44092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44092)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_fdd945e1511be68f).

  <a id="reading-method-capi_fdd945e1511be68f"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_bpf_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44118)

  **Форма вызова [`ma_bpf_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44118):**

  ```lm2
  audio.miniaudio\ma_bpf_process_pcm_frames(input_pBPF input_pFramesOut input_pFramesIn input_frameCount)
  ```

  **Реализация в заголовке:** [miniaudio.h:49795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-49795) · [LMX adapter: audio.lm2:44104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44104)

  Источник: [miniaudio.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4876) · [LMX adapter: audio.lm2:44104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44104) · [miniaudio.h:49795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-49795) · [LMX adapter: audio.lm2:44104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44104)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_6df9476675e93d8e).

  <a id="reading-method-capi_6df9476675e93d8e"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_bpf_reinit`](../../docs/core_catalog/bindings/audio.lm2#L41656)

  **Форма вызова [`ma_bpf_reinit`](../../docs/core_catalog/bindings/audio.lm2#L41656):**

  ```lm2
  audio.miniaudio\ma_bpf_reinit(input_pConfig input_pBPF)
  ```

  **Реализация в заголовке:** [miniaudio.h:49790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-49790) · [LMX adapter: audio.lm2:41647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41647)

  Источник: [miniaudio.h:4875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4875) · [LMX adapter: audio.lm2:41647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41647) · [miniaudio.h:49790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-49790) · [LMX adapter: audio.lm2:41647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41647)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_815f0add23d2cf4b).

  <a id="reading-method-capi_815f0add23d2cf4b"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_bpf_uninit`](../../docs/core_catalog/bindings/audio.lm2#L44131)

  **Форма вызова [`ma_bpf_uninit`](../../docs/core_catalog/bindings/audio.lm2#L44131):**

  ```lm2
  audio.miniaudio\ma_bpf_uninit(input_pBPF input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [miniaudio.h:49773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-49773) · [LMX adapter: audio.lm2:44123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44123)

  Источник: [miniaudio.h:4874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4874) · [LMX adapter: audio.lm2:44123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44123) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [LMX adapter: audio.lm2:44123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44123)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_0929828caa170db9).

  <a id="reading-method-capi_0929828caa170db9"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

<a id="family-audio-delay"></a>
### Задержка и эхо

| Аргументы | Назначение и использование |
| --- | --- |
| `pDelay`, `pDelayNode` | Состояние фильтра/задержки либо соответствующий узел графа; хранит историю между блоками. |
| `pFramesIn`, `pFramesOut` | Входные и выходные PCM-данные; буферы готовят под формат, число каналов и запрошенное число кадров или отсчётов. |
| `frameCount`, `channels`, `sampleRate` | Размер блока в PCM-кадрах, число каналов, формат отсчёта и частота в Hz. |
| `delayInFrames`, `decay`, `value` | Длительность задержки в PCM-кадрах и коэффициент затухания; `value` задаёт выбранный параметр delay. |
| `pConfig`, `pAllocationCallbacks` | `pConfig` задаёт настройки. `pAllocationCallbacks` управляет выделением памяти; в вариантах с готовым heap размер сначала получают через `pHeapSizeInBytes`. |

- [`audio.ma_delay_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40776)

  **Форма вызова [`ma_delay_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40776):**

  ```lm2
  audio.miniaudio\ma_delay_config_init(input_channels input_sampleRate input_delayInFrames input_decay)
  ```

  **Реализация в заголовке:** [miniaudio.h:50563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-50563) · [LMX adapter: audio.lm2:40767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40767)

  Источник: [miniaudio.h:5018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5018) · [LMX adapter: audio.lm2:40767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40767) · [miniaudio.h:50563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-50563) · [LMX adapter: audio.lm2:40767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40767)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_4dd298c4767760e8).

  <a id="reading-method-capi_4dd298c4767760e8"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_delay_get_decay`](../../docs/core_catalog/bindings/audio.lm2#L49870)

  **Форма вызова [`ma_delay_get_decay`](../../docs/core_catalog/bindings/audio.lm2#L49870):**

  ```lm2
  audio.miniaudio\ma_delay_get_decay(input_pDelay)
  ```

  **Реализация в заголовке:** [miniaudio.h:50707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-50707) · [LMX adapter: audio.lm2:49864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49864)

  Источник: [miniaudio.h:5037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5037) · [LMX adapter: audio.lm2:49864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49864) · [miniaudio.h:5027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5027) · [LMX adapter: audio.lm2:49864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49864)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_fd068faa370c5be3).

  <a id="reading-method-capi_fd068faa370c5be3"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_delay_get_dry`](../../docs/core_catalog/bindings/audio.lm2#L49876)

  **Форма вызова [`ma_delay_get_dry`](../../docs/core_catalog/bindings/audio.lm2#L49876):**

  ```lm2
  audio.miniaudio\ma_delay_get_dry(input_pDelay)
  ```

  <a id="worked-capi_32af88b26d3a152f"></a>
  **Пример на LMX · `ma_delay_get_dry`**

  При добавлении эха часть исходного сигнала проходит без задержки. Найдём её вклад для отсчёта 0,8.

  ```lm2
  DirectSignal:
      const: delay :@audio.miniaudio\ma_delay
      return: float
      run:
          dry :float audio.miniaudio\ma_delay_get_dry(delay)
          return: dry * 0.8
  ```

  Если коэффициент прямого сигнала равен 0,5, его вклад равен 0,4. Эхо добавляется отдельно.

  **Реализация в заголовке:** [miniaudio.h:50689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-50689) · [LMX adapter: audio.lm2:49864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49864)

  Источник: [miniaudio.h:5035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5035) · [LMX adapter: audio.lm2:49864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49864) · [miniaudio.h:5027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5027) · [LMX adapter: audio.lm2:49864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49864)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_32af88b26d3a152f).

  <a id="reading-method-capi_32af88b26d3a152f"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_delay_get_wet`](../../docs/core_catalog/bindings/audio.lm2#L49882)

  **Форма вызова [`ma_delay_get_wet`](../../docs/core_catalog/bindings/audio.lm2#L49882):**

  ```lm2
  audio.miniaudio\ma_delay_get_wet(input_pDelay)
  ```

  **Реализация в заголовке:** [miniaudio.h:50671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-50671) · [LMX adapter: audio.lm2:49864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49864)

  Источник: [miniaudio.h:5033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5033) · [LMX adapter: audio.lm2:49864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49864) · [miniaudio.h:5027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5027) · [LMX adapter: audio.lm2:49864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49864)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_550d54b72419c9ed).

  <a id="reading-method-capi_550d54b72419c9ed"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_delay_init`](../../docs/core_catalog/bindings/audio.lm2#L41993)

  **Форма вызова [`ma_delay_init`](../../docs/core_catalog/bindings/audio.lm2#L41993):**

  ```lm2
  audio.miniaudio\ma_delay_init(input_pConfig input_pAllocationCallbacks input_pDelay)
  ```

  **Реализация в заголовке:** [miniaudio.h:50580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-50580) · [LMX adapter: audio.lm2:41981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41981)

  Источник: [miniaudio.h:5029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5029) · [LMX adapter: audio.lm2:41981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41981) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [LMX adapter: audio.lm2:41981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41981)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_36db5ee6c1c037d5).

  <a id="reading-method-capi_36db5ee6c1c037d5"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_delay_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40789)

  **Фрагмент исходного примера:**

  ```c
  }


  /* Echo / Delay. */
  {
      ma_delay_node_config delayNodeConfig = ma_delay_node_config_init(CHANNELS, SAMPLE_RATE, (ma_uint32)(SAMPLE_RATE * DELAY_IN_SECONDS), DECAY);

      result = ma_delay_node_init(&g_nodeGraph, &delayNodeConfig, NULL, &g_delayNode);
      if (result != MA_SUCCESS) {
          printf("ERROR: Failed to initialize delay node.");
          return -1;
      }

  ```

  Понадобится доступное звуковое устройство. Аргументы указаны в исходнике. Лицензия примера — Unlicense OR MIT-0.

  **Форма вызова [`ma_delay_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40789):**

  ```lm2
  audio.miniaudio\ma_delay_node_config_init(input_channels input_sampleRate input_delayInFrames input_decay)
  ```

  **Реализация в заголовке:** [miniaudio.h:76676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-76676) · [LMX adapter: audio.lm2:40780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40780)

  Источник: [miniaudio.h:11102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11102) · [LMX adapter: audio.lm2:40780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40780) · [node_graph.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fnode_graph.c&lang=ru#line-130)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_19b4bb3fb8f23b05).

  <a id="reading-method-capi_19b4bb3fb8f23b05"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_delay_node_get_decay`](../../docs/core_catalog/bindings/audio.lm2#L49893)

  **Форма вызова [`ma_delay_node_get_decay`](../../docs/core_catalog/bindings/audio.lm2#L49893):**

  ```lm2
  audio.miniaudio\ma_delay_node_get_decay(input_pDelayNode)
  ```

  **Реализация в заголовке:** [miniaudio.h:76791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-76791) · [LMX adapter: audio.lm2:49887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49887)

  Источник: [miniaudio.h:11118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11118) · [LMX adapter: audio.lm2:49887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49887) · [miniaudio.h:76791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-76791) · [LMX adapter: audio.lm2:49887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49887)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_37605cc4d409b4d0).

  <a id="reading-method-capi_37605cc4d409b4d0"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_delay_node_get_dry`](../../docs/core_catalog/bindings/audio.lm2#L49899)

  **Форма вызова [`ma_delay_node_get_dry`](../../docs/core_catalog/bindings/audio.lm2#L49899):**

  ```lm2
  audio.miniaudio\ma_delay_node_get_dry(input_pDelayNode)
  ```

  **Реализация в заголовке:** [miniaudio.h:76773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-76773) · [LMX adapter: audio.lm2:49887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49887)

  Источник: [miniaudio.h:11116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11116) · [LMX adapter: audio.lm2:49887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49887) · [miniaudio.h:76773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-76773) · [LMX adapter: audio.lm2:49887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49887)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_fe395108790c3b11).

  <a id="reading-method-capi_fe395108790c3b11"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_delay_node_get_wet`](../../docs/core_catalog/bindings/audio.lm2#L49905)

  **Форма вызова [`ma_delay_node_get_wet`](../../docs/core_catalog/bindings/audio.lm2#L49905):**

  ```lm2
  audio.miniaudio\ma_delay_node_get_wet(input_pDelayNode)
  ```

  **Реализация в заголовке:** [miniaudio.h:76755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-76755) · [LMX adapter: audio.lm2:49887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49887)

  Источник: [miniaudio.h:11114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11114) · [LMX adapter: audio.lm2:49887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49887) · [miniaudio.h:76755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-76755) · [LMX adapter: audio.lm2:49887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49887)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_ac515ad5e1a68e69).

  <a id="reading-method-capi_ac515ad5e1a68e69"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_delay_node_init`](../../docs/core_catalog/bindings/audio.lm2#L46256)

  **Фрагмент исходного примера:**

  ```c

  /* Echo / Delay. */
  {
      ma_delay_node_config delayNodeConfig = ma_delay_node_config_init(CHANNELS, SAMPLE_RATE, (ma_uint32)(SAMPLE_RATE * DELAY_IN_SECONDS), DECAY);

      result = ma_delay_node_init(&g_nodeGraph, &delayNodeConfig, NULL, &g_delayNode);
      if (result != MA_SUCCESS) {
          printf("ERROR: Failed to initialize delay node.");
          return -1;
      }

      /* Connect the output bus of the delay node to the input bus of the endpoint. */
      ma_node_attach_output_bus(&g_delayNode, 0, ma_node_graph_get_endpoint(&g_nodeGraph), 0);
  ```

  Понадобится доступное звуковое устройство. Аргументы указаны в исходнике. Лицензия примера — Unlicense OR MIT-0.

  **Форма вызова [`ma_delay_node_init`](../../docs/core_catalog/bindings/audio.lm2#L46256):**

  ```lm2
  audio.miniaudio\ma_delay_node_init(input_pNodeGraph input_pConfig input_pAllocationCallbacks input_pDelayNode)
  ```

  **Реализация в заголовке:** [miniaudio.h:76705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-76705) · [LMX adapter: audio.lm2:46241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46241)

  Источник: [miniaudio.h:11111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11111) · [LMX adapter: audio.lm2:46241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46241) · [node_graph.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fnode_graph.c&lang=ru#line-132)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_e7dada42e3f608d4).

  <a id="reading-method-capi_e7dada42e3f608d4"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_delay_node_set_decay`](../../docs/core_catalog/bindings/audio.lm2#L44725)

  **Форма вызова [`ma_delay_node_set_decay`](../../docs/core_catalog/bindings/audio.lm2#L44725):**

  ```lm2
  audio.miniaudio\ma_delay_node_set_decay(input_pDelayNode input_value)
  ```

  **Реализация в заголовке:** [miniaudio.h:76782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-76782) · [LMX adapter: audio.lm2:44718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44718)

  Источник: [miniaudio.h:11117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11117) · [LMX adapter: audio.lm2:44718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44718) · [miniaudio.h:76782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-76782) · [LMX adapter: audio.lm2:44718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44718)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_841de1d61cd79994).

  <a id="reading-method-capi_841de1d61cd79994"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_delay_node_set_dry`](../../docs/core_catalog/bindings/audio.lm2#L44732)

  **Форма вызова [`ma_delay_node_set_dry`](../../docs/core_catalog/bindings/audio.lm2#L44732):**

  ```lm2
  audio.miniaudio\ma_delay_node_set_dry(input_pDelayNode input_value)
  ```

  **Реализация в заголовке:** [miniaudio.h:76764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-76764) · [LMX adapter: audio.lm2:44718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44718)

  Источник: [miniaudio.h:11115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11115) · [LMX adapter: audio.lm2:44718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44718) · [miniaudio.h:76764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-76764) · [LMX adapter: audio.lm2:44718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44718)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_d5c08856866e9996).

  <a id="reading-method-capi_d5c08856866e9996"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_delay_node_set_wet`](../../docs/core_catalog/bindings/audio.lm2#L44739)

  **Форма вызова [`ma_delay_node_set_wet`](../../docs/core_catalog/bindings/audio.lm2#L44739):**

  ```lm2
  audio.miniaudio\ma_delay_node_set_wet(input_pDelayNode input_value)
  ```

  **Реализация в заголовке:** [miniaudio.h:76746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-76746) · [LMX adapter: audio.lm2:44718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44718)

  Источник: [miniaudio.h:11113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11113) · [LMX adapter: audio.lm2:44718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44718) · [miniaudio.h:76746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-76746) · [LMX adapter: audio.lm2:44718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44718)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_263794d73310664e).

  <a id="reading-method-capi_263794d73310664e"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_delay_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L44752)

  **Фрагмент исходного примера:**

  ```c

      /* Splitter. */
      ma_splitter_node_uninit(&g_splitterNode, NULL);

      /* Echo / Delay */
      ma_delay_node_uninit(&g_delayNode, NULL);

      /* Low Pass Filter */
      ma_lpf_node_uninit(&g_lpfNode, NULL);

      /* Node Graph */
      ma_node_graph_uninit(&g_nodeGraph, NULL);
  }
  ```

  Понадобится доступное звуковое устройство. Аргументы указаны в исходнике. Лицензия примера — Unlicense OR MIT-0.

  **Форма вызова [`ma_delay_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L44752):**

  ```lm2
  audio.miniaudio\ma_delay_node_uninit(input_pDelayNode input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [miniaudio.h:76735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-76735) · [LMX adapter: audio.lm2:44744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44744)

  Источник: [miniaudio.h:11112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11112) · [LMX adapter: audio.lm2:44744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44744) · [node_graph.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fnode_graph.c&lang=ru#line-238)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_3c9ae9b9519f2529).

  <a id="reading-method-capi_3c9ae9b9519f2529"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_delay_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44771)

  **Форма вызова [`ma_delay_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44771):**

  ```lm2
  audio.miniaudio\ma_delay_process_pcm_frames(input_pDelay input_pFramesOut input_pFramesIn input_frameCount)
  ```

  **Реализация в заголовке:** [miniaudio.h:50619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-50619) · [LMX adapter: audio.lm2:44757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44757)

  Источник: [miniaudio.h:5031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5031) · [LMX adapter: audio.lm2:44757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44757) · [miniaudio.h:50619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-50619) · [LMX adapter: audio.lm2:44757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44757)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_294e09f03c70c041).

  <a id="reading-method-capi_294e09f03c70c041"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_delay_set_decay`](../../docs/core_catalog/bindings/audio.lm2#L44699)

  **Форма вызова [`ma_delay_set_decay`](../../docs/core_catalog/bindings/audio.lm2#L44699):**

  ```lm2
  audio.miniaudio\ma_delay_set_decay(input_pDelay input_value)
  ```

  **Реализация в заголовке:** [miniaudio.h:50698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-50698) · [LMX adapter: audio.lm2:44692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44692)

  Источник: [miniaudio.h:5036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5036) · [LMX adapter: audio.lm2:44692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44692) · [miniaudio.h:5027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5027) · [LMX adapter: audio.lm2:44692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44692)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_34cff744c49a9ba6).

  <a id="reading-method-capi_34cff744c49a9ba6"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_delay_set_dry`](../../docs/core_catalog/bindings/audio.lm2#L44706)

  **Форма вызова [`ma_delay_set_dry`](../../docs/core_catalog/bindings/audio.lm2#L44706):**

  ```lm2
  audio.miniaudio\ma_delay_set_dry(input_pDelay input_value)
  ```

  **Реализация в заголовке:** [miniaudio.h:50680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-50680) · [LMX adapter: audio.lm2:44692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44692)

  Источник: [miniaudio.h:5034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5034) · [LMX adapter: audio.lm2:44692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44692) · [miniaudio.h:5027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5027) · [LMX adapter: audio.lm2:44692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44692)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_7d3f18a8fe1c95ab).

  <a id="reading-method-capi_7d3f18a8fe1c95ab"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_delay_set_wet`](../../docs/core_catalog/bindings/audio.lm2#L44713)

  **Форма вызова [`ma_delay_set_wet`](../../docs/core_catalog/bindings/audio.lm2#L44713):**

  ```lm2
  audio.miniaudio\ma_delay_set_wet(input_pDelay input_value)
  ```

  **Реализация в заголовке:** [miniaudio.h:50662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-50662) · [LMX adapter: audio.lm2:44692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44692)

  Источник: [miniaudio.h:5032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5032) · [LMX adapter: audio.lm2:44692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44692) · [miniaudio.h:5027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5027) · [LMX adapter: audio.lm2:44692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44692)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8565fb8781e90288).

  <a id="reading-method-capi_8565fb8781e90288"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_delay_uninit`](../../docs/core_catalog/bindings/audio.lm2#L44784)

  **Форма вызова [`ma_delay_uninit`](../../docs/core_catalog/bindings/audio.lm2#L44784):**

  ```lm2
  audio.miniaudio\ma_delay_uninit(input_pDelay input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [miniaudio.h:50610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-50610) · [LMX adapter: audio.lm2:44776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44776)

  Источник: [miniaudio.h:5030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5030) · [LMX adapter: audio.lm2:44776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44776) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [LMX adapter: audio.lm2:44776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44776)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8cb51506e4bda75a).

  <a id="reading-method-capi_8cb51506e4bda75a"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

<a id="family-audio-equalizer"></a>
### Коррекция частотной характеристики

| Аргументы | Назначение и использование |
| --- | --- |
| `pFilter`, `pNode` | Состояние фильтра/задержки либо соответствующий узел графа; хранит историю между блоками. |
| `pFramesIn`, `pFramesOut` | Входные и выходные PCM-данные; буферы готовят под формат, число каналов и запрошенное число кадров или отсчётов. |
| `frameCount`, `channels`, `format`, `sampleRate` | Размер блока в PCM-кадрах, число каналов, формат отсчёта и частота в Hz. |
| `frequency`, `gainDB`, `q`, `shelfSlope` | Частота среза/центра в Hz, усиление в dB, добротность `q` либо наклон полки. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` задаёт настройки. `pAllocationCallbacks` управляет выделением памяти; в вариантах с готовым heap размер сначала получают через `pHeapSizeInBytes`. |

- [`audio.ma_hishelf2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40337)

  **Форма вызова [`ma_hishelf2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40337):**

  ```lm2
  audio.miniaudio\ma_hishelf2_config_init(input_format input_channels input_sampleRate input_gainDB input_shelfSlope input_frequency)
  ```

  **Реализация в заголовке:** [miniaudio.h:50391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-50391) · [LMX adapter: audio.lm2:40325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40325)

  Источник: [miniaudio.h:4987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4987) · [LMX adapter: audio.lm2:40325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40325) · [miniaudio.h:50391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-50391) · [LMX adapter: audio.lm2:40325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40325)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_eb8c5cdce37ee216).

  <a id="reading-method-capi_eb8c5cdce37ee216"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_hishelf2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L42322)

  **Форма вызова [`ma_hishelf2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L42322):**

  ```lm2
  audio.miniaudio\ma_hishelf2_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  **Реализация в заголовке:** [miniaudio.h:50441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-50441) · [LMX adapter: audio.lm2:42313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42313)

  Источник: [miniaudio.h:4994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4994) · [LMX adapter: audio.lm2:42313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42313) · [miniaudio.h:50441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-50441) · [LMX adapter: audio.lm2:42313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42313)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_7f0ab69ad4746834).

  <a id="reading-method-capi_7f0ab69ad4746834"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_hishelf2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L50007)

  **Форма вызова [`ma_hishelf2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L50007):**

  ```lm2
  audio.miniaudio\ma_hishelf2_get_latency(input_pFilter)
  ```

  **Реализация в заголовке:** [miniaudio.h:50549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-50549) · [LMX adapter: audio.lm2:50001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50001)

  Источник: [miniaudio.h:5000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5000) · [LMX adapter: audio.lm2:50001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50001) · [miniaudio.h:50549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-50549) · [LMX adapter: audio.lm2:50001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50001)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_2515d3e9e609f551).

  <a id="reading-method-capi_2515d3e9e609f551"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_hishelf2_init`](../../docs/core_catalog/bindings/audio.lm2#L42294)

  **Форма вызова [`ma_hishelf2_init`](../../docs/core_catalog/bindings/audio.lm2#L42294):**

  ```lm2
  audio.miniaudio\ma_hishelf2_init(input_pConfig input_pAllocationCallbacks input_pFilter)
  ```

  **Реализация в заголовке:** [miniaudio.h:50473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-50473) · [LMX adapter: audio.lm2:42282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42282)

  Источник: [miniaudio.h:4996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4996) · [LMX adapter: audio.lm2:42282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42282) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [LMX adapter: audio.lm2:42282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42282)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_039456249d853f9d).

  <a id="reading-method-capi_039456249d853f9d"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_hishelf2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L42277)

  **Форма вызова [`ma_hishelf2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L42277):**

  ```lm2
  audio.miniaudio\ma_hishelf2_init_preallocated(input_pConfig input_pHeap input_pFilter)
  ```

  **Реализация в заголовке:** [miniaudio.h:50449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-50449) · [LMX adapter: audio.lm2:42265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42265)

  Источник: [miniaudio.h:4995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4995) · [LMX adapter: audio.lm2:42265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42265) · [miniaudio.h:50449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-50449) · [LMX adapter: audio.lm2:42265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42265)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_927d4e5be7adebe7).

  <a id="reading-method-capi_927d4e5be7adebe7"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_hishelf2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45478)

  **Форма вызова [`ma_hishelf2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45478):**

  ```lm2
  audio.miniaudio\ma_hishelf2_process_pcm_frames(input_pFilter input_pFramesOut input_pFramesIn input_frameCount)
  ```

  **Реализация в заголовке:** [miniaudio.h:50540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-50540) · [LMX adapter: audio.lm2:45464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45464)

  Источник: [miniaudio.h:4999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4999) · [LMX adapter: audio.lm2:45464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45464) · [miniaudio.h:50540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-50540) · [LMX adapter: audio.lm2:45464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45464)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_1622f46bc7206674).

  <a id="reading-method-capi_1622f46bc7206674"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_hishelf2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L42308)

  **Форма вызова [`ma_hishelf2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L42308):**

  ```lm2
  audio.miniaudio\ma_hishelf2_reinit(input_pConfig input_pFilter)
  ```

  **Реализация в заголовке:** [miniaudio.h:50512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-50512) · [LMX adapter: audio.lm2:42299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42299)

  Источник: [miniaudio.h:4998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4998) · [LMX adapter: audio.lm2:42299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42299) · [miniaudio.h:50512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-50512) · [LMX adapter: audio.lm2:42299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42299)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_49c30f91819ca0fe).

  <a id="reading-method-capi_49c30f91819ca0fe"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_hishelf2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L45491)

  **Форма вызова [`ma_hishelf2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L45491):**

  ```lm2
  audio.miniaudio\ma_hishelf2_uninit(input_pFilter input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [miniaudio.h:50503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-50503) · [LMX adapter: audio.lm2:45483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45483)

  Источник: [miniaudio.h:4997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4997) · [LMX adapter: audio.lm2:45483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45483) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [LMX adapter: audio.lm2:45483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45483)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_6c1a3106b8ec8da2).

  <a id="reading-method-capi_6c1a3106b8ec8da2"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_hishelf_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40691)

  **Форма вызова [`ma_hishelf_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40691):**

  ```lm2
  audio.miniaudio\ma_hishelf_node_config_init(input_channels input_sampleRate input_gainDB input_q input_frequency)
  ```

  **Реализация в заголовке:** [miniaudio.h:76584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-76584) · [LMX adapter: audio.lm2:40681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40681)

  Источник: [miniaudio.h:11082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11082) · [LMX adapter: audio.lm2:40681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40681) · [miniaudio.h:76584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-76584) · [LMX adapter: audio.lm2:40681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40681)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f3cc14e0489a414e).

  <a id="reading-method-capi_f3cc14e0489a414e"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_hishelf_node_init`](../../docs/core_catalog/bindings/audio.lm2#L46276)

  **Форма вызова [`ma_hishelf_node_init`](../../docs/core_catalog/bindings/audio.lm2#L46276):**

  ```lm2
  audio.miniaudio\ma_hishelf_node_init(input_pNodeGraph input_pConfig input_pAllocationCallbacks input_pNode)
  ```

  **Реализация в заголовке:** [miniaudio.h:76613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-76613) · [LMX adapter: audio.lm2:46261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46261)

  Источник: [miniaudio.h:11091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11091) · [LMX adapter: audio.lm2:46261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46261) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [LMX adapter: audio.lm2:46261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46261)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f5f6787799c1e59e).

  <a id="reading-method-capi_f5f6787799c1e59e"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_hishelf_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L42336)

  **Форма вызова [`ma_hishelf_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L42336):**

  ```lm2
  audio.miniaudio\ma_hishelf_node_reinit(input_pConfig input_pNode)
  ```

  **Реализация в заголовке:** [miniaudio.h:76650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-76650) · [LMX adapter: audio.lm2:42327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42327)

  Источник: [miniaudio.h:11092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11092) · [LMX adapter: audio.lm2:42327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42327) · [miniaudio.h:76650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-76650) · [LMX adapter: audio.lm2:42327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42327)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_835004481fa06ce1).

  <a id="reading-method-capi_835004481fa06ce1"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_hishelf_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L45504)

  **Форма вызова [`ma_hishelf_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L45504):**

  ```lm2
  audio.miniaudio\ma_hishelf_node_uninit(input_pNode input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [miniaudio.h:76661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-76661) · [LMX adapter: audio.lm2:45496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45496)

  Источник: [miniaudio.h:11093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11093) · [LMX adapter: audio.lm2:45496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45496) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [LMX adapter: audio.lm2:45496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45496)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_2959a5965437e461).

  <a id="reading-method-capi_2959a5965437e461"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_loshelf2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40353)

  **Форма вызова [`ma_loshelf2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40353):**

  ```lm2
  audio.miniaudio\ma_loshelf2_config_init(input_format input_channels input_sampleRate input_gainDB input_shelfSlope input_frequency)
  ```

  **Реализация в заголовке:** [miniaudio.h:50218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-50218) · [LMX adapter: audio.lm2:40341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40341)

  Источник: [miniaudio.h:4956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4956) · [LMX adapter: audio.lm2:40341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40341) · [miniaudio.h:50218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-50218) · [LMX adapter: audio.lm2:40341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40341)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_75add2890f10475d).

  <a id="reading-method-capi_75add2890f10475d"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_loshelf2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L42722)

  **Форма вызова [`ma_loshelf2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L42722):**

  ```lm2
  audio.miniaudio\ma_loshelf2_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  **Реализация в заголовке:** [miniaudio.h:50268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-50268) · [LMX adapter: audio.lm2:42713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42713)

  Источник: [miniaudio.h:4963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4963) · [LMX adapter: audio.lm2:42713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42713) · [miniaudio.h:50268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-50268) · [LMX adapter: audio.lm2:42713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42713)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_fd97ca549bff5cc5).

  <a id="reading-method-capi_fd97ca549bff5cc5"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_loshelf2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L50068)

  **Форма вызова [`ma_loshelf2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L50068):**

  ```lm2
  audio.miniaudio\ma_loshelf2_get_latency(input_pFilter)
  ```

  **Реализация в заголовке:** [miniaudio.h:50376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-50376) · [LMX adapter: audio.lm2:50062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50062)

  Источник: [miniaudio.h:4969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4969) · [LMX adapter: audio.lm2:50062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50062) · [miniaudio.h:50376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-50376) · [LMX adapter: audio.lm2:50062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50062)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_6ec99b42ab45de90).

  <a id="reading-method-capi_6ec99b42ab45de90"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_loshelf2_init`](../../docs/core_catalog/bindings/audio.lm2#L42694)

  **Форма вызова [`ma_loshelf2_init`](../../docs/core_catalog/bindings/audio.lm2#L42694):**

  ```lm2
  audio.miniaudio\ma_loshelf2_init(input_pConfig input_pAllocationCallbacks input_pFilter)
  ```

  **Реализация в заголовке:** [miniaudio.h:50300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-50300) · [LMX adapter: audio.lm2:42682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42682)

  Источник: [miniaudio.h:4965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4965) · [LMX adapter: audio.lm2:42682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42682) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [LMX adapter: audio.lm2:42682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42682)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_505870fea12163ca).

  <a id="reading-method-capi_505870fea12163ca"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_loshelf2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L42677)

  **Форма вызова [`ma_loshelf2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L42677):**

  ```lm2
  audio.miniaudio\ma_loshelf2_init_preallocated(input_pConfig input_pHeap input_pFilter)
  ```

  **Реализация в заголовке:** [miniaudio.h:50276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-50276) · [LMX adapter: audio.lm2:42665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42665)

  Источник: [miniaudio.h:4964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4964) · [LMX adapter: audio.lm2:42665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42665) · [miniaudio.h:50276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-50276) · [LMX adapter: audio.lm2:42665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42665)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a12ac573dc501057).

  <a id="reading-method-capi_a12ac573dc501057"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_loshelf2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45997)

  **Форма вызова [`ma_loshelf2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45997):**

  ```lm2
  audio.miniaudio\ma_loshelf2_process_pcm_frames(input_pFilter input_pFramesOut input_pFramesIn input_frameCount)
  ```

  **Реализация в заголовке:** [miniaudio.h:50367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-50367) · [LMX adapter: audio.lm2:45983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45983)

  Источник: [miniaudio.h:4968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4968) · [LMX adapter: audio.lm2:45983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45983) · [miniaudio.h:50367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-50367) · [LMX adapter: audio.lm2:45983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45983)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8e8e5f774cd2dd4b).

  <a id="reading-method-capi_8e8e5f774cd2dd4b"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_loshelf2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L42708)

  **Форма вызова [`ma_loshelf2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L42708):**

  ```lm2
  audio.miniaudio\ma_loshelf2_reinit(input_pConfig input_pFilter)
  ```

  **Реализация в заголовке:** [miniaudio.h:50339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-50339) · [LMX adapter: audio.lm2:42699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42699)

  Источник: [miniaudio.h:4967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4967) · [LMX adapter: audio.lm2:42699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42699) · [miniaudio.h:50339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-50339) · [LMX adapter: audio.lm2:42699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42699)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_c004d86957694cb1).

  <a id="reading-method-capi_c004d86957694cb1"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_loshelf2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L46010)

  **Форма вызова [`ma_loshelf2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L46010):**

  ```lm2
  audio.miniaudio\ma_loshelf2_uninit(input_pFilter input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [miniaudio.h:50330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-50330) · [LMX adapter: audio.lm2:46002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46002)

  Источник: [miniaudio.h:4966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4966) · [LMX adapter: audio.lm2:46002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46002) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [LMX adapter: audio.lm2:46002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46002)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_235d14bff0338350).

  <a id="reading-method-capi_235d14bff0338350"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_loshelf_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40705)

  **Форма вызова [`ma_loshelf_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40705):**

  ```lm2
  audio.miniaudio\ma_loshelf_node_config_init(input_channels input_sampleRate input_gainDB input_q input_frequency)
  ```

  **Реализация в заголовке:** [miniaudio.h:76490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-76490) · [LMX adapter: audio.lm2:40695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40695)

  Источник: [miniaudio.h:11059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11059) · [LMX adapter: audio.lm2:40695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40695) · [miniaudio.h:76490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-76490) · [LMX adapter: audio.lm2:40695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40695)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_143891e3b3462727).

  <a id="reading-method-capi_143891e3b3462727"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_loshelf_node_init`](../../docs/core_catalog/bindings/audio.lm2#L46316)

  **Форма вызова [`ma_loshelf_node_init`](../../docs/core_catalog/bindings/audio.lm2#L46316):**

  ```lm2
  audio.miniaudio\ma_loshelf_node_init(input_pNodeGraph input_pConfig input_pAllocationCallbacks input_pNode)
  ```

  **Реализация в заголовке:** [miniaudio.h:76519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-76519) · [LMX adapter: audio.lm2:46301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46301)

  Источник: [miniaudio.h:11068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11068) · [LMX adapter: audio.lm2:46301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46301) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [LMX adapter: audio.lm2:46301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46301)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_6c7ec1519985b5c3).

  <a id="reading-method-capi_6c7ec1519985b5c3"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_loshelf_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L42736)

  **Форма вызова [`ma_loshelf_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L42736):**

  ```lm2
  audio.miniaudio\ma_loshelf_node_reinit(input_pConfig input_pNode)
  ```

  **Реализация в заголовке:** [miniaudio.h:76556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-76556) · [LMX adapter: audio.lm2:42727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42727)

  Источник: [miniaudio.h:11069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11069) · [LMX adapter: audio.lm2:42727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42727) · [miniaudio.h:76556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-76556) · [LMX adapter: audio.lm2:42727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42727)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_e0403f478f81dc63).

  <a id="reading-method-capi_e0403f478f81dc63"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_loshelf_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L46023)

  **Форма вызова [`ma_loshelf_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L46023):**

  ```lm2
  audio.miniaudio\ma_loshelf_node_uninit(input_pNode input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [miniaudio.h:76567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-76567) · [LMX adapter: audio.lm2:46015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46015)

  Источник: [miniaudio.h:11070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11070) · [LMX adapter: audio.lm2:46015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46015) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [LMX adapter: audio.lm2:46015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46015)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_d69cb0e24afe2d25).

  <a id="reading-method-capi_d69cb0e24afe2d25"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_peak2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40321)

  **Форма вызова [`ma_peak2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40321):**

  ```lm2
  audio.miniaudio\ma_peak2_config_init(input_format input_channels input_sampleRate input_gainDB input_q input_frequency)
  ```

  **Реализация в заголовке:** [miniaudio.h:50043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-50043) · [LMX adapter: audio.lm2:40309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40309)

  Источник: [miniaudio.h:4925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4925) · [LMX adapter: audio.lm2:40309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40309) · [miniaudio.h:50043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-50043) · [LMX adapter: audio.lm2:40309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40309)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_1be1b055b07388db).

  <a id="reading-method-capi_1be1b055b07388db"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_peak2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L43242)

  **Форма вызова [`ma_peak2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L43242):**

  ```lm2
  audio.miniaudio\ma_peak2_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  <a id="worked-capi_f69ee4c50297bfdc"></a>
  **Пример на LMX · `ma_peak2_get_heap_size`**

  Усилим область около 2 кГц на 3 дБ. Перед созданием этой полосы эквалайзера проверим запас 64 байта.

  ```lm2
  EqualizerBand:
      const: band :@audio.miniaudio\ma_peak2_config
      return: int
      run:
          bytes :size_t 0
          status :audio.miniaudio\ma_result audio.miniaudio\ma_peak2_get_heap_size(band, @bytes)
          if: status != 0
              return: 0
          return: bytes <= 64
  ```

  Размер относится к рабочему состоянию фильтра. Буфер с самой музыкой хранится отдельно.

  **Реализация в заголовке:** [miniaudio.h:50095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-50095) · [LMX adapter: audio.lm2:43233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43233)

  Источник: [miniaudio.h:4932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4932) · [LMX adapter: audio.lm2:43233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43233) · [miniaudio.h:50095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-50095) · [LMX adapter: audio.lm2:43233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43233)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f69ee4c50297bfdc).

  <a id="reading-method-capi_f69ee4c50297bfdc"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_peak2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L50245)

  **Форма вызова [`ma_peak2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L50245):**

  ```lm2
  audio.miniaudio\ma_peak2_get_latency(input_pFilter)
  ```

  **Реализация в заголовке:** [miniaudio.h:50203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-50203) · [LMX adapter: audio.lm2:50239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50239)

  Источник: [miniaudio.h:4938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4938) · [LMX adapter: audio.lm2:50239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50239) · [miniaudio.h:50203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-50203) · [LMX adapter: audio.lm2:50239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50239)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_7667bfe2a30957a0).

  <a id="reading-method-capi_7667bfe2a30957a0"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_peak2_init`](../../docs/core_catalog/bindings/audio.lm2#L43214)

  **Форма вызова [`ma_peak2_init`](../../docs/core_catalog/bindings/audio.lm2#L43214):**

  ```lm2
  audio.miniaudio\ma_peak2_init(input_pConfig input_pAllocationCallbacks input_pFilter)
  ```

  **Реализация в заголовке:** [miniaudio.h:50127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-50127) · [LMX adapter: audio.lm2:43202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43202)

  Источник: [miniaudio.h:4934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4934) · [LMX adapter: audio.lm2:43202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43202) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [LMX adapter: audio.lm2:43202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43202)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_990c6a089889f176).

  <a id="reading-method-capi_990c6a089889f176"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_peak2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L43197)

  **Форма вызова [`ma_peak2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L43197):**

  ```lm2
  audio.miniaudio\ma_peak2_init_preallocated(input_pConfig input_pHeap input_pFilter)
  ```

  **Реализация в заголовке:** [miniaudio.h:50103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-50103) · [LMX adapter: audio.lm2:43185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43185)

  Источник: [miniaudio.h:4933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4933) · [LMX adapter: audio.lm2:43185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43185) · [miniaudio.h:50103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-50103) · [LMX adapter: audio.lm2:43185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43185)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_dd827a65a03b43a2).

  <a id="reading-method-capi_dd827a65a03b43a2"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_peak2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46990)

  **Форма вызова [`ma_peak2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46990):**

  ```lm2
  audio.miniaudio\ma_peak2_process_pcm_frames(input_pFilter input_pFramesOut input_pFramesIn input_frameCount)
  ```

  **Реализация в заголовке:** [miniaudio.h:50194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-50194) · [LMX adapter: audio.lm2:46976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46976)

  Источник: [miniaudio.h:4937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4937) · [LMX adapter: audio.lm2:46976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46976) · [miniaudio.h:50194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-50194) · [LMX adapter: audio.lm2:46976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46976)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_bab67edf3b61c8b7).

  <a id="reading-method-capi_bab67edf3b61c8b7"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_peak2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L43228)

  **Форма вызова [`ma_peak2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L43228):**

  ```lm2
  audio.miniaudio\ma_peak2_reinit(input_pConfig input_pFilter)
  ```

  **Реализация в заголовке:** [miniaudio.h:50166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-50166) · [LMX adapter: audio.lm2:43219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43219)

  Источник: [miniaudio.h:4936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4936) · [LMX adapter: audio.lm2:43219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43219) · [miniaudio.h:50166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-50166) · [LMX adapter: audio.lm2:43219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43219)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_6f96eac3e3fefdc0).

  <a id="reading-method-capi_6f96eac3e3fefdc0"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_peak2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47003)

  **Форма вызова [`ma_peak2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47003):**

  ```lm2
  audio.miniaudio\ma_peak2_uninit(input_pFilter input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [miniaudio.h:50157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-50157) · [LMX adapter: audio.lm2:46995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46995)

  Источник: [miniaudio.h:4935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4935) · [LMX adapter: audio.lm2:46995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46995) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [LMX adapter: audio.lm2:46995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46995)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8b81211b8da8aa86).

  <a id="reading-method-capi_8b81211b8da8aa86"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_peak_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40719)

  **Форма вызова [`ma_peak_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40719):**

  ```lm2
  audio.miniaudio\ma_peak_node_config_init(input_channels input_sampleRate input_gainDB input_q input_frequency)
  ```

  **Реализация в заголовке:** [miniaudio.h:76395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-76395) · [LMX adapter: audio.lm2:40709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40709)

  Источник: [miniaudio.h:11036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11036) · [LMX adapter: audio.lm2:40709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40709) · [miniaudio.h:76395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-76395) · [LMX adapter: audio.lm2:40709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40709)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_24a6bfcb1586e992).

  <a id="reading-method-capi_24a6bfcb1586e992"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_peak_node_init`](../../docs/core_catalog/bindings/audio.lm2#L46433)

  **Форма вызова [`ma_peak_node_init`](../../docs/core_catalog/bindings/audio.lm2#L46433):**

  ```lm2
  audio.miniaudio\ma_peak_node_init(input_pNodeGraph input_pConfig input_pAllocationCallbacks input_pNode)
  ```

  **Реализация в заголовке:** [miniaudio.h:76424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-76424) · [LMX adapter: audio.lm2:46418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46418)

  Источник: [miniaudio.h:11045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11045) · [LMX adapter: audio.lm2:46418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46418) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [LMX adapter: audio.lm2:46418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46418)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_09ad9e98ec9f6455).

  <a id="reading-method-capi_09ad9e98ec9f6455"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_peak_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L43256)

  **Форма вызова [`ma_peak_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L43256):**

  ```lm2
  audio.miniaudio\ma_peak_node_reinit(input_pConfig input_pNode)
  ```

  **Реализация в заголовке:** [miniaudio.h:76462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-76462) · [LMX adapter: audio.lm2:43247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43247)

  Источник: [miniaudio.h:11046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11046) · [LMX adapter: audio.lm2:43247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43247) · [miniaudio.h:76462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-76462) · [LMX adapter: audio.lm2:43247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43247)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_1c6af14e20ecd8f4).

  <a id="reading-method-capi_1c6af14e20ecd8f4"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_peak_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47016)

  **Форма вызова [`ma_peak_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47016):**

  ```lm2
  audio.miniaudio\ma_peak_node_uninit(input_pNode input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [miniaudio.h:76473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-76473) · [LMX adapter: audio.lm2:47008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47008)

  Источник: [miniaudio.h:11047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11047) · [LMX adapter: audio.lm2:47008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47008) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [LMX adapter: audio.lm2:47008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47008)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_11e93fb1654a2dbb).

  <a id="reading-method-capi_11e93fb1654a2dbb"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

<a id="family-audio-highpass"></a>
### Фильтры верхних частот

| Аргументы | Назначение и использование |
| --- | --- |
| `pHPF`, `pLPF`, `pNode` | Состояние фильтра/задержки либо соответствующий узел графа; хранит историю между блоками. |
| `pFramesIn`, `pFramesOut` | Входные и выходные PCM-данные; буферы готовят под формат, число каналов и запрошенное число кадров или отсчётов. |
| `frameCount`, `channels`, `format`, `sampleRate` | Размер блока в PCM-кадрах, число каналов, формат отсчёта и частота в Hz. |
| `cutoffFrequency`, `q` | Частота среза/центра в Hz, усиление в dB, добротность `q` либо наклон полки. |
| `order` | Коэффициенты числителя `b` и знаменателя `a` секции biquad; `order` — порядок составного фильтра. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` задаёт настройки. `pAllocationCallbacks` управляет выделением памяти; в вариантах с готовым heap размер сначала получают через `pHeapSizeInBytes`. |

- [`audio.ma_hpf1_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40213)

  **Форма вызова [`ma_hpf1_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40213):**

  ```lm2
  audio.miniaudio\ma_hpf1_config_init(input_format input_channels input_sampleRate input_cutoffFrequency)
  ```

  **Реализация в заголовке:** [miniaudio.h:48561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-48561) · [LMX adapter: audio.lm2:40203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40203)

  Источник: [miniaudio.h:4746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4746) · [LMX adapter: audio.lm2:40203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40203) · [miniaudio.h:48561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-48561) · [LMX adapter: audio.lm2:40203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40203)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_1967fcc8c16afc4c).

  <a id="reading-method-capi_1967fcc8c16afc4c"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_hpf1_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L42398)

  **Форма вызова [`ma_hpf1_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L42398):**

  ```lm2
  audio.miniaudio\ma_hpf1_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  **Реализация в заголовке:** [miniaudio.h:48626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-48626) · [LMX adapter: audio.lm2:42389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42389)

  Источник: [miniaudio.h:4761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4761) · [LMX adapter: audio.lm2:42389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42389) · [miniaudio.h:48626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-48626) · [LMX adapter: audio.lm2:42389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42389)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_6723b32695c87456).

  <a id="reading-method-capi_6723b32695c87456"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_hpf1_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L50029)

  **Форма вызова [`ma_hpf1_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L50029):**

  ```lm2
  audio.miniaudio\ma_hpf1_get_latency(input_pHPF)
  ```

  **Реализация в заголовке:** [miniaudio.h:48821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-48821) · [LMX adapter: audio.lm2:50023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50023)

  Источник: [miniaudio.h:4767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4767) · [LMX adapter: audio.lm2:50023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50023) · [miniaudio.h:48821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-48821) · [LMX adapter: audio.lm2:50023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50023)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_b1621a9752d9f7a0).

  <a id="reading-method-capi_b1621a9752d9f7a0"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_hpf1_init`](../../docs/core_catalog/bindings/audio.lm2#L42370)

  **Форма вызова [`ma_hpf1_init`](../../docs/core_catalog/bindings/audio.lm2#L42370):**

  ```lm2
  audio.miniaudio\ma_hpf1_init(input_pConfig input_pAllocationCallbacks input_pHPF)
  ```

  **Реализация в заголовке:** [miniaudio.h:48669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-48669) · [LMX adapter: audio.lm2:42358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42358)

  Источник: [miniaudio.h:4763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4763) · [LMX adapter: audio.lm2:42358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42358) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [LMX adapter: audio.lm2:42358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42358)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_e9c7106eaa013121).

  <a id="reading-method-capi_e9c7106eaa013121"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_hpf1_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L42353)

  **Форма вызова [`ma_hpf1_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L42353):**

  ```lm2
  audio.miniaudio\ma_hpf1_init_preallocated(input_pConfig input_pHeap input_pLPF)
  ```

  **Реализация в заголовке:** [miniaudio.h:48645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-48645) · [LMX adapter: audio.lm2:42341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42341)

  Источник: [miniaudio.h:4762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4762) · [LMX adapter: audio.lm2:42341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42341) · [miniaudio.h:48645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-48645) · [LMX adapter: audio.lm2:42341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42341)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_d5f9705e50873729).

  <a id="reading-method-capi_d5f9705e50873729"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_hpf1_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45523)

  **Форма вызова [`ma_hpf1_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45523):**

  ```lm2
  audio.miniaudio\ma_hpf1_process_pcm_frames(input_pHPF input_pFramesOut input_pFramesIn input_frameCount)
  ```

  **Реализация в заголовке:** [miniaudio.h:48785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-48785) · [LMX adapter: audio.lm2:45509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45509)

  Источник: [miniaudio.h:4766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4766) · [LMX adapter: audio.lm2:45509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45509) · [miniaudio.h:48785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-48785) · [LMX adapter: audio.lm2:45509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45509)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_989d7867f1403097).

  <a id="reading-method-capi_989d7867f1403097"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_hpf1_reinit`](../../docs/core_catalog/bindings/audio.lm2#L42384)

  **Форма вызова [`ma_hpf1_reinit`](../../docs/core_catalog/bindings/audio.lm2#L42384):**

  ```lm2
  audio.miniaudio\ma_hpf1_reinit(input_pConfig input_pHPF)
  ```

  **Реализация в заголовке:** [miniaudio.h:48710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-48710) · [LMX adapter: audio.lm2:42375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42375)

  Источник: [miniaudio.h:4765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4765) · [LMX adapter: audio.lm2:42375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42375) · [miniaudio.h:48710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-48710) · [LMX adapter: audio.lm2:42375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42375)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_fe72f52fcf61aa49).

  <a id="reading-method-capi_fe72f52fcf61aa49"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_hpf1_uninit`](../../docs/core_catalog/bindings/audio.lm2#L45536)

  **Форма вызова [`ma_hpf1_uninit`](../../docs/core_catalog/bindings/audio.lm2#L45536):**

  ```lm2
  audio.miniaudio\ma_hpf1_uninit(input_pHPF input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [miniaudio.h:48699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-48699) · [LMX adapter: audio.lm2:45528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45528)

  Источник: [miniaudio.h:4764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4764) · [LMX adapter: audio.lm2:45528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45528) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [LMX adapter: audio.lm2:45528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45528)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_06dd8d3cf922d63d).

  <a id="reading-method-capi_06dd8d3cf922d63d"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_hpf2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40258)

  **Форма вызова [`ma_hpf2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40258):**

  ```lm2
  audio.miniaudio\ma_hpf2_config_init(input_format input_channels input_sampleRate input_cutoffFrequency input_q)
  ```

  **Реализация в заголовке:** [miniaudio.h:48574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-48574) · [LMX adapter: audio.lm2:40247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40247)

  Источник: [miniaudio.h:4747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4747) · [LMX adapter: audio.lm2:40247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40247) · [miniaudio.h:48574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-48574) · [LMX adapter: audio.lm2:40247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40247)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_183d5158ccc48fc6).

  <a id="reading-method-capi_183d5158ccc48fc6"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_hpf2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L42460)

  **Форма вызова [`ma_hpf2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L42460):**

  ```lm2
  audio.miniaudio\ma_hpf2_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  **Реализация в заголовке:** [miniaudio.h:48861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-48861) · [LMX adapter: audio.lm2:42451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42451)

  Источник: [miniaudio.h:4774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4774) · [LMX adapter: audio.lm2:42451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42451) · [miniaudio.h:48861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-48861) · [LMX adapter: audio.lm2:42451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42451)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_056b633c43e3da45).

  <a id="reading-method-capi_056b633c43e3da45"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_hpf2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L50040)

  **Форма вызова [`ma_hpf2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L50040):**

  ```lm2
  audio.miniaudio\ma_hpf2_get_latency(input_pHPF)
  ```

  **Реализация в заголовке:** [miniaudio.h:48969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-48969) · [LMX adapter: audio.lm2:50034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50034)

  Источник: [miniaudio.h:4780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4780) · [LMX adapter: audio.lm2:50034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50034) · [miniaudio.h:48969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-48969) · [LMX adapter: audio.lm2:50034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50034)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_67dacd07092da222).

  <a id="reading-method-capi_67dacd07092da222"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_hpf2_init`](../../docs/core_catalog/bindings/audio.lm2#L42432)

  **Форма вызова [`ma_hpf2_init`](../../docs/core_catalog/bindings/audio.lm2#L42432):**

  ```lm2
  audio.miniaudio\ma_hpf2_init(input_pConfig input_pAllocationCallbacks input_pHPF)
  ```

  **Реализация в заголовке:** [miniaudio.h:48893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-48893) · [LMX adapter: audio.lm2:42420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42420)

  Источник: [miniaudio.h:4776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4776) · [LMX adapter: audio.lm2:42420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42420) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [LMX adapter: audio.lm2:42420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42420)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_008c88d97cfcb761).

  <a id="reading-method-capi_008c88d97cfcb761"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_hpf2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L42415)

  **Форма вызова [`ma_hpf2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L42415):**

  ```lm2
  audio.miniaudio\ma_hpf2_init_preallocated(input_pConfig input_pHeap input_pHPF)
  ```

  **Реализация в заголовке:** [miniaudio.h:48869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-48869) · [LMX adapter: audio.lm2:42403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42403)

  Источник: [miniaudio.h:4775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4775) · [LMX adapter: audio.lm2:42403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42403) · [miniaudio.h:48869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-48869) · [LMX adapter: audio.lm2:42403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42403)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_36de7c16e0fa4b0d).

  <a id="reading-method-capi_36de7c16e0fa4b0d"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_hpf2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45555)

  **Форма вызова [`ma_hpf2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45555):**

  ```lm2
  audio.miniaudio\ma_hpf2_process_pcm_frames(input_pHPF input_pFramesOut input_pFramesIn input_frameCount)
  ```

  **Реализация в заголовке:** [miniaudio.h:48960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-48960) · [LMX adapter: audio.lm2:45541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45541)

  Источник: [miniaudio.h:4779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4779) · [LMX adapter: audio.lm2:45541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45541) · [miniaudio.h:48960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-48960) · [LMX adapter: audio.lm2:45541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45541)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_1edbf765d9413b8d).

  <a id="reading-method-capi_1edbf765d9413b8d"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_hpf2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L42446)

  **Форма вызова [`ma_hpf2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L42446):**

  ```lm2
  audio.miniaudio\ma_hpf2_reinit(input_pConfig input_pHPF)
  ```

  **Реализация в заголовке:** [miniaudio.h:48932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-48932) · [LMX adapter: audio.lm2:42437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42437)

  Источник: [miniaudio.h:4778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4778) · [LMX adapter: audio.lm2:42437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42437) · [miniaudio.h:48932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-48932) · [LMX adapter: audio.lm2:42437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42437)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_c116b8e88ef302c1).

  <a id="reading-method-capi_c116b8e88ef302c1"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_hpf2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L45568)

  **Форма вызова [`ma_hpf2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L45568):**

  ```lm2
  audio.miniaudio\ma_hpf2_uninit(input_pHPF input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [miniaudio.h:48923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-48923) · [LMX adapter: audio.lm2:45560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45560)

  Источник: [miniaudio.h:4777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4777) · [LMX adapter: audio.lm2:45560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45560) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [LMX adapter: audio.lm2:45560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45560)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_683430b3ce3a6cc4).

  <a id="reading-method-capi_683430b3ce3a6cc4"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_hpf_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40386)

  **Форма вызова [`ma_hpf_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40386):**

  ```lm2
  audio.miniaudio\ma_hpf_config_init(input_format input_channels input_sampleRate input_cutoffFrequency input_order)
  ```

  **Реализация в заголовке:** [miniaudio.h:48979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-48979) · [LMX adapter: audio.lm2:40374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40374)

  Источник: [miniaudio.h:4792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4792) · [LMX adapter: audio.lm2:40374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40374) · [miniaudio.h:48979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-48979) · [LMX adapter: audio.lm2:40374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40374)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_ad236c6649166306).

  <a id="reading-method-capi_ad236c6649166306"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_hpf_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L42535)

  **Форма вызова [`ma_hpf_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L42535):**

  ```lm2
  audio.miniaudio\ma_hpf_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  <a id="worked-capi_21e3932b005fe599"></a>
  **Пример на LMX · `ma_hpf_get_heap_size`**

  Чтобы ослабить низкий гул, настроим фильтр верхних частот со срезом 80 Гц. Для состояния зарезервировано 512 байтов.

  ```lm2
  RemoveRumble:
      const: highPass :@audio.miniaudio\ma_hpf_config
      return: int
      run:
          bytes :size_t 0
          status :audio.miniaudio\ma_result audio.miniaudio\ma_hpf_get_heap_size(highPass, @bytes)
          if: status != 0
              return: 0
          return: bytes <= 512
  ```

  Метод проверяет вместимость для выбранного порядка и числа каналов до обработки первого кадра.

  **Реализация в заголовке:** [miniaudio.h:49204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-49204) · [LMX adapter: audio.lm2:42526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42526)

  Источник: [miniaudio.h:4809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4809) · [LMX adapter: audio.lm2:42526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42526) · [miniaudio.h:49204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-49204) · [LMX adapter: audio.lm2:42526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42526)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_21e3932b005fe599).

  <a id="reading-method-capi_21e3932b005fe599"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_hpf_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L50018)

  **Форма вызова [`ma_hpf_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L50018):**

  ```lm2
  audio.miniaudio\ma_hpf_get_latency(input_pHPF)
  ```

  **Реализация в заголовке:** [miniaudio.h:49369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-49369) · [LMX adapter: audio.lm2:50012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50012)

  Источник: [miniaudio.h:4815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4815) · [LMX adapter: audio.lm2:50012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50012) · [miniaudio.h:49369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-49369) · [LMX adapter: audio.lm2:50012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50012)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_6b5cb7a1f09ac96b).

  <a id="reading-method-capi_6b5cb7a1f09ac96b"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_hpf_init`](../../docs/core_catalog/bindings/audio.lm2#L42494)

  **Форма вызова [`ma_hpf_init`](../../docs/core_catalog/bindings/audio.lm2#L42494):**

  ```lm2
  audio.miniaudio\ma_hpf_init(input_pConfig input_pAllocationCallbacks input_pHPF)
  ```

  **Реализация в заголовке:** [miniaudio.h:49236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-49236) · [LMX adapter: audio.lm2:42482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42482)

  Источник: [miniaudio.h:4811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4811) · [LMX adapter: audio.lm2:42482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42482) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [LMX adapter: audio.lm2:42482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42482)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_c030bf6db5461086).

  <a id="reading-method-capi_c030bf6db5461086"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_hpf_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L42477)

  **Форма вызова [`ma_hpf_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L42477):**

  ```lm2
  audio.miniaudio\ma_hpf_init_preallocated(input_pConfig input_pHeap input_pLPF)
  ```

  **Реализация в заголовке:** [miniaudio.h:49225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-49225) · [LMX adapter: audio.lm2:42465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42465)

  Источник: [miniaudio.h:4810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4810) · [LMX adapter: audio.lm2:42465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42465) · [miniaudio.h:49225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-49225) · [LMX adapter: audio.lm2:42465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42465)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_aee378d8faf6eb03).

  <a id="reading-method-capi_aee378d8faf6eb03"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_hpf_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40748)

  **Форма вызова [`ma_hpf_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40748):**

  ```lm2
  audio.miniaudio\ma_hpf_node_config_init(input_channels input_sampleRate input_cutoffFrequency input_order)
  ```

  **Реализация в заголовке:** [miniaudio.h:76112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-76112) · [LMX adapter: audio.lm2:40738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40738)

  Источник: [miniaudio.h:10967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10967) · [LMX adapter: audio.lm2:40738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40738) · [miniaudio.h:76112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-76112) · [LMX adapter: audio.lm2:40738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40738)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_451e5e6d2b47fb7b).

  <a id="reading-method-capi_451e5e6d2b47fb7b"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_hpf_node_init`](../../docs/core_catalog/bindings/audio.lm2#L46296)

  **Форма вызова [`ma_hpf_node_init`](../../docs/core_catalog/bindings/audio.lm2#L46296):**

  ```lm2
  audio.miniaudio\ma_hpf_node_init(input_pNodeGraph input_pConfig input_pAllocationCallbacks input_pNode)
  ```

  **Реализация в заголовке:** [miniaudio.h:76141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-76141) · [LMX adapter: audio.lm2:46281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46281)

  Источник: [miniaudio.h:10976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10976) · [LMX adapter: audio.lm2:46281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46281) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [LMX adapter: audio.lm2:46281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46281)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_37e015f743ea069a).

  <a id="reading-method-capi_37e015f743ea069a"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_hpf_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L42521)

  **Форма вызова [`ma_hpf_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L42521):**

  ```lm2
  audio.miniaudio\ma_hpf_node_reinit(input_pConfig input_pNode)
  ```

  **Реализация в заголовке:** [miniaudio.h:76178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-76178) · [LMX adapter: audio.lm2:42513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42513)

  Источник: [miniaudio.h:10977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10977) · [LMX adapter: audio.lm2:42513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42513) · [miniaudio.h:76178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-76178) · [LMX adapter: audio.lm2:42513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42513)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_aabdc56743371408).

  <a id="reading-method-capi_aabdc56743371408"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_hpf_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L45580)

  **Форма вызова [`ma_hpf_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L45580):**

  ```lm2
  audio.miniaudio\ma_hpf_node_uninit(input_pNode input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [miniaudio.h:76189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-76189) · [LMX adapter: audio.lm2:45573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45573)

  Источник: [miniaudio.h:10978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10978) · [LMX adapter: audio.lm2:45573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45573) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [LMX adapter: audio.lm2:45573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45573)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_bfceadf2913c85ff).

  <a id="reading-method-capi_bfceadf2913c85ff"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_hpf_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45599)

  **Форма вызова [`ma_hpf_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45599):**

  ```lm2
  audio.miniaudio\ma_hpf_process_pcm_frames(input_pHPF input_pFramesOut input_pFramesIn input_frameCount)
  ```

  **Реализация в заголовке:** [miniaudio.h:49293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-49293) · [LMX adapter: audio.lm2:45585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45585)

  Источник: [miniaudio.h:4814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4814) · [LMX adapter: audio.lm2:45585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45585) · [miniaudio.h:49293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-49293) · [LMX adapter: audio.lm2:45585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45585)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_14cd2a43e1079f15).

  <a id="reading-method-capi_14cd2a43e1079f15"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_hpf_reinit`](../../docs/core_catalog/bindings/audio.lm2#L42508)

  **Форма вызова [`ma_hpf_reinit`](../../docs/core_catalog/bindings/audio.lm2#L42508):**

  ```lm2
  audio.miniaudio\ma_hpf_reinit(input_pConfig input_pHPF)
  ```

  **Реализация в заголовке:** [miniaudio.h:49288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-49288) · [LMX adapter: audio.lm2:42499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42499)

  Источник: [miniaudio.h:4813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4813) · [LMX adapter: audio.lm2:42499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42499) · [miniaudio.h:49288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-49288) · [LMX adapter: audio.lm2:42499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42499)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_77cb95ec628af8e8).

  <a id="reading-method-capi_77cb95ec628af8e8"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_hpf_uninit`](../../docs/core_catalog/bindings/audio.lm2#L45612)

  **Форма вызова [`ma_hpf_uninit`](../../docs/core_catalog/bindings/audio.lm2#L45612):**

  ```lm2
  audio.miniaudio\ma_hpf_uninit(input_pHPF input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [miniaudio.h:49266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-49266) · [LMX adapter: audio.lm2:45604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45604)

  Источник: [miniaudio.h:4812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4812) · [LMX adapter: audio.lm2:45604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45604) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [LMX adapter: audio.lm2:45604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45604)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a5ca7881a4488fe8).

  <a id="reading-method-capi_a5ca7881a4488fe8"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

<a id="family-audio-lowpass"></a>
### Фильтры нижних частот

| Аргументы | Назначение и использование |
| --- | --- |
| `pHPF`, `pLPF`, `pNode` | Состояние фильтра/задержки либо соответствующий узел графа; хранит историю между блоками. |
| `pFramesIn`, `pFramesOut` | Входные и выходные PCM-данные; буферы готовят под формат, число каналов и запрошенное число кадров или отсчётов. |
| `frameCount`, `channels`, `format`, `sampleRate` | Размер блока в PCM-кадрах, число каналов, формат отсчёта и частота в Hz. |
| `cutoffFrequency`, `q` | Частота среза/центра в Hz, усиление в dB, добротность `q` либо наклон полки. |
| `order` | Коэффициенты числителя `b` и знаменателя `a` секции biquad; `order` — порядок составного фильтра. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` задаёт настройки. `pAllocationCallbacks` управляет выделением памяти; в вариантах с готовым heap размер сначала получают через `pHeapSizeInBytes`. |

- [`audio.ma_lpf1_clear_cache`](../../docs/core_catalog/bindings/audio.lm2#L51372)

  **Форма вызова [`ma_lpf1_clear_cache`](../../docs/core_catalog/bindings/audio.lm2#L51372):**

  ```lm2
  audio.miniaudio\ma_lpf1_clear_cache(input_pLPF)
  ```

  **Реализация в заголовке:** [miniaudio.h:47859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-47859) · [LMX adapter: audio.lm2:51366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51366)

  Источник: [miniaudio.h:4677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4677) · [LMX adapter: audio.lm2:51366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51366) · [miniaudio.h:47859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-47859) · [LMX adapter: audio.lm2:51366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51366)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_381ffd9abd00d65e).

  <a id="reading-method-capi_381ffd9abd00d65e"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_lpf1_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40227)

  **Форма вызова [`ma_lpf1_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40227):**

  ```lm2
  audio.miniaudio\ma_lpf1_config_init(input_format input_channels input_sampleRate input_cutoffFrequency)
  ```

  **Реализация в заголовке:** [miniaudio.h:47673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-47673) · [LMX adapter: audio.lm2:40217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40217)

  Источник: [miniaudio.h:4657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4657) · [LMX adapter: audio.lm2:40217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40217) · [miniaudio.h:47673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-47673) · [LMX adapter: audio.lm2:40217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40217)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_356c2f516e75e827).

  <a id="reading-method-capi_356c2f516e75e827"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_lpf1_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L42798)

  **Форма вызова [`ma_lpf1_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L42798):**

  ```lm2
  audio.miniaudio\ma_lpf1_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  **Реализация в заголовке:** [miniaudio.h:47739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-47739) · [LMX adapter: audio.lm2:42789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42789)

  Источник: [miniaudio.h:4672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4672) · [LMX adapter: audio.lm2:42789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42789) · [miniaudio.h:4655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4655) · [LMX adapter: audio.lm2:42789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42789)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a4229bcf912495fe).

  <a id="reading-method-capi_a4229bcf912495fe"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_lpf1_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L50090)

  **Форма вызова [`ma_lpf1_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L50090):**

  ```lm2
  audio.miniaudio\ma_lpf1_get_latency(input_pLPF)
  ```

  **Реализация в заголовке:** [miniaudio.h:47949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-47949) · [LMX adapter: audio.lm2:50084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50084)

  Источник: [miniaudio.h:4679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4679) · [LMX adapter: audio.lm2:50084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50084) · [miniaudio.h:47949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-47949) · [LMX adapter: audio.lm2:50084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50084)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_04624f16795bb035).

  <a id="reading-method-capi_04624f16795bb035"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_lpf1_init`](../../docs/core_catalog/bindings/audio.lm2#L42770)

  **Форма вызова [`ma_lpf1_init`](../../docs/core_catalog/bindings/audio.lm2#L42770):**

  ```lm2
  audio.miniaudio\ma_lpf1_init(input_pConfig input_pAllocationCallbacks input_pLPF)
  ```

  **Реализация в заголовке:** [miniaudio.h:47782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-47782) · [LMX adapter: audio.lm2:42758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42758)

  Источник: [miniaudio.h:4674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4674) · [LMX adapter: audio.lm2:42758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42758) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [LMX adapter: audio.lm2:42758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42758)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_40f2930401a8e7bb).

  <a id="reading-method-capi_40f2930401a8e7bb"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_lpf1_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L42753)

  **Форма вызова [`ma_lpf1_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L42753):**

  ```lm2
  audio.miniaudio\ma_lpf1_init_preallocated(input_pConfig input_pHeap input_pLPF)
  ```

  **Реализация в заголовке:** [miniaudio.h:47758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-47758) · [LMX adapter: audio.lm2:42741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42741)

  Источник: [miniaudio.h:4673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4673) · [LMX adapter: audio.lm2:42741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42741) · [miniaudio.h:4655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4655) · [LMX adapter: audio.lm2:42741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42741)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_bbecfe8fea0196da).

  <a id="reading-method-capi_bbecfe8fea0196da"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_lpf1_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46042)

  **Форма вызова [`ma_lpf1_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46042):**

  ```lm2
  audio.miniaudio\ma_lpf1_process_pcm_frames(input_pLPF input_pFramesOut input_pFramesIn input_frameCount)
  ```

  **Реализация в заголовке:** [miniaudio.h:47913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-47913) · [LMX adapter: audio.lm2:46028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46028)

  Источник: [miniaudio.h:4678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4678) · [LMX adapter: audio.lm2:46028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46028) · [miniaudio.h:47913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-47913) · [LMX adapter: audio.lm2:46028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46028)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_ee56066cfac874c3).

  <a id="reading-method-capi_ee56066cfac874c3"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_lpf1_reinit`](../../docs/core_catalog/bindings/audio.lm2#L42784)

  **Форма вызова [`ma_lpf1_reinit`](../../docs/core_catalog/bindings/audio.lm2#L42784):**

  ```lm2
  audio.miniaudio\ma_lpf1_reinit(input_pConfig input_pLPF)
  ```

  **Реализация в заголовке:** [miniaudio.h:47823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-47823) · [LMX adapter: audio.lm2:42775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42775)

  Источник: [miniaudio.h:4676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4676) · [LMX adapter: audio.lm2:42775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42775) · [miniaudio.h:4655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4655) · [LMX adapter: audio.lm2:42775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42775)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_6615eb0932a4df20).

  <a id="reading-method-capi_6615eb0932a4df20"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_lpf1_uninit`](../../docs/core_catalog/bindings/audio.lm2#L46055)

  **Форма вызова [`ma_lpf1_uninit`](../../docs/core_catalog/bindings/audio.lm2#L46055):**

  ```lm2
  audio.miniaudio\ma_lpf1_uninit(input_pLPF input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [miniaudio.h:47812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-47812) · [LMX adapter: audio.lm2:46047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46047)

  Источник: [miniaudio.h:4675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4675) · [LMX adapter: audio.lm2:46047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46047) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [LMX adapter: audio.lm2:46047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46047)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_d68ef82de3687549).

  <a id="reading-method-capi_d68ef82de3687549"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_lpf2_clear_cache`](../../docs/core_catalog/bindings/audio.lm2#L51383)

  **Форма вызова [`ma_lpf2_clear_cache`](../../docs/core_catalog/bindings/audio.lm2#L51383):**

  ```lm2
  audio.miniaudio\ma_lpf2_clear_cache(input_pLPF)
  ```

  **Реализация в заголовке:** [miniaudio.h:48078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-48078) · [LMX adapter: audio.lm2:51377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51377)

  Источник: [miniaudio.h:4691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4691) · [LMX adapter: audio.lm2:51377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51377) · [miniaudio.h:48078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-48078) · [LMX adapter: audio.lm2:51377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51377)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_eb1b973a8ff8ee07).

  <a id="reading-method-capi_eb1b973a8ff8ee07"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_lpf2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40273)

  **Форма вызова [`ma_lpf2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40273):**

  ```lm2
  audio.miniaudio\ma_lpf2_config_init(input_format input_channels input_sampleRate input_cutoffFrequency input_q)
  ```

  **Реализация в заголовке:** [miniaudio.h:47687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-47687) · [LMX adapter: audio.lm2:40262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40262)

  Источник: [miniaudio.h:4658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4658) · [LMX adapter: audio.lm2:40262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40262) · [miniaudio.h:47687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-47687) · [LMX adapter: audio.lm2:40262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40262)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_34e29b148af3d893).

  <a id="reading-method-capi_34e29b148af3d893"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_lpf2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L42860)

  **Форма вызова [`ma_lpf2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L42860):**

  ```lm2
  audio.miniaudio\ma_lpf2_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  **Реализация в заголовке:** [miniaudio.h:47989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-47989) · [LMX adapter: audio.lm2:42851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42851)

  Источник: [miniaudio.h:4686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4686) · [LMX adapter: audio.lm2:42851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42851) · [miniaudio.h:4655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4655) · [LMX adapter: audio.lm2:42851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42851)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_2237b1fc20dd11af).

  <a id="reading-method-capi_2237b1fc20dd11af"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_lpf2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L50101)

  **Форма вызова [`ma_lpf2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L50101):**

  ```lm2
  audio.miniaudio\ma_lpf2_get_latency(input_pLPF)
  ```

  **Реализация в заголовке:** [miniaudio.h:48108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-48108) · [LMX adapter: audio.lm2:50095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50095)

  Источник: [miniaudio.h:4693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4693) · [LMX adapter: audio.lm2:50095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50095) · [miniaudio.h:48108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-48108) · [LMX adapter: audio.lm2:50095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50095)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_21ad37b69b100aa5).

  <a id="reading-method-capi_21ad37b69b100aa5"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_lpf2_init`](../../docs/core_catalog/bindings/audio.lm2#L42832)

  **Форма вызова [`ma_lpf2_init`](../../docs/core_catalog/bindings/audio.lm2#L42832):**

  ```lm2
  audio.miniaudio\ma_lpf2_init(input_pConfig input_pAllocationCallbacks input_pLPF)
  ```

  **Реализация в заголовке:** [miniaudio.h:48021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-48021) · [LMX adapter: audio.lm2:42820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42820)

  Источник: [miniaudio.h:4688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4688) · [LMX adapter: audio.lm2:42820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42820) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [LMX adapter: audio.lm2:42820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42820)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_b9b5dce9ace274f2).

  <a id="reading-method-capi_b9b5dce9ace274f2"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_lpf2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L42815)

  **Форма вызова [`ma_lpf2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L42815):**

  ```lm2
  audio.miniaudio\ma_lpf2_init_preallocated(input_pConfig input_pHeap input_pHPF)
  ```

  **Реализация в заголовке:** [miniaudio.h:47997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-47997) · [LMX adapter: audio.lm2:42803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42803)

  Источник: [miniaudio.h:4687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4687) · [LMX adapter: audio.lm2:42803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42803) · [miniaudio.h:4655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4655) · [LMX adapter: audio.lm2:42803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42803)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_33a9538fa20e1d9f).

  <a id="reading-method-capi_33a9538fa20e1d9f"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_lpf2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46074)

  **Форма вызова [`ma_lpf2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46074):**

  ```lm2
  audio.miniaudio\ma_lpf2_process_pcm_frames(input_pLPF input_pFramesOut input_pFramesIn input_frameCount)
  ```

  **Реализация в заголовке:** [miniaudio.h:48099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-48099) · [LMX adapter: audio.lm2:46060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46060)

  Источник: [miniaudio.h:4692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4692) · [LMX adapter: audio.lm2:46060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46060) · [miniaudio.h:48099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-48099) · [LMX adapter: audio.lm2:46060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46060)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a649ab06feb7b9e1).

  <a id="reading-method-capi_a649ab06feb7b9e1"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_lpf2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L42846)

  **Форма вызова [`ma_lpf2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L42846):**

  ```lm2
  audio.miniaudio\ma_lpf2_reinit(input_pConfig input_pLPF)
  ```

  **Реализация в заголовке:** [miniaudio.h:48060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-48060) · [LMX adapter: audio.lm2:42837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42837)

  Источник: [miniaudio.h:4690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4690) · [LMX adapter: audio.lm2:42837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42837) · [miniaudio.h:4655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4655) · [LMX adapter: audio.lm2:42837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42837)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_4fbb70f03de1080e).

  <a id="reading-method-capi_4fbb70f03de1080e"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_lpf2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L46087)

  **Форма вызова [`ma_lpf2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L46087):**

  ```lm2
  audio.miniaudio\ma_lpf2_uninit(input_pLPF input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [miniaudio.h:48051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-48051) · [LMX adapter: audio.lm2:46079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46079)

  Источник: [miniaudio.h:4689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4689) · [LMX adapter: audio.lm2:46079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46079) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [LMX adapter: audio.lm2:46079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46079)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_0bfc9750cdf9c486).

  <a id="reading-method-capi_0bfc9750cdf9c486"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_lpf_clear_cache`](../../docs/core_catalog/bindings/audio.lm2#L51361)

  **Форма вызова [`ma_lpf_clear_cache`](../../docs/core_catalog/bindings/audio.lm2#L51361):**

  ```lm2
  audio.miniaudio\ma_lpf_clear_cache(input_pLPF)
  ```

  **Реализация в заголовке:** [miniaudio.h:48432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-48432) · [LMX adapter: audio.lm2:51355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51355)

  Источник: [miniaudio.h:4727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4727) · [LMX adapter: audio.lm2:51355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51355) · [miniaudio.h:48432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-48432) · [LMX adapter: audio.lm2:51355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51355)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8683bc0b83315f8f).

  <a id="reading-method-capi_8683bc0b83315f8f"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_lpf_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40402)

  **Форма вызова [`ma_lpf_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40402):**

  ```lm2
  audio.miniaudio\ma_lpf_config_init(input_format input_channels input_sampleRate input_cutoffFrequency input_order)
  ```

  **Реализация в заголовке:** [miniaudio.h:48118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-48118) · [LMX adapter: audio.lm2:40390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40390)

  Источник: [miniaudio.h:4705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4705) · [LMX adapter: audio.lm2:40390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40390) · [miniaudio.h:48118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-48118) · [LMX adapter: audio.lm2:40390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40390)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_aaf089216e2ff744).

  <a id="reading-method-capi_aaf089216e2ff744"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_lpf_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L42935)

  **Форма вызова [`ma_lpf_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L42935):**

  ```lm2
  audio.miniaudio\ma_lpf_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  <a id="worked-capi_c744461ae794c69f"></a>
  **Пример на LMX · `ma_lpf_get_heap_size`**

  Подготовим фильтр нижних частот со срезом 6 кГц при частоте записи 48 кГц. Проверим запас 512 байтов.

  ```lm2
  SoftenTreble:
      const: lowPass :@audio.miniaudio\ma_lpf_config
      return: int
      run:
          bytes :size_t 0
          status :audio.miniaudio\ma_result audio.miniaudio\ma_lpf_get_heap_size(lowPass, @bytes)
          if: status != 0
              return: 0
          return: bytes <= 512
  ```

  При добавлении каналов обновите настройки и повторите запрос размера.

  **Реализация в заголовке:** [miniaudio.h:48343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-48343) · [LMX adapter: audio.lm2:42926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42926)

  Источник: [miniaudio.h:4722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4722) · [LMX adapter: audio.lm2:42926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42926) · [miniaudio.h:48343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-48343) · [LMX adapter: audio.lm2:42926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42926)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_c744461ae794c69f).

  <a id="reading-method-capi_c744461ae794c69f"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_lpf_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L50079)

  **Форма вызова [`ma_lpf_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L50079):**

  ```lm2
  audio.miniaudio\ma_lpf_get_latency(input_pLPF)
  ```

  **Реализация в заголовке:** [miniaudio.h:48546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-48546) · [LMX adapter: audio.lm2:50073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50073)

  Источник: [miniaudio.h:4729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4729) · [LMX adapter: audio.lm2:50073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50073) · [miniaudio.h:48546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-48546) · [LMX adapter: audio.lm2:50073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50073)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_3e13466f1f5d141b).

  <a id="reading-method-capi_3e13466f1f5d141b"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_lpf_init`](../../docs/core_catalog/bindings/audio.lm2#L42894)

  **Форма вызова [`ma_lpf_init`](../../docs/core_catalog/bindings/audio.lm2#L42894):**

  ```lm2
  audio.miniaudio\ma_lpf_init(input_pConfig input_pAllocationCallbacks input_pLPF)
  ```

  **Реализация в заголовке:** [miniaudio.h:48375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-48375) · [LMX adapter: audio.lm2:42882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42882)

  Источник: [miniaudio.h:4724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4724) · [LMX adapter: audio.lm2:42882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42882) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [LMX adapter: audio.lm2:42882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42882)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_7df4c4eddbfab38c).

  <a id="reading-method-capi_7df4c4eddbfab38c"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_lpf_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L42877)

  **Форма вызова [`ma_lpf_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L42877):**

  ```lm2
  audio.miniaudio\ma_lpf_init_preallocated(input_pConfig input_pHeap input_pLPF)
  ```

  **Реализация в заголовке:** [miniaudio.h:48364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-48364) · [LMX adapter: audio.lm2:42865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42865)

  Источник: [miniaudio.h:4723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4723) · [LMX adapter: audio.lm2:42865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42865) · [miniaudio.h:48364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-48364) · [LMX adapter: audio.lm2:42865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42865)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_14f2225f6b877316).

  <a id="reading-method-capi_14f2225f6b877316"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_lpf_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40762)

  **Фрагмент исходного примера:**

  ```c
  }


  /* Low Pass Filter. */
  {
      ma_lpf_node_config lpfNodeConfig = ma_lpf_node_config_init(CHANNELS, SAMPLE_RATE, SAMPLE_RATE / LPF_CUTOFF_FACTOR, LPF_ORDER);

      result = ma_lpf_node_init(&g_nodeGraph, &lpfNodeConfig, NULL, &g_lpfNode);
      if (result != MA_SUCCESS) {
          printf("ERROR: Failed to initialize low pass filter node.");
          return -1;
      }

  ```

  Понадобится доступное звуковое устройство. Аргументы указаны в исходнике. Лицензия примера — Unlicense OR MIT-0.

  **Форма вызова [`ma_lpf_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40762):**

  ```lm2
  audio.miniaudio\ma_lpf_node_config_init(input_channels input_sampleRate input_cutoffFrequency input_order)
  ```

  **Реализация в заголовке:** [miniaudio.h:76018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-76018) · [LMX adapter: audio.lm2:40752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40752)

  Источник: [miniaudio.h:10944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10944) · [LMX adapter: audio.lm2:40752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40752) · [node_graph.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fnode_graph.c&lang=ru#line-112)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_27d262449720761c).

  <a id="reading-method-capi_27d262449720761c"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_lpf_node_init`](../../docs/core_catalog/bindings/audio.lm2#L46336)

  **Фрагмент исходного примера:**

  ```c

  /* Low Pass Filter. */
  {
      ma_lpf_node_config lpfNodeConfig = ma_lpf_node_config_init(CHANNELS, SAMPLE_RATE, SAMPLE_RATE / LPF_CUTOFF_FACTOR, LPF_ORDER);

      result = ma_lpf_node_init(&g_nodeGraph, &lpfNodeConfig, NULL, &g_lpfNode);
      if (result != MA_SUCCESS) {
          printf("ERROR: Failed to initialize low pass filter node.");
          return -1;
      }

      /* Connect the output bus of the low pass filter node to the input bus of the endpoint. */
      ma_node_attach_output_bus(&g_lpfNode, 0, ma_node_graph_get_endpoint(&g_nodeGraph), 0);
  ```

  Понадобится доступное звуковое устройство. Аргументы указаны в исходнике. Лицензия примера — Unlicense OR MIT-0.

  **Форма вызова [`ma_lpf_node_init`](../../docs/core_catalog/bindings/audio.lm2#L46336):**

  ```lm2
  audio.miniaudio\ma_lpf_node_init(input_pNodeGraph input_pConfig input_pAllocationCallbacks input_pNode)
  ```

  **Реализация в заголовке:** [miniaudio.h:76047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-76047) · [LMX adapter: audio.lm2:46321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46321)

  Источник: [miniaudio.h:10953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10953) · [LMX adapter: audio.lm2:46321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46321) · [node_graph.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fnode_graph.c&lang=ru#line-114)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_27a84a18f527813d).

  <a id="reading-method-capi_27a84a18f527813d"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_lpf_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L42921)

  **Форма вызова [`ma_lpf_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L42921):**

  ```lm2
  audio.miniaudio\ma_lpf_node_reinit(input_pConfig input_pNode)
  ```

  **Реализация в заголовке:** [miniaudio.h:76084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-76084) · [LMX adapter: audio.lm2:42913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42913)

  Источник: [miniaudio.h:10954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10954) · [LMX adapter: audio.lm2:42913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42913) · [miniaudio.h:76084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-76084) · [LMX adapter: audio.lm2:42913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42913)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_9a638dc3ea49e50c).

  <a id="reading-method-capi_9a638dc3ea49e50c"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_lpf_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L46099)

  **Фрагмент исходного примера:**

  ```c

          /* Echo / Delay */
          ma_delay_node_uninit(&g_delayNode, NULL);

          /* Low Pass Filter */
          ma_lpf_node_uninit(&g_lpfNode, NULL);

          /* Node Graph */
          ma_node_graph_uninit(&g_nodeGraph, NULL);
      }

      return 0;
  }
  ```

  Понадобится доступное звуковое устройство. Аргументы указаны в исходнике. Лицензия примера — Unlicense OR MIT-0.

  **Форма вызова [`ma_lpf_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L46099):**

  ```lm2
  audio.miniaudio\ma_lpf_node_uninit(input_pNode input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [miniaudio.h:76095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-76095) · [LMX adapter: audio.lm2:46092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46092)

  Источник: [miniaudio.h:10955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10955) · [LMX adapter: audio.lm2:46092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46092) · [node_graph.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fnode_graph.c&lang=ru#line-241)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_59c8363983393daf).

  <a id="reading-method-capi_59c8363983393daf"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_lpf_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46118)

  **Форма вызова [`ma_lpf_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46118):**

  ```lm2
  audio.miniaudio\ma_lpf_process_pcm_frames(input_pLPF input_pFramesOut input_pFramesIn input_frameCount)
  ```

  **Реализация в заголовке:** [miniaudio.h:48488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-48488) · [LMX adapter: audio.lm2:46104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46104)

  Источник: [miniaudio.h:4728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4728) · [LMX adapter: audio.lm2:46104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46104) · [miniaudio.h:48488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-48488) · [LMX adapter: audio.lm2:46104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46104)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5904060f2a4ba5d8).

  <a id="reading-method-capi_5904060f2a4ba5d8"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_lpf_reinit`](../../docs/core_catalog/bindings/audio.lm2#L42908)

  **Форма вызова [`ma_lpf_reinit`](../../docs/core_catalog/bindings/audio.lm2#L42908):**

  ```lm2
  audio.miniaudio\ma_lpf_reinit(input_pConfig input_pLPF)
  ```

  **Реализация в заголовке:** [miniaudio.h:48427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-48427) · [LMX adapter: audio.lm2:42899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42899)

  Источник: [miniaudio.h:4726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4726) · [LMX adapter: audio.lm2:42899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42899) · [miniaudio.h:48427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-48427) · [LMX adapter: audio.lm2:42899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42899)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_b83e6491ce14ed71).

  <a id="reading-method-capi_b83e6491ce14ed71"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_lpf_uninit`](../../docs/core_catalog/bindings/audio.lm2#L46131)

  **Форма вызова [`ma_lpf_uninit`](../../docs/core_catalog/bindings/audio.lm2#L46131):**

  ```lm2
  audio.miniaudio\ma_lpf_uninit(input_pLPF input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [miniaudio.h:48405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-48405) · [LMX adapter: audio.lm2:46123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46123)

  Источник: [miniaudio.h:4725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4725) · [LMX adapter: audio.lm2:46123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46123) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [LMX adapter: audio.lm2:46123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46123)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_86316781cd147e0d).

  <a id="reading-method-capi_86316781cd147e0d"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

<a id="family-audio-notch"></a>
### Режекторные фильтры

| Аргументы | Назначение и использование |
| --- | --- |
| `pFilter`, `pNode` | Состояние фильтра/задержки либо соответствующий узел графа; хранит историю между блоками. |
| `pFramesIn`, `pFramesOut` | Входные и выходные PCM-данные; буферы готовят под формат, число каналов и запрошенное число кадров или отсчётов. |
| `frameCount`, `channels`, `format`, `sampleRate` | Размер блока в PCM-кадрах, число каналов, формат отсчёта и частота в Hz. |
| `frequency`, `q` | Частота среза/центра в Hz, усиление в dB, добротность `q` либо наклон полки. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` задаёт настройки. `pAllocationCallbacks` управляет выделением памяти; в вариантах с готовым heap размер сначала получают через `pHeapSizeInBytes`. |

- [`audio.ma_notch2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40288)

  **Форма вызова [`ma_notch2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40288):**

  ```lm2
  audio.miniaudio\ma_notch2_config_init(input_format input_channels input_sampleRate input_q input_frequency)
  ```

  **Реализация в заголовке:** [miniaudio.h:49870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-49870) · [LMX adapter: audio.lm2:40277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40277)

  Источник: [miniaudio.h:4894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4894) · [LMX adapter: audio.lm2:40277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40277) · [miniaudio.h:49870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-49870) · [LMX adapter: audio.lm2:40277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40277)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5727c5c57395e5b9).

  <a id="reading-method-capi_5727c5c57395e5b9"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_notch2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L43139)

  **Форма вызова [`ma_notch2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L43139):**

  ```lm2
  audio.miniaudio\ma_notch2_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  <a id="worked-capi_ff861ef6b2869495"></a>
  **Пример на LMX · `ma_notch2_get_heap_size`**

  Для подавления узкой помехи на 50 Гц настроим режекторный фильтр. Ограничим рабочую память 64 байтами.

  ```lm2
  RejectHum:
      const: notch :@audio.miniaudio\ma_notch2_config
      return: int
      run:
          bytes :size_t 0
          status :audio.miniaudio\ma_result audio.miniaudio\ma_notch2_get_heap_size(notch, @bytes)
          if: status != 0
              return: 0
          return: bytes <= 64
  ```

  Проверка учитывает состояние фильтра по всем каналам, даже если частота помехи у них одна.

  **Реализация в заголовке:** [miniaudio.h:49919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-49919) · [LMX adapter: audio.lm2:43130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43130)

  Источник: [miniaudio.h:4901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4901) · [LMX adapter: audio.lm2:43130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43130) · [miniaudio.h:49919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-49919) · [LMX adapter: audio.lm2:43130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43130)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_ff861ef6b2869495).

  <a id="reading-method-capi_ff861ef6b2869495"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_notch2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L50186)

  **Форма вызова [`ma_notch2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L50186):**

  ```lm2
  audio.miniaudio\ma_notch2_get_latency(input_pFilter)
  ```

  **Реализация в заголовке:** [miniaudio.h:50027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-50027) · [LMX adapter: audio.lm2:50180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50180)

  Источник: [miniaudio.h:4907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4907) · [LMX adapter: audio.lm2:50180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50180) · [miniaudio.h:50027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-50027) · [LMX adapter: audio.lm2:50180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50180)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_21f871748259a20e).

  <a id="reading-method-capi_21f871748259a20e"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_notch2_init`](../../docs/core_catalog/bindings/audio.lm2#L43111)

  **Форма вызова [`ma_notch2_init`](../../docs/core_catalog/bindings/audio.lm2#L43111):**

  ```lm2
  audio.miniaudio\ma_notch2_init(input_pConfig input_pAllocationCallbacks input_pFilter)
  ```

  **Реализация в заголовке:** [miniaudio.h:49951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-49951) · [LMX adapter: audio.lm2:43099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43099)

  Источник: [miniaudio.h:4903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4903) · [LMX adapter: audio.lm2:43099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43099) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [LMX adapter: audio.lm2:43099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43099)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5ae4b38283425674).

  <a id="reading-method-capi_5ae4b38283425674"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_notch2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L43094)

  **Форма вызова [`ma_notch2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L43094):**

  ```lm2
  audio.miniaudio\ma_notch2_init_preallocated(input_pConfig input_pHeap input_pFilter)
  ```

  **Реализация в заголовке:** [miniaudio.h:49927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-49927) · [LMX adapter: audio.lm2:43082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43082)

  Источник: [miniaudio.h:4902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4902) · [LMX adapter: audio.lm2:43082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43082) · [miniaudio.h:49927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-49927) · [LMX adapter: audio.lm2:43082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43082)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f35d71e6b1736fef).

  <a id="reading-method-capi_f35d71e6b1736fef"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_notch2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46645)

  **Форма вызова [`ma_notch2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46645):**

  ```lm2
  audio.miniaudio\ma_notch2_process_pcm_frames(input_pFilter input_pFramesOut input_pFramesIn input_frameCount)
  ```

  **Реализация в заголовке:** [miniaudio.h:50018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-50018) · [LMX adapter: audio.lm2:46631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46631)

  Источник: [miniaudio.h:4906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4906) · [LMX adapter: audio.lm2:46631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46631) · [miniaudio.h:50018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-50018) · [LMX adapter: audio.lm2:46631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46631)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_48e7494f55cdeb9f).

  <a id="reading-method-capi_48e7494f55cdeb9f"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_notch2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L43125)

  **Форма вызова [`ma_notch2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L43125):**

  ```lm2
  audio.miniaudio\ma_notch2_reinit(input_pConfig input_pFilter)
  ```

  **Реализация в заголовке:** [miniaudio.h:49990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-49990) · [LMX adapter: audio.lm2:43116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43116)

  Источник: [miniaudio.h:4905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4905) · [LMX adapter: audio.lm2:43116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43116) · [miniaudio.h:49990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-49990) · [LMX adapter: audio.lm2:43116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43116)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a10e5d6d25a0100b).

  <a id="reading-method-capi_a10e5d6d25a0100b"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_notch2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L46658)

  **Форма вызова [`ma_notch2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L46658):**

  ```lm2
  audio.miniaudio\ma_notch2_uninit(input_pFilter input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [miniaudio.h:49981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-49981) · [LMX adapter: audio.lm2:46650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46650)

  Источник: [miniaudio.h:4904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4904) · [LMX adapter: audio.lm2:46650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46650) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [LMX adapter: audio.lm2:46650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46650)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5fe5b7bfbdfcd9e5).

  <a id="reading-method-capi_5fe5b7bfbdfcd9e5"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_notch_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40676)

  **Форма вызова [`ma_notch_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40676):**

  ```lm2
  audio.miniaudio\ma_notch_node_config_init(input_channels input_sampleRate input_q input_frequency)
  ```

  **Реализация в заголовке:** [miniaudio.h:76301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-76301) · [LMX adapter: audio.lm2:40667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40667)

  Источник: [miniaudio.h:11013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11013) · [LMX adapter: audio.lm2:40667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40667) · [miniaudio.h:76301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-76301) · [LMX adapter: audio.lm2:40667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40667)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a965eb5f959f94c9).

  <a id="reading-method-capi_a965eb5f959f94c9"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_notch_node_init`](../../docs/core_catalog/bindings/audio.lm2#L46413)

  **Форма вызова [`ma_notch_node_init`](../../docs/core_catalog/bindings/audio.lm2#L46413):**

  ```lm2
  audio.miniaudio\ma_notch_node_init(input_pNodeGraph input_pConfig input_pAllocationCallbacks input_pNode)
  ```

  **Реализация в заголовке:** [miniaudio.h:76330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-76330) · [LMX adapter: audio.lm2:46398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46398)

  Источник: [miniaudio.h:11022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11022) · [LMX adapter: audio.lm2:46398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46398) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [LMX adapter: audio.lm2:46398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46398)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_28af2433d72e5df5).

  <a id="reading-method-capi_28af2433d72e5df5"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_notch_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L43152)

  **Форма вызова [`ma_notch_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L43152):**

  ```lm2
  audio.miniaudio\ma_notch_node_reinit(input_pConfig input_pNode)
  ```

  **Реализация в заголовке:** [miniaudio.h:76367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-76367) · [LMX adapter: audio.lm2:43144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43144)

  Источник: [miniaudio.h:11023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11023) · [LMX adapter: audio.lm2:43144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43144) · [miniaudio.h:76367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-76367) · [LMX adapter: audio.lm2:43144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43144)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_3e65afcebb5d34f2).

  <a id="reading-method-capi_3e65afcebb5d34f2"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_notch_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L46670)

  **Форма вызова [`ma_notch_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L46670):**

  ```lm2
  audio.miniaudio\ma_notch_node_uninit(input_pNode input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [miniaudio.h:76378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-76378) · [LMX adapter: audio.lm2:46663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46663)

  Источник: [miniaudio.h:11024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11024) · [LMX adapter: audio.lm2:46663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46663) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [LMX adapter: audio.lm2:46663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46663)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_15ee2d0a1a3e00b1).

  <a id="reading-method-capi_15ee2d0a1a3e00b1"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
