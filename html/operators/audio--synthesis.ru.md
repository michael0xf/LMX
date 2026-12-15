# Синтез и музыкальные инструменты

Синтез и музыкальные инструменты — библиотеки miniaudio и TinySoundFont.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio`.

Генераторы волн и шума создают PCM по параметрам сигнала. SoundFont-синтезатор дополнительно использует банк инструментов и события нот: выбор программы, начало ноты, изменение параметров и завершение ноты предшествуют получению блока звука.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| TinySoundFont | [Справка](../../docs/core_catalog/bindings/media_TinySoundFont.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L14) | TinySoundFont синтезирует звук SoundFont; сопутствующий TinyMidiLoader разбирает MIDI-сообщения из памяти или потоков. |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L39573) | Создание аудиоустройств и обработка PCM с явным владением. |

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

- [`audio\ma_noise_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40174)

  **Форма вызова [`ma_noise_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40174):**

  ```lm2
  audio\miniaudio\ma_noise_config_init(input_format input_channels input_type input_seed input_amplitude)
  ```

  **Реализация в заголовке:** [miniaudio.h:68939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68939) · [Адаптер LMX: audio.lm2:40161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40161)

  Источник: [miniaudio.h:10273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10273) · [Адаптер LMX: audio.lm2:40161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40161) · [miniaudio.h:68939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68939) · [Адаптер LMX: audio.lm2:40161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40161)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_39f3a812761e4cfe).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_noise_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L43078)

  **Форма вызова [`ma_noise_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L43078):**

  ```lm2
  audio\miniaudio\ma_noise_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  <a id="worked-capi_4d1b4a52fac46de4"></a>
  **Пример на LMX · `ma_noise_get_heap_size`**

  Подготовим генератор белого шума для одного канала. Узнаем, обойдётся ли он без дополнительной памяти.

  ```lm2
  WhiteNoise:
      const: white :@audio\miniaudio\ma_noise_config
      return: int
      run:
          bytes :size_t 0
          status :audio\miniaudio\ma_result audio\miniaudio\ma_noise_get_heap_size(white, @bytes)
          if: status != 0
              return: 0
          return: bytes <= 0
  ```

  Для белого шума размер равен нулю. Розовый шум хранит промежуточные суммы и требует отдельного расчёта.

  **Реализация в заголовке:** [miniaudio.h:69059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-69059) · [Адаптер LMX: audio.lm2:43069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43069)

  Источник: [miniaudio.h:10299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10299) · [Адаптер LMX: audio.lm2:43069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43069) · [miniaudio.h:10271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10271) · [Адаптер LMX: audio.lm2:43069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43069)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_4d1b4a52fac46de4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_noise_init`](../../docs/core_catalog/bindings/audio.lm2#L43064)

  **Форма вызова [`ma_noise_init`](../../docs/core_catalog/bindings/audio.lm2#L43064):**

  ```lm2
  audio\miniaudio\ma_noise_init(input_pConfig input_pAllocationCallbacks input_pNoise)
  ```

  **Реализация в заголовке:** [miniaudio.h:69135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-69135) · [Адаптер LMX: audio.lm2:43052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43052)

  Источник: [miniaudio.h:10301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10301) · [Адаптер LMX: audio.lm2:43052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43052) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [Адаптер LMX: audio.lm2:43052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43052)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_b63af06c97c87273).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_noise_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L43047)

  **Форма вызова [`ma_noise_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L43047):**

  ```lm2
  audio\miniaudio\ma_noise_init_preallocated(input_pConfig input_pHeap input_pNoise)
  ```

  **Реализация в заголовке:** [miniaudio.h:69080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-69080) · [Адаптер LMX: audio.lm2:43035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43035)

  Источник: [miniaudio.h:10300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10300) · [Адаптер LMX: audio.lm2:43035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43035) · [miniaudio.h:10271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10271) · [Адаптер LMX: audio.lm2:43035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43035)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_d75ae6c6e28e6147).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_noise_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46614)

  **Форма вызова [`ma_noise_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46614):**

  ```lm2
  audio\miniaudio\ma_noise_read_pcm_frames(input_pNoise input_pFramesOut input_frameCount input_pFramesRead)
  ```

  **Реализация в заголовке:** [miniaudio.h:69490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-69490) · [Адаптер LMX: audio.lm2:46600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46600)

  Источник: [miniaudio.h:10303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10303) · [Адаптер LMX: audio.lm2:46600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46600) · [miniaudio.h:69490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-69490) · [Адаптер LMX: audio.lm2:46600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46600)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_2043e1b98b3b57b2).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_noise_set_amplitude`](../../docs/core_catalog/bindings/audio.lm2#L46569)

  **Форма вызова [`ma_noise_set_amplitude`](../../docs/core_catalog/bindings/audio.lm2#L46569):**

  ```lm2
  audio\miniaudio\ma_noise_set_amplitude(input_pNoise input_amplitude)
  ```

  **Реализация в заголовке:** [miniaudio.h:69178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-69178) · [Адаптер LMX: audio.lm2:46561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46561)

  Источник: [miniaudio.h:10304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10304) · [Адаптер LMX: audio.lm2:46561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46561) · [miniaudio.h:69178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-69178) · [Адаптер LMX: audio.lm2:46561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46561)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5061d543b941e1bf).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_noise_set_seed`](../../docs/core_catalog/bindings/audio.lm2#L46582)

  **Форма вызова [`ma_noise_set_seed`](../../docs/core_catalog/bindings/audio.lm2#L46582):**

  ```lm2
  audio\miniaudio\ma_noise_set_seed(input_pNoise input_seed)
  ```

  **Реализация в заголовке:** [miniaudio.h:69188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-69188) · [Адаптер LMX: audio.lm2:46574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46574)

  Источник: [miniaudio.h:10305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10305) · [Адаптер LMX: audio.lm2:46574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46574) · [miniaudio.h:10297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10297) · [Адаптер LMX: audio.lm2:46574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46574)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f24c13d834a3ae71).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_noise_set_type`](../../docs/core_catalog/bindings/audio.lm2#L46595)

  **Форма вызова [`ma_noise_set_type`](../../docs/core_catalog/bindings/audio.lm2#L46595):**

  ```lm2
  audio\miniaudio\ma_noise_set_type(input_pNoise input_type)
  ```

  **Реализация в заголовке:** [miniaudio.h:69199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-69199) · [Адаптер LMX: audio.lm2:46587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46587)

  Источник: [miniaudio.h:10306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10306) · [Адаптер LMX: audio.lm2:46587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46587) · [miniaudio.h:10297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10297) · [Адаптер LMX: audio.lm2:46587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46587)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f914d289859ad340).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_noise_uninit`](../../docs/core_catalog/bindings/audio.lm2#L46627)

  **Форма вызова [`ma_noise_uninit`](../../docs/core_catalog/bindings/audio.lm2#L46627):**

  ```lm2
  audio\miniaudio\ma_noise_uninit(input_pNoise input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [miniaudio.h:69165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-69165) · [Адаптер LMX: audio.lm2:46619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46619)

  Источник: [miniaudio.h:10302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10302) · [Адаптер LMX: audio.lm2:46619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46619) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [Адаптер LMX: audio.lm2:46619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46619)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_bc5fc8bb98bba6dd).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pulsewave_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40306)

  **Форма вызова [`ma_pulsewave_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40306):**

  ```lm2
  audio\miniaudio\ma_pulsewave_config_init(input_format input_channels input_sampleRate input_dutyCycle input_amplitude input_frequency)
  ```

  **Реализация в заголовке:** [miniaudio.h:68802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68802) · [Адаптер LMX: audio.lm2:40294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40294)

  Источник: [miniaudio.h:10238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10238) · [Адаптер LMX: audio.lm2:40294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40294) · [miniaudio.h:68802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68802) · [Адаптер LMX: audio.lm2:40294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40294)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5e3dd68d78d68e24).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pulsewave_init`](../../docs/core_catalog/bindings/audio.lm2#L43271)

  **Форма вызова [`ma_pulsewave_init`](../../docs/core_catalog/bindings/audio.lm2#L43271):**

  ```lm2
  audio\miniaudio\ma_pulsewave_init(input_pConfig input_pWaveform)
  ```

  **Реализация в заголовке:** [miniaudio.h:68817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68817) · [Адаптер LMX: audio.lm2:43262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43262)

  Источник: [miniaudio.h:10246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10246) · [Адаптер LMX: audio.lm2:43262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43262) · [miniaudio.h:68817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68817) · [Адаптер LMX: audio.lm2:43262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43262)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_c88d38cc4dd9d0e9).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pulsewave_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47099)

  **Форма вызова [`ma_pulsewave_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47099):**

  ```lm2
  audio\miniaudio\ma_pulsewave_read_pcm_frames(input_pWaveform input_pFramesOut input_frameCount input_pFramesRead)
  ```

  **Реализация в заголовке:** [miniaudio.h:68852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68852) · [Адаптер LMX: audio.lm2:47085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47085)

  Источник: [miniaudio.h:10248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10248) · [Адаптер LMX: audio.lm2:47085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47085) · [miniaudio.h:68852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68852) · [Адаптер LMX: audio.lm2:47085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47085)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_d95b41a6c83e81c1).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pulsewave_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L47080)

  **Форма вызова [`ma_pulsewave_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L47080):**

  ```lm2
  audio\miniaudio\ma_pulsewave_seek_to_pcm_frame(input_pWaveform input_frameIndex)
  ```

  **Реализация в заголовке:** [miniaudio.h:68879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68879) · [Адаптер LMX: audio.lm2:47072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47072)

  Источник: [miniaudio.h:10249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10249) · [Адаптер LMX: audio.lm2:47072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47072) · [miniaudio.h:68879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68879) · [Адаптер LMX: audio.lm2:47072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47072)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f490689842db5ed9).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pulsewave_set_amplitude`](../../docs/core_catalog/bindings/audio.lm2#L47030)

  **Форма вызова [`ma_pulsewave_set_amplitude`](../../docs/core_catalog/bindings/audio.lm2#L47030):**

  ```lm2
  audio\miniaudio\ma_pulsewave_set_amplitude(input_pWaveform input_amplitude)
  ```

  **Реализация в заголовке:** [miniaudio.h:68890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68890) · [Адаптер LMX: audio.lm2:47022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47022)

  Источник: [miniaudio.h:10250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10250) · [Адаптер LMX: audio.lm2:47022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47022) · [miniaudio.h:68890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68890) · [Адаптер LMX: audio.lm2:47022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47022)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_bea1be8423bd48ba).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pulsewave_set_duty_cycle`](../../docs/core_catalog/bindings/audio.lm2#L47042)

  **Форма вызова [`ma_pulsewave_set_duty_cycle`](../../docs/core_catalog/bindings/audio.lm2#L47042):**

  ```lm2
  audio\miniaudio\ma_pulsewave_set_duty_cycle(input_pWaveform input_dutyCycle)
  ```

  **Реализация в заголовке:** [miniaudio.h:68926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68926) · [Адаптер LMX: audio.lm2:47034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47034)

  Источник: [miniaudio.h:10253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10253) · [Адаптер LMX: audio.lm2:47034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47034) · [miniaudio.h:68926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68926) · [Адаптер LMX: audio.lm2:47034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47034)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_fea31f121856cbb0).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pulsewave_set_frequency`](../../docs/core_catalog/bindings/audio.lm2#L47054)

  **Форма вызова [`ma_pulsewave_set_frequency`](../../docs/core_catalog/bindings/audio.lm2#L47054):**

  ```lm2
  audio\miniaudio\ma_pulsewave_set_frequency(input_pWaveform input_frequency)
  ```

  **Реализация в заголовке:** [miniaudio.h:68902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68902) · [Адаптер LMX: audio.lm2:47046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47046)

  Источник: [miniaudio.h:10251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10251) · [Адаптер LMX: audio.lm2:47046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47046) · [miniaudio.h:68902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68902) · [Адаптер LMX: audio.lm2:47046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47046)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a96626e101492f65).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pulsewave_set_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L47067)

  **Форма вызова [`ma_pulsewave_set_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L47067):**

  ```lm2
  audio\miniaudio\ma_pulsewave_set_sample_rate(input_pWaveform input_sampleRate)
  ```

  **Реализация в заголовке:** [miniaudio.h:68914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68914) · [Адаптер LMX: audio.lm2:47059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47059)

  Источник: [miniaudio.h:10252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10252) · [Адаптер LMX: audio.lm2:47059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47059) · [miniaudio.h:68914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68914) · [Адаптер LMX: audio.lm2:47059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47059)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8201a5286eb08bfe).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pulsewave_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51540)

  **Форма вызова [`ma_pulsewave_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51540):**

  ```lm2
  audio\miniaudio\ma_pulsewave_uninit(input_pWaveform)
  ```

  **Реализация в заголовке:** [miniaudio.h:68843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68843) · [Адаптер LMX: audio.lm2:51535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51535)

  Источник: [miniaudio.h:10247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10247) · [Адаптер LMX: audio.lm2:51535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51535) · [miniaudio.h:68843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68843) · [Адаптер LMX: audio.lm2:51535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51535)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_d2f944f150cf1b45).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_waveform_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40496)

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

  **Форма вызова [`ma_waveform_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40496):**

  ```lm2
  audio\miniaudio\ma_waveform_config_init(input_format input_channels input_sampleRate input_type input_amplitude input_frequency)
  ```

  **Реализация в заголовке:** [miniaudio.h:68368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68368) · [Адаптер LMX: audio.lm2:40483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40483)

  Источник: [miniaudio.h:10209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10209) · [Адаптер LMX: audio.lm2:40483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40483) · [simple_playback_sine.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fsimple_playback_sine.c&lang=ru#line-61)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_30a2834eef0f36b1).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_waveform_init`](../../docs/core_catalog/bindings/audio.lm2#L43686)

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

  **Форма вызова [`ma_waveform_init`](../../docs/core_catalog/bindings/audio.lm2#L43686):**

  ```lm2
  audio\miniaudio\ma_waveform_init(input_pConfig input_pWaveform)
  ```

  **Реализация в заголовке:** [miniaudio.h:68435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68435) · [Адаптер LMX: audio.lm2:43677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43677)

  Источник: [miniaudio.h:10219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10219) · [Адаптер LMX: audio.lm2:43677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43677) · [simple_playback_sine.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fsimple_playback_sine.c&lang=ru#line-62)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_bfdcb24fd0614b79).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_waveform_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49545)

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

  **Форма вызова [`ma_waveform_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49545):**

  ```lm2
  audio\miniaudio\ma_waveform_read_pcm_frames(input_pWaveform input_pFramesOut input_frameCount input_pFramesRead)
  ```

  **Реализация в заголовке:** [miniaudio.h:68741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68741) · [Адаптер LMX: audio.lm2:49531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49531)

  Источник: [miniaudio.h:10221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10221) · [Адаптер LMX: audio.lm2:49531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49531) · [simple_playback_sine.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fsimple_playback_sine.c&lang=ru#line-35)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_84ccfad02287a219).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_waveform_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L49513)

  **Форма вызова [`ma_waveform_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L49513):**

  ```lm2
  audio\miniaudio\ma_waveform_seek_to_pcm_frame(input_pWaveform input_frameIndex)
  ```

  **Реализация в заголовке:** [miniaudio.h:68791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68791) · [Адаптер LMX: audio.lm2:49505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49505)

  Источник: [miniaudio.h:10222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10222) · [Адаптер LMX: audio.lm2:49505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49505) · [miniaudio.h:68791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68791) · [Адаптер LMX: audio.lm2:49505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49505)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_72fdfbde4ca0887d).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_waveform_set_amplitude`](../../docs/core_catalog/bindings/audio.lm2#L49475)

  **Форма вызова [`ma_waveform_set_amplitude`](../../docs/core_catalog/bindings/audio.lm2#L49475):**

  ```lm2
  audio\miniaudio\ma_waveform_set_amplitude(input_pWaveform input_amplitude)
  ```

  **Реализация в заголовке:** [miniaudio.h:68470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68470) · [Адаптер LMX: audio.lm2:49467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49467)

  Источник: [miniaudio.h:10223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10223) · [Адаптер LMX: audio.lm2:49467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49467) · [miniaudio.h:68470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68470) · [Адаптер LMX: audio.lm2:49467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49467)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_ad84aa0fa174d073).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_waveform_set_frequency`](../../docs/core_catalog/bindings/audio.lm2#L49487)

  **Форма вызова [`ma_waveform_set_frequency`](../../docs/core_catalog/bindings/audio.lm2#L49487):**

  ```lm2
  audio\miniaudio\ma_waveform_set_frequency(input_pWaveform input_frequency)
  ```

  **Реализация в заголовке:** [miniaudio.h:68480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68480) · [Адаптер LMX: audio.lm2:49479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49479)

  Источник: [miniaudio.h:10224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10224) · [Адаптер LMX: audio.lm2:49479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49479) · [miniaudio.h:68480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68480) · [Адаптер LMX: audio.lm2:49479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49479)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_b21cdb4b57877e97).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_waveform_set_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L49500)

  **Форма вызова [`ma_waveform_set_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L49500):**

  ```lm2
  audio\miniaudio\ma_waveform_set_sample_rate(input_pWaveform input_sampleRate)
  ```

  **Реализация в заголовке:** [miniaudio.h:68502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68502) · [Адаптер LMX: audio.lm2:49492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49492)

  Источник: [miniaudio.h:10226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10226) · [Адаптер LMX: audio.lm2:49492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49492) · [miniaudio.h:10217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10217) · [Адаптер LMX: audio.lm2:49492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49492)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_9e94555a637e9a31).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_waveform_set_type`](../../docs/core_catalog/bindings/audio.lm2#L49526)

  **Форма вызова [`ma_waveform_set_type`](../../docs/core_catalog/bindings/audio.lm2#L49526):**

  ```lm2
  audio\miniaudio\ma_waveform_set_type(input_pWaveform input_type)
  ```

  **Реализация в заголовке:** [miniaudio.h:68492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68492) · [Адаптер LMX: audio.lm2:49518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49518)

  Источник: [miniaudio.h:10225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10225) · [Адаптер LMX: audio.lm2:49518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49518) · [miniaudio.h:10217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10217) · [Адаптер LMX: audio.lm2:49518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49518)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_6c351ae7be280c68).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_waveform_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51831)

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

  **Форма вызова [`ma_waveform_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51831):**

  ```lm2
  audio\miniaudio\ma_waveform_uninit(input_pWaveform)
  ```

  **Реализация в заголовке:** [miniaudio.h:68461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68461) · [Адаптер LMX: audio.lm2:51826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51826)

  Источник: [miniaudio.h:10220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10220) · [Адаптер LMX: audio.lm2:51826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51826) · [simple_playback_sine.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fsimple_playback_sine.c&lang=ru#line-78)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_de1dac66376a8279).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

<a id="family-audio-midi"></a>
### Сообщения MIDI

| Аргументы | Назначение и использование |
| --- | --- |
| `filename`, `buffer`, `size`, `stream` | MIDI-файл, буфер размером `size` байтов или поток чтения. |
| `first_message`, `f` | Начало списка разобранных сообщений MIDI. |
| `used_channels`, `used_programs`, `total_notes`, `time_first_note`, `time_length` | Выходная статистика: каналы, программы, ноты; времена — в миллисекундах. |
| `set_tempo_message` | Сообщение MIDI tempo; результат — микросекунды на четвертную ноту. |

- [`audio\tml_free`](../../docs/core_catalog/bindings/audio.lm2#L652)

  Освободите всю memory связанного списка сообщений (также можно вызвать free() вручную)

  **Форма вызова [`tml_free`](../../docs/core_catalog/bindings/audio.lm2#L652):**

  ```lm2
  audio\TinySoundFont\tml_free(input_f)
  ```

  **Реализация в заголовке:** [tml.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-522) · [Адаптер LMX: audio.lm2:646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-646)

  Источник: [tml.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-140) · [Адаптер LMX: audio.lm2:646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-646) · [tml.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-141) · [Адаптер LMX: audio.lm2:646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-646)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_5afbbd2e0744d75a).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tml_get_info`](../../docs/core_catalog/bindings/audio.lm2#L199)

  Получите информацию об этом загруженном файле MIDI, возвращает количество нот. NULL может быть передан для любого pointer выходного значения, если он не нужен. (т. е. 1, если используется канал 15, а не другой)

  **Форма вызова [`tml_get_info`](../../docs/core_catalog/bindings/audio.lm2#L199):**

  ```lm2
  audio\TinySoundFont\tml_get_info(input_first_message input_used_channels input_used_programs input_total_notes input_time_first_note input_time_length)
  ```

  **Реализация в заголовке:** [tml.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-491) · [Адаптер LMX: audio.lm2:184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-184)

  Источник: [tml.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-127) · [Адаптер LMX: audio.lm2:184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-184) · [tml.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-135) · [Адаптер LMX: audio.lm2:184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-184)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_4ad8a8d6d2152512).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tml_get_tempo_value`](../../docs/core_catalog/bindings/audio.lm2#L663)

  Считайте значение темпа (микросекунды на четвертную ноту) из сообщения type TML_SET_TEMPO.

  **Форма вызова [`tml_get_tempo_value`](../../docs/core_catalog/bindings/audio.lm2#L663):**

  ```lm2
  audio\TinySoundFont\tml_get_tempo_value(input_set_tempo_message)
  ```

  **Реализация в заголовке:** [tml.h:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-514) · [Адаптер LMX: audio.lm2:656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-656)

  Источник: [tml.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-137) · [Адаптер LMX: audio.lm2:656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-656) · [tml.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-138) · [Адаптер LMX: audio.lm2:656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-656)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_7a84557756d9192b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tml_load`](../../docs/core_catalog/bindings/audio.lm2#L619)

  Общий method загрузки Midi с использованием приведенной выше structure stream.

  **Форма вызова [`tml_load`](../../docs/core_catalog/bindings/audio.lm2#L619):**

  ```lm2
  audio\TinySoundFont\tml_load(input_stream)
  ```

  **Реализация в заголовке:** [tml.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-384) · [Адаптер LMX: audio.lm2:613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-613)

  Источник: [tml.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-153) · [Адаптер LMX: audio.lm2:613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-613) · [tml.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-154) · [Адаптер LMX: audio.lm2:613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-613)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_ddc63b9a40b06947).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tml_load_filename`](../../docs/core_catalog/bindings/audio.lm2#L104)

  Непосредственно загрузите файл MIDI по пути к файлу .mid.

  **Форма вызова [`tml_load_filename`](../../docs/core_catalog/bindings/audio.lm2#L104):**

  ```lm2
  audio\TinySoundFont\tml_load_filename(input_filename)
  ```

  <a id="worked-capi_c493c7a42dd2b68f"></a>
  **Пример на LMX · `tml_load_filename`**

  Сохраним адрес, возвращённый `tml_load_filename`, и проверим его перед обращением к данным.

  ```lm2
  address :@audio\TinySoundFont\TMLDEF_tml_message audio\TinySoundFont\tml_load_filename(filename)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация в заголовке:** [tml.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-210) · [Адаптер LMX: audio.lm2:98](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-98)

  Источник: [tml.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-120) · [Адаптер LMX: audio.lm2:98](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-98) · [tml.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-121) · [Адаптер LMX: audio.lm2:98](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-98)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_c493c7a42dd2b68f).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tml_load_memory`](../../docs/core_catalog/bindings/audio.lm2#L127)

  Загрузите файл MIDI из блока memory.

  **Форма вызова [`tml_load_memory`](../../docs/core_catalog/bindings/audio.lm2#L127):**

  ```lm2
  audio\TinySoundFont\tml_load_memory(input_buffer input_size)
  ```

  **Реализация в заголовке:** [tml.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-229) · [Адаптер LMX: audio.lm2:119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-119)

  Источник: [tml.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-124) · [Адаптер LMX: audio.lm2:119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-119) · [tml.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-125) · [Адаптер LMX: audio.lm2:119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-119)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_8f224458342e90f4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)

  <a id="scenario-more_systems_midi_note_duration"></a>
  **Прочитать длительность ноты из MIDI**

  MIDI хранит события нот, а не звуковую волну. Загрузим одну ноту C4: включение в момент 0 и выключение через 96 делений при 96 делениях на четверть.

  ```lm3
  include: "../bindings/audio.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/media_TinySoundFont.lm2"
  include: "fixtures/more_systems_media.lm3"

  MoreSystemsMidiNoteDuration:
      return: int
      run:
          first :@audio\TinySoundFont\tml_message audio\TinySoundFont\tml_load_memory(@(SystemsFixtures\midi[0]) length(SystemsFixtures\midi))
          Standard\assert(first != 0 && first\type = TinySoundFontNative\TML_NOTE_ON() && first\time = 0)
          Standard\assert(first\data\bytes\first\key = 60 && first\data\bytes\second\velocity = 100)
          Standard\assert(first\next != 0 && first\next\type = TinySoundFontNative\TML_NOTE_OFF() && first\next\time = 500)
          Standard\assert(first\next\data\bytes\first\key = 60 && first\next\next = 0)
          int:
              channels := 0
              programs := 0
              notes := 0
          uint:
              start := 99
              duration := 0
          Standard\assert(audio\TinySoundFont\tml_get_info(first @channels @programs @notes @start @duration) = 1)
          Standard\assert(channels = 1 && notes = 1 && start = 0 && duration = 500)
          audio\TinySoundFont\tml_free(first)
          Standard\puts("MIDI: note 60 lasts 500 ms")
          return: 0
  ```

  При стандартном темпе длительность равна 500 мс. Список содержит включение и выключение ноты 60; освобождается весь исходный список.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_midi_note_duration.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_midi_note_duration.lm3&lang=ru&ref=main#line-1)

- [`audio\tml_load_tsf_stream`](../../docs/core_catalog/bindings/audio.lm2#L630)

  **Форма вызова [`tml_load_tsf_stream`](../../docs/core_catalog/bindings/audio.lm2#L630):**

  ```lm2
  audio\TinySoundFont\tml_load_tsf_stream(input_stream)
  ```

  **Реализация в заголовке:** [tml.h:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-486) · [Адаптер LMX: audio.lm2:624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-624)

  Источник: [tml.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=ru#line-158) · [Адаптер LMX: audio.lm2:624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-624)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_89daeabab65789da).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)

<a id="example-capi_8f224458342e90f4"></a>
#### Пример на LMX · `tml_load_memory`

Для проигрывания музыки нужен список событий MIDI. Попробуем прочитать его через TinyMidiLoader из буфера с 14 нулевыми байтами.

```lm2
ReadMidiHeader:
    const: data :@
    return: @audio\TinySoundFont\TMLDEF_tml_message
    run:
        length :int 14
        return: audio\TinySoundFont\tml_load_memory(data length)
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

- [`audio\tsf_active_voice_count`](../../docs/core_catalog/bindings/audio.lm2#L674)

  Возвращает количество активных голосов

  **Форма вызова [`tsf_active_voice_count`](../../docs/core_catalog/bindings/audio.lm2#L674):**

  ```lm2
  audio\TinySoundFont\tsf_active_voice_count(input_f)
  ```

  **Реализация в заголовке:** [tsf.h:1702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1702) · [Адаптер LMX: audio.lm2:668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-668)

  Источник: [tsf.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-186) · [Адаптер LMX: audio.lm2:668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-668) · [tsf.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-187) · [Адаптер LMX: audio.lm2:668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-668)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_f2e9ece13cafbdf3).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_bank_get_presetname`](../../docs/core_catalog/bindings/audio.lm2#L179)

  Возвращает имя пресета по банку и номеру пресета.

  **Форма вызова [`tsf_bank_get_presetname`](../../docs/core_catalog/bindings/audio.lm2#L179):**

  ```lm2
  audio\TinySoundFont\tsf_bank_get_presetname(input_f input_bank input_preset_number)
  ```

  **Реализация в заголовке:** [tsf.h:1523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1523) · [Адаптер LMX: audio.lm2:170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-170)

  Источник: [tsf.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-113) · [Адаптер LMX: audio.lm2:170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-170) · [tsf.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-114) · [Адаптер LMX: audio.lm2:170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-170)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_85175a4c92ab2315).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_bank_note_off`](../../docs/core_catalog/bindings/audio.lm2#L500)

  **Форма вызова [`tsf_bank_note_off`](../../docs/core_catalog/bindings/audio.lm2#L500):**

  ```lm2
  audio\TinySoundFont\tsf_bank_note_off(input_f input_bank input_preset_number input_key)
  ```

  **Реализация в заголовке:** [tsf.h:1687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1687) · [Адаптер LMX: audio.lm2:491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-491)

  Источник: [tsf.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-181) · [Адаптер LMX: audio.lm2:491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-491)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_ffac70403c7a305e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_bank_note_on`](../../docs/core_catalog/bindings/audio.lm2#L558)

  **Форма вызова [`tsf_bank_note_on`](../../docs/core_catalog/bindings/audio.lm2#L558):**

  ```lm2
  audio\TinySoundFont\tsf_bank_note_on(input_f input_bank input_preset_number input_key input_vel)
  ```

  **Реализация в заголовке:** [tsf.h:1660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1660) · [Адаптер LMX: audio.lm2:547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-547)

  Источник: [tsf.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-176) · [Адаптер LMX: audio.lm2:547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-547)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_ca5d802ff3da1cf9).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_get_pan`](../../docs/core_catalog/bindings/audio.lm2#L242)

  **Форма вызова [`tsf_channel_get_pan`](../../docs/core_catalog/bindings/audio.lm2#L242):**

  ```lm2
  audio\TinySoundFont\tsf_channel_get_pan(input_f input_channel)
  ```

  **Реализация в заголовке:** [tsf.h:2050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-2050) · [Адаптер LMX: audio.lm2:235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-235)

  Источник: [tsf.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-241) · [Адаптер LMX: audio.lm2:235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-235)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_b8797dd94873af92).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_get_pitchrange`](../../docs/core_catalog/bindings/audio.lm2#L248)

  **Форма вызова [`tsf_channel_get_pitchrange`](../../docs/core_catalog/bindings/audio.lm2#L248):**

  ```lm2
  audio\TinySoundFont\tsf_channel_get_pitchrange(input_f input_channel)
  ```

  **Реализация в заголовке:** [tsf.h:2065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-2065) · [Адаптер LMX: audio.lm2:235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-235)

  Источник: [tsf.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-244) · [Адаптер LMX: audio.lm2:235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-235)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_0b936e162d73bae2).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_get_pitchwheel`](../../docs/core_catalog/bindings/audio.lm2#L271)

  **Форма вызова [`tsf_channel_get_pitchwheel`](../../docs/core_catalog/bindings/audio.lm2#L271):**

  ```lm2
  audio\TinySoundFont\tsf_channel_get_pitchwheel(input_f input_channel)
  ```

  **Реализация в заголовке:** [tsf.h:2060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-2060) · [Адаптер LMX: audio.lm2:264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-264)

  Источник: [tsf.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-243) · [Адаптер LMX: audio.lm2:264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-264)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_7177723fd49006ad).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_get_preset_bank`](../../docs/core_catalog/bindings/audio.lm2#L277)

  **Форма вызова [`tsf_channel_get_preset_bank`](../../docs/core_catalog/bindings/audio.lm2#L277):**

  ```lm2
  audio\TinySoundFont\tsf_channel_get_preset_bank(input_f input_channel)
  ```

  **Реализация в заголовке:** [tsf.h:2040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-2040) · [Адаптер LMX: audio.lm2:264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-264)

  Источник: [tsf.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-239) · [Адаптер LMX: audio.lm2:264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-264)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_c05fcbbcaabccced).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_get_preset_index`](../../docs/core_catalog/bindings/audio.lm2#L284)

  Получить текущие значения, установленные на каналах

  **Форма вызова [`tsf_channel_get_preset_index`](../../docs/core_catalog/bindings/audio.lm2#L284):**

  ```lm2
  audio\TinySoundFont\tsf_channel_get_preset_index(input_f input_channel)
  ```

  **Реализация в заголовке:** [tsf.h:2035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-2035) · [Адаптер LMX: audio.lm2:264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-264)

  Источник: [tsf.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-237) · [Адаптер LMX: audio.lm2:264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-264) · [tsf.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-238) · [Адаптер LMX: audio.lm2:264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-264)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_e497da609bd35e47).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_get_preset_number`](../../docs/core_catalog/bindings/audio.lm2#L290)

  **Форма вызова [`tsf_channel_get_preset_number`](../../docs/core_catalog/bindings/audio.lm2#L290):**

  ```lm2
  audio\TinySoundFont\tsf_channel_get_preset_number(input_f input_channel)
  ```

  **Реализация в заголовке:** [tsf.h:2045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-2045) · [Адаптер LMX: audio.lm2:264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-264)

  Источник: [tsf.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-240) · [Адаптер LMX: audio.lm2:264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-264)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_054e2cf4591ee664).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_get_tuning`](../../docs/core_catalog/bindings/audio.lm2#L254)

  **Форма вызова [`tsf_channel_get_tuning`](../../docs/core_catalog/bindings/audio.lm2#L254):**

  ```lm2
  audio\TinySoundFont\tsf_channel_get_tuning(input_f input_channel)
  ```

  **Реализация в заголовке:** [tsf.h:2070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-2070) · [Адаптер LMX: audio.lm2:235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-235)

  Источник: [tsf.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-245) · [Адаптер LMX: audio.lm2:235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-235)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_a22cdae3eeaf4418).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_get_volume`](../../docs/core_catalog/bindings/audio.lm2#L260)

  **Форма вызова [`tsf_channel_get_volume`](../../docs/core_catalog/bindings/audio.lm2#L260):**

  ```lm2
  audio\TinySoundFont\tsf_channel_get_volume(input_f input_channel)
  ```

  **Реализация в заголовке:** [tsf.h:2055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-2055) · [Адаптер LMX: audio.lm2:235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-235)

  Источник: [tsf.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-242) · [Адаптер LMX: audio.lm2:235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-235)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_4be8b14810c9ad54).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_midi_control`](../../docs/core_catalog/bindings/audio.lm2#L526)

  **Форма вызова [`tsf_channel_midi_control`](../../docs/core_catalog/bindings/audio.lm2#L526):**

  ```lm2
  audio\TinySoundFont\tsf_channel_midi_control(input_f input_channel input_controller input_control_value)
  ```

  **Реализация в заголовке:** [tsf.h:1985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1985) · [Адаптер LMX: audio.lm2:517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-517)

  Источник: [tsf.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-235) · [Адаптер LMX: audio.lm2:517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-517)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_c6546233be2c9254).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_note_off`](../../docs/core_catalog/bindings/audio.lm2#L411)

  **Форма вызова [`tsf_channel_note_off`](../../docs/core_catalog/bindings/audio.lm2#L411):**

  ```lm2
  audio\TinySoundFont\tsf_channel_note_off(input_f input_channel input_key)
  ```

  **Реализация в заголовке:** [tsf.h:1943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1943) · [Адаптер LMX: audio.lm2:403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-403)

  Источник: [tsf.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-229) · [Адаптер LMX: audio.lm2:403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-403)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_194ec59560ebb39f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_note_off_all`](../../docs/core_catalog/bindings/audio.lm2#L301)

  **Форма вызова [`tsf_channel_note_off_all`](../../docs/core_catalog/bindings/audio.lm2#L301):**

  ```lm2
  audio\TinySoundFont\tsf_channel_note_off_all(input_f input_channel)
  ```

  **Реализация в заголовке:** [tsf.h:1968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1968) · [Адаптер LMX: audio.lm2:294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-294)

  Источник: [tsf.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-230) · [Адаптер LMX: audio.lm2:294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-294)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_3c0f79d2ff75cf11).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_note_on`](../../docs/core_catalog/bindings/audio.lm2#L469)

  Запуск или остановка воспроизведения нот на канале (необходимо установить предустановку канала) (tsf_channel_note_on возвращает 0 в случае неудачи выделения нового голоса, в противном случае 1)

  **Форма вызова [`tsf_channel_note_on`](../../docs/core_catalog/bindings/audio.lm2#L469):**

  ```lm2
  audio\TinySoundFont\tsf_channel_note_on(input_f input_channel input_key input_vel)
  ```

  **Реализация в заголовке:** [tsf.h:1931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1931) · [Адаптер LMX: audio.lm2:457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-457)

  Источник: [tsf.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-223) · [Адаптер LMX: audio.lm2:457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-457) · [tsf.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-228) · [Адаптер LMX: audio.lm2:457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-457)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_b32accd926dcfba4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_set_bank`](../../docs/core_catalog/bindings/audio.lm2#L387)

  **Форма вызова [`tsf_channel_set_bank`](../../docs/core_catalog/bindings/audio.lm2#L387):**

  ```lm2
  audio\TinySoundFont\tsf_channel_set_bank(input_f input_channel input_bank)
  ```

  **Реализация в заголовке:** [tsf.h:1834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1834) · [Адаптер LMX: audio.lm2:379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-379)

  Источник: [tsf.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-214) · [Адаптер LMX: audio.lm2:379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-379)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_4e5ebb1de501f411).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_set_bank_preset`](../../docs/core_catalog/bindings/audio.lm2#L513)

  **Форма вызова [`tsf_channel_set_bank_preset`](../../docs/core_catalog/bindings/audio.lm2#L513):**

  ```lm2
  audio\TinySoundFont\tsf_channel_set_bank_preset(input_f input_channel input_bank input_preset_number)
  ```

  **Реализация в заголовке:** [tsf.h:1842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1842) · [Адаптер LMX: audio.lm2:504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-504)

  Источник: [tsf.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-215) · [Адаптер LMX: audio.lm2:504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-504)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_a524fcfe5fcab86e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_set_pan`](../../docs/core_catalog/bindings/audio.lm2#L335)

  **Форма вызова [`tsf_channel_set_pan`](../../docs/core_catalog/bindings/audio.lm2#L335):**

  ```lm2
  audio\TinySoundFont\tsf_channel_set_pan(input_f input_channel input_pan)
  ```

  **Реализация в заголовке:** [tsf.h:1854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1854) · [Адаптер LMX: audio.lm2:326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-326)

  Источник: [tsf.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-216) · [Адаптер LMX: audio.lm2:326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-326)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_04728fc46dade23e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_set_pitchrange`](../../docs/core_catalog/bindings/audio.lm2#L348)

  **Форма вызова [`tsf_channel_set_pitchrange`](../../docs/core_catalog/bindings/audio.lm2#L348):**

  ```lm2
  audio\TinySoundFont\tsf_channel_set_pitchrange(input_f input_channel input_pitch_range)
  ```

  **Реализация в заголовке:** [tsf.h:1895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1895) · [Адаптер LMX: audio.lm2:339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-339)

  Источник: [tsf.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-219) · [Адаптер LMX: audio.lm2:339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-339)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_85d6991570e2b95d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_set_pitchwheel`](../../docs/core_catalog/bindings/audio.lm2#L423)

  **Форма вызова [`tsf_channel_set_pitchwheel`](../../docs/core_catalog/bindings/audio.lm2#L423):**

  ```lm2
  audio\TinySoundFont\tsf_channel_set_pitchwheel(input_f input_channel input_pitch_wheel)
  ```

  **Реализация в заголовке:** [tsf.h:1885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1885) · [Адаптер LMX: audio.lm2:415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-415)

  Источник: [tsf.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-218) · [Адаптер LMX: audio.lm2:415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-415)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_146b47c5e1f98ed6).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_set_presetindex`](../../docs/core_catalog/bindings/audio.lm2#L439)

  function канала более высокого уровня, настройка parameter канала preset_number: номер пресета (альтернативно preset_index) flag_mididrums: 0  для обычных каналов, в противном случае примените MIDI правила канала ударных. Bank: номер банка инструментов (альтернативно preset_index).

  **Форма вызова [`tsf_channel_set_presetindex`](../../docs/core_catalog/bindings/audio.lm2#L439):**

  ```lm2
  audio\TinySoundFont\tsf_channel_set_presetindex(input_f input_channel input_preset_index)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function канала более высокого уровня, настройка parameter канала preset_number: номер пресета (альтернативно preset_index) flag_mididrums: 0  для обычных каналов, в противном случае примените MIDI правила канала ударных. Bank: номер банка инструментов (альтернативно preset_index).

  Pan: значение стереопанорамирования от 0.0 (слева) до 1.0. (справа) (по умолчанию 0.5 в центре) объем: линейный масштабный коэффициент объема (по умолчанию 1.0 полный) pitch_wheel: положение колеса шага от 0 до 16383 (по умолчанию 8192) без изменения высоты тона) pitch_range: диапазон pitch wheel в полутонах (по умолчанию 2.0, всего +/- 2 полутона) tuning: настройка всех звучащих voices в полутонах (по умолчанию 0.0, стандартная настройка (A440)) flag_sustain: 0 завершает notes, удерживаемые sustain, и отключает удержание sustain; иначе включает его (tsf_set_preset_number и set_bank_preset возвращают 0, если preset не существует, иначе 1) (tsf_channel_set_... возвращают 0, если новому channel требовалось allocation и оно не удалось, иначе 1)

  </details>

  **Реализация в заголовке:** [tsf.h:1804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1804) · [Адаптер LMX: audio.lm2:427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-427)

  Источник: [tsf.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-198) · [Адаптер LMX: audio.lm2:427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-427) · [tsf.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-212) · [Адаптер LMX: audio.lm2:427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-427)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_3516db733864dbaa).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_set_presetnumber`](../../docs/core_catalog/bindings/audio.lm2#L542)

  **Форма вызова [`tsf_channel_set_presetnumber`](../../docs/core_catalog/bindings/audio.lm2#L542):**

  ```lm2
  audio\TinySoundFont\tsf_channel_set_presetnumber(input_f input_channel input_preset_number input_CPP_DEFAULT0)
  ```

  **Реализация в заголовке:** [tsf.h:1812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1812) · [Адаптер LMX: audio.lm2:531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-531)

  Источник: [tsf.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-213) · [Адаптер LMX: audio.lm2:531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-531)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_d6e4eae2c1006f2f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_set_sustain`](../../docs/core_catalog/bindings/audio.lm2#L399)

  **Форма вызова [`tsf_channel_set_sustain`](../../docs/core_catalog/bindings/audio.lm2#L399):**

  ```lm2
  audio\TinySoundFont\tsf_channel_set_sustain(input_f input_channel input_flag_sustain)
  ```

  **Реализация в заголовке:** [tsf.h:1915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1915) · [Адаптер LMX: audio.lm2:391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-391)

  Источник: [tsf.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-221) · [Адаптер LMX: audio.lm2:391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-391)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_1bde72d49baceb0f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_set_tuning`](../../docs/core_catalog/bindings/audio.lm2#L361)

  **Форма вызова [`tsf_channel_set_tuning`](../../docs/core_catalog/bindings/audio.lm2#L361):**

  ```lm2
  audio\TinySoundFont\tsf_channel_set_tuning(input_f input_channel input_tuning)
  ```

  **Реализация в заголовке:** [tsf.h:1905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1905) · [Адаптер LMX: audio.lm2:352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-352)

  Источник: [tsf.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-220) · [Адаптер LMX: audio.lm2:352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-352)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_881b6b9fbdd9bf25).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L374)

  **Форма вызова [`tsf_channel_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L374):**

  ```lm2
  audio\TinySoundFont\tsf_channel_set_volume(input_f input_channel input_volume)
  ```

  **Реализация в заголовке:** [tsf.h:1871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1871) · [Адаптер LMX: audio.lm2:365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-365)

  Источник: [tsf.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-217) · [Адаптер LMX: audio.lm2:365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-365)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_e0247e4e8de2c29a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_channel_sounds_off_all`](../../docs/core_catalog/bindings/audio.lm2#L307)

  **Форма вызова [`tsf_channel_sounds_off_all`](../../docs/core_catalog/bindings/audio.lm2#L307):**

  ```lm2
  audio\TinySoundFont\tsf_channel_sounds_off_all(input_f input_channel)
  ```

  **Реализация в заголовке:** [tsf.h:1977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1977) · [Адаптер LMX: audio.lm2:294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-294)

  Источник: [tsf.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-231) · [Адаптер LMX: audio.lm2:294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-294)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_de912829bc4d2845).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_close`](../../docs/core_catalog/bindings/audio.lm2#L684)

  Освободите memory, связанную с этим instance tsf.

  **Форма вызова [`tsf_close`](../../docs/core_catalog/bindings/audio.lm2#L684):**

  ```lm2
  audio\TinySoundFont\tsf_close(input_f)
  ```

  **Реализация в заголовке:** [tsf.h:1478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1478) · [Адаптер LMX: audio.lm2:678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-678)

  Источник: [tsf.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-98) · [Адаптер LMX: audio.lm2:678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-678) · [tsf.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-99) · [Адаптер LMX: audio.lm2:678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-678)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_25392c31f14654c5).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_copy`](../../docs/core_catalog/bindings/audio.lm2#L708)

  Скопируйте instance tsf из существующего, также используйте tsf_close, чтобы закрыть его. Все скопированные instance tsf и их исходный instance связаны между собой и используют общий звуковой шрифт. Это позволяет загрузить звуковой шрифт только один раз, но использовать его для нескольких независимых воспроизведений. (Эта function не является thread-safe без блокировки.)

  **Форма вызова [`tsf_copy`](../../docs/core_catalog/bindings/audio.lm2#L708):**

  ```lm2
  audio\TinySoundFont\tsf_copy(input_f)
  ```

  **Реализация в заголовке:** [tsf.h:1458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1458) · [Адаптер LMX: audio.lm2:700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-700)

  Источник: [tsf.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-92) · [Адаптер LMX: audio.lm2:700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-700) · [tsf.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-96) · [Адаптер LMX: audio.lm2:700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-700)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_df9a966c4510b295).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_get_presetcount`](../../docs/core_catalog/bindings/audio.lm2#L608)

  Возвращает количество пресетов в загруженном SoundFont.

  **Форма вызова [`tsf_get_presetcount`](../../docs/core_catalog/bindings/audio.lm2#L608):**

  ```lm2
  audio\TinySoundFont\tsf_get_presetcount(input_f)
  ```

  <a id="worked-capi_1c8aa7870cef8a56"></a>
  **Пример на LMX · `tsf_get_presetcount`**

  Соберём входные данные для `tsf_get_presetcount` в одном описании метода.

  ```lm2
  ReadTsfGetPresetcount:
      const: f :@audio\TinySoundFont\tsf
      return: audio\TinySoundFont\TSFDEF_int
      run:
          return: audio\TinySoundFont\tsf_get_presetcount(f)
  ```

  При вызове `run` получим значение типа `TSFDEF_int`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [tsf.h:1513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1513) · [Адаптер LMX: audio.lm2:602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-602)

  Источник: [tsf.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-107) · [Адаптер LMX: audio.lm2:602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-602) · [tsf.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-108) · [Адаптер LMX: audio.lm2:602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-602)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_1c8aa7870cef8a56).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_get_presetindex`](../../docs/core_catalog/bindings/audio.lm2#L166)

  Возвращает index пресета из банка и номера пресета или -1, если он не существует в загруженном SoundFont.

  **Форма вызова [`tsf_get_presetindex`](../../docs/core_catalog/bindings/audio.lm2#L166):**

  ```lm2
  audio\TinySoundFont\tsf_get_presetindex(input_f input_bank input_preset_number)
  ```

  **Реализация в заголовке:** [tsf.h:1503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1503) · [Адаптер LMX: audio.lm2:157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-157)

  Источник: [tsf.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-104) · [Адаптер LMX: audio.lm2:157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-157) · [tsf.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-105) · [Адаптер LMX: audio.lm2:157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-157)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_486b056f147d2cf9).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_get_presetname`](../../docs/core_catalog/bindings/audio.lm2#L152)

  Возвращает имя предустановленного index >= 0 и < tsf_get_presetcount().

  **Форма вызова [`tsf_get_presetname`](../../docs/core_catalog/bindings/audio.lm2#L152):**

  ```lm2
  audio\TinySoundFont\tsf_get_presetname(input_f input_preset_index)
  ```

  **Реализация в заголовке:** [tsf.h:1518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1518) · [Адаптер LMX: audio.lm2:144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-144)

  Источник: [tsf.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-110) · [Адаптер LMX: audio.lm2:144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-144) · [tsf.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-111) · [Адаптер LMX: audio.lm2:144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-144)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_8a4eb5f102dd917f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_load`](../../docs/core_catalog/bindings/audio.lm2#L641)

  Общий method загрузки SoundFont с использованием приведенной выше structure stream.

  **Форма вызова [`tsf_load`](../../docs/core_catalog/bindings/audio.lm2#L641):**

  ```lm2
  audio\TinySoundFont\tsf_load(input_stream)
  ```

  **Реализация в заголовке:** [tsf.h:1361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1361) · [Адаптер LMX: audio.lm2:634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-634)

  Источник: [tsf.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-89) · [Адаптер LMX: audio.lm2:634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-634) · [tsf.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-90) · [Адаптер LMX: audio.lm2:634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-634)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_2d1cec361388f64c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_load_filename`](../../docs/core_catalog/bindings/audio.lm2#L114)

  Непосредственно загрузите SoundFont из пути к файлу .sf2.

  **Форма вызова [`tsf_load_filename`](../../docs/core_catalog/bindings/audio.lm2#L114):**

  ```lm2
  audio\TinySoundFont\tsf_load_filename(input_filename)
  ```

  **Реализация в заголовке:** [tsf.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-351) · [Адаптер LMX: audio.lm2:108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-108)

  Источник: [tsf.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-69) · [Адаптер LMX: audio.lm2:108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-108) · [tsf.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-70) · [Адаптер LMX: audio.lm2:108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-108)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_eff01f1da4cf7ae6).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_load_memory`](../../docs/core_catalog/bindings/audio.lm2#L139)

  Загрузите SoundFont из блока memory

  **Форма вызова [`tsf_load_memory`](../../docs/core_catalog/bindings/audio.lm2#L139):**

  ```lm2
  audio\TinySoundFont\tsf_load_memory(input_buffer input_size)
  ```

  **Реализация в заголовке:** [tsf.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-375) · [Адаптер LMX: audio.lm2:131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-131)

  Источник: [tsf.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-73) · [Адаптер LMX: audio.lm2:131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-131) · [tsf.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-74) · [Адаптер LMX: audio.lm2:131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-131)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_bc1551804c844b00).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_note_off`](../../docs/core_catalog/bindings/audio.lm2#L452)

  Остановить воспроизведение ноты (bank_note_off возвращает 0, если пресет не существует, в противном случае 1)

  **Форма вызова [`tsf_note_off`](../../docs/core_catalog/bindings/audio.lm2#L452):**

  ```lm2
  audio\TinySoundFont\tsf_note_off(input_f input_preset_index input_key)
  ```

  **Реализация в заголовке:** [tsf.h:1667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1667) · [Адаптер LMX: audio.lm2:443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-443)

  Источник: [tsf.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-178) · [Адаптер LMX: audio.lm2:443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-443) · [tsf.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-180) · [Адаптер LMX: audio.lm2:443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-443)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_e7488aa46dd5910f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_note_off_all`](../../docs/core_catalog/bindings/audio.lm2#L690)

  Остановить воспроизведение всех нот (завершить сустейном и отпустить)

  **Форма вызова [`tsf_note_off_all`](../../docs/core_catalog/bindings/audio.lm2#L690):**

  ```lm2
  audio\TinySoundFont\tsf_note_off_all(input_f)
  ```

  **Реализация в заголовке:** [tsf.h:1695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1695) · [Адаптер LMX: audio.lm2:678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-678)

  Источник: [tsf.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-183) · [Адаптер LMX: audio.lm2:678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-678) · [tsf.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-184) · [Адаптер LMX: audio.lm2:678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-678)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_7b29f6374cd9f265).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_note_on`](../../docs/core_catalog/bindings/audio.lm2#L486)

  Начало воспроизведения банка нот: номер банка инструментов (альтернативный номер предустановки preset_index) preset_number:  (альтернатива preset_index) (tsf_note_on  возвращает 0, если не удалось выделить новый голос, в противном случае 1) (tsf_bank_note_on  возвращает 0, если пресет не существует или выделение не удалось, в противном случае 1)

  **Форма вызова [`tsf_note_on`](../../docs/core_catalog/bindings/audio.lm2#L486):**

  ```lm2
  audio\TinySoundFont\tsf_note_on(input_f input_preset_index input_key input_vel)
  ```

  **Реализация в заголовке:** [tsf.h:1553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1553) · [Адаптер LMX: audio.lm2:473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-473)

  Источник: [tsf.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-167) · [Адаптер LMX: audio.lm2:473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-473) · [tsf.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-175) · [Адаптер LMX: audio.lm2:473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-473)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_ed4d04c2447d0540).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_render_float`](../../docs/core_catalog/bindings/audio.lm2#L577)

  **Форма вызова [`tsf_render_float`](../../docs/core_catalog/bindings/audio.lm2#L577):**

  ```lm2
  audio\TinySoundFont\tsf_render_float(input_f input_buffer input_samples input_CPP_DEFAULT0)
  ```

  **Реализация в заголовке:** [tsf.h:1738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1738) · [Адаптер LMX: audio.lm2:563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-563)

  Источник: [tsf.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-196) · [Адаптер LMX: audio.lm2:563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-563)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_eb73428d6a125c45).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_render_short`](../../docs/core_catalog/bindings/audio.lm2#L597)

  Рендеринг выходных выборок в buffer. Вы можете визуализировать либо как signed значения bit 16 (tsf_render_short), либо как значения bit 32 float (tsf_render_float) flag_mixing: , если 0 сначала очищает buffer, в противном случае смешивайте с существующими данными).

  **Форма вызова [`tsf_render_short`](../../docs/core_catalog/bindings/audio.lm2#L597):**

  ```lm2
  audio\TinySoundFont\tsf_render_short(input_f input_buffer input_samples input_CPP_DEFAULT0)
  ```

  **Реализация в заголовке:** [tsf.h:1710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1710) · [Адаптер LMX: audio.lm2:582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-582)

  Источник: [tsf.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-189) · [Адаптер LMX: audio.lm2:582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-582) · [tsf.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-195) · [Адаптер LMX: audio.lm2:582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-582)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_35a64b7fc0b0dff8).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_reset`](../../docs/core_catalog/bindings/audio.lm2#L696)

  Немедленно остановите воспроизведение всех нот и сбросьте все parameter канала.

  **Форма вызова [`tsf_reset`](../../docs/core_catalog/bindings/audio.lm2#L696):**

  ```lm2
  audio\TinySoundFont\tsf_reset(input_f)
  ```

  **Реализация в заголовке:** [tsf.h:1494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1494) · [Адаптер LMX: audio.lm2:678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-678)

  Источник: [tsf.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-101) · [Адаптер LMX: audio.lm2:678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-678) · [tsf.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-102) · [Адаптер LMX: audio.lm2:678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-678)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_67ce18d22980401c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_set_max_voices`](../../docs/core_catalog/bindings/audio.lm2#L321)

  Установите максимальное количество голосов для одновременного воспроизведения. В зависимости от звукового фонда одна нота может вызвать запуск множества новых голосов, поэтому не делайте это число слишком маленьким, иначе звуки могут не воспроизводиться. (tsf_set_max_voices возвращает 0, если выделение не удалось, в противном случае 1)

  **Форма вызова [`tsf_set_max_voices`](../../docs/core_catalog/bindings/audio.lm2#L321):**

  ```lm2
  audio\TinySoundFont\tsf_set_max_voices(input_f input_max_voices)
  ```

  **Реализация в заголовке:** [tsf.h:1540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1540) · [Адаптер LMX: audio.lm2:311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-311)

  Источник: [tsf.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-160) · [Адаптер LMX: audio.lm2:311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-311) · [tsf.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-165) · [Адаптер LMX: audio.lm2:311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-311)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_bcd2e06d1ba68838).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_set_output`](../../docs/core_catalog/bindings/audio.lm2#L217)

  Безопасность резьбы:

  **Форма вызова [`tsf_set_output`](../../docs/core_catalog/bindings/audio.lm2#L217):**

  ```lm2
  audio\TinySoundFont\tsf_set_output(input_f input_outputmode input_samplerate input_CPP_DEFAULT0)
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

  **Реализация в заголовке:** [tsf.h:1528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1528) · [Адаптер LMX: audio.lm2:204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-204)

  Источник: [tsf.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-127) · [Адаптер LMX: audio.lm2:204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-204) · [tsf.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-154) · [Адаптер LMX: audio.lm2:204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-204)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_7119b990a0e5d12c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)

- [`audio\tsf_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L230)

  Установите глобальный выигрыш как коэффициент объема

  **Форма вызова [`tsf_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L230):**

  ```lm2
  audio\TinySoundFont\tsf_set_volume(input_f input_global_gain)
  ```

  **Реализация в заголовке:** [tsf.h:1535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-1535) · [Адаптер LMX: audio.lm2:222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-222)

  Источник: [tsf.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-156) · [Адаптер LMX: audio.lm2:222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-222) · [tsf.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=ru#line-158) · [Адаптер LMX: audio.lm2:222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-222)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.ru.md#method-capi_0427211921e9adb4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont) · [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI) · [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
