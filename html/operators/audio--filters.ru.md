# Фильтры и эффекты

Фильтры и эффекты — библиотека miniaudio.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio`.

Фильтр подготавливается из частоты дискретизации и своих коэффициентов или частотных параметров. Затем один объект обрабатывает последовательные блоки PCM, сохраняя историю между ними. Для включения в граф обработки используются соответствующие варианты узлов.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L37149) | Создание аудиоустройств и обработка PCM с явным владением. |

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

- [`audio\ma_biquad_clear_cache`](../../docs/core_catalog/bindings/audio.lm2#L47349)

  **Форма вызова [`ma_biquad_clear_cache`](../../docs/core_catalog/bindings/audio.lm2#L47349):**

  ```lm2
  audio\miniaudio\ma_biquad_clear_cache(input_pBQ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4638](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4638)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f190cee45e725c6a).

- [`audio\ma_biquad_config_init`](../../docs/core_catalog/bindings/audio.lm2#L41208)

  **Форма вызова [`ma_biquad_config_init`](../../docs/core_catalog/bindings/audio.lm2#L41208):**

  ```lm2
  audio\miniaudio\ma_biquad_config_init(input_format input_channels input_b0 input_b1 input_b2 input_a0 input_a1 input_a2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4614)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_9ae59c92f9b3fbdf).

- [`audio\ma_biquad_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L38666)

  **Форма вызова [`ma_biquad_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L38666):**

  ```lm2
  audio\miniaudio\ma_biquad_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4633)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_00dc8acd6a19de15).

- [`audio\ma_biquad_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L37187)

  **Форма вызова [`ma_biquad_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L37187):**

  ```lm2
  audio\miniaudio\ma_biquad_get_latency(input_pBQ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4640)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f72720af97c3ea74).

- [`audio\ma_biquad_init`](../../docs/core_catalog/bindings/audio.lm2#L38616)

  **Форма вызова [`ma_biquad_init`](../../docs/core_catalog/bindings/audio.lm2#L38616):**

  ```lm2
  audio\miniaudio\ma_biquad_init(input_pConfig input_pAllocationCallbacks input_pBQ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4635](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4635)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_0f513f45b1a8576a).

- [`audio\ma_biquad_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L38630)

  **Форма вызова [`ma_biquad_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L38630):**

  ```lm2
  audio\miniaudio\ma_biquad_init_preallocated(input_pConfig input_pHeap input_pBQ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4634](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4634)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8b20adc3a45235d3).

- [`audio\ma_biquad_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L41450)

  **Форма вызова [`ma_biquad_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L41450):**

  ```lm2
  audio\miniaudio\ma_biquad_node_config_init(input_channels input_b0 input_b1 input_b2 input_a0 input_a1 input_a2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10921](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10921)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_fcf04d087deddb30).

- [`audio\ma_biquad_node_init`](../../docs/core_catalog/bindings/audio.lm2#L44047)

  **Форма вызова [`ma_biquad_node_init`](../../docs/core_catalog/bindings/audio.lm2#L44047):**

  ```lm2
  audio\miniaudio\ma_biquad_node_init(input_pNodeGraph input_pConfig input_pAllocationCallbacks input_pNode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10930](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10930)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_c9db99963fa67328).

- [`audio\ma_biquad_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L38654)

  **Форма вызова [`ma_biquad_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L38654):**

  ```lm2
  audio\miniaudio\ma_biquad_node_reinit(input_pConfig input_pNode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10931)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_162bc97e6f77eb65).

- [`audio\ma_biquad_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L42093)

  **Форма вызова [`ma_biquad_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L42093):**

  ```lm2
  audio\miniaudio\ma_biquad_node_uninit(input_pNode input_pAllocationCallbacks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10932](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10932)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5eb27ebac3e4f443).

- [`audio\ma_biquad_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L42109)

  **Форма вызова [`ma_biquad_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L42109):**

  ```lm2
  audio\miniaudio\ma_biquad_process_pcm_frames(input_pBQ input_pFramesOut input_pFramesIn input_frameCount)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4639](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4639)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_49bb00bc440ee8ea).

- [`audio\ma_biquad_reinit`](../../docs/core_catalog/bindings/audio.lm2#L38642)

  **Форма вызова [`ma_biquad_reinit`](../../docs/core_catalog/bindings/audio.lm2#L38642):**

  ```lm2
  audio\miniaudio\ma_biquad_reinit(input_pConfig input_pBQ)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4637)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_7aa9208c1931da4d).

- [`audio\ma_biquad_uninit`](../../docs/core_catalog/bindings/audio.lm2#L42082)

  **Форма вызова [`ma_biquad_uninit`](../../docs/core_catalog/bindings/audio.lm2#L42082):**

  ```lm2
  audio\miniaudio\ma_biquad_uninit(input_pBQ input_pAllocationCallbacks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4636](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4636)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_961238758ece64ca).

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

- [`audio\ma_bpf2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40982)

  **Форма вызова [`ma_bpf2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40982):**

  ```lm2
  audio\miniaudio\ma_bpf2_config_init(input_format input_channels input_sampleRate input_cutoffFrequency input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4832)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_c4bcccb63fed64b2).

- [`audio\ma_bpf2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L38718)

  **Форма вызова [`ma_bpf2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L38718):**

  ```lm2
  audio\miniaudio\ma_bpf2_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4839](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4839)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_29b7723d7c9ca523).

- [`audio\ma_bpf2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L37197)

  **Форма вызова [`ma_bpf2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L37197):**

  ```lm2
  audio\miniaudio\ma_bpf2_get_latency(input_pBPF)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4845](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4845)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_fa3165b137ca57cf).

- [`audio\ma_bpf2_init`](../../docs/core_catalog/bindings/audio.lm2#L38680)

  **Форма вызова [`ma_bpf2_init`](../../docs/core_catalog/bindings/audio.lm2#L38680):**

  ```lm2
  audio\miniaudio\ma_bpf2_init(input_pConfig input_pAllocationCallbacks input_pBPF)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4841](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4841)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_83162cc1413d97a4).

- [`audio\ma_bpf2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L38694)

  **Форма вызова [`ma_bpf2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L38694):**

  ```lm2
  audio\miniaudio\ma_bpf2_init_preallocated(input_pConfig input_pHeap input_pBPF)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4840)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_cf5e601e5e9c7a86).

- [`audio\ma_bpf2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L42136)

  **Форма вызова [`ma_bpf2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L42136):**

  ```lm2
  audio\miniaudio\ma_bpf2_process_pcm_frames(input_pBPF input_pFramesOut input_pFramesIn input_frameCount)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4844](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4844)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8ef36fa34aa47095).

- [`audio\ma_bpf2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L38706)

  **Форма вызова [`ma_bpf2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L38706):**

  ```lm2
  audio\miniaudio\ma_bpf2_reinit(input_pConfig input_pBPF)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4843](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4843)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_0b5bf6b3b777e4d9).

- [`audio\ma_bpf2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L42120)

  **Форма вызова [`ma_bpf2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L42120):**

  ```lm2
  audio\miniaudio\ma_bpf2_uninit(input_pBPF input_pAllocationCallbacks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4842](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4842)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_35019335c3a49ad7).

- [`audio\ma_bpf_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40930)

  **Форма вызова [`ma_bpf_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40930):**

  ```lm2
  audio\miniaudio\ma_bpf_config_init(input_format input_channels input_sampleRate input_cutoffFrequency input_order)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4857](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4857)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_dc93f3fe4703e2ab).

- [`audio\ma_bpf_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L38782)

  **Форма вызова [`ma_bpf_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L38782):**

  ```lm2
  audio\miniaudio\ma_bpf_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4871](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4871)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_626020283f98994d).

- [`audio\ma_bpf_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L37207)

  **Форма вызова [`ma_bpf_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L37207):**

  ```lm2
  audio\miniaudio\ma_bpf_get_latency(input_pBPF)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4877](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4877)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_312d4682c2af5533).

- [`audio\ma_bpf_init`](../../docs/core_catalog/bindings/audio.lm2#L38732)

  **Форма вызова [`ma_bpf_init`](../../docs/core_catalog/bindings/audio.lm2#L38732):**

  ```lm2
  audio\miniaudio\ma_bpf_init(input_pConfig input_pAllocationCallbacks input_pBPF)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4873](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4873)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_25479c63174e30dd).

- [`audio\ma_bpf_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L38746)

  **Форма вызова [`ma_bpf_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L38746):**

  ```lm2
  audio\miniaudio\ma_bpf_init_preallocated(input_pConfig input_pHeap input_pBPF)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4872](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4872)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_d49e250402c439e7).

- [`audio\ma_bpf_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L41330)

  **Форма вызова [`ma_bpf_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L41330):**

  ```lm2
  audio\miniaudio\ma_bpf_node_config_init(input_channels input_sampleRate input_cutoffFrequency input_order)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10990)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5b0a7c19d8d1ebc4).

- [`audio\ma_bpf_node_init`](../../docs/core_catalog/bindings/audio.lm2#L44063)

  **Форма вызова [`ma_bpf_node_init`](../../docs/core_catalog/bindings/audio.lm2#L44063):**

  ```lm2
  audio\miniaudio\ma_bpf_node_init(input_pNodeGraph input_pConfig input_pAllocationCallbacks input_pNode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10999](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10999)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_bd1deb05a517ba40).

- [`audio\ma_bpf_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L38770)

  **Форма вызова [`ma_bpf_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L38770):**

  ```lm2
  audio\miniaudio\ma_bpf_node_reinit(input_pConfig input_pNode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:11000](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11000)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_cd61181a663cb752).

- [`audio\ma_bpf_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L42158)

  **Форма вызова [`ma_bpf_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L42158):**

  ```lm2
  audio\miniaudio\ma_bpf_node_uninit(input_pNode input_pAllocationCallbacks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:11001](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11001)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_fdd945e1511be68f).

- [`audio\ma_bpf_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L42174)

  **Форма вызова [`ma_bpf_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L42174):**

  ```lm2
  audio\miniaudio\ma_bpf_process_pcm_frames(input_pBPF input_pFramesOut input_pFramesIn input_frameCount)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4876)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_6df9476675e93d8e).

- [`audio\ma_bpf_reinit`](../../docs/core_catalog/bindings/audio.lm2#L38758)

  **Форма вызова [`ma_bpf_reinit`](../../docs/core_catalog/bindings/audio.lm2#L38758):**

  ```lm2
  audio\miniaudio\ma_bpf_reinit(input_pConfig input_pBPF)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4875](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4875)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_815f0add23d2cf4b).

- [`audio\ma_bpf_uninit`](../../docs/core_catalog/bindings/audio.lm2#L42147)

  **Форма вызова [`ma_bpf_uninit`](../../docs/core_catalog/bindings/audio.lm2#L42147):**

  ```lm2
  audio\miniaudio\ma_bpf_uninit(input_pBPF input_pAllocationCallbacks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4874](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4874)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_0929828caa170db9).

<a id="family-audio-delay"></a>
### Задержка и эхо

| Аргументы | Назначение и использование |
| --- | --- |
| `pDelay`, `pDelayNode` | Состояние фильтра/задержки либо соответствующий узел графа; хранит историю между блоками. |
| `pFramesIn`, `pFramesOut` | Входные и выходные PCM-данные; буферы готовят под формат, число каналов и запрошенное число кадров или отсчётов. |
| `frameCount`, `channels`, `sampleRate` | Размер блока в PCM-кадрах, число каналов, формат отсчёта и частота в Hz. |
| `delayInFrames`, `decay`, `value` | Длительность задержки в PCM-кадрах и коэффициент затухания; `value` задаёт выбранный параметр delay. |
| `pConfig`, `pAllocationCallbacks` | `pConfig` задаёт настройки. `pAllocationCallbacks` управляет выделением памяти; в вариантах с готовым heap размер сначала получают через `pHeapSizeInBytes`. |

- [`audio\ma_delay_config_init`](../../docs/core_catalog/bindings/audio.lm2#L41299)

  **Форма вызова [`ma_delay_config_init`](../../docs/core_catalog/bindings/audio.lm2#L41299):**

  ```lm2
  audio\miniaudio\ma_delay_config_init(input_channels input_sampleRate input_delayInFrames input_decay)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5018](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5018)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_4dd298c4767760e8).

- [`audio\ma_delay_get_decay`](../../docs/core_catalog/bindings/audio.lm2#L37265)

  **Форма вызова [`ma_delay_get_decay`](../../docs/core_catalog/bindings/audio.lm2#L37265):**

  ```lm2
  audio\miniaudio\ma_delay_get_decay(input_pDelay)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5037](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5037)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_fd068faa370c5be3).

- [`audio\ma_delay_get_dry`](../../docs/core_catalog/bindings/audio.lm2#L37270)

  **Форма вызова [`ma_delay_get_dry`](../../docs/core_catalog/bindings/audio.lm2#L37270):**

  ```lm2
  audio\miniaudio\ma_delay_get_dry(input_pDelay)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5035](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5035)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_32af88b26d3a152f).

- [`audio\ma_delay_get_wet`](../../docs/core_catalog/bindings/audio.lm2#L37275)

  **Форма вызова [`ma_delay_get_wet`](../../docs/core_catalog/bindings/audio.lm2#L37275):**

  ```lm2
  audio\miniaudio\ma_delay_get_wet(input_pDelay)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5033](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5033)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_550d54b72419c9ed).

- [`audio\ma_delay_init`](../../docs/core_catalog/bindings/audio.lm2#L39049)

  **Форма вызова [`ma_delay_init`](../../docs/core_catalog/bindings/audio.lm2#L39049):**

  ```lm2
  audio\miniaudio\ma_delay_init(input_pConfig input_pAllocationCallbacks input_pDelay)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5029](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5029)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_36db5ee6c1c037d5).

- [`audio\ma_delay_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L41314)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Unlicense OR MIT-0. Пример не запускался (NOT_RUN). Условия запуска: Системное аудиоустройство; аргументы указаны в программе. Запуск интерактивный; аудиоустройства при отборе примеров не открывались.

  **Форма вызова [`ma_delay_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L41314):**

  ```lm2
  audio\miniaudio\ma_delay_node_config_init(input_channels input_sampleRate input_delayInFrames input_decay)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:11102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11102) · [node_graph.c:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/node_graph.c#L130)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_19b4bb3fb8f23b05).

- [`audio\ma_delay_node_get_decay`](../../docs/core_catalog/bindings/audio.lm2#L37285)

  **Форма вызова [`ma_delay_node_get_decay`](../../docs/core_catalog/bindings/audio.lm2#L37285):**

  ```lm2
  audio\miniaudio\ma_delay_node_get_decay(input_pDelayNode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:11118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11118)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_37605cc4d409b4d0).

- [`audio\ma_delay_node_get_dry`](../../docs/core_catalog/bindings/audio.lm2#L37290)

  **Форма вызова [`ma_delay_node_get_dry`](../../docs/core_catalog/bindings/audio.lm2#L37290):**

  ```lm2
  audio\miniaudio\ma_delay_node_get_dry(input_pDelayNode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:11116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11116)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_fe395108790c3b11).

- [`audio\ma_delay_node_get_wet`](../../docs/core_catalog/bindings/audio.lm2#L37295)

  **Форма вызова [`ma_delay_node_get_wet`](../../docs/core_catalog/bindings/audio.lm2#L37295):**

  ```lm2
  audio\miniaudio\ma_delay_node_get_wet(input_pDelayNode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:11114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11114)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_ac515ad5e1a68e69).

- [`audio\ma_delay_node_init`](../../docs/core_catalog/bindings/audio.lm2#L44095)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Unlicense OR MIT-0. Пример не запускался (NOT_RUN). Условия запуска: Системное аудиоустройство; аргументы указаны в программе. Запуск интерактивный; аудиоустройства при отборе примеров не открывались.

  **Форма вызова [`ma_delay_node_init`](../../docs/core_catalog/bindings/audio.lm2#L44095):**

  ```lm2
  audio\miniaudio\ma_delay_node_init(input_pNodeGraph input_pConfig input_pAllocationCallbacks input_pDelayNode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:11111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11111) · [node_graph.c:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/node_graph.c#L132)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_e7dada42e3f608d4).

- [`audio\ma_delay_node_set_decay`](../../docs/core_catalog/bindings/audio.lm2#L42733)

  **Форма вызова [`ma_delay_node_set_decay`](../../docs/core_catalog/bindings/audio.lm2#L42733):**

  ```lm2
  audio\miniaudio\ma_delay_node_set_decay(input_pDelayNode input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:11117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11117)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_841de1d61cd79994).

- [`audio\ma_delay_node_set_dry`](../../docs/core_catalog/bindings/audio.lm2#L42739)

  **Форма вызова [`ma_delay_node_set_dry`](../../docs/core_catalog/bindings/audio.lm2#L42739):**

  ```lm2
  audio\miniaudio\ma_delay_node_set_dry(input_pDelayNode input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:11115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11115)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_d5c08856866e9996).

- [`audio\ma_delay_node_set_wet`](../../docs/core_catalog/bindings/audio.lm2#L42745)

  **Форма вызова [`ma_delay_node_set_wet`](../../docs/core_catalog/bindings/audio.lm2#L42745):**

  ```lm2
  audio\miniaudio\ma_delay_node_set_wet(input_pDelayNode input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:11113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11113)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_263794d73310664e).

- [`audio\ma_delay_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L42722)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Unlicense OR MIT-0. Пример не запускался (NOT_RUN). Условия запуска: Системное аудиоустройство; аргументы указаны в программе. Запуск интерактивный; аудиоустройства при отборе примеров не открывались.

  **Форма вызова [`ma_delay_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L42722):**

  ```lm2
  audio\miniaudio\ma_delay_node_uninit(input_pDelayNode input_pAllocationCallbacks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:11112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11112) · [node_graph.c:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/node_graph.c#L238)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_3c9ae9b9519f2529).

- [`audio\ma_delay_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L42761)

  **Форма вызова [`ma_delay_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L42761):**

  ```lm2
  audio\miniaudio\ma_delay_process_pcm_frames(input_pDelay input_pFramesOut input_pFramesIn input_frameCount)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5031](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5031)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_294e09f03c70c041).

- [`audio\ma_delay_set_decay`](../../docs/core_catalog/bindings/audio.lm2#L42699)

  **Форма вызова [`ma_delay_set_decay`](../../docs/core_catalog/bindings/audio.lm2#L42699):**

  ```lm2
  audio\miniaudio\ma_delay_set_decay(input_pDelay input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5036](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5036)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_34cff744c49a9ba6).

- [`audio\ma_delay_set_dry`](../../docs/core_catalog/bindings/audio.lm2#L42705)

  **Форма вызова [`ma_delay_set_dry`](../../docs/core_catalog/bindings/audio.lm2#L42705):**

  ```lm2
  audio\miniaudio\ma_delay_set_dry(input_pDelay input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5034](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5034)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_7d3f18a8fe1c95ab).

- [`audio\ma_delay_set_wet`](../../docs/core_catalog/bindings/audio.lm2#L42711)

  **Форма вызова [`ma_delay_set_wet`](../../docs/core_catalog/bindings/audio.lm2#L42711):**

  ```lm2
  audio\miniaudio\ma_delay_set_wet(input_pDelay input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5032](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5032)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8565fb8781e90288).

- [`audio\ma_delay_uninit`](../../docs/core_catalog/bindings/audio.lm2#L42688)

  **Форма вызова [`ma_delay_uninit`](../../docs/core_catalog/bindings/audio.lm2#L42688):**

  ```lm2
  audio\miniaudio\ma_delay_uninit(input_pDelay input_pAllocationCallbacks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5030)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8cb51506e4bda75a).

<a id="family-audio-equalizer"></a>
### Коррекция частотной характеристики

| Аргументы | Назначение и использование |
| --- | --- |
| `pFilter`, `pNode` | Состояние фильтра/задержки либо соответствующий узел графа; хранит историю между блоками. |
| `pFramesIn`, `pFramesOut` | Входные и выходные PCM-данные; буферы готовят под формат, число каналов и запрошенное число кадров или отсчётов. |
| `frameCount`, `channels`, `format`, `sampleRate` | Размер блока в PCM-кадрах, число каналов, формат отсчёта и частота в Hz. |
| `frequency`, `gainDB`, `q`, `shelfSlope` | Частота среза/центра в Hz, усиление в dB, добротность `q` либо наклон полки. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` задаёт настройки. `pAllocationCallbacks` управляет выделением памяти; в вариантах с готовым heap размер сначала получают через `pHeapSizeInBytes`. |

- [`audio\ma_hishelf2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L41091)

  **Форма вызова [`ma_hishelf2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L41091):**

  ```lm2
  audio\miniaudio\ma_hishelf2_config_init(input_format input_channels input_sampleRate input_gainDB input_shelfSlope input_frequency)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4987](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4987)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_eb8c5cdce37ee216).

- [`audio\ma_hishelf2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L39335)

  **Форма вызова [`ma_hishelf2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L39335):**

  ```lm2
  audio\miniaudio\ma_hishelf2_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4994](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4994)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_7f0ab69ad4746834).

- [`audio\ma_hishelf2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L37388)

  **Форма вызова [`ma_hishelf2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L37388):**

  ```lm2
  audio\miniaudio\ma_hishelf2_get_latency(input_pFilter)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5000](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5000)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_2515d3e9e609f551).

- [`audio\ma_hishelf2_init`](../../docs/core_catalog/bindings/audio.lm2#L39297)

  **Форма вызова [`ma_hishelf2_init`](../../docs/core_catalog/bindings/audio.lm2#L39297):**

  ```lm2
  audio\miniaudio\ma_hishelf2_init(input_pConfig input_pAllocationCallbacks input_pFilter)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4996](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4996)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_039456249d853f9d).

- [`audio\ma_hishelf2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L39311)

  **Форма вызова [`ma_hishelf2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L39311):**

  ```lm2
  audio\miniaudio\ma_hishelf2_init_preallocated(input_pConfig input_pHeap input_pFilter)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4995)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_927d4e5be7adebe7).

- [`audio\ma_hishelf2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43381)

  **Форма вызова [`ma_hishelf2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43381):**

  ```lm2
  audio\miniaudio\ma_hishelf2_process_pcm_frames(input_pFilter input_pFramesOut input_pFramesIn input_frameCount)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4999](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4999)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_1622f46bc7206674).

- [`audio\ma_hishelf2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L39323)

  **Форма вызова [`ma_hishelf2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L39323):**

  ```lm2
  audio\miniaudio\ma_hishelf2_reinit(input_pConfig input_pFilter)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4998](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4998)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_49c30f91819ca0fe).

- [`audio\ma_hishelf2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L43365)

  **Форма вызова [`ma_hishelf2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L43365):**

  ```lm2
  audio\miniaudio\ma_hishelf2_uninit(input_pFilter input_pAllocationCallbacks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4997](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4997)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_6c1a3106b8ec8da2).

- [`audio\ma_hishelf_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L41394)

  **Форма вызова [`ma_hishelf_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L41394):**

  ```lm2
  audio\miniaudio\ma_hishelf_node_config_init(input_channels input_sampleRate input_gainDB input_q input_frequency)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:11082](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11082)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f3cc14e0489a414e).

- [`audio\ma_hishelf_node_init`](../../docs/core_catalog/bindings/audio.lm2#L44111)

  **Форма вызова [`ma_hishelf_node_init`](../../docs/core_catalog/bindings/audio.lm2#L44111):**

  ```lm2
  audio\miniaudio\ma_hishelf_node_init(input_pNodeGraph input_pConfig input_pAllocationCallbacks input_pNode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:11091](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11091)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f5f6787799c1e59e).

- [`audio\ma_hishelf_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L39347)

  **Форма вызова [`ma_hishelf_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L39347):**

  ```lm2
  audio\miniaudio\ma_hishelf_node_reinit(input_pConfig input_pNode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:11092](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11092)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_835004481fa06ce1).

- [`audio\ma_hishelf_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L43392)

  **Форма вызова [`ma_hishelf_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L43392):**

  ```lm2
  audio\miniaudio\ma_hishelf_node_uninit(input_pNode input_pAllocationCallbacks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:11093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11093)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_2959a5965437e461).

- [`audio\ma_loshelf2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L41110)

  **Форма вызова [`ma_loshelf2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L41110):**

  ```lm2
  audio\miniaudio\ma_loshelf2_config_init(input_format input_channels input_sampleRate input_gainDB input_shelfSlope input_frequency)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4956](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4956)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_75add2890f10475d).

- [`audio\ma_loshelf2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L39674)

  **Форма вызова [`ma_loshelf2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L39674):**

  ```lm2
  audio\miniaudio\ma_loshelf2_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4963](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4963)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_fd97ca549bff5cc5).

- [`audio\ma_loshelf2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L37443)

  **Форма вызова [`ma_loshelf2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L37443):**

  ```lm2
  audio\miniaudio\ma_loshelf2_get_latency(input_pFilter)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4969](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4969)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_6ec99b42ab45de90).

- [`audio\ma_loshelf2_init`](../../docs/core_catalog/bindings/audio.lm2#L39636)

  **Форма вызова [`ma_loshelf2_init`](../../docs/core_catalog/bindings/audio.lm2#L39636):**

  ```lm2
  audio\miniaudio\ma_loshelf2_init(input_pConfig input_pAllocationCallbacks input_pFilter)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4965](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4965)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_505870fea12163ca).

- [`audio\ma_loshelf2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L39650)

  **Форма вызова [`ma_loshelf2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L39650):**

  ```lm2
  audio\miniaudio\ma_loshelf2_init_preallocated(input_pConfig input_pHeap input_pFilter)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4964](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4964)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a12ac573dc501057).

- [`audio\ma_loshelf2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43826)

  **Форма вызова [`ma_loshelf2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43826):**

  ```lm2
  audio\miniaudio\ma_loshelf2_process_pcm_frames(input_pFilter input_pFramesOut input_pFramesIn input_frameCount)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4968](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4968)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8e8e5f774cd2dd4b).

- [`audio\ma_loshelf2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L39662)

  **Форма вызова [`ma_loshelf2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L39662):**

  ```lm2
  audio\miniaudio\ma_loshelf2_reinit(input_pConfig input_pFilter)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4967](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4967)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_c004d86957694cb1).

- [`audio\ma_loshelf2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L43810)

  **Форма вызова [`ma_loshelf2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L43810):**

  ```lm2
  audio\miniaudio\ma_loshelf2_uninit(input_pFilter input_pAllocationCallbacks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4966](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4966)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_235d14bff0338350).

- [`audio\ma_loshelf_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L41411)

  **Форма вызова [`ma_loshelf_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L41411):**

  ```lm2
  audio\miniaudio\ma_loshelf_node_config_init(input_channels input_sampleRate input_gainDB input_q input_frequency)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:11059](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11059)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_143891e3b3462727).

- [`audio\ma_loshelf_node_init`](../../docs/core_catalog/bindings/audio.lm2#L44143)

  **Форма вызова [`ma_loshelf_node_init`](../../docs/core_catalog/bindings/audio.lm2#L44143):**

  ```lm2
  audio\miniaudio\ma_loshelf_node_init(input_pNodeGraph input_pConfig input_pAllocationCallbacks input_pNode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:11068](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11068)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_6c7ec1519985b5c3).

- [`audio\ma_loshelf_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L39686)

  **Форма вызова [`ma_loshelf_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L39686):**

  ```lm2
  audio\miniaudio\ma_loshelf_node_reinit(input_pConfig input_pNode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:11069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11069)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_e0403f478f81dc63).

- [`audio\ma_loshelf_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L43837)

  **Форма вызова [`ma_loshelf_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L43837):**

  ```lm2
  audio\miniaudio\ma_loshelf_node_uninit(input_pNode input_pAllocationCallbacks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:11070](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11070)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_d69cb0e24afe2d25).

- [`audio\ma_peak2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L41072)

  **Форма вызова [`ma_peak2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L41072):**

  ```lm2
  audio\miniaudio\ma_peak2_config_init(input_format input_channels input_sampleRate input_gainDB input_q input_frequency)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4925](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4925)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_1be1b055b07388db).

- [`audio\ma_peak2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L40120)

  **Форма вызова [`ma_peak2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L40120):**

  ```lm2
  audio\miniaudio\ma_peak2_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4932](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4932)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f69ee4c50297bfdc).

- [`audio\ma_peak2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L37602)

  **Форма вызова [`ma_peak2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L37602):**

  ```lm2
  audio\miniaudio\ma_peak2_get_latency(input_pFilter)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4938](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4938)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_7667bfe2a30957a0).

- [`audio\ma_peak2_init`](../../docs/core_catalog/bindings/audio.lm2#L40082)

  **Форма вызова [`ma_peak2_init`](../../docs/core_catalog/bindings/audio.lm2#L40082):**

  ```lm2
  audio\miniaudio\ma_peak2_init(input_pConfig input_pAllocationCallbacks input_pFilter)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4934](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4934)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_990c6a089889f176).

- [`audio\ma_peak2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L40096)

  **Форма вызова [`ma_peak2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L40096):**

  ```lm2
  audio\miniaudio\ma_peak2_init_preallocated(input_pConfig input_pHeap input_pFilter)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4933)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_dd827a65a03b43a2).

- [`audio\ma_peak2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44673)

  **Форма вызова [`ma_peak2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44673):**

  ```lm2
  audio\miniaudio\ma_peak2_process_pcm_frames(input_pFilter input_pFramesOut input_pFramesIn input_frameCount)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4937](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4937)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_bab67edf3b61c8b7).

- [`audio\ma_peak2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L40108)

  **Форма вызова [`ma_peak2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L40108):**

  ```lm2
  audio\miniaudio\ma_peak2_reinit(input_pConfig input_pFilter)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4936](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4936)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_6f96eac3e3fefdc0).

- [`audio\ma_peak2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L44657)

  **Форма вызова [`ma_peak2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L44657):**

  ```lm2
  audio\miniaudio\ma_peak2_uninit(input_pFilter input_pAllocationCallbacks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4935](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4935)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8b81211b8da8aa86).

- [`audio\ma_peak_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L41428)

  **Форма вызова [`ma_peak_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L41428):**

  ```lm2
  audio\miniaudio\ma_peak_node_config_init(input_channels input_sampleRate input_gainDB input_q input_frequency)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:11036](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11036)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_24a6bfcb1586e992).

- [`audio\ma_peak_node_init`](../../docs/core_catalog/bindings/audio.lm2#L44237)

  **Форма вызова [`ma_peak_node_init`](../../docs/core_catalog/bindings/audio.lm2#L44237):**

  ```lm2
  audio\miniaudio\ma_peak_node_init(input_pNodeGraph input_pConfig input_pAllocationCallbacks input_pNode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:11045](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11045)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_09ad9e98ec9f6455).

- [`audio\ma_peak_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L40132)

  **Форма вызова [`ma_peak_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L40132):**

  ```lm2
  audio\miniaudio\ma_peak_node_reinit(input_pConfig input_pNode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:11046](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11046)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_1c6af14e20ecd8f4).

- [`audio\ma_peak_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L44684)

  **Форма вызова [`ma_peak_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L44684):**

  ```lm2
  audio\miniaudio\ma_peak_node_uninit(input_pNode input_pAllocationCallbacks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:11047](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11047)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_11e93fb1654a2dbb).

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

- [`audio\ma_hpf1_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40897)

  **Форма вызова [`ma_hpf1_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40897):**

  ```lm2
  audio\miniaudio\ma_hpf1_config_init(input_format input_channels input_sampleRate input_cutoffFrequency)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4746)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_1967fcc8c16afc4c).

- [`audio\ma_hpf1_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L39399)

  **Форма вызова [`ma_hpf1_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L39399):**

  ```lm2
  audio\miniaudio\ma_hpf1_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4761](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4761)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_6723b32695c87456).

- [`audio\ma_hpf1_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L37398)

  **Форма вызова [`ma_hpf1_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L37398):**

  ```lm2
  audio\miniaudio\ma_hpf1_get_latency(input_pHPF)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4767](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4767)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_b1621a9752d9f7a0).

- [`audio\ma_hpf1_init`](../../docs/core_catalog/bindings/audio.lm2#L39361)

  **Форма вызова [`ma_hpf1_init`](../../docs/core_catalog/bindings/audio.lm2#L39361):**

  ```lm2
  audio\miniaudio\ma_hpf1_init(input_pConfig input_pAllocationCallbacks input_pHPF)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4763](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4763)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_e9c7106eaa013121).

- [`audio\ma_hpf1_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L39375)

  **Форма вызова [`ma_hpf1_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L39375):**

  ```lm2
  audio\miniaudio\ma_hpf1_init_preallocated(input_pConfig input_pHeap input_pLPF)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4762](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4762)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_d5f9705e50873729).

- [`audio\ma_hpf1_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43419)

  **Форма вызова [`ma_hpf1_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43419):**

  ```lm2
  audio\miniaudio\ma_hpf1_process_pcm_frames(input_pHPF input_pFramesOut input_pFramesIn input_frameCount)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4766](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4766)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_989d7867f1403097).

- [`audio\ma_hpf1_reinit`](../../docs/core_catalog/bindings/audio.lm2#L39387)

  **Форма вызова [`ma_hpf1_reinit`](../../docs/core_catalog/bindings/audio.lm2#L39387):**

  ```lm2
  audio\miniaudio\ma_hpf1_reinit(input_pConfig input_pHPF)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4765](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4765)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_fe72f52fcf61aa49).

- [`audio\ma_hpf1_uninit`](../../docs/core_catalog/bindings/audio.lm2#L43403)

  **Форма вызова [`ma_hpf1_uninit`](../../docs/core_catalog/bindings/audio.lm2#L43403):**

  ```lm2
  audio\miniaudio\ma_hpf1_uninit(input_pHPF input_pAllocationCallbacks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4764](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4764)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_06dd8d3cf922d63d).

- [`audio\ma_hpf2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40999)

  **Форма вызова [`ma_hpf2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40999):**

  ```lm2
  audio\miniaudio\ma_hpf2_config_init(input_format input_channels input_sampleRate input_cutoffFrequency input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4747](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4747)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_183d5158ccc48fc6).

- [`audio\ma_hpf2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L39451)

  **Форма вызова [`ma_hpf2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L39451):**

  ```lm2
  audio\miniaudio\ma_hpf2_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4774)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_056b633c43e3da45).

- [`audio\ma_hpf2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L37408)

  **Форма вызова [`ma_hpf2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L37408):**

  ```lm2
  audio\miniaudio\ma_hpf2_get_latency(input_pHPF)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4780)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_67dacd07092da222).

- [`audio\ma_hpf2_init`](../../docs/core_catalog/bindings/audio.lm2#L39413)

  **Форма вызова [`ma_hpf2_init`](../../docs/core_catalog/bindings/audio.lm2#L39413):**

  ```lm2
  audio\miniaudio\ma_hpf2_init(input_pConfig input_pAllocationCallbacks input_pHPF)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4776](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4776)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_008c88d97cfcb761).

- [`audio\ma_hpf2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L39427)

  **Форма вызова [`ma_hpf2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L39427):**

  ```lm2
  audio\miniaudio\ma_hpf2_init_preallocated(input_pConfig input_pHeap input_pHPF)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4775](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4775)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_36de7c16e0fa4b0d).

- [`audio\ma_hpf2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43446)

  **Форма вызова [`ma_hpf2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43446):**

  ```lm2
  audio\miniaudio\ma_hpf2_process_pcm_frames(input_pHPF input_pFramesOut input_pFramesIn input_frameCount)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4779](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4779)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_1edbf765d9413b8d).

- [`audio\ma_hpf2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L39439)

  **Форма вызова [`ma_hpf2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L39439):**

  ```lm2
  audio\miniaudio\ma_hpf2_reinit(input_pConfig input_pHPF)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4778](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4778)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_c116b8e88ef302c1).

- [`audio\ma_hpf2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L43430)

  **Форма вызова [`ma_hpf2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L43430):**

  ```lm2
  audio\miniaudio\ma_hpf2_uninit(input_pHPF input_pAllocationCallbacks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4777)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_683430b3ce3a6cc4).

- [`audio\ma_hpf_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40947)

  **Форма вызова [`ma_hpf_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40947):**

  ```lm2
  audio\miniaudio\ma_hpf_config_init(input_format input_channels input_sampleRate input_cutoffFrequency input_order)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4792](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4792)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_ad236c6649166306).

- [`audio\ma_hpf_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L39515)

  **Форма вызова [`ma_hpf_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L39515):**

  ```lm2
  audio\miniaudio\ma_hpf_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4809](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4809)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_21e3932b005fe599).

- [`audio\ma_hpf_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L37418)

  **Форма вызова [`ma_hpf_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L37418):**

  ```lm2
  audio\miniaudio\ma_hpf_get_latency(input_pHPF)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4815](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4815)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_6b5cb7a1f09ac96b).

- [`audio\ma_hpf_init`](../../docs/core_catalog/bindings/audio.lm2#L39465)

  **Форма вызова [`ma_hpf_init`](../../docs/core_catalog/bindings/audio.lm2#L39465):**

  ```lm2
  audio\miniaudio\ma_hpf_init(input_pConfig input_pAllocationCallbacks input_pHPF)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4811)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_c030bf6db5461086).

- [`audio\ma_hpf_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L39479)

  **Форма вызова [`ma_hpf_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L39479):**

  ```lm2
  audio\miniaudio\ma_hpf_init_preallocated(input_pConfig input_pHeap input_pLPF)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4810](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4810)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_aee378d8faf6eb03).

- [`audio\ma_hpf_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L41345)

  **Форма вызова [`ma_hpf_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L41345):**

  ```lm2
  audio\miniaudio\ma_hpf_node_config_init(input_channels input_sampleRate input_cutoffFrequency input_order)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10967](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10967)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_451e5e6d2b47fb7b).

- [`audio\ma_hpf_node_init`](../../docs/core_catalog/bindings/audio.lm2#L44127)

  **Форма вызова [`ma_hpf_node_init`](../../docs/core_catalog/bindings/audio.lm2#L44127):**

  ```lm2
  audio\miniaudio\ma_hpf_node_init(input_pNodeGraph input_pConfig input_pAllocationCallbacks input_pNode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10976](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10976)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_37e015f743ea069a).

- [`audio\ma_hpf_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L39503)

  **Форма вызова [`ma_hpf_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L39503):**

  ```lm2
  audio\miniaudio\ma_hpf_node_reinit(input_pConfig input_pNode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10977)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_aabdc56743371408).

- [`audio\ma_hpf_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L43468)

  **Форма вызова [`ma_hpf_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L43468):**

  ```lm2
  audio\miniaudio\ma_hpf_node_uninit(input_pNode input_pAllocationCallbacks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10978](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10978)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_bfceadf2913c85ff).

- [`audio\ma_hpf_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43484)

  **Форма вызова [`ma_hpf_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43484):**

  ```lm2
  audio\miniaudio\ma_hpf_process_pcm_frames(input_pHPF input_pFramesOut input_pFramesIn input_frameCount)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4814](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4814)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_14cd2a43e1079f15).

- [`audio\ma_hpf_reinit`](../../docs/core_catalog/bindings/audio.lm2#L39491)

  **Форма вызова [`ma_hpf_reinit`](../../docs/core_catalog/bindings/audio.lm2#L39491):**

  ```lm2
  audio\miniaudio\ma_hpf_reinit(input_pConfig input_pHPF)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4813](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4813)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_77cb95ec628af8e8).

- [`audio\ma_hpf_uninit`](../../docs/core_catalog/bindings/audio.lm2#L43457)

  **Форма вызова [`ma_hpf_uninit`](../../docs/core_catalog/bindings/audio.lm2#L43457):**

  ```lm2
  audio\miniaudio\ma_hpf_uninit(input_pHPF input_pAllocationCallbacks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4812](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4812)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a5ca7881a4488fe8).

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

- [`audio\ma_lpf1_clear_cache`](../../docs/core_catalog/bindings/audio.lm2#L47735)

  **Форма вызова [`ma_lpf1_clear_cache`](../../docs/core_catalog/bindings/audio.lm2#L47735):**

  ```lm2
  audio\miniaudio\ma_lpf1_clear_cache(input_pLPF)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4677](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4677)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_381ffd9abd00d65e).

- [`audio\ma_lpf1_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40912)

  **Форма вызова [`ma_lpf1_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40912):**

  ```lm2
  audio\miniaudio\ma_lpf1_config_init(input_format input_channels input_sampleRate input_cutoffFrequency)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4657](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4657)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_356c2f516e75e827).

- [`audio\ma_lpf1_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L39738)

  **Форма вызова [`ma_lpf1_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L39738):**

  ```lm2
  audio\miniaudio\ma_lpf1_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4672](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4672)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a4229bcf912495fe).

- [`audio\ma_lpf1_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L37453)

  **Форма вызова [`ma_lpf1_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L37453):**

  ```lm2
  audio\miniaudio\ma_lpf1_get_latency(input_pLPF)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4679)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_04624f16795bb035).

- [`audio\ma_lpf1_init`](../../docs/core_catalog/bindings/audio.lm2#L39700)

  **Форма вызова [`ma_lpf1_init`](../../docs/core_catalog/bindings/audio.lm2#L39700):**

  ```lm2
  audio\miniaudio\ma_lpf1_init(input_pConfig input_pAllocationCallbacks input_pLPF)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4674](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4674)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_40f2930401a8e7bb).

- [`audio\ma_lpf1_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L39714)

  **Форма вызова [`ma_lpf1_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L39714):**

  ```lm2
  audio\miniaudio\ma_lpf1_init_preallocated(input_pConfig input_pHeap input_pLPF)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4673](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4673)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_bbecfe8fea0196da).

- [`audio\ma_lpf1_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43864)

  **Форма вызова [`ma_lpf1_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43864):**

  ```lm2
  audio\miniaudio\ma_lpf1_process_pcm_frames(input_pLPF input_pFramesOut input_pFramesIn input_frameCount)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4678)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_ee56066cfac874c3).

- [`audio\ma_lpf1_reinit`](../../docs/core_catalog/bindings/audio.lm2#L39726)

  **Форма вызова [`ma_lpf1_reinit`](../../docs/core_catalog/bindings/audio.lm2#L39726):**

  ```lm2
  audio\miniaudio\ma_lpf1_reinit(input_pConfig input_pLPF)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4676](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4676)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_6615eb0932a4df20).

- [`audio\ma_lpf1_uninit`](../../docs/core_catalog/bindings/audio.lm2#L43848)

  **Форма вызова [`ma_lpf1_uninit`](../../docs/core_catalog/bindings/audio.lm2#L43848):**

  ```lm2
  audio\miniaudio\ma_lpf1_uninit(input_pLPF input_pAllocationCallbacks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4675](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4675)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_d68ef82de3687549).

- [`audio\ma_lpf2_clear_cache`](../../docs/core_catalog/bindings/audio.lm2#L47745)

  **Форма вызова [`ma_lpf2_clear_cache`](../../docs/core_catalog/bindings/audio.lm2#L47745):**

  ```lm2
  audio\miniaudio\ma_lpf2_clear_cache(input_pLPF)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4691](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4691)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_eb1b973a8ff8ee07).

- [`audio\ma_lpf2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L41016)

  **Форма вызова [`ma_lpf2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L41016):**

  ```lm2
  audio\miniaudio\ma_lpf2_config_init(input_format input_channels input_sampleRate input_cutoffFrequency input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4658](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4658)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_34e29b148af3d893).

- [`audio\ma_lpf2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L39790)

  **Форма вызова [`ma_lpf2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L39790):**

  ```lm2
  audio\miniaudio\ma_lpf2_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4686](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4686)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_2237b1fc20dd11af).

- [`audio\ma_lpf2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L37463)

  **Форма вызова [`ma_lpf2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L37463):**

  ```lm2
  audio\miniaudio\ma_lpf2_get_latency(input_pLPF)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4693](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4693)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_21ad37b69b100aa5).

- [`audio\ma_lpf2_init`](../../docs/core_catalog/bindings/audio.lm2#L39752)

  **Форма вызова [`ma_lpf2_init`](../../docs/core_catalog/bindings/audio.lm2#L39752):**

  ```lm2
  audio\miniaudio\ma_lpf2_init(input_pConfig input_pAllocationCallbacks input_pLPF)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4688](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4688)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_b9b5dce9ace274f2).

- [`audio\ma_lpf2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L39766)

  **Форма вызова [`ma_lpf2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L39766):**

  ```lm2
  audio\miniaudio\ma_lpf2_init_preallocated(input_pConfig input_pHeap input_pHPF)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4687)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_33a9538fa20e1d9f).

- [`audio\ma_lpf2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43891)

  **Форма вызова [`ma_lpf2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43891):**

  ```lm2
  audio\miniaudio\ma_lpf2_process_pcm_frames(input_pLPF input_pFramesOut input_pFramesIn input_frameCount)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4692)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a649ab06feb7b9e1).

- [`audio\ma_lpf2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L39778)

  **Форма вызова [`ma_lpf2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L39778):**

  ```lm2
  audio\miniaudio\ma_lpf2_reinit(input_pConfig input_pLPF)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4690)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_4fbb70f03de1080e).

- [`audio\ma_lpf2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L43875)

  **Форма вызова [`ma_lpf2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L43875):**

  ```lm2
  audio\miniaudio\ma_lpf2_uninit(input_pLPF input_pAllocationCallbacks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4689)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_0bfc9750cdf9c486).

- [`audio\ma_lpf_clear_cache`](../../docs/core_catalog/bindings/audio.lm2#L47725)

  **Форма вызова [`ma_lpf_clear_cache`](../../docs/core_catalog/bindings/audio.lm2#L47725):**

  ```lm2
  audio\miniaudio\ma_lpf_clear_cache(input_pLPF)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4727](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4727)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8683bc0b83315f8f).

- [`audio\ma_lpf_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40964)

  **Форма вызова [`ma_lpf_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40964):**

  ```lm2
  audio\miniaudio\ma_lpf_config_init(input_format input_channels input_sampleRate input_cutoffFrequency input_order)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4705)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_aaf089216e2ff744).

- [`audio\ma_lpf_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L39854)

  **Форма вызова [`ma_lpf_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L39854):**

  ```lm2
  audio\miniaudio\ma_lpf_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4722)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_c744461ae794c69f).

- [`audio\ma_lpf_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L37473)

  **Форма вызова [`ma_lpf_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L37473):**

  ```lm2
  audio\miniaudio\ma_lpf_get_latency(input_pLPF)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4729](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4729)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_3e13466f1f5d141b).

- [`audio\ma_lpf_init`](../../docs/core_catalog/bindings/audio.lm2#L39804)

  **Форма вызова [`ma_lpf_init`](../../docs/core_catalog/bindings/audio.lm2#L39804):**

  ```lm2
  audio\miniaudio\ma_lpf_init(input_pConfig input_pAllocationCallbacks input_pLPF)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4724](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4724)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_7df4c4eddbfab38c).

- [`audio\ma_lpf_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L39818)

  **Форма вызова [`ma_lpf_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L39818):**

  ```lm2
  audio\miniaudio\ma_lpf_init_preallocated(input_pConfig input_pHeap input_pLPF)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4723](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4723)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_14f2225f6b877316).

- [`audio\ma_lpf_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L41360)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Unlicense OR MIT-0. Пример не запускался (NOT_RUN). Условия запуска: Системное аудиоустройство; аргументы указаны в программе. Запуск интерактивный; аудиоустройства при отборе примеров не открывались.

  **Форма вызова [`ma_lpf_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L41360):**

  ```lm2
  audio\miniaudio\ma_lpf_node_config_init(input_channels input_sampleRate input_cutoffFrequency input_order)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10944](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10944) · [node_graph.c:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/node_graph.c#L112)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_27d262449720761c).

- [`audio\ma_lpf_node_init`](../../docs/core_catalog/bindings/audio.lm2#L44159)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Unlicense OR MIT-0. Пример не запускался (NOT_RUN). Условия запуска: Системное аудиоустройство; аргументы указаны в программе. Запуск интерактивный; аудиоустройства при отборе примеров не открывались.

  **Форма вызова [`ma_lpf_node_init`](../../docs/core_catalog/bindings/audio.lm2#L44159):**

  ```lm2
  audio\miniaudio\ma_lpf_node_init(input_pNodeGraph input_pConfig input_pAllocationCallbacks input_pNode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10953) · [node_graph.c:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/node_graph.c#L114)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_27a84a18f527813d).

- [`audio\ma_lpf_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L39842)

  **Форма вызова [`ma_lpf_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L39842):**

  ```lm2
  audio\miniaudio\ma_lpf_node_reinit(input_pConfig input_pNode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10954](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10954)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_9a638dc3ea49e50c).

- [`audio\ma_lpf_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L43913)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Unlicense OR MIT-0. Пример не запускался (NOT_RUN). Условия запуска: Системное аудиоустройство; аргументы указаны в программе. Запуск интерактивный; аудиоустройства при отборе примеров не открывались.

  **Форма вызова [`ma_lpf_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L43913):**

  ```lm2
  audio\miniaudio\ma_lpf_node_uninit(input_pNode input_pAllocationCallbacks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10955) · [node_graph.c:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/node_graph.c#L241)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_59c8363983393daf).

- [`audio\ma_lpf_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43929)

  **Форма вызова [`ma_lpf_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43929):**

  ```lm2
  audio\miniaudio\ma_lpf_process_pcm_frames(input_pLPF input_pFramesOut input_pFramesIn input_frameCount)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4728)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5904060f2a4ba5d8).

- [`audio\ma_lpf_reinit`](../../docs/core_catalog/bindings/audio.lm2#L39830)

  **Форма вызова [`ma_lpf_reinit`](../../docs/core_catalog/bindings/audio.lm2#L39830):**

  ```lm2
  audio\miniaudio\ma_lpf_reinit(input_pConfig input_pLPF)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4726)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_b83e6491ce14ed71).

- [`audio\ma_lpf_uninit`](../../docs/core_catalog/bindings/audio.lm2#L43902)

  **Форма вызова [`ma_lpf_uninit`](../../docs/core_catalog/bindings/audio.lm2#L43902):**

  ```lm2
  audio\miniaudio\ma_lpf_uninit(input_pLPF input_pAllocationCallbacks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4725)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_86316781cd147e0d).

<a id="family-audio-notch"></a>
### Режекторные фильтры

| Аргументы | Назначение и использование |
| --- | --- |
| `pFilter`, `pNode` | Состояние фильтра/задержки либо соответствующий узел графа; хранит историю между блоками. |
| `pFramesIn`, `pFramesOut` | Входные и выходные PCM-данные; буферы готовят под формат, число каналов и запрошенное число кадров или отсчётов. |
| `frameCount`, `channels`, `format`, `sampleRate` | Размер блока в PCM-кадрах, число каналов, формат отсчёта и частота в Hz. |
| `frequency`, `q` | Частота среза/центра в Hz, усиление в dB, добротность `q` либо наклон полки. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` задаёт настройки. `pAllocationCallbacks` управляет выделением памяти; в вариантах с готовым heap размер сначала получают через `pHeapSizeInBytes`. |

- [`audio\ma_notch2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L41033)

  **Форма вызова [`ma_notch2_config_init`](../../docs/core_catalog/bindings/audio.lm2#L41033):**

  ```lm2
  audio\miniaudio\ma_notch2_config_init(input_format input_channels input_sampleRate input_q input_frequency)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4894](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4894)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5727c5c57395e5b9).

- [`audio\ma_notch2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L40032)

  **Форма вызова [`ma_notch2_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L40032):**

  ```lm2
  audio\miniaudio\ma_notch2_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4901](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4901)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_ff861ef6b2869495).

- [`audio\ma_notch2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L37549)

  **Форма вызова [`ma_notch2_get_latency`](../../docs/core_catalog/bindings/audio.lm2#L37549):**

  ```lm2
  audio\miniaudio\ma_notch2_get_latency(input_pFilter)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4907](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4907)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_21f871748259a20e).

- [`audio\ma_notch2_init`](../../docs/core_catalog/bindings/audio.lm2#L39994)

  **Форма вызова [`ma_notch2_init`](../../docs/core_catalog/bindings/audio.lm2#L39994):**

  ```lm2
  audio\miniaudio\ma_notch2_init(input_pConfig input_pAllocationCallbacks input_pFilter)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4903](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4903)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5ae4b38283425674).

- [`audio\ma_notch2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L40008)

  **Форма вызова [`ma_notch2_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L40008):**

  ```lm2
  audio\miniaudio\ma_notch2_init_preallocated(input_pConfig input_pHeap input_pFilter)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4902](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4902)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f35d71e6b1736fef).

- [`audio\ma_notch2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44371)

  **Форма вызова [`ma_notch2_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44371):**

  ```lm2
  audio\miniaudio\ma_notch2_process_pcm_frames(input_pFilter input_pFramesOut input_pFramesIn input_frameCount)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4906](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4906)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_48e7494f55cdeb9f).

- [`audio\ma_notch2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L40020)

  **Форма вызова [`ma_notch2_reinit`](../../docs/core_catalog/bindings/audio.lm2#L40020):**

  ```lm2
  audio\miniaudio\ma_notch2_reinit(input_pConfig input_pFilter)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4905](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4905)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a10e5d6d25a0100b).

- [`audio\ma_notch2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L44355)

  **Форма вызова [`ma_notch2_uninit`](../../docs/core_catalog/bindings/audio.lm2#L44355):**

  ```lm2
  audio\miniaudio\ma_notch2_uninit(input_pFilter input_pAllocationCallbacks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:4904](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4904)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5fe5b7bfbdfcd9e5).

- [`audio\ma_notch_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L41376)

  **Форма вызова [`ma_notch_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L41376):**

  ```lm2
  audio\miniaudio\ma_notch_node_config_init(input_channels input_sampleRate input_q input_frequency)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:11013](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11013)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a965eb5f959f94c9).

- [`audio\ma_notch_node_init`](../../docs/core_catalog/bindings/audio.lm2#L44221)

  **Форма вызова [`ma_notch_node_init`](../../docs/core_catalog/bindings/audio.lm2#L44221):**

  ```lm2
  audio\miniaudio\ma_notch_node_init(input_pNodeGraph input_pConfig input_pAllocationCallbacks input_pNode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:11022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11022)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_28af2433d72e5df5).

- [`audio\ma_notch_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L40044)

  **Форма вызова [`ma_notch_node_reinit`](../../docs/core_catalog/bindings/audio.lm2#L40044):**

  ```lm2
  audio\miniaudio\ma_notch_node_reinit(input_pConfig input_pNode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:11023](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11023)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_3e65afcebb5d34f2).

- [`audio\ma_notch_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L44382)

  **Форма вызова [`ma_notch_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L44382):**

  ```lm2
  audio\miniaudio\ma_notch_node_uninit(input_pNode input_pAllocationCallbacks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:11024](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L11024)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_15ee2d0a1a3e00b1).

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
