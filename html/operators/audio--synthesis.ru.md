# Синтез и музыкальные инструменты

Синтез и музыкальные инструменты — библиотеки miniaudio и TinySoundFont.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `audio`.

Генераторы волн и шума создают PCM по параметрам сигнала. SoundFont-синтезатор дополнительно использует банк инструментов и события нот: выбор программы, начало ноты, изменение параметров и завершение ноты предшествуют получению блока звука.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| TinySoundFont | [Справка](../../docs/core_catalog/bindings/media_TinySoundFont.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L13) | TinySoundFont синтезирует звук SoundFont; сопутствующий TinyMidiLoader разбирает MIDI-сообщения из памяти или потоков. |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L39572) | Создание аудиоустройств и обработка PCM с явным владением. |

<a id="purpose-synthesis"></a>
## Синтез и музыкальные инструменты


<a id="family-audio-waveform"></a>
### Волны и шум

| Аргументы | Назначение и использование |
| --- | --- |
| `pWaveform`, `pNoise`, `pConfig` | Состояние генератора и его настройки. |
| `format`, `channels`, `sampleRate` | Формат одного отсчёта, число каналов и частота дискретизации в Hz; варианты In/Out задают стороны преобразования. |
| `type`, `frequency`, `amplitude`, `dutyCycle`, `seed` | Форма волны/вид шума, частота в Hz, амплитуда, доля периода импульса и начальный seed шума. |
| `pFramesOut`, `frameCount`, `pFramesRead`, `frameIndex` | Выходной PCM-буфер, запрошенное/полученное число кадров и позиция в кадрах. |

- [`audio.ma_noise_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40173)

  **Форма вызова [`ma_noise_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40173):**

  ```lm2
  audio.miniaudio\ma_noise_config_init(input_format input_channels input_type input_seed input_amplitude)
  ```

  **Реализация в заголовке:** [miniaudio.h:68939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68939) · [LMX adapter: audio.lm2:40160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40160)

  Источник: [miniaudio.h:10273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10273) · [LMX adapter: audio.lm2:40160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40160) · [miniaudio.h:68939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68939) · [LMX adapter: audio.lm2:40160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40160)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_39f3a812761e4cfe).

  <a id="reading-method-capi_39f3a812761e4cfe"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_noise_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L43077)

  **Форма вызова [`ma_noise_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L43077):**

  ```lm2
  audio.miniaudio\ma_noise_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  <a id="worked-capi_4d1b4a52fac46de4"></a>
  **Пример на LMX · `ma_noise_get_heap_size`**

  Подготовим генератор белого шума для одного канала. Узнаем, обойдётся ли он без дополнительной памяти.

  ```lm2
  WhiteNoise:
      const: white :@audio.miniaudio\ma_noise_config
      return: int
      run:
          bytes :size_t 0
          status :audio.miniaudio\ma_result audio.miniaudio\ma_noise_get_heap_size(white, @bytes)
          if: status != 0
              return: 0
          return: bytes <= 0
  ```

  Для белого шума размер равен нулю. Розовый шум хранит промежуточные суммы и требует отдельного расчёта.

  **Реализация в заголовке:** [miniaudio.h:69059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-69059) · [LMX adapter: audio.lm2:43068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43068)

  Источник: [miniaudio.h:10299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10299) · [LMX adapter: audio.lm2:43068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43068) · [miniaudio.h:10271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10271) · [LMX adapter: audio.lm2:43068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43068)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_4d1b4a52fac46de4).

  <a id="reading-method-capi_4d1b4a52fac46de4"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_noise_init`](../../docs/core_catalog/bindings/audio.lm2#L43063)

  **Форма вызова [`ma_noise_init`](../../docs/core_catalog/bindings/audio.lm2#L43063):**

  ```lm2
  audio.miniaudio\ma_noise_init(input_pConfig input_pAllocationCallbacks input_pNoise)
  ```

  **Реализация в заголовке:** [miniaudio.h:69135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-69135) · [LMX adapter: audio.lm2:43051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43051)

  Источник: [miniaudio.h:10301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10301) · [LMX adapter: audio.lm2:43051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43051) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [LMX adapter: audio.lm2:43051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43051)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_b63af06c97c87273).

  <a id="reading-method-capi_b63af06c97c87273"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_noise_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L43046)

  **Форма вызова [`ma_noise_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L43046):**

  ```lm2
  audio.miniaudio\ma_noise_init_preallocated(input_pConfig input_pHeap input_pNoise)
  ```

  **Реализация в заголовке:** [miniaudio.h:69080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-69080) · [LMX adapter: audio.lm2:43034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43034)

  Источник: [miniaudio.h:10300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10300) · [LMX adapter: audio.lm2:43034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43034) · [miniaudio.h:10271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10271) · [LMX adapter: audio.lm2:43034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43034)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_d75ae6c6e28e6147).

  <a id="reading-method-capi_d75ae6c6e28e6147"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_noise_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46613)

  **Форма вызова [`ma_noise_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46613):**

  ```lm2
  audio.miniaudio\ma_noise_read_pcm_frames(input_pNoise input_pFramesOut input_frameCount input_pFramesRead)
  ```

  **Реализация в заголовке:** [miniaudio.h:69490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-69490) · [LMX adapter: audio.lm2:46599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46599)

  Источник: [miniaudio.h:10303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10303) · [LMX adapter: audio.lm2:46599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46599) · [miniaudio.h:69490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-69490) · [LMX adapter: audio.lm2:46599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46599)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_2043e1b98b3b57b2).

  <a id="reading-method-capi_2043e1b98b3b57b2"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_noise_set_amplitude`](../../docs/core_catalog/bindings/audio.lm2#L46568)

  **Форма вызова [`ma_noise_set_amplitude`](../../docs/core_catalog/bindings/audio.lm2#L46568):**

  ```lm2
  audio.miniaudio\ma_noise_set_amplitude(input_pNoise input_amplitude)
  ```

  **Реализация в заголовке:** [miniaudio.h:69178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-69178) · [LMX adapter: audio.lm2:46560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46560)

  Источник: [miniaudio.h:10304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10304) · [LMX adapter: audio.lm2:46560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46560) · [miniaudio.h:69178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-69178) · [LMX adapter: audio.lm2:46560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46560)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5061d543b941e1bf).

  <a id="reading-method-capi_5061d543b941e1bf"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_noise_set_seed`](../../docs/core_catalog/bindings/audio.lm2#L46581)

  **Форма вызова [`ma_noise_set_seed`](../../docs/core_catalog/bindings/audio.lm2#L46581):**

  ```lm2
  audio.miniaudio\ma_noise_set_seed(input_pNoise input_seed)
  ```

  **Реализация в заголовке:** [miniaudio.h:69188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-69188) · [LMX adapter: audio.lm2:46573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46573)

  Источник: [miniaudio.h:10305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10305) · [LMX adapter: audio.lm2:46573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46573) · [miniaudio.h:10297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10297) · [LMX adapter: audio.lm2:46573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46573)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f24c13d834a3ae71).

  <a id="reading-method-capi_f24c13d834a3ae71"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_noise_set_type`](../../docs/core_catalog/bindings/audio.lm2#L46594)

  **Форма вызова [`ma_noise_set_type`](../../docs/core_catalog/bindings/audio.lm2#L46594):**

  ```lm2
  audio.miniaudio\ma_noise_set_type(input_pNoise input_type)
  ```

  **Реализация в заголовке:** [miniaudio.h:69199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-69199) · [LMX adapter: audio.lm2:46586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46586)

  Источник: [miniaudio.h:10306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10306) · [LMX adapter: audio.lm2:46586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46586) · [miniaudio.h:10297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10297) · [LMX adapter: audio.lm2:46586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46586)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f914d289859ad340).

  <a id="reading-method-capi_f914d289859ad340"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_noise_uninit`](../../docs/core_catalog/bindings/audio.lm2#L46626)

  **Форма вызова [`ma_noise_uninit`](../../docs/core_catalog/bindings/audio.lm2#L46626):**

  ```lm2
  audio.miniaudio\ma_noise_uninit(input_pNoise input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [miniaudio.h:69165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-69165) · [LMX adapter: audio.lm2:46618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46618)

  Источник: [miniaudio.h:10302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10302) · [LMX adapter: audio.lm2:46618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46618) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [LMX adapter: audio.lm2:46618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46618)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_bc5fc8bb98bba6dd).

  <a id="reading-method-capi_bc5fc8bb98bba6dd"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_pulsewave_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40305)

  **Форма вызова [`ma_pulsewave_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40305):**

  ```lm2
  audio.miniaudio\ma_pulsewave_config_init(input_format input_channels input_sampleRate input_dutyCycle input_amplitude input_frequency)
  ```

  **Реализация в заголовке:** [miniaudio.h:68802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68802) · [LMX adapter: audio.lm2:40293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40293)

  Источник: [miniaudio.h:10238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10238) · [LMX adapter: audio.lm2:40293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40293) · [miniaudio.h:68802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68802) · [LMX adapter: audio.lm2:40293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40293)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5e3dd68d78d68e24).

  <a id="reading-method-capi_5e3dd68d78d68e24"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_pulsewave_init`](../../docs/core_catalog/bindings/audio.lm2#L43270)

  **Форма вызова [`ma_pulsewave_init`](../../docs/core_catalog/bindings/audio.lm2#L43270):**

  ```lm2
  audio.miniaudio\ma_pulsewave_init(input_pConfig input_pWaveform)
  ```

  **Реализация в заголовке:** [miniaudio.h:68817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68817) · [LMX adapter: audio.lm2:43261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43261)

  Источник: [miniaudio.h:10246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10246) · [LMX adapter: audio.lm2:43261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43261) · [miniaudio.h:68817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68817) · [LMX adapter: audio.lm2:43261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43261)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_c88d38cc4dd9d0e9).

  <a id="reading-method-capi_c88d38cc4dd9d0e9"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_pulsewave_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47098)

  **Форма вызова [`ma_pulsewave_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47098):**

  ```lm2
  audio.miniaudio\ma_pulsewave_read_pcm_frames(input_pWaveform input_pFramesOut input_frameCount input_pFramesRead)
  ```

  **Реализация в заголовке:** [miniaudio.h:68852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68852) · [LMX adapter: audio.lm2:47084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47084)

  Источник: [miniaudio.h:10248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10248) · [LMX adapter: audio.lm2:47084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47084) · [miniaudio.h:68852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68852) · [LMX adapter: audio.lm2:47084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47084)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_d95b41a6c83e81c1).

  <a id="reading-method-capi_d95b41a6c83e81c1"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_pulsewave_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L47079)

  **Форма вызова [`ma_pulsewave_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L47079):**

  ```lm2
  audio.miniaudio\ma_pulsewave_seek_to_pcm_frame(input_pWaveform input_frameIndex)
  ```

  **Реализация в заголовке:** [miniaudio.h:68879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68879) · [LMX adapter: audio.lm2:47071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47071)

  Источник: [miniaudio.h:10249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10249) · [LMX adapter: audio.lm2:47071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47071) · [miniaudio.h:68879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68879) · [LMX adapter: audio.lm2:47071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47071)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f490689842db5ed9).

  <a id="reading-method-capi_f490689842db5ed9"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_pulsewave_set_amplitude`](../../docs/core_catalog/bindings/audio.lm2#L47029)

  **Форма вызова [`ma_pulsewave_set_amplitude`](../../docs/core_catalog/bindings/audio.lm2#L47029):**

  ```lm2
  audio.miniaudio\ma_pulsewave_set_amplitude(input_pWaveform input_amplitude)
  ```

  **Реализация в заголовке:** [miniaudio.h:68890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68890) · [LMX adapter: audio.lm2:47021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47021)

  Источник: [miniaudio.h:10250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10250) · [LMX adapter: audio.lm2:47021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47021) · [miniaudio.h:68890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68890) · [LMX adapter: audio.lm2:47021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47021)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_bea1be8423bd48ba).

  <a id="reading-method-capi_bea1be8423bd48ba"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_pulsewave_set_duty_cycle`](../../docs/core_catalog/bindings/audio.lm2#L47041)

  **Форма вызова [`ma_pulsewave_set_duty_cycle`](../../docs/core_catalog/bindings/audio.lm2#L47041):**

  ```lm2
  audio.miniaudio\ma_pulsewave_set_duty_cycle(input_pWaveform input_dutyCycle)
  ```

  **Реализация в заголовке:** [miniaudio.h:68926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68926) · [LMX adapter: audio.lm2:47033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47033)

  Источник: [miniaudio.h:10253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10253) · [LMX adapter: audio.lm2:47033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47033) · [miniaudio.h:68926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68926) · [LMX adapter: audio.lm2:47033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47033)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_fea31f121856cbb0).

  <a id="reading-method-capi_fea31f121856cbb0"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_pulsewave_set_frequency`](../../docs/core_catalog/bindings/audio.lm2#L47053)

  **Форма вызова [`ma_pulsewave_set_frequency`](../../docs/core_catalog/bindings/audio.lm2#L47053):**

  ```lm2
  audio.miniaudio\ma_pulsewave_set_frequency(input_pWaveform input_frequency)
  ```

  **Реализация в заголовке:** [miniaudio.h:68902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68902) · [LMX adapter: audio.lm2:47045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47045)

  Источник: [miniaudio.h:10251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10251) · [LMX adapter: audio.lm2:47045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47045) · [miniaudio.h:68902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68902) · [LMX adapter: audio.lm2:47045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47045)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a96626e101492f65).

  <a id="reading-method-capi_a96626e101492f65"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_pulsewave_set_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L47066)

  **Форма вызова [`ma_pulsewave_set_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L47066):**

  ```lm2
  audio.miniaudio\ma_pulsewave_set_sample_rate(input_pWaveform input_sampleRate)
  ```

  **Реализация в заголовке:** [miniaudio.h:68914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68914) · [LMX adapter: audio.lm2:47058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47058)

  Источник: [miniaudio.h:10252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10252) · [LMX adapter: audio.lm2:47058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47058) · [miniaudio.h:68914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68914) · [LMX adapter: audio.lm2:47058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47058)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8201a5286eb08bfe).

  <a id="reading-method-capi_8201a5286eb08bfe"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_pulsewave_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51539)

  **Форма вызова [`ma_pulsewave_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51539):**

  ```lm2
  audio.miniaudio\ma_pulsewave_uninit(input_pWaveform)
  ```

  **Реализация в заголовке:** [miniaudio.h:68843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68843) · [LMX adapter: audio.lm2:51534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51534)

  Источник: [miniaudio.h:10247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10247) · [LMX adapter: audio.lm2:51534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51534) · [miniaudio.h:68843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68843) · [LMX adapter: audio.lm2:51534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51534)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_d2f944f150cf1b45).

  <a id="reading-method-capi_d2f944f150cf1b45"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_waveform_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40495)

  **Фрагмент исходного примера:**

  ```c
      return -4;
  }

  printf("Device Name: %s\n", device.playback.name);

  sineWaveConfig = ma_waveform_config_init(device.playback.format, device.playback.channels, device.sampleRate, ma_waveform_type_sine, 0.2, 220);
  ma_waveform_init(&sineWaveConfig, &sineWave);

  if (ma_device_start(&device) != MA_SUCCESS) {
      printf("Failed to start playback device.\n");
      ma_device_uninit(&device);
      return -5;
  }
  ```

  Для воспроизведения понадобится звуковое устройство. Сигнал формируется в программе. Лицензия примера — Unlicense OR MIT-0.

  **Форма вызова [`ma_waveform_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40495):**

  ```lm2
  audio.miniaudio\ma_waveform_config_init(input_format input_channels input_sampleRate input_type input_amplitude input_frequency)
  ```

  **Реализация в заголовке:** [miniaudio.h:68368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68368) · [LMX adapter: audio.lm2:40482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40482)

  Источник: [miniaudio.h:10209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10209) · [LMX adapter: audio.lm2:40482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40482) · [simple_playback_sine.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fsimple_playback_sine.c&lang=ru#line-61)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_30a2834eef0f36b1).

  <a id="reading-method-capi_30a2834eef0f36b1"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_waveform_init`](../../docs/core_catalog/bindings/audio.lm2#L43685)

  **Фрагмент исходного примера:**

  ```c
  }

  printf("Device Name: %s\n", device.playback.name);

  sineWaveConfig = ma_waveform_config_init(device.playback.format, device.playback.channels, device.sampleRate, ma_waveform_type_sine, 0.2, 220);
  ma_waveform_init(&sineWaveConfig, &sineWave);

  if (ma_device_start(&device) != MA_SUCCESS) {
      printf("Failed to start playback device.\n");
      ma_device_uninit(&device);
      return -5;
  }

  ```

  Для воспроизведения понадобится звуковое устройство. Сигнал формируется в программе. Лицензия примера — Unlicense OR MIT-0.

  **Форма вызова [`ma_waveform_init`](../../docs/core_catalog/bindings/audio.lm2#L43685):**

  ```lm2
  audio.miniaudio\ma_waveform_init(input_pConfig input_pWaveform)
  ```

  **Реализация в заголовке:** [miniaudio.h:68435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68435) · [LMX adapter: audio.lm2:43676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43676)

  Источник: [miniaudio.h:10219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10219) · [LMX adapter: audio.lm2:43676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43676) · [simple_playback_sine.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fsimple_playback_sine.c&lang=ru#line-62)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_bfdcb24fd0614b79).

  <a id="reading-method-capi_bfdcb24fd0614b79"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_waveform_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49544)

  **Фрагмент исходного примера:**

  ```c
  #define DEVICE_CHANNELS     2
  #define DEVICE_SAMPLE_RATE  48000

  void data_callback(ma_device* pDevice, void* pOutput, const void* pInput, ma_uint32 frameCount)
  {
      ma_waveform_read_pcm_frames((ma_waveform*)pDevice->pUserData, pOutput, frameCount, NULL);

      (void)pInput;   /* Unused. */
  }

  int main(int argc, char** argv)
  {
      ma_waveform sineWave;
  ```

  Для воспроизведения понадобится звуковое устройство. Сигнал формируется в программе. Лицензия примера — Unlicense OR MIT-0.

  **Форма вызова [`ma_waveform_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49544):**

  ```lm2
  audio.miniaudio\ma_waveform_read_pcm_frames(input_pWaveform input_pFramesOut input_frameCount input_pFramesRead)
  ```

  **Реализация в заголовке:** [miniaudio.h:68741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68741) · [LMX adapter: audio.lm2:49530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49530)

  Источник: [miniaudio.h:10221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10221) · [LMX adapter: audio.lm2:49530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49530) · [simple_playback_sine.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fsimple_playback_sine.c&lang=ru#line-35)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_84ccfad02287a219).

  <a id="reading-method-capi_84ccfad02287a219"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_waveform_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L49512)

  **Форма вызова [`ma_waveform_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L49512):**

  ```lm2
  audio.miniaudio\ma_waveform_seek_to_pcm_frame(input_pWaveform input_frameIndex)
  ```

  **Реализация в заголовке:** [miniaudio.h:68791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68791) · [LMX adapter: audio.lm2:49504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49504)

  Источник: [miniaudio.h:10222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10222) · [LMX adapter: audio.lm2:49504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49504) · [miniaudio.h:68791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68791) · [LMX adapter: audio.lm2:49504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49504)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_72fdfbde4ca0887d).

  <a id="reading-method-capi_72fdfbde4ca0887d"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_waveform_set_amplitude`](../../docs/core_catalog/bindings/audio.lm2#L49474)

  **Форма вызова [`ma_waveform_set_amplitude`](../../docs/core_catalog/bindings/audio.lm2#L49474):**

  ```lm2
  audio.miniaudio\ma_waveform_set_amplitude(input_pWaveform input_amplitude)
  ```

  **Реализация в заголовке:** [miniaudio.h:68470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68470) · [LMX adapter: audio.lm2:49466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49466)

  Источник: [miniaudio.h:10223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10223) · [LMX adapter: audio.lm2:49466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49466) · [miniaudio.h:68470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68470) · [LMX adapter: audio.lm2:49466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49466)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_ad84aa0fa174d073).

  <a id="reading-method-capi_ad84aa0fa174d073"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_waveform_set_frequency`](../../docs/core_catalog/bindings/audio.lm2#L49486)

  **Форма вызова [`ma_waveform_set_frequency`](../../docs/core_catalog/bindings/audio.lm2#L49486):**

  ```lm2
  audio.miniaudio\ma_waveform_set_frequency(input_pWaveform input_frequency)
  ```

  **Реализация в заголовке:** [miniaudio.h:68480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68480) · [LMX adapter: audio.lm2:49478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49478)

  Источник: [miniaudio.h:10224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10224) · [LMX adapter: audio.lm2:49478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49478) · [miniaudio.h:68480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68480) · [LMX adapter: audio.lm2:49478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49478)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_b21cdb4b57877e97).

  <a id="reading-method-capi_b21cdb4b57877e97"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_waveform_set_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L49499)

  **Форма вызова [`ma_waveform_set_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L49499):**

  ```lm2
  audio.miniaudio\ma_waveform_set_sample_rate(input_pWaveform input_sampleRate)
  ```

  **Реализация в заголовке:** [miniaudio.h:68502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68502) · [LMX adapter: audio.lm2:49491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49491)

  Источник: [miniaudio.h:10226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10226) · [LMX adapter: audio.lm2:49491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49491) · [miniaudio.h:10217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10217) · [LMX adapter: audio.lm2:49491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49491)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_9e94555a637e9a31).

  <a id="reading-method-capi_9e94555a637e9a31"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_waveform_set_type`](../../docs/core_catalog/bindings/audio.lm2#L49525)

  **Форма вызова [`ma_waveform_set_type`](../../docs/core_catalog/bindings/audio.lm2#L49525):**

  ```lm2
  audio.miniaudio\ma_waveform_set_type(input_pWaveform input_type)
  ```

  **Реализация в заголовке:** [miniaudio.h:68492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68492) · [LMX adapter: audio.lm2:49517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49517)

  Источник: [miniaudio.h:10225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10225) · [LMX adapter: audio.lm2:49517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49517) · [miniaudio.h:10217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10217) · [LMX adapter: audio.lm2:49517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49517)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_6c351ae7be280c68).

  <a id="reading-method-capi_6c351ae7be280c68"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_waveform_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51830)

  **Фрагмент исходного примера:**

  ```c
      printf("Press Enter to quit...\n");
      getchar();
  #endif

      ma_device_uninit(&device);
      ma_waveform_uninit(&sineWave);  /* Uninitialize the waveform after the device so we don't pull it from under the device while it's being reference in the data callback. */

      (void)argc;
      (void)argv;
      return 0;
  }
  ```

  Для воспроизведения понадобится звуковое устройство. Сигнал формируется в программе. Лицензия примера — Unlicense OR MIT-0.

  **Форма вызова [`ma_waveform_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51830):**

  ```lm2
  audio.miniaudio\ma_waveform_uninit(input_pWaveform)
  ```

  **Реализация в заголовке:** [miniaudio.h:68461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68461) · [LMX adapter: audio.lm2:51825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51825)

  Источник: [miniaudio.h:10220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10220) · [LMX adapter: audio.lm2:51825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51825) · [simple_playback_sine.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fsimple_playback_sine.c&lang=ru#line-78)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_de1dac66376a8279).

  <a id="reading-method-capi_de1dac66376a8279"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

<a id="family-audio-midi"></a>
### Сообщения MIDI

| Аргументы | Назначение и использование |
| --- | --- |
| `filename`, `buffer`, `size`, `stream` | MIDI-файл, буфер размером `size` байтов или поток чтения. |
| `first_message`, `f` | Начало списка разобранных сообщений MIDI. |
| `used_channels`, `used_programs`, `total_notes`, `time_first_note`, `time_length` | Выходная статистика: каналы, программы, ноты; времена — в миллисекундах. |
| `set_tempo_message` | Сообщение MIDI tempo; результат — микросекунды на четвертную ноту. |

- [`audio.tml_free`](../../docs/core_catalog/bindings/audio.lm2#L651)

  Освободите всю memory связанного списка сообщений (также можно вызвать free() вручную)

  **Форма вызова [`tml_free`](../../docs/core_catalog/bindings/audio.lm2#L651):**

  ```lm2
  audio.TinySoundFont\tml_free(input_f)
  ```

  **Реализация в заголовке:** [tml.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-522) · [LMX adapter: audio.lm2:645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-645)

  Источник: [tml.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-140) · [LMX adapter: audio.lm2:645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-645) · [tml.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-141) · [LMX adapter: audio.lm2:645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-645)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_5afbbd2e0744d75a).

  <a id="reading-method-capi_5afbbd2e0744d75a"></a>

  [По теме: Как MIDI events и sound banks превращаются в музыку](../read.html?doc=html/reading/music-synthesis.ru.md&lang=ru)

- [`audio.tml_get_info`](../../docs/core_catalog/bindings/audio.lm2#L198)

  Получите информацию об этом загруженном файле MIDI, возвращает количество нот. NULL может быть передан для любого pointer выходного значения, если он не нужен. (т. е. 1, если используется канал 15, а не другой)

  **Форма вызова [`tml_get_info`](../../docs/core_catalog/bindings/audio.lm2#L198):**

  ```lm2
  audio.TinySoundFont\tml_get_info(input_first_message input_used_channels input_used_programs input_total_notes input_time_first_note input_time_length)
  ```

  **Реализация в заголовке:** [tml.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-491) · [LMX adapter: audio.lm2:183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-183)

  Источник: [tml.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-127) · [LMX adapter: audio.lm2:183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-183) · [tml.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-135) · [LMX adapter: audio.lm2:183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-183)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_4ad8a8d6d2152512).

  <a id="reading-method-capi_4ad8a8d6d2152512"></a>

  [По теме: Как MIDI events и sound banks превращаются в музыку](../read.html?doc=html/reading/music-synthesis.ru.md&lang=ru)

- [`audio.tml_get_tempo_value`](../../docs/core_catalog/bindings/audio.lm2#L662)

  Считайте значение темпа (микросекунды на четвертную ноту) из сообщения type TML_SET_TEMPO.

  **Форма вызова [`tml_get_tempo_value`](../../docs/core_catalog/bindings/audio.lm2#L662):**

  ```lm2
  audio.TinySoundFont\tml_get_tempo_value(input_set_tempo_message)
  ```

  **Реализация в заголовке:** [tml.h:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-514) · [LMX adapter: audio.lm2:655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-655)

  Источник: [tml.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-137) · [LMX adapter: audio.lm2:655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-655) · [tml.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-138) · [LMX adapter: audio.lm2:655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-655)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_7a84557756d9192b).

  <a id="reading-method-capi_7a84557756d9192b"></a>

  [По теме: Как MIDI events и sound banks превращаются в музыку](../read.html?doc=html/reading/music-synthesis.ru.md&lang=ru)

- [`audio.tml_load`](../../docs/core_catalog/bindings/audio.lm2#L618)

  Общий method загрузки Midi с использованием приведенной выше structure stream.

  **Форма вызова [`tml_load`](../../docs/core_catalog/bindings/audio.lm2#L618):**

  ```lm2
  audio.TinySoundFont\tml_load(input_stream)
  ```

  **Реализация в заголовке:** [tml.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-384) · [LMX adapter: audio.lm2:612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-612)

  Источник: [tml.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-153) · [LMX adapter: audio.lm2:612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-612) · [tml.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-154) · [LMX adapter: audio.lm2:612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-612)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_ddc63b9a40b06947).

  <a id="reading-method-capi_ddc63b9a40b06947"></a>

  [По теме: Как MIDI events и sound banks превращаются в музыку](../read.html?doc=html/reading/music-synthesis.ru.md&lang=ru)

- [`audio.tml_load_filename`](../../docs/core_catalog/bindings/audio.lm2#L103)

  Непосредственно загрузите файл MIDI по пути к файлу .mid.

  **Форма вызова [`tml_load_filename`](../../docs/core_catalog/bindings/audio.lm2#L103):**

  ```lm2
  audio.TinySoundFont\tml_load_filename(input_filename)
  ```

  <a id="worked-capi_c493c7a42dd2b68f"></a>
  **Пример на LMX · `tml_load_filename`**

  Сохраним адрес, возвращённый `tml_load_filename`, и проверим его перед обращением к данным.

  ```lm2
  address :@audio.TinySoundFont\TMLDEF_tml_message audio.TinySoundFont\tml_load_filename(filename)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация в заголовке:** [tml.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-210) · [LMX adapter: audio.lm2:97](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-97)

  Источник: [tml.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-120) · [LMX adapter: audio.lm2:97](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-97) · [tml.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-121) · [LMX adapter: audio.lm2:97](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-97)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_c493c7a42dd2b68f).

  <a id="reading-method-capi_c493c7a42dd2b68f"></a>

  [По теме: Как MIDI events и sound banks превращаются в музыку](../read.html?doc=html/reading/music-synthesis.ru.md&lang=ru)

- [`audio.tml_load_memory`](../../docs/core_catalog/bindings/audio.lm2#L126)

  Загрузите файл MIDI из блока memory.

  **Форма вызова [`tml_load_memory`](../../docs/core_catalog/bindings/audio.lm2#L126):**

  ```lm2
  audio.TinySoundFont\tml_load_memory(input_buffer input_size)
  ```

  **Реализация в заголовке:** [tml.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-229) · [LMX adapter: audio.lm2:118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-118)

  Источник: [tml.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-124) · [LMX adapter: audio.lm2:118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-118) · [tml.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-125) · [LMX adapter: audio.lm2:118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-118)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_8f224458342e90f4).

  <a id="reading-method-capi_8f224458342e90f4"></a>

  [По теме: Как MIDI events и sound banks превращаются в музыку](../read.html?doc=html/reading/music-synthesis.ru.md&lang=ru)

  <a id="scenario-more_systems_midi_note_duration"></a>
  **Прочитать длительность ноты из MIDI**

  MIDI хранит события нот, а не звуковую волну. Загрузим одну ноту C4: включение в момент 0 и выключение через 96 делений при 96 делениях на четверть.

  ```lm3
  include: "../bindings/audio.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/media_tinysoundfont.lm2"
  include: "fixtures/more_systems_media.lm3"

  MoreSystemsMidiNoteDuration:
      return: int
      run:
          first :@audio.TinySoundFont\tml_message audio.TinySoundFont\tml_load_memory(@(more_systems_media.SystemsFixtures\midi[0]) length(more_systems_media.SystemsFixtures\midi))
          standard.assert(first != 0 && first\type = media_tinysoundfont.TML_NOTE_ON() && first\time = 0)
          standard.assert(first\data\bytes\first\key = 60 && first\data\bytes\second\velocity = 100)
          standard.assert(first\next != 0 && first\next\type = media_tinysoundfont.TML_NOTE_OFF() && first\next\time = 500)
          standard.assert(first\next\data\bytes\first\key = 60 && first\next\next = 0)
          int:
              channels := 0
              programs := 0
              notes := 0
          uint:
              start := 99
              duration := 0
          standard.assert(audio.TinySoundFont\tml_get_info(first @channels @programs @notes @start @duration) = 1)
          standard.assert(channels = 1 && notes = 1 && start = 0 && duration = 500)
          audio.TinySoundFont\tml_free(first)
          standard.puts("MIDI: note 60 lasts 500 ms")
          return: 0
  ```

  При стандартном темпе длительность равна 500 мс. Список содержит включение и выключение ноты 60; освобождается весь исходный список.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_midi_note_duration.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_midi_note_duration.lm3&lang=ru&ref=main#line-1)

- [`audio.tml_load_tsf_stream`](../../docs/core_catalog/bindings/audio.lm2#L629)

  **Форма вызова [`tml_load_tsf_stream`](../../docs/core_catalog/bindings/audio.lm2#L629):**

  ```lm2
  audio.TinySoundFont\tml_load_tsf_stream(input_stream)
  ```

  **Реализация в заголовке:** [tml.h:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-486) · [LMX adapter: audio.lm2:623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-623)

  Источник: [tml.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-158) · [LMX adapter: audio.lm2:623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-623)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_89daeabab65789da).

  <a id="reading-method-capi_89daeabab65789da"></a>

  [По теме: Как MIDI events и sound banks превращаются в музыку](../read.html?doc=html/reading/music-synthesis.ru.md&lang=ru)

<a id="example-capi_8f224458342e90f4"></a>
#### Пример на LMX · `tml_load_memory`

Для проигрывания музыки нужен список событий MIDI. Попробуем прочитать его через TinyMidiLoader из буфера с 14 нулевыми байтами.

```lm2
ReadMidiHeader:
    const: data :@
    return: @audio.TinySoundFont\TMLDEF_tml_message
    run:
        length :int 14
        return: audio.TinySoundFont\tml_load_memory(data length)
```

Без начальной метки `MThd` загрузчик возвращает пустой указатель. Событий для воспроизведения нет.

[`tml_load_memory`](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_8f224458342e90f4) · [Исходные данные](../../docs/core_catalog/bindings/media_TinySoundFont.help.lm2#L52) · [Проверка вызова](../../docs/core_catalog/bindings/media_TinySoundFont.help.lm2#L66)

**Практические примеры**

- [Прочитать длительность ноты из MIDI](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#scenario-more_systems_midi_note_duration)

<a id="family-audio-soundfont"></a>
### Инструменты SoundFont

| Аргументы | Назначение и использование |
| --- | --- |
| `f` | Загруженный SoundFont и состояние его голосов/каналов. |
| `channel`, `bank`, `preset_number`, `preset_index` | Канал синтезатора, банк и номер программы либо индекс preset в файле. |
| `key`, `vel`, `controller`, `control_value` | MIDI-нота, нормированная скорость нажатия `vel` (0–1), номер контроллера и его значение. |
| `buffer`, `samples` | Выходной PCM-буфер и число кадров; размер буфера учитывает моно/стереорежим. |
| `pan`, `pitch_range`, `pitch_wheel`, `tuning`, `volume` | Панорама (0–1), диапазон pitch bend в полутонах, значение pitch wheel, настройка строя и линейная громкость канала. |

- [`audio.tsf_active_voice_count`](../../docs/core_catalog/bindings/audio.lm2#L673)

  Возвращает количество активных голосов

  **Форма вызова [`tsf_active_voice_count`](../../docs/core_catalog/bindings/audio.lm2#L673):**

  ```lm2
  audio.TinySoundFont\tsf_active_voice_count(input_f)
  ```

  **Реализация в заголовке:** [tsf.h:1702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1702) · [LMX adapter: audio.lm2:667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-667)

  Источник: [tsf.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-186) · [LMX adapter: audio.lm2:667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-667) · [tsf.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-187) · [LMX adapter: audio.lm2:667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-667)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_f2e9ece13cafbdf3).

  <a id="reading-method-capi_f2e9ece13cafbdf3"></a>

  [По теме: Как MIDI events и sound banks превращаются в музыку](../read.html?doc=html/reading/music-synthesis.ru.md&lang=ru)

- [`audio.tsf_bank_get_presetname`](../../docs/core_catalog/bindings/audio.lm2#L178)

  Возвращает имя пресета по банку и номеру пресета.

  **Форма вызова [`tsf_bank_get_presetname`](../../docs/core_catalog/bindings/audio.lm2#L178):**

  ```lm2
  audio.TinySoundFont\tsf_bank_get_presetname(input_f input_bank input_preset_number)
  ```

  **Реализация в заголовке:** [tsf.h:1523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1523) · [LMX adapter: audio.lm2:169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-169)

  Источник: [tsf.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-113) · [LMX adapter: audio.lm2:169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-169) · [tsf.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-114) · [LMX adapter: audio.lm2:169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-169)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_85175a4c92ab2315).

  <a id="reading-method-capi_85175a4c92ab2315"></a>

  [По теме: Как MIDI events и sound banks превращаются в музыку](../read.html?doc=html/reading/music-synthesis.ru.md&lang=ru)

- [`audio.tsf_bank_note_off`](../../docs/core_catalog/bindings/audio.lm2#L499)

  **Форма вызова [`tsf_bank_note_off`](../../docs/core_catalog/bindings/audio.lm2#L499):**

  ```lm2
  audio.TinySoundFont\tsf_bank_note_off(input_f input_bank input_preset_number input_key)
  ```

  **Реализация в заголовке:** [tsf.h:1687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1687) · [LMX adapter: audio.lm2:490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-490)

  Источник: [tsf.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-181) · [LMX adapter: audio.lm2:490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-490)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_ffac70403c7a305e).

  <a id="reading-method-capi_ffac70403c7a305e"></a>

  [По теме: Как MIDI events и sound banks превращаются в музыку](../read.html?doc=html/reading/music-synthesis.ru.md&lang=ru)

- [`audio.tsf_bank_note_on`](../../docs/core_catalog/bindings/audio.lm2#L557)

  **Форма вызова [`tsf_bank_note_on`](../../docs/core_catalog/bindings/audio.lm2#L557):**

  ```lm2
  audio.TinySoundFont\tsf_bank_note_on(input_f input_bank input_preset_number input_key input_vel)
  ```

  **Реализация в заголовке:** [tsf.h:1660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1660) · [LMX adapter: audio.lm2:546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-546)

  Источник: [tsf.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-176) · [LMX adapter: audio.lm2:546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-546)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_ca5d802ff3da1cf9).

  <a id="reading-method-capi_ca5d802ff3da1cf9"></a>

  [По теме: Как MIDI events и sound banks превращаются в музыку](../read.html?doc=html/reading/music-synthesis.ru.md&lang=ru)

- [`audio.tsf_channel_get_pan`](../../docs/core_catalog/bindings/audio.lm2#L241)

  **Форма вызова [`tsf_channel_get_pan`](../../docs/core_catalog/bindings/audio.lm2#L241):**

  ```lm2
  audio.TinySoundFont\tsf_channel_get_pan(input_f input_channel)
  ```

  **Реализация в заголовке:** [tsf.h:2050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-2050) · [LMX adapter: audio.lm2:234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-234)

  Источник: [tsf.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-241) · [LMX adapter: audio.lm2:234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-234)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_b8797dd94873af92).

  <a id="reading-method-capi_b8797dd94873af92"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.tsf_channel_get_pitchrange`](../../docs/core_catalog/bindings/audio.lm2#L247)

  **Форма вызова [`tsf_channel_get_pitchrange`](../../docs/core_catalog/bindings/audio.lm2#L247):**

  ```lm2
  audio.TinySoundFont\tsf_channel_get_pitchrange(input_f input_channel)
  ```

  **Реализация в заголовке:** [tsf.h:2065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-2065) · [LMX adapter: audio.lm2:234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-234)

  Источник: [tsf.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-244) · [LMX adapter: audio.lm2:234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-234)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_0b936e162d73bae2).

  <a id="reading-method-capi_0b936e162d73bae2"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.tsf_channel_get_pitchwheel`](../../docs/core_catalog/bindings/audio.lm2#L270)

  **Форма вызова [`tsf_channel_get_pitchwheel`](../../docs/core_catalog/bindings/audio.lm2#L270):**

  ```lm2
  audio.TinySoundFont\tsf_channel_get_pitchwheel(input_f input_channel)
  ```

  **Реализация в заголовке:** [tsf.h:2060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-2060) · [LMX adapter: audio.lm2:263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-263)

  Источник: [tsf.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-243) · [LMX adapter: audio.lm2:263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-263)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_7177723fd49006ad).

  <a id="reading-method-capi_7177723fd49006ad"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.tsf_channel_get_preset_bank`](../../docs/core_catalog/bindings/audio.lm2#L276)

  **Форма вызова [`tsf_channel_get_preset_bank`](../../docs/core_catalog/bindings/audio.lm2#L276):**

  ```lm2
  audio.TinySoundFont\tsf_channel_get_preset_bank(input_f input_channel)
  ```

  **Реализация в заголовке:** [tsf.h:2040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-2040) · [LMX adapter: audio.lm2:263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-263)

  Источник: [tsf.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-239) · [LMX adapter: audio.lm2:263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-263)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_c05fcbbcaabccced).

  <a id="reading-method-capi_c05fcbbcaabccced"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.tsf_channel_get_preset_index`](../../docs/core_catalog/bindings/audio.lm2#L283)

  Получить текущие значения, установленные на каналах

  **Форма вызова [`tsf_channel_get_preset_index`](../../docs/core_catalog/bindings/audio.lm2#L283):**

  ```lm2
  audio.TinySoundFont\tsf_channel_get_preset_index(input_f input_channel)
  ```

  **Реализация в заголовке:** [tsf.h:2035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-2035) · [LMX adapter: audio.lm2:263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-263)

  Источник: [tsf.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-237) · [LMX adapter: audio.lm2:263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-263) · [tsf.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-238) · [LMX adapter: audio.lm2:263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-263)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_e497da609bd35e47).

  <a id="reading-method-capi_e497da609bd35e47"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.tsf_channel_get_preset_number`](../../docs/core_catalog/bindings/audio.lm2#L289)

  **Форма вызова [`tsf_channel_get_preset_number`](../../docs/core_catalog/bindings/audio.lm2#L289):**

  ```lm2
  audio.TinySoundFont\tsf_channel_get_preset_number(input_f input_channel)
  ```

  **Реализация в заголовке:** [tsf.h:2045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-2045) · [LMX adapter: audio.lm2:263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-263)

  Источник: [tsf.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-240) · [LMX adapter: audio.lm2:263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-263)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_054e2cf4591ee664).

  <a id="reading-method-capi_054e2cf4591ee664"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.tsf_channel_get_tuning`](../../docs/core_catalog/bindings/audio.lm2#L253)

  **Форма вызова [`tsf_channel_get_tuning`](../../docs/core_catalog/bindings/audio.lm2#L253):**

  ```lm2
  audio.TinySoundFont\tsf_channel_get_tuning(input_f input_channel)
  ```

  **Реализация в заголовке:** [tsf.h:2070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-2070) · [LMX adapter: audio.lm2:234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-234)

  Источник: [tsf.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-245) · [LMX adapter: audio.lm2:234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-234)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_a22cdae3eeaf4418).

  <a id="reading-method-capi_a22cdae3eeaf4418"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.tsf_channel_get_volume`](../../docs/core_catalog/bindings/audio.lm2#L259)

  **Форма вызова [`tsf_channel_get_volume`](../../docs/core_catalog/bindings/audio.lm2#L259):**

  ```lm2
  audio.TinySoundFont\tsf_channel_get_volume(input_f input_channel)
  ```

  **Реализация в заголовке:** [tsf.h:2055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-2055) · [LMX adapter: audio.lm2:234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-234)

  Источник: [tsf.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-242) · [LMX adapter: audio.lm2:234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-234)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_4be8b14810c9ad54).

  <a id="reading-method-capi_4be8b14810c9ad54"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.tsf_channel_midi_control`](../../docs/core_catalog/bindings/audio.lm2#L525)

  **Форма вызова [`tsf_channel_midi_control`](../../docs/core_catalog/bindings/audio.lm2#L525):**

  ```lm2
  audio.TinySoundFont\tsf_channel_midi_control(input_f input_channel input_controller input_control_value)
  ```

  **Реализация в заголовке:** [tsf.h:1985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1985) · [LMX adapter: audio.lm2:516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-516)

  Источник: [tsf.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-235) · [LMX adapter: audio.lm2:516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-516)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_c6546233be2c9254).

  <a id="reading-method-capi_c6546233be2c9254"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.tsf_channel_note_off`](../../docs/core_catalog/bindings/audio.lm2#L410)

  **Форма вызова [`tsf_channel_note_off`](../../docs/core_catalog/bindings/audio.lm2#L410):**

  ```lm2
  audio.TinySoundFont\tsf_channel_note_off(input_f input_channel input_key)
  ```

  **Реализация в заголовке:** [tsf.h:1943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1943) · [LMX adapter: audio.lm2:402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-402)

  Источник: [tsf.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-229) · [LMX adapter: audio.lm2:402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-402)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_194ec59560ebb39f).

  <a id="reading-method-capi_194ec59560ebb39f"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.tsf_channel_note_off_all`](../../docs/core_catalog/bindings/audio.lm2#L300)

  **Форма вызова [`tsf_channel_note_off_all`](../../docs/core_catalog/bindings/audio.lm2#L300):**

  ```lm2
  audio.TinySoundFont\tsf_channel_note_off_all(input_f input_channel)
  ```

  **Реализация в заголовке:** [tsf.h:1968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1968) · [LMX adapter: audio.lm2:293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-293)

  Источник: [tsf.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-230) · [LMX adapter: audio.lm2:293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-293)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_3c0f79d2ff75cf11).

  <a id="reading-method-capi_3c0f79d2ff75cf11"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.tsf_channel_note_on`](../../docs/core_catalog/bindings/audio.lm2#L468)

  Запуск или остановка воспроизведения нот на канале (необходимо установить предустановку канала) (tsf_channel_note_on возвращает 0 в случае неудачи выделения нового голоса, в противном случае 1)

  **Форма вызова [`tsf_channel_note_on`](../../docs/core_catalog/bindings/audio.lm2#L468):**

  ```lm2
  audio.TinySoundFont\tsf_channel_note_on(input_f input_channel input_key input_vel)
  ```

  **Реализация в заголовке:** [tsf.h:1931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1931) · [LMX adapter: audio.lm2:456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-456)

  Источник: [tsf.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-223) · [LMX adapter: audio.lm2:456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-456) · [tsf.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-228) · [LMX adapter: audio.lm2:456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-456)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_b32accd926dcfba4).

  <a id="reading-method-capi_b32accd926dcfba4"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.tsf_channel_set_bank`](../../docs/core_catalog/bindings/audio.lm2#L386)

  **Форма вызова [`tsf_channel_set_bank`](../../docs/core_catalog/bindings/audio.lm2#L386):**

  ```lm2
  audio.TinySoundFont\tsf_channel_set_bank(input_f input_channel input_bank)
  ```

  **Реализация в заголовке:** [tsf.h:1834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1834) · [LMX adapter: audio.lm2:378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-378)

  Источник: [tsf.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-214) · [LMX adapter: audio.lm2:378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-378)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_4e5ebb1de501f411).

  <a id="reading-method-capi_4e5ebb1de501f411"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.tsf_channel_set_bank_preset`](../../docs/core_catalog/bindings/audio.lm2#L512)

  **Форма вызова [`tsf_channel_set_bank_preset`](../../docs/core_catalog/bindings/audio.lm2#L512):**

  ```lm2
  audio.TinySoundFont\tsf_channel_set_bank_preset(input_f input_channel input_bank input_preset_number)
  ```

  **Реализация в заголовке:** [tsf.h:1842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1842) · [LMX adapter: audio.lm2:503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-503)

  Источник: [tsf.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-215) · [LMX adapter: audio.lm2:503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-503)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_a524fcfe5fcab86e).

  <a id="reading-method-capi_a524fcfe5fcab86e"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.tsf_channel_set_pan`](../../docs/core_catalog/bindings/audio.lm2#L334)

  **Форма вызова [`tsf_channel_set_pan`](../../docs/core_catalog/bindings/audio.lm2#L334):**

  ```lm2
  audio.TinySoundFont\tsf_channel_set_pan(input_f input_channel input_pan)
  ```

  **Реализация в заголовке:** [tsf.h:1854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1854) · [LMX adapter: audio.lm2:325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-325)

  Источник: [tsf.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-216) · [LMX adapter: audio.lm2:325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-325)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_04728fc46dade23e).

  <a id="reading-method-capi_04728fc46dade23e"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.tsf_channel_set_pitchrange`](../../docs/core_catalog/bindings/audio.lm2#L347)

  **Форма вызова [`tsf_channel_set_pitchrange`](../../docs/core_catalog/bindings/audio.lm2#L347):**

  ```lm2
  audio.TinySoundFont\tsf_channel_set_pitchrange(input_f input_channel input_pitch_range)
  ```

  **Реализация в заголовке:** [tsf.h:1895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1895) · [LMX adapter: audio.lm2:338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-338)

  Источник: [tsf.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-219) · [LMX adapter: audio.lm2:338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-338)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_85d6991570e2b95d).

  <a id="reading-method-capi_85d6991570e2b95d"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.tsf_channel_set_pitchwheel`](../../docs/core_catalog/bindings/audio.lm2#L422)

  **Форма вызова [`tsf_channel_set_pitchwheel`](../../docs/core_catalog/bindings/audio.lm2#L422):**

  ```lm2
  audio.TinySoundFont\tsf_channel_set_pitchwheel(input_f input_channel input_pitch_wheel)
  ```

  **Реализация в заголовке:** [tsf.h:1885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1885) · [LMX adapter: audio.lm2:414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-414)

  Источник: [tsf.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-218) · [LMX adapter: audio.lm2:414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-414)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_146b47c5e1f98ed6).

  <a id="reading-method-capi_146b47c5e1f98ed6"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.tsf_channel_set_presetindex`](../../docs/core_catalog/bindings/audio.lm2#L438)

  function канала более высокого уровня, настройка parameter канала preset_number: номер пресета (альтернативно preset_index) flag_mididrums: 0  для обычных каналов, в противном случае примените MIDI правила канала ударных. Bank: номер банка инструментов (альтернативно preset_index).

  **Форма вызова [`tsf_channel_set_presetindex`](../../docs/core_catalog/bindings/audio.lm2#L438):**

  ```lm2
  audio.TinySoundFont\tsf_channel_set_presetindex(input_f input_channel input_preset_index)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function канала более высокого уровня, настройка parameter канала preset_number: номер пресета (альтернативно preset_index) flag_mididrums: 0  для обычных каналов, в противном случае примените MIDI правила канала ударных. Bank: номер банка инструментов (альтернативно preset_index).

  Pan: значение стереопанорамирования от 0.0 (слева) до 1.0. (справа) (по умолчанию 0.5 в центре) объем: линейный масштабный коэффициент объема (по умолчанию 1.0 полный) pitch_wheel: положение колеса шага от 0 до 16383 (по умолчанию 8192) без изменения высоты тона) pitch_range: диапазон pitch wheel в полутонах (по умолчанию 2.0, всего +/- 2 полутона) tuning: настройка всех звучащих voices в полутонах (по умолчанию 0.0, стандартная настройка (A440)) flag_sustain: 0 завершает notes, удерживаемые sustain, и отключает удержание sustain; иначе включает его (tsf_set_preset_number и set_bank_preset возвращают 0, если preset не существует, иначе 1) (tsf_channel_set_... возвращают 0, если новому channel требовалось allocation и оно не удалось, иначе 1)

  </details>

  **Реализация в заголовке:** [tsf.h:1804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1804) · [LMX adapter: audio.lm2:426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-426)

  Источник: [tsf.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-198) · [LMX adapter: audio.lm2:426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-426) · [tsf.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-212) · [LMX adapter: audio.lm2:426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-426)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_3516db733864dbaa).

  <a id="reading-method-capi_3516db733864dbaa"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.tsf_channel_set_presetnumber`](../../docs/core_catalog/bindings/audio.lm2#L541)

  **Форма вызова [`tsf_channel_set_presetnumber`](../../docs/core_catalog/bindings/audio.lm2#L541):**

  ```lm2
  audio.TinySoundFont\tsf_channel_set_presetnumber(input_f input_channel input_preset_number input_CPP_DEFAULT0)
  ```

  **Реализация в заголовке:** [tsf.h:1812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1812) · [LMX adapter: audio.lm2:530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-530)

  Источник: [tsf.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-213) · [LMX adapter: audio.lm2:530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-530)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_d6e4eae2c1006f2f).

  <a id="reading-method-capi_d6e4eae2c1006f2f"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.tsf_channel_set_sustain`](../../docs/core_catalog/bindings/audio.lm2#L398)

  **Форма вызова [`tsf_channel_set_sustain`](../../docs/core_catalog/bindings/audio.lm2#L398):**

  ```lm2
  audio.TinySoundFont\tsf_channel_set_sustain(input_f input_channel input_flag_sustain)
  ```

  **Реализация в заголовке:** [tsf.h:1915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1915) · [LMX adapter: audio.lm2:390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-390)

  Источник: [tsf.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-221) · [LMX adapter: audio.lm2:390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-390)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_1bde72d49baceb0f).

  <a id="reading-method-capi_1bde72d49baceb0f"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.tsf_channel_set_tuning`](../../docs/core_catalog/bindings/audio.lm2#L360)

  **Форма вызова [`tsf_channel_set_tuning`](../../docs/core_catalog/bindings/audio.lm2#L360):**

  ```lm2
  audio.TinySoundFont\tsf_channel_set_tuning(input_f input_channel input_tuning)
  ```

  **Реализация в заголовке:** [tsf.h:1905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1905) · [LMX adapter: audio.lm2:351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-351)

  Источник: [tsf.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-220) · [LMX adapter: audio.lm2:351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-351)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_881b6b9fbdd9bf25).

  <a id="reading-method-capi_881b6b9fbdd9bf25"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.tsf_channel_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L373)

  **Форма вызова [`tsf_channel_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L373):**

  ```lm2
  audio.TinySoundFont\tsf_channel_set_volume(input_f input_channel input_volume)
  ```

  **Реализация в заголовке:** [tsf.h:1871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1871) · [LMX adapter: audio.lm2:364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-364)

  Источник: [tsf.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-217) · [LMX adapter: audio.lm2:364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-364)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_e0247e4e8de2c29a).

  <a id="reading-method-capi_e0247e4e8de2c29a"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.tsf_channel_sounds_off_all`](../../docs/core_catalog/bindings/audio.lm2#L306)

  **Форма вызова [`tsf_channel_sounds_off_all`](../../docs/core_catalog/bindings/audio.lm2#L306):**

  ```lm2
  audio.TinySoundFont\tsf_channel_sounds_off_all(input_f input_channel)
  ```

  **Реализация в заголовке:** [tsf.h:1977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1977) · [LMX adapter: audio.lm2:293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-293)

  Источник: [tsf.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-231) · [LMX adapter: audio.lm2:293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-293)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_de912829bc4d2845).

  <a id="reading-method-capi_de912829bc4d2845"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.tsf_close`](../../docs/core_catalog/bindings/audio.lm2#L683)

  Освободите memory, связанную с этим instance tsf.

  **Форма вызова [`tsf_close`](../../docs/core_catalog/bindings/audio.lm2#L683):**

  ```lm2
  audio.TinySoundFont\tsf_close(input_f)
  ```

  **Реализация в заголовке:** [tsf.h:1478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1478) · [LMX adapter: audio.lm2:677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-677)

  Источник: [tsf.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-98) · [LMX adapter: audio.lm2:677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-677) · [tsf.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-99) · [LMX adapter: audio.lm2:677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-677)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_25392c31f14654c5).

  <a id="reading-method-capi_25392c31f14654c5"></a>

  [По теме: Как MIDI events и sound banks превращаются в музыку](../read.html?doc=html/reading/music-synthesis.ru.md&lang=ru)

- [`audio.tsf_copy`](../../docs/core_catalog/bindings/audio.lm2#L707)

  Скопируйте instance tsf из существующего, также используйте tsf_close, чтобы закрыть его. Все скопированные instance tsf и их исходный instance связаны между собой и используют общий звуковой шрифт. Это позволяет загрузить звуковой шрифт только один раз, но использовать его для нескольких независимых воспроизведений. (Эта function не является thread-safe без блокировки.)

  **Форма вызова [`tsf_copy`](../../docs/core_catalog/bindings/audio.lm2#L707):**

  ```lm2
  audio.TinySoundFont\tsf_copy(input_f)
  ```

  **Реализация в заголовке:** [tsf.h:1458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1458) · [LMX adapter: audio.lm2:699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-699)

  Источник: [tsf.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-92) · [LMX adapter: audio.lm2:699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-699) · [tsf.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-96) · [LMX adapter: audio.lm2:699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-699)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_df9a966c4510b295).

  <a id="reading-method-capi_df9a966c4510b295"></a>

  [По теме: Как MIDI events и sound banks превращаются в музыку](../read.html?doc=html/reading/music-synthesis.ru.md&lang=ru)

- [`audio.tsf_get_presetcount`](../../docs/core_catalog/bindings/audio.lm2#L607)

  Возвращает количество пресетов в загруженном SoundFont.

  **Форма вызова [`tsf_get_presetcount`](../../docs/core_catalog/bindings/audio.lm2#L607):**

  ```lm2
  audio.TinySoundFont\tsf_get_presetcount(input_f)
  ```

  <a id="worked-capi_1c8aa7870cef8a56"></a>
  **Пример на LMX · `tsf_get_presetcount`**

  Соберём входные данные для `tsf_get_presetcount` в одном описании метода.

  ```lm2
  ReadTsfGetPresetcount:
      const: f :@audio.TinySoundFont\tsf
      return: audio.TinySoundFont\TSFDEF_int
      run:
          return: audio.TinySoundFont\tsf_get_presetcount(f)
  ```

  При вызове `run` получим значение типа `TSFDEF_int`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [tsf.h:1513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1513) · [LMX adapter: audio.lm2:601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-601)

  Источник: [tsf.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-107) · [LMX adapter: audio.lm2:601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-601) · [tsf.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-108) · [LMX adapter: audio.lm2:601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-601)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_1c8aa7870cef8a56).

  <a id="reading-method-capi_1c8aa7870cef8a56"></a>

  [По теме: Как MIDI events и sound banks превращаются в музыку](../read.html?doc=html/reading/music-synthesis.ru.md&lang=ru)

- [`audio.tsf_get_presetindex`](../../docs/core_catalog/bindings/audio.lm2#L165)

  Возвращает index пресета из банка и номера пресета или -1, если он не существует в загруженном SoundFont.

  **Форма вызова [`tsf_get_presetindex`](../../docs/core_catalog/bindings/audio.lm2#L165):**

  ```lm2
  audio.TinySoundFont\tsf_get_presetindex(input_f input_bank input_preset_number)
  ```

  **Реализация в заголовке:** [tsf.h:1503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1503) · [LMX adapter: audio.lm2:156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-156)

  Источник: [tsf.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-104) · [LMX adapter: audio.lm2:156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-156) · [tsf.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-105) · [LMX adapter: audio.lm2:156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-156)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_486b056f147d2cf9).

  <a id="reading-method-capi_486b056f147d2cf9"></a>

  [По теме: Как MIDI events и sound banks превращаются в музыку](../read.html?doc=html/reading/music-synthesis.ru.md&lang=ru)

- [`audio.tsf_get_presetname`](../../docs/core_catalog/bindings/audio.lm2#L151)

  Возвращает имя предустановленного index >= 0 и < tsf_get_presetcount().

  **Форма вызова [`tsf_get_presetname`](../../docs/core_catalog/bindings/audio.lm2#L151):**

  ```lm2
  audio.TinySoundFont\tsf_get_presetname(input_f input_preset_index)
  ```

  **Реализация в заголовке:** [tsf.h:1518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1518) · [LMX adapter: audio.lm2:143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-143)

  Источник: [tsf.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-110) · [LMX adapter: audio.lm2:143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-143) · [tsf.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-111) · [LMX adapter: audio.lm2:143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-143)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_8a4eb5f102dd917f).

  <a id="reading-method-capi_8a4eb5f102dd917f"></a>

  [По теме: Как MIDI events и sound banks превращаются в музыку](../read.html?doc=html/reading/music-synthesis.ru.md&lang=ru)

- [`audio.tsf_load`](../../docs/core_catalog/bindings/audio.lm2#L640)

  Общий method загрузки SoundFont с использованием приведенной выше structure stream.

  **Форма вызова [`tsf_load`](../../docs/core_catalog/bindings/audio.lm2#L640):**

  ```lm2
  audio.TinySoundFont\tsf_load(input_stream)
  ```

  **Реализация в заголовке:** [tsf.h:1361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1361) · [LMX adapter: audio.lm2:633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-633)

  Источник: [tsf.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-89) · [LMX adapter: audio.lm2:633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-633) · [tsf.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-90) · [LMX adapter: audio.lm2:633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-633)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_2d1cec361388f64c).

  <a id="reading-method-capi_2d1cec361388f64c"></a>

  [По теме: Как MIDI events и sound banks превращаются в музыку](../read.html?doc=html/reading/music-synthesis.ru.md&lang=ru)

- [`audio.tsf_load_filename`](../../docs/core_catalog/bindings/audio.lm2#L113)

  Непосредственно загрузите SoundFont из пути к файлу .sf2.

  **Форма вызова [`tsf_load_filename`](../../docs/core_catalog/bindings/audio.lm2#L113):**

  ```lm2
  audio.TinySoundFont\tsf_load_filename(input_filename)
  ```

  **Реализация в заголовке:** [tsf.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-351) · [LMX adapter: audio.lm2:107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-107)

  Источник: [tsf.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-69) · [LMX adapter: audio.lm2:107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-107) · [tsf.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-70) · [LMX adapter: audio.lm2:107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-107)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_eff01f1da4cf7ae6).

  <a id="reading-method-capi_eff01f1da4cf7ae6"></a>

  [По теме: Как MIDI events и sound banks превращаются в музыку](../read.html?doc=html/reading/music-synthesis.ru.md&lang=ru)

- [`audio.tsf_load_memory`](../../docs/core_catalog/bindings/audio.lm2#L138)

  Загрузите SoundFont из блока memory

  **Форма вызова [`tsf_load_memory`](../../docs/core_catalog/bindings/audio.lm2#L138):**

  ```lm2
  audio.TinySoundFont\tsf_load_memory(input_buffer input_size)
  ```

  **Реализация в заголовке:** [tsf.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-375) · [LMX adapter: audio.lm2:130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-130)

  Источник: [tsf.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-73) · [LMX adapter: audio.lm2:130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-130) · [tsf.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-74) · [LMX adapter: audio.lm2:130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-130)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_bc1551804c844b00).

  <a id="reading-method-capi_bc1551804c844b00"></a>

  [По теме: Как MIDI events и sound banks превращаются в музыку](../read.html?doc=html/reading/music-synthesis.ru.md&lang=ru)

- [`audio.tsf_note_off`](../../docs/core_catalog/bindings/audio.lm2#L451)

  Остановить воспроизведение ноты (bank_note_off возвращает 0, если пресет не существует, в противном случае 1)

  **Форма вызова [`tsf_note_off`](../../docs/core_catalog/bindings/audio.lm2#L451):**

  ```lm2
  audio.TinySoundFont\tsf_note_off(input_f input_preset_index input_key)
  ```

  **Реализация в заголовке:** [tsf.h:1667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1667) · [LMX adapter: audio.lm2:442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-442)

  Источник: [tsf.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-178) · [LMX adapter: audio.lm2:442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-442) · [tsf.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-180) · [LMX adapter: audio.lm2:442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-442)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_e7488aa46dd5910f).

  <a id="reading-method-capi_e7488aa46dd5910f"></a>

  [По теме: Как MIDI events и sound banks превращаются в музыку](../read.html?doc=html/reading/music-synthesis.ru.md&lang=ru)

- [`audio.tsf_note_off_all`](../../docs/core_catalog/bindings/audio.lm2#L689)

  Остановить воспроизведение всех нот (завершить сустейном и отпустить)

  **Форма вызова [`tsf_note_off_all`](../../docs/core_catalog/bindings/audio.lm2#L689):**

  ```lm2
  audio.TinySoundFont\tsf_note_off_all(input_f)
  ```

  **Реализация в заголовке:** [tsf.h:1695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1695) · [LMX adapter: audio.lm2:677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-677)

  Источник: [tsf.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-183) · [LMX adapter: audio.lm2:677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-677) · [tsf.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-184) · [LMX adapter: audio.lm2:677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-677)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_7b29f6374cd9f265).

  <a id="reading-method-capi_7b29f6374cd9f265"></a>

  [По теме: Как MIDI events и sound banks превращаются в музыку](../read.html?doc=html/reading/music-synthesis.ru.md&lang=ru)

- [`audio.tsf_note_on`](../../docs/core_catalog/bindings/audio.lm2#L485)

  Начало воспроизведения банка нот: номер банка инструментов (альтернативный номер предустановки preset_index) preset_number:  (альтернатива preset_index) (tsf_note_on  возвращает 0, если не удалось выделить новый голос, в противном случае 1) (tsf_bank_note_on  возвращает 0, если пресет не существует или выделение не удалось, в противном случае 1)

  **Форма вызова [`tsf_note_on`](../../docs/core_catalog/bindings/audio.lm2#L485):**

  ```lm2
  audio.TinySoundFont\tsf_note_on(input_f input_preset_index input_key input_vel)
  ```

  **Реализация в заголовке:** [tsf.h:1553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1553) · [LMX adapter: audio.lm2:472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-472)

  Источник: [tsf.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-167) · [LMX adapter: audio.lm2:472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-472) · [tsf.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-175) · [LMX adapter: audio.lm2:472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-472)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_ed4d04c2447d0540).

  <a id="reading-method-capi_ed4d04c2447d0540"></a>

  [По теме: Как MIDI events и sound banks превращаются в музыку](../read.html?doc=html/reading/music-synthesis.ru.md&lang=ru)

- [`audio.tsf_render_float`](../../docs/core_catalog/bindings/audio.lm2#L576)

  **Форма вызова [`tsf_render_float`](../../docs/core_catalog/bindings/audio.lm2#L576):**

  ```lm2
  audio.TinySoundFont\tsf_render_float(input_f input_buffer input_samples input_CPP_DEFAULT0)
  ```

  **Реализация в заголовке:** [tsf.h:1738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1738) · [LMX adapter: audio.lm2:562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-562)

  Источник: [tsf.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-196) · [LMX adapter: audio.lm2:562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-562)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_eb73428d6a125c45).

  <a id="reading-method-capi_eb73428d6a125c45"></a>

  [По теме: Как MIDI events и sound banks превращаются в музыку](../read.html?doc=html/reading/music-synthesis.ru.md&lang=ru)

- [`audio.tsf_render_short`](../../docs/core_catalog/bindings/audio.lm2#L596)

  Рендеринг выходных выборок в buffer. Вы можете визуализировать либо как signed значения bit 16 (tsf_render_short), либо как значения bit 32 float (tsf_render_float) flag_mixing: , если 0 сначала очищает buffer, в противном случае смешивайте с существующими данными).

  **Форма вызова [`tsf_render_short`](../../docs/core_catalog/bindings/audio.lm2#L596):**

  ```lm2
  audio.TinySoundFont\tsf_render_short(input_f input_buffer input_samples input_CPP_DEFAULT0)
  ```

  **Реализация в заголовке:** [tsf.h:1710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1710) · [LMX adapter: audio.lm2:581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-581)

  Источник: [tsf.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-189) · [LMX adapter: audio.lm2:581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-581) · [tsf.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-195) · [LMX adapter: audio.lm2:581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-581)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_35a64b7fc0b0dff8).

  <a id="reading-method-capi_35a64b7fc0b0dff8"></a>

  [По теме: Как MIDI events и sound banks превращаются в музыку](../read.html?doc=html/reading/music-synthesis.ru.md&lang=ru)

- [`audio.tsf_reset`](../../docs/core_catalog/bindings/audio.lm2#L695)

  Немедленно остановите воспроизведение всех нот и сбросьте все parameter канала.

  **Форма вызова [`tsf_reset`](../../docs/core_catalog/bindings/audio.lm2#L695):**

  ```lm2
  audio.TinySoundFont\tsf_reset(input_f)
  ```

  **Реализация в заголовке:** [tsf.h:1494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1494) · [LMX adapter: audio.lm2:677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-677)

  Источник: [tsf.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-101) · [LMX adapter: audio.lm2:677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-677) · [tsf.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-102) · [LMX adapter: audio.lm2:677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-677)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_67ce18d22980401c).

  <a id="reading-method-capi_67ce18d22980401c"></a>

  [По теме: Как MIDI events и sound banks превращаются в музыку](../read.html?doc=html/reading/music-synthesis.ru.md&lang=ru)

- [`audio.tsf_set_max_voices`](../../docs/core_catalog/bindings/audio.lm2#L320)

  Установите максимальное количество голосов для одновременного воспроизведения. В зависимости от звукового фонда одна нота может вызвать запуск множества новых голосов, поэтому не делайте это число слишком маленьким, иначе звуки могут не воспроизводиться. (tsf_set_max_voices возвращает 0, если выделение не удалось, в противном случае 1)

  **Форма вызова [`tsf_set_max_voices`](../../docs/core_catalog/bindings/audio.lm2#L320):**

  ```lm2
  audio.TinySoundFont\tsf_set_max_voices(input_f input_max_voices)
  ```

  **Реализация в заголовке:** [tsf.h:1540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1540) · [LMX adapter: audio.lm2:310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-310)

  Источник: [tsf.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-160) · [LMX adapter: audio.lm2:310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-310) · [tsf.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-165) · [LMX adapter: audio.lm2:310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-310)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_bcd2e06d1ba68838).

  <a id="reading-method-capi_bcd2e06d1ba68838"></a>

  [По теме: Как MIDI events и sound banks превращаются в музыку](../read.html?doc=html/reading/music-synthesis.ru.md&lang=ru)

- [`audio.tsf_set_output`](../../docs/core_catalog/bindings/audio.lm2#L216)

  Безопасность резьбы:

  **Форма вызова [`tsf_set_output`](../../docs/core_catalog/bindings/audio.lm2#L216):**

  ```lm2
  audio.TinySoundFont\tsf_set_output(input_f input_outputmode input_samplerate input_CPP_DEFAULT0)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  1. Рендеринг/голоса:

  Ваш аудиовыход, который вызывает function tsf_render*, скорее всего, будет работать в другом thread, чем тот, в котором вызываются function воспроизведения tsf_note*. В этом случае необходимо использовать какой-то элемент управления параллелизмом, например mutex, чтобы они не вызывались одновременно. Альтернативно, вы можете заранее выделить максимальное количество голосов, которые могут воспроизводиться одновременно, вызвав tsf_set_max_voices после загрузки.

  Таким образом, перераспределение memory не произойдет во время tsf_note_on, а TSF должен стать в основном thread-safe. Существует теоретическая вероятность того, что конечные ноты окажут негативное влияние на голос, воспроизводимый в данный момент, но это трудно сказать. Также имейте в виду, что это не тестировалось.

  2. Каналы:

  Вызовы function tsf_channel_set_... могут выделять новые каналы, если ранее не использовался канал с таким номером. Обязательно создайте все каналы вначале, если вы вызываете tsf_render* из другого thread.

  Настройте parameter method рендеринга голоса global_gain_db: прирост громкости в децибелах (>0 означает выше, <0 означает ниже)

  </details>

  **Реализация в заголовке:** [tsf.h:1528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1528) · [LMX adapter: audio.lm2:203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-203)

  Источник: [tsf.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-127) · [LMX adapter: audio.lm2:203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-203) · [tsf.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-154) · [LMX adapter: audio.lm2:203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-203)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_7119b990a0e5d12c).

  <a id="reading-method-capi_7119b990a0e5d12c"></a>

  [По теме: Как MIDI events и sound banks превращаются в музыку](../read.html?doc=html/reading/music-synthesis.ru.md&lang=ru)

- [`audio.tsf_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L229)

  Установите глобальный выигрыш как коэффициент объема

  **Форма вызова [`tsf_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L229):**

  ```lm2
  audio.TinySoundFont\tsf_set_volume(input_f input_global_gain)
  ```

  **Реализация в заголовке:** [tsf.h:1535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1535) · [LMX adapter: audio.lm2:221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-221)

  Источник: [tsf.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-156) · [LMX adapter: audio.lm2:221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-221) · [tsf.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-158) · [LMX adapter: audio.lm2:221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-221)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_0427211921e9adb4).

  <a id="reading-method-capi_0427211921e9adb4"></a>

  [По теме: Как MIDI events и sound banks превращаются в музыку](../read.html?doc=html/reading/music-synthesis.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
