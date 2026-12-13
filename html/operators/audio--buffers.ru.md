# Буферы и источники данных

Буферы и источники данных — библиотеки cute_sound и miniaudio.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio`.

Источник данных предоставляет PCM через общий интерфейс чтения и позиционирования. Обычный буфер хранит готовые кадры, кольцевой буфер связывает производителя и потребителя, а менеджер ресурсов управляет загруженными и потоковыми источниками.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cute_sound | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L905) | Загрузка звуковых источников, воспроизведение и микширование через объекты движка. |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L40270) | Создание аудиоустройств и обработка PCM с явным владением. |

<a id="purpose-buffers"></a>
## Буферы и источники данных


<a id="family-audio-buffer"></a>
### Буферы PCM

| Аргументы | Назначение и использование |
| --- | --- |
| `pAudioBuffer`, `pAudioBufferRef`, `pPagedAudioBuffer` | Состояние PCM-буфера, ссылки на внешний буфер либо последовательности страниц. |
| `pData`, `pInitialData`, `format`, `channels` | Исходные PCM-данные, формат отсчёта и число каналов. |
| `frameCount`, `sizeInFrames`, `pageSizeInFrames`, `frameIndex` | Количество и позиции задаются в PCM-кадрах, включая все каналы. |
| `ppFramesOut`, `pFrameCount`, `pFramesOut`, `pCursor`, `pLength`, `pAvailableFrames` | `map` возвращает участок буфера и его доступную длину; свойства позиции/длины тоже выражены в PCM-кадрах. |
| `pConfig`, `pAllocationCallbacks` | `pConfig` задаёт настройки. `pAllocationCallbacks` управляет выделением памяти; в вариантах с готовым heap размер сначала получают через `pHeapSizeInBytes`. |

- [`audio\ma_paged_audio_buffer_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49404)

  Возвращает MA_AT_END, если доступных страниц больше нет.

  **Форма вызова [`ma_paged_audio_buffer_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49404):**

  ```lm2
  audio\miniaudio\ma_paged_audio_buffer_read_pcm_frames(input_pPagedAudioBuffer input_pFramesOut input_frameCount input_pFramesRead)
  ```

  **Реализация в заголовке:** [miniaudio.h:60977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60977) · [Адаптер LMX: audio.lm2:49389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49389)

  Источник: [miniaudio.h:6017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6017) · [Адаптер LMX: audio.lm2:49389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49389) · [miniaudio.h:60977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60977) · [Адаптер LMX: audio.lm2:49389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49389)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_e174c0ceb881c8ce).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_audio_buffer_alloc_and_init`](../../docs/core_catalog/bindings/audio.lm2#L43964)

  Всегда копирует данные. В противном случае использовать это значение не имеет смысла. Используйте ma_audio_buffer_uninit_and_free() для отмены инициализации.

  **Форма вызова [`ma_audio_buffer_alloc_and_init`](../../docs/core_catalog/bindings/audio.lm2#L43964):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_alloc_and_init(input_pConfig input_ppAudioBuffer)
  ```

  **Реализация в заголовке:** [miniaudio.h:60570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60570) · [Адаптер LMX: audio.lm2:43953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43953)

  Источник: [miniaudio.h:5947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5947) · [Адаптер LMX: audio.lm2:43953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43953) · [miniaudio.h:60570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60570) · [Адаптер LMX: audio.lm2:43953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43953)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_6888888d346f1c09).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_audio_buffer_at_end`](../../docs/core_catalog/bindings/audio.lm2#L52399)

  **Форма вызова [`ma_audio_buffer_at_end`](../../docs/core_catalog/bindings/audio.lm2#L52399):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_at_end(input_pAudioBuffer)
  ```

  **Реализация в заголовке:** [miniaudio.h:60673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60673) · [Адаптер LMX: audio.lm2:52393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52393)

  Источник: [miniaudio.h:5954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5954) · [Адаптер LMX: audio.lm2:52393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52393) · [miniaudio.h:60673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60673) · [Адаптер LMX: audio.lm2:52393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52393)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a6155d2f4b49b502).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_audio_buffer_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43097)

  **Форма вызова [`ma_audio_buffer_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43097):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_config_init(input_format input_channels input_sizeInFrames input_pData input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [miniaudio.h:60470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60470) · [Адаптер LMX: audio.lm2:43083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43083)

  Источник: [miniaudio.h:5935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5935) · [Адаптер LMX: audio.lm2:43083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43083) · [miniaudio.h:60470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60470) · [Адаптер LMX: audio.lm2:43083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43083)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_ab3abfe48b476b12).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_audio_buffer_get_available_frames`](../../docs/core_catalog/bindings/audio.lm2#L43977)

  **Форма вызова [`ma_audio_buffer_get_available_frames`](../../docs/core_catalog/bindings/audio.lm2#L43977):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_get_available_frames(input_pAudioBuffer input_pAvailableFrames)
  ```

  **Реализация в заголовке:** [miniaudio.h:60700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60700) · [Адаптер LMX: audio.lm2:43969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43969)

  Источник: [miniaudio.h:5957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5957) · [Адаптер LMX: audio.lm2:43969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43969) · [miniaudio.h:60700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60700) · [Адаптер LMX: audio.lm2:43969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43969)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_edf950815d6cb7f8).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_audio_buffer_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43989)

  **Форма вызова [`ma_audio_buffer_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43989):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_get_cursor_in_pcm_frames(input_pAudioBuffer input_pCursor)
  ```

  **Реализация в заголовке:** [miniaudio.h:60682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60682) · [Адаптер LMX: audio.lm2:43981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43981)

  Источник: [miniaudio.h:5955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5955) · [Адаптер LMX: audio.lm2:43981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43981) · [miniaudio.h:60682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60682) · [Адаптер LMX: audio.lm2:43981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43981)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_99b57655e3891dd6).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_audio_buffer_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44001)

  **Форма вызова [`ma_audio_buffer_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44001):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_get_length_in_pcm_frames(input_pAudioBuffer input_pLength)
  ```

  <a id="worked-capi_b126f52c94bace0f"></a>
  **Пример на LMX · `ma_audio_buffer_get_length_in_pcm_frames`**

  В стереобуфере записано 960 отсчётов. В каждом кадре по одному отсчёту левого и правого каналов.

  ```lm2
  BufferFrames:
      const: @audio\miniaudio\ma_audio_buffer: sound
      @audio\miniaudio\ma_uint64: frames
      return: audio\miniaudio\ma_result
      run:
          return: audio\miniaudio\ma_audio_buffer_get_length_in_pcm_frames(sound frames)
  ```

  При коде 0 в поле длины получим 480 кадров.

  **Реализация в заголовке:** [miniaudio.h:60691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60691) · [Адаптер LMX: audio.lm2:43993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43993)

  Источник: [miniaudio.h:5956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5956) · [Адаптер LMX: audio.lm2:43993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43993) · [miniaudio.h:60691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60691) · [Адаптер LMX: audio.lm2:43993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43993)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_b126f52c94bace0f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_audio_buffer_init`](../../docs/core_catalog/bindings/audio.lm2#L43940)

  **Форма вызова [`ma_audio_buffer_init`](../../docs/core_catalog/bindings/audio.lm2#L43940):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_init(input_pConfig input_pAudioBuffer)
  ```

  **Реализация в заголовке:** [miniaudio.h:60560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60560) · [Адаптер LMX: audio.lm2:43931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43931)

  Источник: [miniaudio.h:5945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5945) · [Адаптер LMX: audio.lm2:43931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43931) · [miniaudio.h:60560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60560) · [Адаптер LMX: audio.lm2:43931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43931)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_31690e9cc7cb1311).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_audio_buffer_init_copy`](../../docs/core_catalog/bindings/audio.lm2#L43948)

  **Форма вызова [`ma_audio_buffer_init_copy`](../../docs/core_catalog/bindings/audio.lm2#L43948):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_init_copy(input_pConfig input_pAudioBuffer)
  ```

  **Реализация в заголовке:** [miniaudio.h:60565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60565) · [Адаптер LMX: audio.lm2:43931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43931)

  Источник: [miniaudio.h:5946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5946) · [Адаптер LMX: audio.lm2:43931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43931) · [miniaudio.h:60565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60565) · [Адаптер LMX: audio.lm2:43931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43931)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_4eb5add87f0087e1).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_audio_buffer_map`](../../docs/core_catalog/bindings/audio.lm2#L46567)

  **Форма вызова [`ma_audio_buffer_map`](../../docs/core_catalog/bindings/audio.lm2#L46567):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_map(input_pAudioBuffer input_ppFramesOut input_pFrameCount)
  ```

  **Реализация в заголовке:** [miniaudio.h:60647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60647) · [Адаптер LMX: audio.lm2:46556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46556)

  Источник: [miniaudio.h:5952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5952) · [Адаптер LMX: audio.lm2:46556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46556) · [miniaudio.h:60647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60647) · [Адаптер LMX: audio.lm2:46556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46556)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_b3ac6f495583f9c1).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_audio_buffer_ref_at_end`](../../docs/core_catalog/bindings/audio.lm2#L52410)

  **Форма вызова [`ma_audio_buffer_ref_at_end`](../../docs/core_catalog/bindings/audio.lm2#L52410):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_ref_at_end(input_pAudioBufferRef)
  ```

  **Реализация в заголовке:** [miniaudio.h:60403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60403) · [Адаптер LMX: audio.lm2:52404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52404)

  Источник: [miniaudio.h:5918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5918) · [Адаптер LMX: audio.lm2:52404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52404) · [miniaudio.h:60403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60403) · [Адаптер LMX: audio.lm2:52404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52404)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8d49301f8e96c201).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_audio_buffer_ref_get_available_frames`](../../docs/core_catalog/bindings/audio.lm2#L44014)

  **Форма вызова [`ma_audio_buffer_ref_get_available_frames`](../../docs/core_catalog/bindings/audio.lm2#L44014):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_ref_get_available_frames(input_pAudioBufferRef input_pAvailableFrames)
  ```

  **Реализация в заголовке:** [miniaudio.h:60446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60446) · [Адаптер LMX: audio.lm2:44006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44006)

  Источник: [miniaudio.h:5921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5921) · [Адаптер LMX: audio.lm2:44006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44006) · [miniaudio.h:60446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60446) · [Адаптер LMX: audio.lm2:44006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44006)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_40ed8b84bc60f4e8).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_audio_buffer_ref_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44026)

  **Форма вызова [`ma_audio_buffer_ref_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44026):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_ref_get_cursor_in_pcm_frames(input_pAudioBufferRef input_pCursor)
  ```

  **Реализация в заголовке:** [miniaudio.h:60412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60412) · [Адаптер LMX: audio.lm2:44018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44018)

  Источник: [miniaudio.h:5919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5919) · [Адаптер LMX: audio.lm2:44018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44018) · [miniaudio.h:60412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60412) · [Адаптер LMX: audio.lm2:44018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44018)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_37e0ae4e7406de3a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_audio_buffer_ref_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44038)

  **Форма вызова [`ma_audio_buffer_ref_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44038):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_ref_get_length_in_pcm_frames(input_pAudioBufferRef input_pLength)
  ```

  **Реализация в заголовке:** [miniaudio.h:60429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60429) · [Адаптер LMX: audio.lm2:44030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44030)

  Источник: [miniaudio.h:5920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5920) · [Адаптер LMX: audio.lm2:44030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44030) · [miniaudio.h:60429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60429) · [Адаптер LMX: audio.lm2:44030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44030)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_183c114d6e77d1bb).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_audio_buffer_ref_init`](../../docs/core_catalog/bindings/audio.lm2#L42627)

  **Форма вызова [`ma_audio_buffer_ref_init`](../../docs/core_catalog/bindings/audio.lm2#L42627):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_ref_init(input_format input_channels input_pData input_sizeInFrames input_pAudioBufferRef)
  ```

  **Реализация в заголовке:** [miniaudio.h:60243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60243) · [Адаптер LMX: audio.lm2:42613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42613)

  Источник: [miniaudio.h:5911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5911) · [Адаптер LMX: audio.lm2:42613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42613) · [miniaudio.h:60243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60243) · [Адаптер LMX: audio.lm2:42613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42613)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_dcde4e4616583748).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

  <a id="scenario-more_systems_audio_buffer_loop"></a>
  **Прочитать аудиобуфер с повтором**

  Создадим представление четырёх монофонических PCM-отсчётов без копирования. Представление хранит текущую позицию чтения, а исходными данными владеет приложение.

  ```lm3
  include: "../bindings/audio.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/media_miniaudio.lm2"

  MoreSystemsAudioBufferLoop:
      return: int
      run:
          []short: samples := [10 20 30 40]
          [6]short: output
          audio\miniaudio\ma_audio_buffer_ref: buffer
          Standard\assert(audio\miniaudio\ma_audio_buffer_ref_init(MiniaudioNative\ma_format_s16() 1 @samples[0] 4 @buffer) = MiniaudioNative\MA_SUCCESS())
          Standard\assert(audio\miniaudio\ma_audio_buffer_ref_read_pcm_frames(@buffer @output[0] 6 MiniaudioNative\MA_TRUE()) = 6)
          int: i := 0
          while: i < 6
              Standard\assert(output[i] = samples[i % 4])
              i += 1
          Standard\assert(audio\miniaudio\ma_audio_buffer_ref_seek_to_pcm_frame(@buffer 3) = MiniaudioNative\MA_SUCCESS())
          Standard\assert(audio\miniaudio\ma_audio_buffer_ref_read_pcm_frames(@buffer @output[0] 2 MiniaudioNative\MA_FALSE()) = 1 && output[0] = 40)
          audio\miniaudio\ma_audio_buffer_ref_uninit(@buffer)
          Standard\puts("looped PCM = 10, 20, 30, 40, 10, 20")
          return: 0
  ```

  Чтение шести кадров с повтором выдаёт 10, 20, 30, 40, 10, 20. После перехода к четвёртому кадру обычное чтение возвращает только один оставшийся кадр.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_audio_buffer_loop.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_audio_buffer_loop.lm3&lang=ru&ref=main#line-1)

- [`audio\ma_audio_buffer_ref_map`](../../docs/core_catalog/bindings/audio.lm2#L46583)

  **Форма вызова [`ma_audio_buffer_ref_map`](../../docs/core_catalog/bindings/audio.lm2#L46583):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_ref_map(input_pAudioBufferRef input_ppFramesOut input_pFrameCount)
  ```

  **Реализация в заголовке:** [miniaudio.h:60352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60352) · [Адаптер LMX: audio.lm2:46572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46572)

  Источник: [miniaudio.h:5916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5916) · [Адаптер LMX: audio.lm2:46572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46572) · [miniaudio.h:60352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60352) · [Адаптер LMX: audio.lm2:46572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46572)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_fe4542228142a115).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_audio_buffer_ref_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L46532)

  **Форма вызова [`ma_audio_buffer_ref_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L46532):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_ref_seek_to_pcm_frame(input_pAudioBufferRef input_frameIndex)
  ```

  **Реализация в заголовке:** [miniaudio.h:60337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60337) · [Адаптер LMX: audio.lm2:46524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46524)

  Источник: [miniaudio.h:5915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5915) · [Адаптер LMX: audio.lm2:46524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46524) · [miniaudio.h:60337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60337) · [Адаптер LMX: audio.lm2:46524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46524)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_b120547913871bf7).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_audio_buffer_ref_set_data`](../../docs/core_catalog/bindings/audio.lm2#L46506)

  **Форма вызова [`ma_audio_buffer_ref_set_data`](../../docs/core_catalog/bindings/audio.lm2#L46506):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_ref_set_data(input_pAudioBufferRef input_pData input_sizeInFrames)
  ```

  **Реализация в заголовке:** [miniaudio.h:60281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60281) · [Адаптер LMX: audio.lm2:46496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46496)

  Источник: [miniaudio.h:5913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5913) · [Адаптер LMX: audio.lm2:46496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46496) · [miniaudio.h:60281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60281) · [Адаптер LMX: audio.lm2:46496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46496)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_63bae7c6b1fbf8c6).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_audio_buffer_ref_uninit`](../../docs/core_catalog/bindings/audio.lm2#L53583)

  **Форма вызова [`ma_audio_buffer_ref_uninit`](../../docs/core_catalog/bindings/audio.lm2#L53583):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_ref_uninit(input_pAudioBufferRef)
  ```

  **Реализация в заголовке:** [miniaudio.h:60272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60272) · [Адаптер LMX: audio.lm2:53578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53578)

  Источник: [miniaudio.h:5912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5912) · [Адаптер LMX: audio.lm2:53578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53578) · [miniaudio.h:60272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60272) · [Адаптер LMX: audio.lm2:53578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53578)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a725d87e0b80cab1).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_audio_buffer_ref_unmap`](../../docs/core_catalog/bindings/audio.lm2#L46520)

  Возвращает MA_AT_END, если достигнут конец. Это следует считать успешным.

  **Форма вызова [`ma_audio_buffer_ref_unmap`](../../docs/core_catalog/bindings/audio.lm2#L46520):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_ref_unmap(input_pAudioBufferRef input_frameCount)
  ```

  **Реализация в заголовке:** [miniaudio.h:60381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60381) · [Адаптер LMX: audio.lm2:46511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46511)

  Источник: [miniaudio.h:5917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5917) · [Адаптер LMX: audio.lm2:46511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46511) · [miniaudio.h:60381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60381) · [Адаптер LMX: audio.lm2:46511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46511)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8e4a455af36e04ce).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_audio_buffer_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L46472)

  **Форма вызова [`ma_audio_buffer_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L46472):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_seek_to_pcm_frame(input_pAudioBuffer input_frameIndex)
  ```

  **Реализация в заголовке:** [miniaudio.h:60638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60638) · [Адаптер LMX: audio.lm2:46464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46464)

  Источник: [miniaudio.h:5951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5951) · [Адаптер LMX: audio.lm2:46464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46464) · [miniaudio.h:60638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60638) · [Адаптер LMX: audio.lm2:46464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46464)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_ef1cc9e27f4c2d21).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_audio_buffer_uninit`](../../docs/core_catalog/bindings/audio.lm2#L53567)

  **Форма вызова [`ma_audio_buffer_uninit`](../../docs/core_catalog/bindings/audio.lm2#L53567):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_uninit(input_pAudioBuffer)
  ```

  **Реализация в заголовке:** [miniaudio.h:60619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60619) · [Адаптер LMX: audio.lm2:53562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53562)

  Источник: [miniaudio.h:5948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5948) · [Адаптер LMX: audio.lm2:53562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53562) · [miniaudio.h:60619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60619) · [Адаптер LMX: audio.lm2:53562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53562)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_90c702ea82337f4a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_audio_buffer_uninit_and_free`](../../docs/core_catalog/bindings/audio.lm2#L53573)

  **Форма вызова [`ma_audio_buffer_uninit_and_free`](../../docs/core_catalog/bindings/audio.lm2#L53573):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_uninit_and_free(input_pAudioBuffer)
  ```

  **Реализация в заголовке:** [miniaudio.h:60624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60624) · [Адаптер LMX: audio.lm2:53562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53562)

  Источник: [miniaudio.h:5949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5949) · [Адаптер LMX: audio.lm2:53562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53562) · [miniaudio.h:60624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60624) · [Адаптер LMX: audio.lm2:53562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53562)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_103913f1b2bfa450).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_audio_buffer_unmap`](../../docs/core_catalog/bindings/audio.lm2#L46460)

  Возвращает MA_AT_END, если достигнут конец. Это следует считать успешным.

  **Форма вызова [`ma_audio_buffer_unmap`](../../docs/core_catalog/bindings/audio.lm2#L46460):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_unmap(input_pAudioBuffer input_frameCount)
  ```

  **Реализация в заголовке:** [miniaudio.h:60664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60664) · [Адаптер LMX: audio.lm2:46451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46451)

  Источник: [miniaudio.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5953) · [Адаптер LMX: audio.lm2:46451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46451) · [miniaudio.h:60664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60664) · [Адаптер LMX: audio.lm2:46451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46451)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5d8aeb2414cfa73c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_paged_audio_buffer_config_init`](../../docs/core_catalog/bindings/audio.lm2#L54099)

  **Форма вызова [`ma_paged_audio_buffer_config_init`](../../docs/core_catalog/bindings/audio.lm2#L54099):**

  ```lm2
  audio\miniaudio\ma_paged_audio_buffer_config_init(input_pData)
  ```

  **Реализация в заголовке:** [miniaudio.h:60878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60878) · [Адаптер LMX: audio.lm2:54093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54093)

  Источник: [miniaudio.h:6003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6003) · [Адаптер LMX: audio.lm2:54093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54093) · [miniaudio.h:60878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60878) · [Адаптер LMX: audio.lm2:54093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54093)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_6a6db5cf77635f7c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_paged_audio_buffer_data_allocate_and_append_page`](../../docs/core_catalog/bindings/audio.lm2#L49292)

  **Форма вызова [`ma_paged_audio_buffer_data_allocate_and_append_page`](../../docs/core_catalog/bindings/audio.lm2#L49292):**

  ```lm2
  audio\miniaudio\ma_paged_audio_buffer_data_allocate_and_append_page(input_pData input_pageSizeInFrames input_pInitialData input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [miniaudio.h:60864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60864) · [Адаптер LMX: audio.lm2:49278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49278)

  Источник: [miniaudio.h:5995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5995) · [Адаптер LMX: audio.lm2:49278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49278) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [Адаптер LMX: audio.lm2:49278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49278)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_b5d120344fe6d9b7).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_paged_audio_buffer_data_allocate_page`](../../docs/core_catalog/bindings/audio.lm2#L49314)

  **Форма вызова [`ma_paged_audio_buffer_data_allocate_page`](../../docs/core_catalog/bindings/audio.lm2#L49314):**

  ```lm2
  audio\miniaudio\ma_paged_audio_buffer_data_allocate_page(input_pData input_pageSizeInFrames input_pInitialData input_pAllocationCallbacks input_ppPage)
  ```

  **Реализация в заголовке:** [miniaudio.h:60792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60792) · [Адаптер LMX: audio.lm2:49297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49297)

  Источник: [miniaudio.h:5992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5992) · [Адаптер LMX: audio.lm2:49297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49297) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [Адаптер LMX: audio.lm2:49297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49297)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_01f3e39be7b5c623).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_paged_audio_buffer_data_append_page`](../../docs/core_catalog/bindings/audio.lm2#L49341)

  **Форма вызова [`ma_paged_audio_buffer_data_append_page`](../../docs/core_catalog/bindings/audio.lm2#L49341):**

  ```lm2
  audio\miniaudio\ma_paged_audio_buffer_data_append_page(input_pData input_pPage)
  ```

  **Реализация в заголовке:** [miniaudio.h:60841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60841) · [Адаптер LMX: audio.lm2:49332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49332)

  Источник: [miniaudio.h:5994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5994) · [Адаптер LMX: audio.lm2:49332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49332) · [miniaudio.h:60841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60841) · [Адаптер LMX: audio.lm2:49332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49332)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_cd8fcc8907ed48de).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_paged_audio_buffer_data_free_page`](../../docs/core_catalog/bindings/audio.lm2#L49358)

  **Форма вызова [`ma_paged_audio_buffer_data_free_page`](../../docs/core_catalog/bindings/audio.lm2#L49358):**

  ```lm2
  audio\miniaudio\ma_paged_audio_buffer_data_free_page(input_pData input_pPage input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [miniaudio.h:60829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60829) · [Адаптер LMX: audio.lm2:49346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49346)

  Источник: [miniaudio.h:5993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5993) · [Адаптер LMX: audio.lm2:49346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49346) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [Адаптер LMX: audio.lm2:49346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49346)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8e48ed26a2376a7e).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_paged_audio_buffer_data_get_head`](../../docs/core_catalog/bindings/audio.lm2#L54109)

  **Форма вызова [`ma_paged_audio_buffer_data_get_head`](../../docs/core_catalog/bindings/audio.lm2#L54109):**

  ```lm2
  audio\miniaudio\ma_paged_audio_buffer_data_get_head(input_pData)
  ```

  **Реализация в заголовке:** [miniaudio.h:60752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60752) · [Адаптер LMX: audio.lm2:54103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54103)

  Источник: [miniaudio.h:5989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5989) · [Адаптер LMX: audio.lm2:54103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54103) · [miniaudio.h:60752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60752) · [Адаптер LMX: audio.lm2:54103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54103)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_7cb1934445faaf9d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_paged_audio_buffer_data_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49371)

  **Форма вызова [`ma_paged_audio_buffer_data_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49371):**

  ```lm2
  audio\miniaudio\ma_paged_audio_buffer_data_get_length_in_pcm_frames(input_pData input_pLength)
  ```

  **Реализация в заголовке:** [miniaudio.h:60770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60770) · [Адаптер LMX: audio.lm2:49363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49363)

  Источник: [miniaudio.h:5991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5991) · [Адаптер LMX: audio.lm2:49363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49363) · [miniaudio.h:60770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60770) · [Адаптер LMX: audio.lm2:49363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49363)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_fcf686b6782a4021).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_paged_audio_buffer_data_get_tail`](../../docs/core_catalog/bindings/audio.lm2#L54115)

  **Форма вызова [`ma_paged_audio_buffer_data_get_tail`](../../docs/core_catalog/bindings/audio.lm2#L54115):**

  ```lm2
  audio\miniaudio\ma_paged_audio_buffer_data_get_tail(input_pData)
  ```

  **Реализация в заголовке:** [miniaudio.h:60761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60761) · [Адаптер LMX: audio.lm2:54103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54103)

  Источник: [miniaudio.h:5990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5990) · [Адаптер LMX: audio.lm2:54103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54103) · [miniaudio.h:60761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60761) · [Адаптер LMX: audio.lm2:54103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54103)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_fe71806d4b045c62).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_paged_audio_buffer_data_init`](../../docs/core_catalog/bindings/audio.lm2#L43152)

  **Форма вызова [`ma_paged_audio_buffer_data_init`](../../docs/core_catalog/bindings/audio.lm2#L43152):**

  ```lm2
  audio\miniaudio\ma_paged_audio_buffer_data_init(input_format input_channels input_pData)
  ```

  **Реализация в заголовке:** [miniaudio.h:60719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60719) · [Адаптер LMX: audio.lm2:43142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43142)

  Источник: [miniaudio.h:5987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5987) · [Адаптер LMX: audio.lm2:43142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43142) · [miniaudio.h:60719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60719) · [Адаптер LMX: audio.lm2:43142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43142)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_e968363b050ab981).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_paged_audio_buffer_data_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49327)

  **Форма вызова [`ma_paged_audio_buffer_data_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49327):**

  ```lm2
  audio\miniaudio\ma_paged_audio_buffer_data_uninit(input_pData input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [miniaudio.h:60734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60734) · [Адаптер LMX: audio.lm2:49319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49319)

  Источник: [miniaudio.h:5988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5988) · [Адаптер LMX: audio.lm2:49319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49319) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [Адаптер LMX: audio.lm2:49319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49319)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_393be112c30d0356).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_paged_audio_buffer_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49417)

  **Форма вызова [`ma_paged_audio_buffer_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49417):**

  ```lm2
  audio\miniaudio\ma_paged_audio_buffer_get_cursor_in_pcm_frames(input_pPagedAudioBuffer input_pCursor)
  ```

  **Реализация в заголовке:** [miniaudio.h:61079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-61079) · [Адаптер LMX: audio.lm2:49409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49409)

  Источник: [miniaudio.h:6019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6019) · [Адаптер LMX: audio.lm2:49409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49409) · [miniaudio.h:61079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-61079) · [Адаптер LMX: audio.lm2:49409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49409)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_1d9f78868dd9634e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_paged_audio_buffer_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49429)

  **Форма вызова [`ma_paged_audio_buffer_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L49429):**

  ```lm2
  audio\miniaudio\ma_paged_audio_buffer_get_length_in_pcm_frames(input_pPagedAudioBuffer input_pLength)
  ```

  **Реализация в заголовке:** [miniaudio.h:61096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-61096) · [Адаптер LMX: audio.lm2:49421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49421)

  Источник: [miniaudio.h:6020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6020) · [Адаптер LMX: audio.lm2:49421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49421) · [miniaudio.h:61096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-61096) · [Адаптер LMX: audio.lm2:49421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49421)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_d726586a18f7c83c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_paged_audio_buffer_init`](../../docs/core_catalog/bindings/audio.lm2#L45743)

  **Форма вызова [`ma_paged_audio_buffer_init`](../../docs/core_catalog/bindings/audio.lm2#L45743):**

  ```lm2
  audio\miniaudio\ma_paged_audio_buffer_init(input_pConfig input_pPagedAudioBuffer)
  ```

  **Реализация в заголовке:** [miniaudio.h:60932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60932) · [Адаптер LMX: audio.lm2:45734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45734)

  Источник: [miniaudio.h:6015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6015) · [Адаптер LMX: audio.lm2:45734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45734) · [miniaudio.h:60932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60932) · [Адаптер LMX: audio.lm2:45734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45734)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_6c6a0521e15e608b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_paged_audio_buffer_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L49384)

  **Форма вызова [`ma_paged_audio_buffer_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L49384):**

  ```lm2
  audio\miniaudio\ma_paged_audio_buffer_seek_to_pcm_frame(input_pPagedAudioBuffer input_frameIndex)
  ```

  **Реализация в заголовке:** [miniaudio.h:61031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-61031) · [Адаптер LMX: audio.lm2:49376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49376)

  Источник: [miniaudio.h:6018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6018) · [Адаптер LMX: audio.lm2:49376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49376) · [miniaudio.h:61031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-61031) · [Адаптер LMX: audio.lm2:49376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49376)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_64b630210a7b7584).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_paged_audio_buffer_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54088)

  **Форма вызова [`ma_paged_audio_buffer_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54088):**

  ```lm2
  audio\miniaudio\ma_paged_audio_buffer_uninit(input_pPagedAudioBuffer)
  ```

  **Реализация в заголовке:** [miniaudio.h:60968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60968) · [Адаптер LMX: audio.lm2:54083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54083)

  Источник: [miniaudio.h:6016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6016) · [Адаптер LMX: audio.lm2:54083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54083) · [miniaudio.h:60968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60968) · [Адаптер LMX: audio.lm2:54083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54083)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_494d2625497bd1a8).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

<a id="family-audio-memory"></a>
### Память

**Аргументы:** `audio` — Загруженные аудиоданные cute_sound, память которых освобождается этим вызовом.

- [`audio\cs_free_audio_source`](../../docs/core_catalog/bindings/audio.lm2#L1408)

  **Форма вызова [`cs_free_audio_source`](../../docs/core_catalog/bindings/audio.lm2#L1408):**

  ```lm2
  audio\cute_sound\cs_free_audio_source(input_audio)
  ```

  <a id="worked-capi_03bdf989d069450c"></a>
  **Пример на LMX · `cs_free_audio_source`**

  При закрытии сцены освободим звуковой ресурс один раз, даже если код завершения выполняется повторно.

  ```lm2
  if: ownsSource
      audio\cute_sound\cs_free_audio_source(soundSource)
      ownsSource := 0
  ```

  После первого вызова сцена больше не владеет источником. Если звук ещё воспроизводится, библиотека откладывает освобождение памяти.

  **Реализация в заголовке:** [cute_sound.h:1712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1712) · [Адаптер LMX: audio.lm2:1404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1404)

  Источник: [cute_sound.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-241) · [Адаптер LMX: audio.lm2:1404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1404)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#method-capi_03bdf989d069450c).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)

<a id="family-audio-buffer-size"></a>
### Размеры и длительность буферов

| Аргументы | Назначение и использование |
| --- | --- |
| `sampleRate`, `nativeSampleRate` | Частоты дискретизации в Hz для перевода между длительностью и числом PCM-кадров. |
| `bufferSizeInMilliseconds`, `bufferSizeInFrames` | Размер буфера в миллисекундах либо PCM-кадрах. |
| `pDescriptor`, `performanceProfile` | Описание устройства и профиль задержки/производительности для выбора размера буфера. |

- [`audio\ma_calculate_buffer_size_in_frames_from_descriptor`](../../docs/core_catalog/bindings/audio.lm2#L44584)

  Вычисляет подходящий размер buffer на основе descriptor, собственной частоты дискретизации и профиля производительности.

  **Форма вызова [`ma_calculate_buffer_size_in_frames_from_descriptor`](../../docs/core_catalog/bindings/audio.lm2#L44584):**

  ```lm2
  audio\miniaudio\ma_calculate_buffer_size_in_frames_from_descriptor(input_pDescriptor input_nativeSampleRate input_performanceProfile)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function используется серверными модулями для определения buffer подходящего размера для использования с устройством в зависимости от значений `periodSizeInFrames` и `periodSizeInMilliseconds` в object `pDescriptor`. Поскольку расчет размера buffer на основе времени зависит от частоты дискретизации, также требуется наиболее точное предположение о собственной частоте дискретизации устройства, и именно здесь появляется `nativeSampleRate`. Кроме того, профиль производительности также необходим для случаев, когда и размер периода в frame, и миллисекунды равны нулю.

  parameter
  ---------- pDescriptor (in)
  A pointer на descriptor устройства, member которого `periodSizeInFrames` и `periodSizeInMilliseconds` будут использоваться для расчета размера buffer.

  nativeSampleRate (in)
   Собственная частота дискретизации устройства. Это используется только тогда, когда member `periodSizeInFrames` `pDescriptor` равен нулю. В этом случае вместо этого будет использоваться `periodSizeInMilliseconds`, и в этом случае частота дискретизации потребуется для преобразования в размер в frame.

  performanceProfile (in)
  Когда оба элемента `periodSizeInFrames` и `periodSizeInMilliseconds` `pDescriptor` равны нулю, miniaudio возвращается к размеру buffer в зависимости от профиля производительности. Профиль, используемый для этого расчета, определяется этим parameter.

  return value
  ------------ Рассчитанный размер buffer в frame.

  Безопасность thread
  ------------- Это безопасно, если ничего одновременно не изменяет `pDescriptor`. Однако эту function следует вызывать только из процедуры инициализации внутреннего устройства, и поэтому она не должна вызывать проблем с многопоточностью.

  Безопасность callback
  --------------- Это безопасно вызывать в callback данных, но нет причин когда-либо делать это.

  Примечания
  ------- Если `nativeSampleRate` равен нулю, эта function вернется к `pDescriptor->sampleRate`. Если оно также равно нулю, вместо него будет использоваться `MA_DEFAULT_SAMPLE_RATE`.

  </details>

  **Реализация в заголовке:** [miniaudio.h:44725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-44725) · [Адаптер LMX: audio.lm2:44569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44569)

  Источник: [miniaudio.h:9604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9604) · [Адаптер LMX: audio.lm2:44569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44569) · [miniaudio.h:9654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9654) · [Адаптер LMX: audio.lm2:44569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44569)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_42c356f8f75c40ff).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_calculate_buffer_size_in_frames_from_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L42117)

  Вычисляет размер buffer в frame на основе указанного количества миллисекунд и частоты дискретизации.

  **Форма вызова [`ma_calculate_buffer_size_in_frames_from_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L42117):**

  ```lm2
  audio\miniaudio\ma_calculate_buffer_size_in_frames_from_milliseconds(input_bufferSizeInMilliseconds input_sampleRate)
  ```

  <a id="worked-capi_68d72b8975512aff"></a>
  **Пример на LMX · `ma_calculate_buffer_size_in_frames_from_milliseconds`**

  Устройство воспроизводит 48 000 кадров в секунду. Сколько кадров поместится в буфере на 10 миллисекунд?

  ```lm2
  TenMilliseconds:
      return: audio\miniaudio\ma_uint32
      run:
          audio\miniaudio\ma_uint32: duration := 10
          audio\miniaudio\ma_uint32: rate := 48000
          return: audio\miniaudio\ma_calculate_buffer_size_in_frames_from_milliseconds(duration rate)
  ```

  Получим 480 кадров. Для стереозвука это 960 отсчётов.

  **Реализация в заголовке:** [miniaudio.h:44773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-44773) · [Адаптер LMX: audio.lm2:42108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42108)

  Источник: [miniaudio.h:9766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9766) · [Адаптер LMX: audio.lm2:42108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42108) · [miniaudio.h:9769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9769) · [Адаптер LMX: audio.lm2:42108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42108)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_68d72b8975512aff).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_calculate_buffer_size_in_milliseconds_from_frames`](../../docs/core_catalog/bindings/audio.lm2#L42104)

  Вычисляет размер buffer в миллисекундах (округляется вверх) на основе указанного количества frame и частоты дискретизации.

  **Форма вызова [`ma_calculate_buffer_size_in_milliseconds_from_frames`](../../docs/core_catalog/bindings/audio.lm2#L42104):**

  ```lm2
  audio\miniaudio\ma_calculate_buffer_size_in_milliseconds_from_frames(input_bufferSizeInFrames input_sampleRate)
  ```

  **Реализация в заголовке:** [miniaudio.h:44763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-44763) · [Адаптер LMX: audio.lm2:42096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42096)

  Источник: [miniaudio.h:9761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9761) · [Адаптер LMX: audio.lm2:42096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42096) · [miniaudio.h:9764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9764) · [Адаптер LMX: audio.lm2:42096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42096)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f3e144f008224a39).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

<a id="family-audio-source"></a>
### Общий интерфейс источника

| Аргументы | Назначение и использование |
| --- | --- |
| `pDataSource`, `pDataSourceNode`, `pNodeGraph` | Источник PCM, представляющий его узел и граф узла. |
| `frameCount`, `secondCount`, `pFramesSeeked`, `pCursor`, `pLength` | Позиции/длины в PCM-кадрах; `secondCount` отдельно задаёт смещение в секундах. |
| `pLoopBegInFrames`, `pLoopEndInFrames`, `pRangeBegInFrames`, `pRangeEndInFrames`, `isLooping` | Границы доступного участка и повторяемого цикла; `isLooping` включает повторение. |
| `pFormat`, `pChannels`, `pSampleRate`, `pChannelMap`, `channelMapCap` | Выходные свойства PCM; частота — Hz, вместимость карты — число каналов. |
| `pConfig`, `pAllocationCallbacks` | `pConfig` задаёт настройки. `pAllocationCallbacks` управляет выделением памяти; в вариантах с готовым heap размер сначала получают через `pHeapSizeInBytes`. |

- [`audio\ma_data_source_config_init`](../../docs/core_catalog/bindings/audio.lm2#L52294)

  **Форма вызова [`ma_data_source_config_init`](../../docs/core_catalog/bindings/audio.lm2#L52294):**

  ```lm2
  audio\miniaudio\ma_data_source_config_init()
  ```

  **Реализация в заголовке:** [miniaudio.h:59327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59327) · [Адаптер LMX: audio.lm2:52289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52289)

  Источник: [miniaudio.h:5858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5858) · [Адаптер LMX: audio.lm2:52289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52289)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_0e264c5be34eb5f9).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_source_get_current`](../../docs/core_catalog/bindings/audio.lm2#L52491)

  **Форма вызова [`ma_data_source_get_current`](../../docs/core_catalog/bindings/audio.lm2#L52491):**

  ```lm2
  audio\miniaudio\ma_data_source_get_current(input_pDataSource)
  ```

  **Реализация в заголовке:** [miniaudio.h:60121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60121) · [Адаптер LMX: audio.lm2:52485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52485)

  Источник: [miniaudio.h:5893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5893) · [Адаптер LMX: audio.lm2:52485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52485) · [miniaudio.h:5872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5872) · [Адаптер LMX: audio.lm2:52485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52485)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_830d98de6491c780).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_source_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47156)

  **Форма вызова [`ma_data_source_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47156):**

  ```lm2
  audio\miniaudio\ma_data_source_get_cursor_in_pcm_frames(input_pDataSource input_pCursor)
  ```

  **Реализация в заголовке:** [miniaudio.h:59805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59805) · [Адаптер LMX: audio.lm2:47148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47148)

  Источник: [miniaudio.h:5882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5882) · [Адаптер LMX: audio.lm2:47148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47148) · [miniaudio.h:59805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59805) · [Адаптер LMX: audio.lm2:47148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47148)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_9a84fdb8dbd6c93f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_source_get_cursor_in_seconds`](../../docs/core_catalog/bindings/audio.lm2#L47110)

  **Форма вызова [`ma_data_source_get_cursor_in_seconds`](../../docs/core_catalog/bindings/audio.lm2#L47110):**

  ```lm2
  audio\miniaudio\ma_data_source_get_cursor_in_seconds(input_pDataSource input_pCursor)
  ```

  **Реализация в заголовке:** [miniaudio.h:59879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59879) · [Адаптер LMX: audio.lm2:47102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47102)

  Источник: [miniaudio.h:5884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5884) · [Адаптер LMX: audio.lm2:47102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47102) · [miniaudio.h:59879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59879) · [Адаптер LMX: audio.lm2:47102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47102)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f4d33f578e4835a4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_source_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L47143)

  **Форма вызова [`ma_data_source_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L47143):**

  ```lm2
  audio\miniaudio\ma_data_source_get_data_format(input_pDataSource input_pFormat input_pChannels input_pSampleRate input_pChannelMap input_channelMapCap)
  ```

  **Реализация в заголовке:** [miniaudio.h:59753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59753) · [Адаптер LMX: audio.lm2:47127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47127)

  Источник: [miniaudio.h:5881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5881) · [Адаптер LMX: audio.lm2:47127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47127) · [miniaudio.h:59753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59753) · [Адаптер LMX: audio.lm2:47127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47127)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_cdd7e82feb7cc423).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_source_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47169)

  Возвращает MA_NOT_IMPLEMENTED, если длина неизвестна или не может быть определена. Декодеры могут вернуть это.

  **Форма вызова [`ma_data_source_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47169):**

  ```lm2
  audio\miniaudio\ma_data_source_get_length_in_pcm_frames(input_pDataSource input_pLength)
  ```

  <a id="worked-capi_e9c35cc6c8729b00"></a>
  **Пример на LMX · `ma_data_source_get_length_in_pcm_frames`**

  Двухсекундная запись при 44 100 Гц открыта как источник данных. Подготовим место для длины в кадрах.

  ```lm2
  TrackLength:
      @audio\miniaudio\ma_data_source: source
      @audio\miniaudio\ma_uint64: frames
      return: audio\miniaudio\ma_result
      run:
          return: audio\miniaudio\ma_data_source_get_length_in_pcm_frames(source frames)
  ```

  При успехе получим 88 200 кадров. У непрерывного потока длина может быть неизвестна, поэтому сначала проверяем код возврата.

  **Реализация в заголовке:** [miniaudio.h:59842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59842) · [Адаптер LMX: audio.lm2:47160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47160)

  Источник: [miniaudio.h:5883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5883) · [Адаптер LMX: audio.lm2:47160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47160) · [miniaudio.h:5872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5872) · [Адаптер LMX: audio.lm2:47160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47160)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_e9c35cc6c8729b00).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_source_get_length_in_seconds`](../../docs/core_catalog/bindings/audio.lm2#L47122)

  **Форма вызова [`ma_data_source_get_length_in_seconds`](../../docs/core_catalog/bindings/audio.lm2#L47122):**

  ```lm2
  audio\miniaudio\ma_data_source_get_length_in_seconds(input_pDataSource input_pLength)
  ```

  **Реализация в заголовке:** [miniaudio.h:59907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59907) · [Адаптер LMX: audio.lm2:47114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47114)

  Источник: [miniaudio.h:5885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5885) · [Адаптер LMX: audio.lm2:47114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47114) · [miniaudio.h:5872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5872) · [Адаптер LMX: audio.lm2:47114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47114)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_e9147626e6b7883c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_source_get_loop_point_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44533)

  **Форма вызова [`ma_data_source_get_loop_point_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44533):**

  ```lm2
  audio\miniaudio\ma_data_source_get_loop_point_in_pcm_frames(input_pDataSource input_pLoopBegInFrames input_pLoopEndInFrames)
  ```

  **Реализация в заголовке:** [miniaudio.h:60084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60084) · [Адаптер LMX: audio.lm2:44523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44523)

  Источник: [miniaudio.h:5891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5891) · [Адаптер LMX: audio.lm2:44523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44523) · [miniaudio.h:5872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5872) · [Адаптер LMX: audio.lm2:44523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44523)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_7f015b58b4a84dde).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_source_get_next`](../../docs/core_catalog/bindings/audio.lm2#L52497)

  **Форма вызова [`ma_data_source_get_next`](../../docs/core_catalog/bindings/audio.lm2#L52497):**

  ```lm2
  audio\miniaudio\ma_data_source_get_next(input_pDataSource)
  ```

  **Реализация в заголовке:** [miniaudio.h:60145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60145) · [Адаптер LMX: audio.lm2:52485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52485)

  Источник: [miniaudio.h:5895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5895) · [Адаптер LMX: audio.lm2:52485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52485) · [miniaudio.h:5872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5872) · [Адаптер LMX: audio.lm2:52485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52485)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_d2c7e8e6e9ab14a8).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_source_get_next_callback`](../../docs/core_catalog/bindings/audio.lm2#L52481)

  **Форма вызова [`ma_data_source_get_next_callback`](../../docs/core_catalog/bindings/audio.lm2#L52481):**

  ```lm2
  audio\miniaudio\ma_data_source_get_next_callback(input_pDataSource)
  ```

  **Реализация в заголовке:** [miniaudio.h:60169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60169) · [Адаптер LMX: audio.lm2:52475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52475)

  Источник: [miniaudio.h:5897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5897) · [Адаптер LMX: audio.lm2:52475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52475) · [miniaudio.h:5872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5872) · [Адаптер LMX: audio.lm2:52475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52475)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_312ef32576c84425).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_source_get_range_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44547)

  **Форма вызова [`ma_data_source_get_range_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44547):**

  ```lm2
  audio\miniaudio\ma_data_source_get_range_in_pcm_frames(input_pDataSource input_pRangeBegInFrames input_pRangeEndInFrames)
  ```

  **Реализация в заголовке:** [miniaudio.h:60033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60033) · [Адаптер LMX: audio.lm2:44537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44537)

  Источник: [miniaudio.h:5889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5889) · [Адаптер LMX: audio.lm2:44537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44537) · [miniaudio.h:5872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5872) · [Адаптер LMX: audio.lm2:44537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44537)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8bf70697bc470ba7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_source_init`](../../docs/core_catalog/bindings/audio.lm2#L44518)

  **Форма вызова [`ma_data_source_init`](../../docs/core_catalog/bindings/audio.lm2#L44518):**

  ```lm2
  audio\miniaudio\ma_data_source_init(input_pConfig input_pDataSource)
  ```

  **Реализация в заголовке:** [miniaudio.h:59337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59337) · [Адаптер LMX: audio.lm2:44509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44509)

  Источник: [miniaudio.h:5874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5874) · [Адаптер LMX: audio.lm2:44509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44509) · [miniaudio.h:5856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5856) · [Адаптер LMX: audio.lm2:44509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44509)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_ee9cd61e7852b3fd).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_source_is_looping`](../../docs/core_catalog/bindings/audio.lm2#L52471)

  **Форма вызова [`ma_data_source_is_looping`](../../docs/core_catalog/bindings/audio.lm2#L52471):**

  ```lm2
  audio\miniaudio\ma_data_source_is_looping(input_pDataSource)
  ```

  **Реализация в заголовке:** [miniaudio.h:59955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59955) · [Адаптер LMX: audio.lm2:52465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52465)

  Источник: [miniaudio.h:5887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5887) · [Адаптер LMX: audio.lm2:52465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52465) · [miniaudio.h:5872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5872) · [Адаптер LMX: audio.lm2:52465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52465)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_1304f5be943ba55b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_source_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L53675)

  **Фрагмент исходного примера:**

  ```c
  for (iarg = 1; iarg < argc; iarg += 1) {
      ma_decoder_config decoderConfig = ma_decoder_config_init(FORMAT, CHANNELS, SAMPLE_RATE);

      result = ma_decoder_init_file(argv[iarg], &decoderConfig, &g_pSoundNodes[g_soundNodeCount].decoder);
      if (result == MA_SUCCESS) {
          ma_data_source_node_config dataSourceNodeConfig = ma_data_source_node_config_init(&g_pSoundNodes[g_soundNodeCount].decoder);

          result = ma_data_source_node_init(&g_nodeGraph, &dataSourceNodeConfig, NULL, &g_pSoundNodes[g_soundNodeCount].node);
          if (result == MA_SUCCESS) {
              /* The data source node has been created successfully. Attach it to the splitter. */
              ma_node_attach_output_bus(&g_pSoundNodes[g_soundNodeCount].node, 0, &g_splitterNode, 0);
              g_soundNodeCount += 1;
          } else {
  ```

  Понадобится доступное звуковое устройство. Аргументы указаны в исходнике. Лицензия примера — Unlicense OR MIT-0.

  **Форма вызова [`ma_data_source_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L53675):**

  ```lm2
  audio\miniaudio\ma_data_source_node_config_init(input_pDataSource)
  ```

  **Реализация в заголовке:** [miniaudio.h:75698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-75698) · [Адаптер LMX: audio.lm2:53669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53669)

  Источник: [miniaudio.h:10877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10877) · [Адаптер LMX: audio.lm2:53669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53669) · [node_graph.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fnode_graph.c&lang=ru#line-175)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_75c57f33593d66df).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_source_node_init`](../../docs/core_catalog/bindings/audio.lm2#L48839)

  **Фрагмент исходного примера:**

  ```c

  result = ma_decoder_init_file(argv[iarg], &decoderConfig, &g_pSoundNodes[g_soundNodeCount].decoder);
  if (result == MA_SUCCESS) {
      ma_data_source_node_config dataSourceNodeConfig = ma_data_source_node_config_init(&g_pSoundNodes[g_soundNodeCount].decoder);

      result = ma_data_source_node_init(&g_nodeGraph, &dataSourceNodeConfig, NULL, &g_pSoundNodes[g_soundNodeCount].node);
      if (result == MA_SUCCESS) {
          /* The data source node has been created successfully. Attach it to the splitter. */
          ma_node_attach_output_bus(&g_pSoundNodes[g_soundNodeCount].node, 0, &g_splitterNode, 0);
          g_soundNodeCount += 1;
      } else {
          printf("WARNING: Failed to init data source node for sound \"%s\". Ignoring.", argv[iarg]);
          ma_decoder_uninit(&g_pSoundNodes[g_soundNodeCount].decoder);
  ```

  Понадобится доступное звуковое устройство. Аргументы указаны в исходнике. Лицензия примера — Unlicense OR MIT-0.

  **Форма вызова [`ma_data_source_node_init`](../../docs/core_catalog/bindings/audio.lm2#L48839):**

  ```lm2
  audio\miniaudio\ma_data_source_node_init(input_pNodeGraph input_pConfig input_pAllocationCallbacks input_pDataSourceNode)
  ```

  **Реализация в заголовке:** [miniaudio.h:75752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-75752) · [Адаптер LMX: audio.lm2:48824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48824)

  Источник: [miniaudio.h:10886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10886) · [Адаптер LMX: audio.lm2:48824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48824) · [node_graph.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fnode_graph.c&lang=ru#line-177)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_95a4a5ad579f55ff).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_source_node_is_looping`](../../docs/core_catalog/bindings/audio.lm2#L53695)

  **Форма вызова [`ma_data_source_node_is_looping`](../../docs/core_catalog/bindings/audio.lm2#L53695):**

  ```lm2
  audio\miniaudio\ma_data_source_node_is_looping(input_pDataSourceNode)
  ```

  **Реализация в заголовке:** [miniaudio.h:75820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-75820) · [Адаптер LMX: audio.lm2:53689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53689)

  Источник: [miniaudio.h:10889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10889) · [Адаптер LMX: audio.lm2:53689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53689) · [miniaudio.h:75820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-75820) · [Адаптер LMX: audio.lm2:53689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53689)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5350d69cce91f1d3).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_source_node_set_looping`](../../docs/core_catalog/bindings/audio.lm2#L47064)

  **Форма вызова [`ma_data_source_node_set_looping`](../../docs/core_catalog/bindings/audio.lm2#L47064):**

  ```lm2
  audio\miniaudio\ma_data_source_node_set_looping(input_pDataSourceNode input_isLooping)
  ```

  **Реализация в заголовке:** [miniaudio.h:75811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-75811) · [Адаптер LMX: audio.lm2:47056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47056)

  Источник: [miniaudio.h:10888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10888) · [Адаптер LMX: audio.lm2:47056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47056) · [miniaudio.h:75811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-75811) · [Адаптер LMX: audio.lm2:47056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47056)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_14ea3a094dab56d7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_source_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47077)

  **Фрагмент исходного примера:**

  ```c
  /* It's good practice to tear down the graph from the lowest level nodes first. */
  int iSound;

  /* Sounds. */
  for (iSound = 0; iSound < g_soundNodeCount; iSound += 1) {
      ma_data_source_node_uninit(&g_pSoundNodes[iSound].node, NULL);
      ma_decoder_uninit(&g_pSoundNodes[iSound].decoder);
  }

  /* Splitter. */
  ma_splitter_node_uninit(&g_splitterNode, NULL);

  /* Echo / Delay */
  ```

  Понадобится доступное звуковое устройство. Аргументы указаны в исходнике. Лицензия примера — Unlicense OR MIT-0.

  **Форма вызова [`ma_data_source_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47077):**

  ```lm2
  audio\miniaudio\ma_data_source_node_uninit(input_pDataSourceNode input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [miniaudio.h:75806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-75806) · [Адаптер LMX: audio.lm2:47069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47069)

  Источник: [miniaudio.h:10887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10887) · [Адаптер LMX: audio.lm2:47069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47069) · [node_graph.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fnode_graph.c&lang=ru#line-230)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_ca824ca2262fddea).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_source_seek_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47051)

  Могу только стремиться вперед. Эквивалент ma_data_source_read_pcm_frames(pDataSource, NULL, frameCount, &framesRead);

  **Форма вызова [`ma_data_source_seek_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47051):**

  ```lm2
  audio\miniaudio\ma_data_source_seek_pcm_frames(input_pDataSource input_frameCount input_pFramesSeeked)
  ```

  **Реализация в заголовке:** [miniaudio.h:59680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59680) · [Адаптер LMX: audio.lm2:47039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47039)

  Источник: [miniaudio.h:5877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5877) · [Адаптер LMX: audio.lm2:47039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47039) · [miniaudio.h:59680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59680) · [Адаптер LMX: audio.lm2:47039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47039)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_eeb69a9856c5093d).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_source_seek_seconds`](../../docs/core_catalog/bindings/audio.lm2#L46964)

  Могу только стремиться вперед. Абстракция к ma_data_source_seek_pcm_frames()

  **Форма вызова [`ma_data_source_seek_seconds`](../../docs/core_catalog/bindings/audio.lm2#L46964):**

  ```lm2
  audio\miniaudio\ma_data_source_seek_seconds(input_pDataSource input_secondCount input_pSecondsSeeked)
  ```

  **Реализация в заголовке:** [miniaudio.h:59706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59706) · [Адаптер LMX: audio.lm2:46953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46953)

  Источник: [miniaudio.h:5879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5879) · [Адаптер LMX: audio.lm2:46953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46953) · [miniaudio.h:5872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5872) · [Адаптер LMX: audio.lm2:46953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46953)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_37acf69b316224e5).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_source_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L47003)

  **Форма вызова [`ma_data_source_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L47003):**

  ```lm2
  audio\miniaudio\ma_data_source_seek_to_pcm_frame(input_pDataSource input_frameIndex)
  ```

  **Реализация в заголовке:** [miniaudio.h:59685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59685) · [Адаптер LMX: audio.lm2:46995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46995)

  Источник: [miniaudio.h:5878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5878) · [Адаптер LMX: audio.lm2:46995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46995) · [miniaudio.h:59685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59685) · [Адаптер LMX: audio.lm2:46995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46995)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_65c3d39388425f87).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_source_seek_to_second`](../../docs/core_catalog/bindings/audio.lm2#L46948)

  Абстракция к ma_data_source_seek_to_pcm_frame()

  **Форма вызова [`ma_data_source_seek_to_second`](../../docs/core_catalog/bindings/audio.lm2#L46948):**

  ```lm2
  audio\miniaudio\ma_data_source_seek_to_second(input_pDataSource input_seekPointInSeconds)
  ```

  **Реализация в заголовке:** [miniaudio.h:59732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59732) · [Адаптер LMX: audio.lm2:46939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46939)

  Источник: [miniaudio.h:5880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5880) · [Адаптер LMX: audio.lm2:46939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46939) · [miniaudio.h:5872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5872) · [Адаптер LMX: audio.lm2:46939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46939)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a4ad011330c7bec1).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_source_set_current`](../../docs/core_catalog/bindings/audio.lm2#L53652)

  **Форма вызова [`ma_data_source_set_current`](../../docs/core_catalog/bindings/audio.lm2#L53652):**

  ```lm2
  audio\miniaudio\ma_data_source_set_current(input_pDataSource input_pCurrentDataSource)
  ```

  **Реализация в заголовке:** [miniaudio.h:60108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60108) · [Адаптер LMX: audio.lm2:53643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53643)

  Источник: [miniaudio.h:5892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5892) · [Адаптер LMX: audio.lm2:53643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53643) · [miniaudio.h:5872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5872) · [Адаптер LMX: audio.lm2:53643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53643)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_21202c05236bd8b6).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_source_set_loop_point_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47019)

  **Форма вызова [`ma_data_source_set_loop_point_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47019):**

  ```lm2
  audio\miniaudio\ma_data_source_set_loop_point_in_pcm_frames(input_pDataSource input_loopBegInFrames input_loopEndInFrames)
  ```

  **Реализация в заголовке:** [miniaudio.h:60057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60057) · [Адаптер LMX: audio.lm2:47008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47008)

  Источник: [miniaudio.h:5890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5890) · [Адаптер LMX: audio.lm2:47008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47008) · [miniaudio.h:60057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60057) · [Адаптер LMX: audio.lm2:47008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47008)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_7ae945a9e97cc8c5).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_source_set_looping`](../../docs/core_catalog/bindings/audio.lm2#L46977)

  **Форма вызова [`ma_data_source_set_looping`](../../docs/core_catalog/bindings/audio.lm2#L46977):**

  ```lm2
  audio\miniaudio\ma_data_source_set_looping(input_pDataSource input_isLooping)
  ```

  **Реализация в заголовке:** [miniaudio.h:59935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59935) · [Адаптер LMX: audio.lm2:46969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46969)

  Источник: [miniaudio.h:5886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5886) · [Адаптер LMX: audio.lm2:46969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46969) · [miniaudio.h:59935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59935) · [Адаптер LMX: audio.lm2:46969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46969)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5f1a09e4fb0c04f6).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_source_set_next`](../../docs/core_catalog/bindings/audio.lm2#L53665)

  **Форма вызова [`ma_data_source_set_next`](../../docs/core_catalog/bindings/audio.lm2#L53665):**

  ```lm2
  audio\miniaudio\ma_data_source_set_next(input_pDataSource input_pNextDataSource)
  ```

  **Реализация в заголовке:** [miniaudio.h:60132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60132) · [Адаптер LMX: audio.lm2:53656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53656)

  Источник: [miniaudio.h:5894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5894) · [Адаптер LMX: audio.lm2:53656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53656) · [miniaudio.h:5872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5872) · [Адаптер LMX: audio.lm2:53656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53656)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_b33d85a8f6c6e094).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_source_set_next_callback`](../../docs/core_catalog/bindings/audio.lm2#L46990)

  **Форма вызова [`ma_data_source_set_next_callback`](../../docs/core_catalog/bindings/audio.lm2#L46990):**

  ```lm2
  audio\miniaudio\ma_data_source_set_next_callback(input_pDataSource input_onGetNext)
  ```

  **Реализация в заголовке:** [miniaudio.h:60156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60156) · [Адаптер LMX: audio.lm2:46982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46982)

  Источник: [miniaudio.h:5896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5896) · [Адаптер LMX: audio.lm2:46982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46982) · [miniaudio.h:60156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60156) · [Адаптер LMX: audio.lm2:46982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46982)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_e4117cd50764e9e5).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_source_set_range_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47034)

  **Форма вызова [`ma_data_source_set_range_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47034):**

  ```lm2
  audio\miniaudio\ma_data_source_set_range_in_pcm_frames(input_pDataSource input_rangeBegInFrames input_rangeEndInFrames)
  ```

  **Реализация в заголовке:** [miniaudio.h:59966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59966) · [Адаптер LMX: audio.lm2:47023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47023)

  Источник: [miniaudio.h:5888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5888) · [Адаптер LMX: audio.lm2:47023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47023) · [miniaudio.h:5872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5872) · [Адаптер LMX: audio.lm2:47023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47023)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_440f4223cf4f1fb7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_source_uninit`](../../docs/core_catalog/bindings/audio.lm2#L53684)

  **Форма вызова [`ma_data_source_uninit`](../../docs/core_catalog/bindings/audio.lm2#L53684):**

  ```lm2
  audio\miniaudio\ma_data_source_uninit(input_pDataSource)
  ```

  **Реализация в заголовке:** [miniaudio.h:59367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59367) · [Адаптер LMX: audio.lm2:53679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53679)

  Источник: [miniaudio.h:5875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5875) · [Адаптер LMX: audio.lm2:53679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53679) · [miniaudio.h:5872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5872) · [Адаптер LMX: audio.lm2:53679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53679)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_cb2e57b71e614e99).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

<a id="family-audio-ring"></a>
### Кольцевые буферы

| Аргументы | Назначение и использование |
| --- | --- |
| `pRB` | Состояние кольцевого буфера с отдельными позициями чтения и записи. |
| `bufferSizeInBytes`, `sizeInBytes`, `subbufferSizeInBytes`, `subbufferStrideInBytes`, `offsetInBytes` | Размеры, смещения и шаг между подбуферами выражены в байтах. |
| `ppBufferOut`, `pSizeInBytes` | `acquire` получает запрошенный размер, возвращает доступный непрерывный участок и его фактический размер. |
| `pBuffer` | В `commit` передаётся участок, полученный от `acquire`; указанное количество сдвигает позицию чтения или записи. |
| `subbufferCount`, `subbufferIndex` | Количество подбуферов и индекс нужного подбуфера. |
| `pOptionalPreallocatedBuffer`, `pAllocationCallbacks` | Готовая память буфера либо функции для её выделения. |
| `sampleRate` | Формат одного отсчёта, число каналов и частота дискретизации в Hz; варианты In/Out задают стороны преобразования. |

- [`audio\ma_duplex_rb_init`](../../docs/core_catalog/bindings/audio.lm2#L43016)

  **Форма вызова [`ma_duplex_rb_init`](../../docs/core_catalog/bindings/audio.lm2#L43016):**

  ```lm2
  audio\miniaudio\ma_duplex_rb_init(input_captureFormat input_captureChannels input_sampleRate input_captureInternalSampleRate input_captureInternalPeriodSizeInFrames input_pAllocationCallbacks input_pRB)
  ```

  **Реализация в заголовке:** [miniaudio.h:59091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59091) · [Адаптер LMX: audio.lm2:42997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42997)

  Источник: [miniaudio.h:6108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6108) · [Адаптер LMX: audio.lm2:42997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42997) · [miniaudio.h:59091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59091) · [Адаптер LMX: audio.lm2:42997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42997)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_3e3ed68c5171484e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_duplex_rb_uninit`](../../docs/core_catalog/bindings/audio.lm2#L53765)

  **Форма вызова [`ma_duplex_rb_uninit`](../../docs/core_catalog/bindings/audio.lm2#L53765):**

  ```lm2
  audio\miniaudio\ma_duplex_rb_uninit(input_pRB)
  ```

  **Реализация в заголовке:** [miniaudio.h:59112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59112) · [Адаптер LMX: audio.lm2:53760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53760)

  Источник: [miniaudio.h:6109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6109) · [Адаптер LMX: audio.lm2:53760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53760) · [miniaudio.h:59112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59112) · [Адаптер LMX: audio.lm2:53760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53760)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_2a114e96a2bfd9d4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_rb_acquire_read`](../../docs/core_catalog/bindings/audio.lm2#L49717)

  **Форма вызова [`ma_rb_acquire_read`](../../docs/core_catalog/bindings/audio.lm2#L49717):**

  ```lm2
  audio\miniaudio\ma_rb_acquire_read(input_pRB input_pSizeInBytes input_ppBufferOut)
  ```

  **Реализация в заголовке:** [miniaudio.h:58415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58415) · [Адаптер LMX: audio.lm2:49706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49706)

  Источник: [miniaudio.h:6046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6046) · [Адаптер LMX: audio.lm2:49706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49706) · [miniaudio.h:6040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6040) · [Адаптер LMX: audio.lm2:49706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49706)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5e262dcf92d8bd74).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_rb_acquire_write`](../../docs/core_catalog/bindings/audio.lm2#L49726)

  **Форма вызова [`ma_rb_acquire_write`](../../docs/core_catalog/bindings/audio.lm2#L49726):**

  ```lm2
  audio\miniaudio\ma_rb_acquire_write(input_pRB input_pSizeInBytes input_ppBufferOut)
  ```

  **Реализация в заголовке:** [miniaudio.h:58491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58491) · [Адаптер LMX: audio.lm2:49706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49706)

  Источник: [miniaudio.h:6048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6048) · [Адаптер LMX: audio.lm2:49706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49706) · [miniaudio.h:6040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6040) · [Адаптер LMX: audio.lm2:49706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49706)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f35954fd15369554).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_rb_available_read`](../../docs/core_catalog/bindings/audio.lm2#L54203)

  **Форма вызова [`ma_rb_available_read`](../../docs/core_catalog/bindings/audio.lm2#L54203):**

  ```lm2
  audio\miniaudio\ma_rb_available_read(input_pRB)
  ```

  **Реализация в заголовке:** [miniaudio.h:58687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58687) · [Адаптер LMX: audio.lm2:54197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54197)

  Источник: [miniaudio.h:6053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6053) · [Адаптер LMX: audio.lm2:54197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54197) · [miniaudio.h:6040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6040) · [Адаптер LMX: audio.lm2:54197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54197)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_14e009d41998ae2f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_rb_available_write`](../../docs/core_catalog/bindings/audio.lm2#L54209)

  **Форма вызова [`ma_rb_available_write`](../../docs/core_catalog/bindings/audio.lm2#L54209):**

  ```lm2
  audio\miniaudio\ma_rb_available_write(input_pRB)
  ```

  **Реализация в заголовке:** [miniaudio.h:58703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58703) · [Адаптер LMX: audio.lm2:54197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54197)

  Источник: [miniaudio.h:6054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6054) · [Адаптер LMX: audio.lm2:54197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54197) · [miniaudio.h:6040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6040) · [Адаптер LMX: audio.lm2:54197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54197)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_60f8cf2fba5dcaf8).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_rb_commit_read`](../../docs/core_catalog/bindings/audio.lm2#L49758)

  **Форма вызова [`ma_rb_commit_read`](../../docs/core_catalog/bindings/audio.lm2#L49758):**

  ```lm2
  audio\miniaudio\ma_rb_commit_read(input_pRB input_sizeInBytes)
  ```

  **Реализация в заголовке:** [miniaudio.h:58458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58458) · [Адаптер LMX: audio.lm2:49750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49750)

  Источник: [miniaudio.h:6047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6047) · [Адаптер LMX: audio.lm2:49750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49750) · [miniaudio.h:6040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6040) · [Адаптер LMX: audio.lm2:49750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49750)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_34e8c7cc9ae41095).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_rb_commit_write`](../../docs/core_catalog/bindings/audio.lm2#L49765)

  **Форма вызова [`ma_rb_commit_write`](../../docs/core_catalog/bindings/audio.lm2#L49765):**

  ```lm2
  audio\miniaudio\ma_rb_commit_write(input_pRB input_sizeInBytes)
  ```

  **Реализация в заголовке:** [miniaudio.h:58540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58540) · [Адаптер LMX: audio.lm2:49750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49750)

  Источник: [miniaudio.h:6049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6049) · [Адаптер LMX: audio.lm2:49750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49750) · [miniaudio.h:6040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6040) · [Адаптер LMX: audio.lm2:49750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49750)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_e906679447300bae).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_rb_get_subbuffer_offset`](../../docs/core_catalog/bindings/audio.lm2#L49777)

  **Форма вызова [`ma_rb_get_subbuffer_offset`](../../docs/core_catalog/bindings/audio.lm2#L49777):**

  ```lm2
  audio\miniaudio\ma_rb_get_subbuffer_offset(input_pRB input_subbufferIndex)
  ```

  **Реализация в заголовке:** [miniaudio.h:58734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58734) · [Адаптер LMX: audio.lm2:49769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49769)

  Источник: [miniaudio.h:6057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6057) · [Адаптер LMX: audio.lm2:49769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49769) · [miniaudio.h:6040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6040) · [Адаптер LMX: audio.lm2:49769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49769)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_20b034a848325d65).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_rb_get_subbuffer_ptr`](../../docs/core_catalog/bindings/audio.lm2#L49792)

  **Форма вызова [`ma_rb_get_subbuffer_ptr`](../../docs/core_catalog/bindings/audio.lm2#L49792):**

  ```lm2
  audio\miniaudio\ma_rb_get_subbuffer_ptr(input_pRB input_subbufferIndex input_pBuffer)
  ```

  **Реализация в заголовке:** [miniaudio.h:58743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58743) · [Адаптер LMX: audio.lm2:49782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49782)

  Источник: [miniaudio.h:6058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6058) · [Адаптер LMX: audio.lm2:49782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49782) · [miniaudio.h:58743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58743) · [Адаптер LMX: audio.lm2:49782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49782)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_468a46d4ab5a6464).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_rb_get_subbuffer_size`](../../docs/core_catalog/bindings/audio.lm2#L54219)

  **Форма вызова [`ma_rb_get_subbuffer_size`](../../docs/core_catalog/bindings/audio.lm2#L54219):**

  ```lm2
  audio\miniaudio\ma_rb_get_subbuffer_size(input_pRB)
  ```

  <a id="worked-capi_9644b098f1389f3a"></a>
  **Пример на LMX · `ma_rb_get_subbuffer_size`**

  В кольцевом буфере четыре блока по 512 байтов. Вычислим суммарный объём полезных данных.

  ```lm2
  RingCapacity:
      @audio\miniaudio\ma_rb: ring
      return: size_t
      run:
          size_t: blockBytes := audio\miniaudio\ma_rb_get_subbuffer_size(ring)
          return: blockBytes * 4
  ```

  Четыре блока вмещают 2048 байтов. Возможные промежутки между ними в это число не входят.

  **Реализация в заголовке:** [miniaudio.h:58712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58712) · [Адаптер LMX: audio.lm2:54213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54213)

  Источник: [miniaudio.h:6055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6055) · [Адаптер LMX: audio.lm2:54213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54213) · [miniaudio.h:6040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6040) · [Адаптер LMX: audio.lm2:54213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54213)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_9644b098f1389f3a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_rb_get_subbuffer_stride`](../../docs/core_catalog/bindings/audio.lm2#L54225)

  **Форма вызова [`ma_rb_get_subbuffer_stride`](../../docs/core_catalog/bindings/audio.lm2#L54225):**

  ```lm2
  audio\miniaudio\ma_rb_get_subbuffer_stride(input_pRB)
  ```

  **Реализация в заголовке:** [miniaudio.h:58721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58721) · [Адаптер LMX: audio.lm2:54213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54213)

  Источник: [miniaudio.h:6056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6056) · [Адаптер LMX: audio.lm2:54213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54213) · [miniaudio.h:6040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6040) · [Адаптер LMX: audio.lm2:54213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54213)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_ea29a5c5088078e0).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_rb_init`](../../docs/core_catalog/bindings/audio.lm2#L52198)

  **Форма вызова [`ma_rb_init`](../../docs/core_catalog/bindings/audio.lm2#L52198):**

  ```lm2
  audio\miniaudio\ma_rb_init(input_bufferSizeInBytes input_pOptionalPreallocatedBuffer input_pAllocationCallbacks input_pRB)
  ```

  **Реализация в заголовке:** [miniaudio.h:58389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58389) · [Адаптер LMX: audio.lm2:52184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52184)

  Источник: [miniaudio.h:6043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6043) · [Адаптер LMX: audio.lm2:52184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52184) · [miniaudio.h:58389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58389) · [Адаптер LMX: audio.lm2:52184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52184)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_0ac98844f57a1b23).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_rb_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L52259)

  **Форма вызова [`ma_rb_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L52259):**

  ```lm2
  audio\miniaudio\ma_rb_init_ex(input_subbufferSizeInBytes input_subbufferCount input_subbufferStrideInBytes input_pOptionalPreallocatedBuffer input_pAllocationCallbacks input_pRB)
  ```

  **Реализация в заголовке:** [miniaudio.h:58336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58336) · [Адаптер LMX: audio.lm2:52241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52241)

  Источник: [miniaudio.h:6042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6042) · [Адаптер LMX: audio.lm2:52241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52241) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [Адаптер LMX: audio.lm2:52241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52241)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_d62cd5ba987b4c20).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_rb_pointer_distance`](../../docs/core_catalog/bindings/audio.lm2#L54193)

  Возвращает расстояние между pointer записи и pointer чтения. Никогда не должно быть отрицательным для правильной программы. Возвращает количество byte, которые можно прочитать до того, как pointer чтения достигнет pointer записи.

  **Форма вызова [`ma_rb_pointer_distance`](../../docs/core_catalog/bindings/audio.lm2#L54193):**

  ```lm2
  audio\miniaudio\ma_rb_pointer_distance(input_pRB)
  ```

  **Реализация в заголовке:** [miniaudio.h:58661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58661) · [Адаптер LMX: audio.lm2:54185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54185)

  Источник: [miniaudio.h:6052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6052) · [Адаптер LMX: audio.lm2:54185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54185) · [miniaudio.h:6040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6040) · [Адаптер LMX: audio.lm2:54185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54185)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_453728db6b9a34c6).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_rb_reset`](../../docs/core_catalog/bindings/audio.lm2#L54234)

  **Форма вызова [`ma_rb_reset`](../../docs/core_catalog/bindings/audio.lm2#L54234):**

  ```lm2
  audio\miniaudio\ma_rb_reset(input_pRB)
  ```

  **Реализация в заголовке:** [miniaudio.h:58405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58405) · [Адаптер LMX: audio.lm2:54229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54229)

  Источник: [miniaudio.h:6045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6045) · [Адаптер LMX: audio.lm2:54229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54229) · [miniaudio.h:6040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6040) · [Адаптер LMX: audio.lm2:54229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54229)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f9dfcb537276dbb2).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_rb_seek_read`](../../docs/core_catalog/bindings/audio.lm2#L49739)

  **Форма вызова [`ma_rb_seek_read`](../../docs/core_catalog/bindings/audio.lm2#L49739):**

  ```lm2
  audio\miniaudio\ma_rb_seek_read(input_pRB input_offsetInBytes)
  ```

  **Реализация в заголовке:** [miniaudio.h:58573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58573) · [Адаптер LMX: audio.lm2:49731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49731)

  Источник: [miniaudio.h:6050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6050) · [Адаптер LMX: audio.lm2:49731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49731) · [miniaudio.h:58573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58573) · [Адаптер LMX: audio.lm2:49731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49731)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_e63c29de8c4ea0b8).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_rb_seek_write`](../../docs/core_catalog/bindings/audio.lm2#L49746)

  **Форма вызова [`ma_rb_seek_write`](../../docs/core_catalog/bindings/audio.lm2#L49746):**

  ```lm2
  audio\miniaudio\ma_rb_seek_write(input_pRB input_offsetInBytes)
  ```

  **Реализация в заголовке:** [miniaudio.h:58617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58617) · [Адаптер LMX: audio.lm2:49731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49731)

  Источник: [miniaudio.h:6051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6051) · [Адаптер LMX: audio.lm2:49731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49731) · [miniaudio.h:58617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58617) · [Адаптер LMX: audio.lm2:49731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49731)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_9f1e590c25b0a09f).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_rb_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54240)

  **Форма вызова [`ma_rb_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54240):**

  ```lm2
  audio\miniaudio\ma_rb_uninit(input_pRB)
  ```

  **Реализация в заголовке:** [miniaudio.h:58394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58394) · [Адаптер LMX: audio.lm2:54229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54229)

  Источник: [miniaudio.h:6044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6044) · [Адаптер LMX: audio.lm2:54229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54229) · [miniaudio.h:6040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6040) · [Адаптер LMX: audio.lm2:54229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54229)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a76530e8e92930c0).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

<a id="family-audio-resource"></a>
### Управление ресурсами

| Аргументы | Назначение и использование |
| --- | --- |
| `pResourceManager`, `pDataBuffer`, `pDataSource`, `pDataStream` | Менеджер ресурсов и связанный с ним буфер, источник либо поток. |
| `pFilePath`, `pName`, `flags`, `pConfig` | Файл или имя ресурса, режим загрузки и настройки объекта. |
| `pNotifications`, `pJob` | Уведомления о завершении этапов загрузки и задание очереди менеджера. |
| `frameIndex`, `pAvailableFrames`, `pCursor`, `pLength` | Позиция и размеры доступного PCM в кадрах. |
| `pFormat`, `pChannels`, `pSampleRate`, `pChannelMap`, `channelMapCap` | Места для формата, каналов и частоты в Hz; карта каналов имеет вместимость `channelMapCap`. |
| `isLooping` | Включает повторение источника при достижении конца. |

- [`audio\ma_resource_manager_config_init`](../../docs/core_catalog/bindings/audio.lm2#L52334)

  **Форма вызова [`ma_resource_manager_config_init`](../../docs/core_catalog/bindings/audio.lm2#L52334):**

  ```lm2
  audio\miniaudio\ma_resource_manager_config_init()
  ```

  **Реализация в заголовке:** [miniaudio.h:70185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-70185) · [Адаптер LMX: audio.lm2:52329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52329)

  Источник: [miniaudio.h:10541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10541) · [Адаптер LMX: audio.lm2:52329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52329)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_981c83b89b81f0bd).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_buffer_get_available_frames`](../../docs/core_catalog/bindings/audio.lm2#L50253)

  **Форма вызова [`ma_resource_manager_data_buffer_get_available_frames`](../../docs/core_catalog/bindings/audio.lm2#L50253):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_buffer_get_available_frames(input_pDataBuffer input_pAvailableFrames)
  ```

  **Реализация в заголовке:** [miniaudio.h:71890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71890) · [Адаптер LMX: audio.lm2:50245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50245)

  Источник: [miniaudio.h:10587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10587) · [Адаптер LMX: audio.lm2:50245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50245) · [miniaudio.h:71890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71890) · [Адаптер LMX: audio.lm2:50245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50245)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_7b9c85c74667e01d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_buffer_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50265)

  **Форма вызова [`ma_resource_manager_data_buffer_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50265):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_buffer_get_cursor_in_pcm_frames(input_pDataBuffer input_pCursor)
  ```

  **Реализация в заголовке:** [miniaudio.h:71815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71815) · [Адаптер LMX: audio.lm2:50257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50257)

  Источник: [miniaudio.h:10582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10582) · [Адаптер LMX: audio.lm2:50257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50257) · [miniaudio.h:71815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71815) · [Адаптер LMX: audio.lm2:50257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50257)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_1c434c3423dd4e3f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_buffer_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L50240)

  **Форма вызова [`ma_resource_manager_data_buffer_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L50240):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_buffer_get_data_format(input_pDataBuffer input_pFormat input_pChannels input_pSampleRate input_pChannelMap input_channelMapCap)
  ```

  **Реализация в заголовке:** [miniaudio.h:71772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71772) · [Адаптер LMX: audio.lm2:50224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50224)

  Источник: [miniaudio.h:10581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10581) · [Адаптер LMX: audio.lm2:50224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50224) · [miniaudio.h:71772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71772) · [Адаптер LMX: audio.lm2:50224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50224)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_48598c95d9d66161).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_buffer_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50277)

  **Форма вызова [`ma_resource_manager_data_buffer_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50277):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_buffer_get_length_in_pcm_frames(input_pDataBuffer input_pLength)
  ```

  <a id="worked-capi_486b62bd6e9dc70e"></a>
  **Пример на LMX · `ma_resource_manager_data_buffer_get_length_in_pcm_frames`**

  Дождёмся загрузки короткой заставки длиной полсекунды при 48 000 Гц. Запросим её длину у менеджера ресурсов.

  ```lm2
  ClipLength:
      @audio\miniaudio\ma_resource_manager_data_buffer: clip
      @audio\miniaudio\ma_uint64: frames
      return: audio\miniaudio\ma_result
      run:
          return: audio\miniaudio\ma_resource_manager_data_buffer_get_length_in_pcm_frames(clip frames)
  ```

  Код 0 разрешает читать результат. Длина заставки равна 24 000 кадров.

  **Реализация в заголовке:** [miniaudio.h:71855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71855) · [Адаптер LMX: audio.lm2:50269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50269)

  Источник: [miniaudio.h:10583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10583) · [Адаптер LMX: audio.lm2:50269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50269) · [miniaudio.h:10461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10461) · [Адаптер LMX: audio.lm2:50269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50269)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_486b62bd6e9dc70e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_buffer_init`](../../docs/core_catalog/bindings/audio.lm2#L50018)

  **Форма вызова [`ma_resource_manager_data_buffer_init`](../../docs/core_catalog/bindings/audio.lm2#L50018):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_buffer_init(input_pResourceManager input_pFilePath input_flags input_pNotifications input_pDataBuffer)
  ```

  **Реализация в заголовке:** [miniaudio.h:71513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71513) · [Адаптер LMX: audio.lm2:50000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50000)

  Источник: [miniaudio.h:10575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10575) · [Адаптер LMX: audio.lm2:50000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50000) · [miniaudio.h:71513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71513) · [Адаптер LMX: audio.lm2:50000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50000)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_584b86f11b4e685e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_buffer_init_copy`](../../docs/core_catalog/bindings/audio.lm2#L50517)

  **Форма вызова [`ma_resource_manager_data_buffer_init_copy`](../../docs/core_catalog/bindings/audio.lm2#L50517):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_buffer_init_copy(input_pResourceManager input_pExistingDataBuffer input_pDataBuffer)
  ```

  **Реализация в заголовке:** [miniaudio.h:71537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71537) · [Адаптер LMX: audio.lm2:50504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50504)

  Источник: [miniaudio.h:10577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10577) · [Адаптер LMX: audio.lm2:50504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50504) · [miniaudio.h:10461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10461) · [Адаптер LMX: audio.lm2:50504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50504)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_82141192d22ca93d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_buffer_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L50595)

  buffer данных.

  **Форма вызова [`ma_resource_manager_data_buffer_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L50595):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_buffer_init_ex(input_pResourceManager input_pConfig input_pDataBuffer)
  ```

  **Реализация в заголовке:** [miniaudio.h:71508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71508) · [Адаптер LMX: audio.lm2:50580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50580)

  Источник: [miniaudio.h:10573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10573) · [Адаптер LMX: audio.lm2:50580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50580) · [miniaudio.h:10574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10574) · [Адаптер LMX: audio.lm2:50580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50580)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_4a952968086da918).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_buffer_init_w`](../../docs/core_catalog/bindings/audio.lm2#L50174)

  **Форма вызова [`ma_resource_manager_data_buffer_init_w`](../../docs/core_catalog/bindings/audio.lm2#L50174):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_buffer_init_w(input_pResourceManager input_pFilePath input_flags input_pNotifications input_pDataBuffer)
  ```

  **Реализация в заголовке:** [miniaudio.h:71525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71525) · [Адаптер LMX: audio.lm2:50156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50156)

  Источник: [miniaudio.h:10576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10576) · [Адаптер LMX: audio.lm2:50156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50156) · [miniaudio.h:71525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71525) · [Адаптер LMX: audio.lm2:50156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50156)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_2bf65335ee85e4e1).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_buffer_is_looping`](../../docs/core_catalog/bindings/audio.lm2#L52914)

  **Форма вызова [`ma_resource_manager_data_buffer_is_looping`](../../docs/core_catalog/bindings/audio.lm2#L52914):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_buffer_is_looping(input_pDataBuffer)
  ```

  **Реализация в заголовке:** [miniaudio.h:71885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71885) · [Адаптер LMX: audio.lm2:52908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52908)

  Источник: [miniaudio.h:10586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10586) · [Адаптер LMX: audio.lm2:52908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52908) · [miniaudio.h:10461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10461) · [Адаптер LMX: audio.lm2:52908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52908)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_2b2f27bd7674e0e3).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_buffer_result`](../../docs/core_catalog/bindings/audio.lm2#L52924)

  **Форма вызова [`ma_resource_manager_data_buffer_result`](../../docs/core_catalog/bindings/audio.lm2#L52924):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_buffer_result(input_pDataBuffer)
  ```

  **Реализация в заголовке:** [miniaudio.h:71871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71871) · [Адаптер LMX: audio.lm2:52918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52918)

  Источник: [miniaudio.h:10584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10584) · [Адаптер LMX: audio.lm2:52918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52918) · [miniaudio.h:10461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10461) · [Адаптер LMX: audio.lm2:52918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52918)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_d4cce65452e5b30e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_buffer_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L50200)

  **Форма вызова [`ma_resource_manager_data_buffer_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L50200):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_buffer_seek_to_pcm_frame(input_pDataBuffer input_frameIndex)
  ```

  **Реализация в заголовке:** [miniaudio.h:71747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71747) · [Адаптер LMX: audio.lm2:50192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50192)

  Источник: [miniaudio.h:10580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10580) · [Адаптер LMX: audio.lm2:50192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50192) · [miniaudio.h:71747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71747) · [Адаптер LMX: audio.lm2:50192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50192)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_7a81f647277a6523).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_buffer_set_looping`](../../docs/core_catalog/bindings/audio.lm2#L50187)

  **Форма вызова [`ma_resource_manager_data_buffer_set_looping`](../../docs/core_catalog/bindings/audio.lm2#L50187):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_buffer_set_looping(input_pDataBuffer input_isLooping)
  ```

  **Реализация в заголовке:** [miniaudio.h:71880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71880) · [Адаптер LMX: audio.lm2:50179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50179)

  Источник: [miniaudio.h:10585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10585) · [Адаптер LMX: audio.lm2:50179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50179) · [miniaudio.h:71880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71880) · [Адаптер LMX: audio.lm2:50179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50179)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_3a40dcd59dd67e82).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_buffer_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54306)

  **Форма вызова [`ma_resource_manager_data_buffer_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54306):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_buffer_uninit(input_pDataBuffer)
  ```

  **Реализация в заголовке:** [miniaudio.h:71569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71569) · [Адаптер LMX: audio.lm2:54300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54300)

  Источник: [miniaudio.h:10578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10578) · [Адаптер LMX: audio.lm2:54300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54300) · [miniaudio.h:10461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10461) · [Адаптер LMX: audio.lm2:54300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54300)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_9d4260b12c3df761).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_source_config_init`](../../docs/core_catalog/bindings/audio.lm2#L52342)

  **Форма вызова [`ma_resource_manager_data_source_config_init`](../../docs/core_catalog/bindings/audio.lm2#L52342):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_source_config_init()
  ```

  **Реализация в заголовке:** [miniaudio.h:70425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-70425) · [Адаптер LMX: audio.lm2:52337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52337)

  Источник: [miniaudio.h:10408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10408) · [Адаптер LMX: audio.lm2:52337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52337)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_d30cf2d0160740c5).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_source_get_available_frames`](../../docs/core_catalog/bindings/audio.lm2#L50356)

  **Форма вызова [`ma_resource_manager_data_source_get_available_frames`](../../docs/core_catalog/bindings/audio.lm2#L50356):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_source_get_available_frames(input_pDataSource input_pAvailableFrames)
  ```

  **Реализация в заголовке:** [miniaudio.h:73003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-73003) · [Адаптер LMX: audio.lm2:50348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50348)

  Источник: [miniaudio.h:10618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10618) · [Адаптер LMX: audio.lm2:50348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50348) · [miniaudio.h:73003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-73003) · [Адаптер LMX: audio.lm2:50348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50348)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8cd9f0ab16d15483).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_source_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50368)

  **Форма вызова [`ma_resource_manager_data_source_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50368):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_source_get_cursor_in_pcm_frames(input_pDataSource input_pCursor)
  ```

  **Реализация в заголовке:** [miniaudio.h:72938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72938) · [Адаптер LMX: audio.lm2:50360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50360)

  Источник: [miniaudio.h:10613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10613) · [Адаптер LMX: audio.lm2:50360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50360) · [miniaudio.h:72938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72938) · [Адаптер LMX: audio.lm2:50360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50360)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_9d08fb4be25ad92b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_source_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L50343)

  **Форма вызова [`ma_resource_manager_data_source_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L50343):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_source_get_data_format(input_pDataSource input_pFormat input_pChannels input_pSampleRate input_pChannelMap input_channelMapCap)
  ```

  **Реализация в заголовке:** [miniaudio.h:72925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72925) · [Адаптер LMX: audio.lm2:50327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50327)

  Источник: [miniaudio.h:10612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10612) · [Адаптер LMX: audio.lm2:50327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50327) · [miniaudio.h:72925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72925) · [Адаптер LMX: audio.lm2:50327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50327)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_aaf785cdb82bdd14).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_source_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50380)

  **Форма вызова [`ma_resource_manager_data_source_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50380):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_source_get_length_in_pcm_frames(input_pDataSource input_pLength)
  ```

  **Реализация в заголовке:** [miniaudio.h:72951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72951) · [Адаптер LMX: audio.lm2:50372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50372)

  Источник: [miniaudio.h:10614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10614) · [Адаптер LMX: audio.lm2:50372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50372) · [miniaudio.h:10510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10510) · [Адаптер LMX: audio.lm2:50372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50372)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_d53fc4438fbefbed).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_source_init`](../../docs/core_catalog/bindings/audio.lm2#L49972)

  **Форма вызова [`ma_resource_manager_data_source_init`](../../docs/core_catalog/bindings/audio.lm2#L49972):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_source_init(input_pResourceManager input_pName input_flags input_pNotifications input_pDataSource)
  ```

  **Реализация в заголовке:** [miniaudio.h:72805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72805) · [Адаптер LMX: audio.lm2:49954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49954)

  Источник: [miniaudio.h:10606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10606) · [Адаптер LMX: audio.lm2:49954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49954) · [miniaudio.h:72805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72805) · [Адаптер LMX: audio.lm2:49954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49954)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_cc955d8696cb52b4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_source_init_copy`](../../docs/core_catalog/bindings/audio.lm2#L50575)

  **Форма вызова [`ma_resource_manager_data_source_init_copy`](../../docs/core_catalog/bindings/audio.lm2#L50575):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_source_init_copy(input_pResourceManager input_pExistingDataSource input_pDataSource)
  ```

  **Реализация в заголовке:** [miniaudio.h:72829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72829) · [Адаптер LMX: audio.lm2:50562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50562)

  Источник: [miniaudio.h:10608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10608) · [Адаптер LMX: audio.lm2:50562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50562) · [miniaudio.h:10510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10510) · [Адаптер LMX: audio.lm2:50562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50562)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_4fcf3d9812fb8d6f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_source_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L50557)

  Источники данных.

  **Форма вызова [`ma_resource_manager_data_source_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L50557):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_source_init_ex(input_pResourceManager input_pConfig input_pDataSource)
  ```

  **Реализация в заголовке:** [miniaudio.h:72788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72788) · [Адаптер LMX: audio.lm2:50542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50542)

  Источник: [miniaudio.h:10604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10604) · [Адаптер LMX: audio.lm2:50542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50542) · [miniaudio.h:10605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10605) · [Адаптер LMX: audio.lm2:50542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50542)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_972e2253ec334bb5).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_source_init_w`](../../docs/core_catalog/bindings/audio.lm2#L50128)

  **Форма вызова [`ma_resource_manager_data_source_init_w`](../../docs/core_catalog/bindings/audio.lm2#L50128):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_source_init_w(input_pResourceManager input_pName input_flags input_pNotifications input_pDataSource)
  ```

  **Реализация в заголовке:** [miniaudio.h:72817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72817) · [Адаптер LMX: audio.lm2:50110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50110)

  Источник: [miniaudio.h:10607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10607) · [Адаптер LMX: audio.lm2:50110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50110) · [miniaudio.h:72817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72817) · [Адаптер LMX: audio.lm2:50110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50110)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_90e31d07def79f5d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_source_is_looping`](../../docs/core_catalog/bindings/audio.lm2#L52935)

  **Форма вызова [`ma_resource_manager_data_source_is_looping`](../../docs/core_catalog/bindings/audio.lm2#L52935):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_source_is_looping(input_pDataSource)
  ```

  **Реализация в заголовке:** [miniaudio.h:72990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72990) · [Адаптер LMX: audio.lm2:52929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52929)

  Источник: [miniaudio.h:10617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10617) · [Адаптер LMX: audio.lm2:52929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52929) · [miniaudio.h:10510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10510) · [Адаптер LMX: audio.lm2:52929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52929)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_6010f2eddf1bf98f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_source_result`](../../docs/core_catalog/bindings/audio.lm2#L52945)

  **Форма вызова [`ma_resource_manager_data_source_result`](../../docs/core_catalog/bindings/audio.lm2#L52945):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_source_result(input_pDataSource)
  ```

  **Реализация в заголовке:** [miniaudio.h:72964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72964) · [Адаптер LMX: audio.lm2:52939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52939)

  Источник: [miniaudio.h:10615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10615) · [Адаптер LMX: audio.lm2:52939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52939) · [miniaudio.h:10510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10510) · [Адаптер LMX: audio.lm2:52939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52939)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_69648de60145e242).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_source_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L50303)

  **Форма вызова [`ma_resource_manager_data_source_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L50303):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_source_seek_to_pcm_frame(input_pDataSource input_frameIndex)
  ```

  **Реализация в заголовке:** [miniaudio.h:72886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72886) · [Адаптер LMX: audio.lm2:50295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50295)

  Источник: [miniaudio.h:10611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10611) · [Адаптер LMX: audio.lm2:50295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50295) · [miniaudio.h:72886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72886) · [Адаптер LMX: audio.lm2:50295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50295)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8c7204d312976b6f).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_source_set_looping`](../../docs/core_catalog/bindings/audio.lm2#L50290)

  **Форма вызова [`ma_resource_manager_data_source_set_looping`](../../docs/core_catalog/bindings/audio.lm2#L50290):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_source_set_looping(input_pDataSource input_isLooping)
  ```

  **Реализация в заголовке:** [miniaudio.h:72977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72977) · [Адаптер LMX: audio.lm2:50282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50282)

  Источник: [miniaudio.h:10616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10616) · [Адаптер LMX: audio.lm2:50282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50282) · [miniaudio.h:72977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72977) · [Адаптер LMX: audio.lm2:50282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50282)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_32837f086fdfb43c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_source_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54317)

  **Форма вызова [`ma_resource_manager_data_source_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54317):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_source_uninit(input_pDataSource)
  ```

  **Реализация в заголовке:** [miniaudio.h:72854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72854) · [Адаптер LMX: audio.lm2:54311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54311)

  Источник: [miniaudio.h:10609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10609) · [Адаптер LMX: audio.lm2:54311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54311) · [miniaudio.h:10510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10510) · [Адаптер LMX: audio.lm2:54311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54311)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_e19a969330878cfb).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_stream_get_available_frames`](../../docs/core_catalog/bindings/audio.lm2#L50459)

  **Форма вызова [`ma_resource_manager_data_stream_get_available_frames`](../../docs/core_catalog/bindings/audio.lm2#L50459):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_stream_get_available_frames(input_pDataStream input_pAvailableFrames)
  ```

  **Реализация в заголовке:** [miniaudio.h:72730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72730) · [Адаптер LMX: audio.lm2:50451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50451)

  Источник: [miniaudio.h:10602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10602) · [Адаптер LMX: audio.lm2:50451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50451) · [miniaudio.h:72730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72730) · [Адаптер LMX: audio.lm2:50451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50451)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f8f8a85b18ba1bef).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_stream_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50471)

  **Форма вызова [`ma_resource_manager_data_stream_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50471):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_stream_get_cursor_in_pcm_frames(input_pDataStream input_pCursor)
  ```

  **Реализация в заголовке:** [miniaudio.h:72640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72640) · [Адаптер LMX: audio.lm2:50463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50463)

  Источник: [miniaudio.h:10597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10597) · [Адаптер LMX: audio.lm2:50463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50463) · [miniaudio.h:72640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72640) · [Адаптер LMX: audio.lm2:50463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50463)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a666bbf6686c5697).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_stream_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L50446)

  **Форма вызова [`ma_resource_manager_data_stream_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L50446):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_stream_get_data_format(input_pDataStream input_pFormat input_pChannels input_pSampleRate input_pChannelMap input_channelMapCap)
  ```

  **Реализация в заголовке:** [miniaudio.h:72604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72604) · [Адаптер LMX: audio.lm2:50430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50430)

  Источник: [miniaudio.h:10596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10596) · [Адаптер LMX: audio.lm2:50430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50430) · [miniaudio.h:72604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72604) · [Адаптер LMX: audio.lm2:50430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50430)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_2499bdaaca76daa9).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_stream_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50483)

  **Форма вызова [`ma_resource_manager_data_stream_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50483):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_stream_get_length_in_pcm_frames(input_pDataStream input_pLength)
  ```

  **Реализация в заголовке:** [miniaudio.h:72672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72672) · [Адаптер LMX: audio.lm2:50475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50475)

  Источник: [miniaudio.h:10598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10598) · [Адаптер LMX: audio.lm2:50475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50475) · [miniaudio.h:10482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10482) · [Адаптер LMX: audio.lm2:50475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50475)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_4f7bcc5bbda4a5c5).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_stream_init`](../../docs/core_catalog/bindings/audio.lm2#L49995)

  **Форма вызова [`ma_resource_manager_data_stream_init`](../../docs/core_catalog/bindings/audio.lm2#L49995):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_stream_init(input_pResourceManager input_pFilePath input_flags input_pNotifications input_pDataStream)
  ```

  **Реализация в заголовке:** [miniaudio.h:72239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72239) · [Адаптер LMX: audio.lm2:49977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49977)

  Источник: [miniaudio.h:10591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10591) · [Адаптер LMX: audio.lm2:49977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49977) · [miniaudio.h:72239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72239) · [Адаптер LMX: audio.lm2:49977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49977)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_92c05683a582090c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_stream_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L50537)

  stream данных.

  **Форма вызова [`ma_resource_manager_data_stream_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L50537):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_stream_init_ex(input_pResourceManager input_pConfig input_pDataStream)
  ```

  **Реализация в заголовке:** [miniaudio.h:72102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72102) · [Адаптер LMX: audio.lm2:50522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50522)

  Источник: [miniaudio.h:10589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10589) · [Адаптер LMX: audio.lm2:50522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50522) · [miniaudio.h:10590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10590) · [Адаптер LMX: audio.lm2:50522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50522)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_7b61d3f476daaebf).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_stream_init_w`](../../docs/core_catalog/bindings/audio.lm2#L50151)

  **Форма вызова [`ma_resource_manager_data_stream_init_w`](../../docs/core_catalog/bindings/audio.lm2#L50151):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_stream_init_w(input_pResourceManager input_pFilePath input_flags input_pNotifications input_pDataStream)
  ```

  **Реализация в заголовке:** [miniaudio.h:72251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72251) · [Адаптер LMX: audio.lm2:50133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50133)

  Источник: [miniaudio.h:10592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10592) · [Адаптер LMX: audio.lm2:50133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50133) · [miniaudio.h:72251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72251) · [Адаптер LMX: audio.lm2:50133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50133)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_7c3ac67f0bb20a77).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_stream_is_looping`](../../docs/core_catalog/bindings/audio.lm2#L52957)

  **Форма вызова [`ma_resource_manager_data_stream_is_looping`](../../docs/core_catalog/bindings/audio.lm2#L52957):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_stream_is_looping(input_pDataStream)
  ```

  **Реализация в заголовке:** [miniaudio.h:72721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72721) · [Адаптер LMX: audio.lm2:52950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52950)

  Источник: [miniaudio.h:10601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10601) · [Адаптер LMX: audio.lm2:52950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52950) · [miniaudio.h:10482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10482) · [Адаптер LMX: audio.lm2:52950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52950)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_70bf22e303211ef7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_stream_result`](../../docs/core_catalog/bindings/audio.lm2#L52968)

  **Форма вызова [`ma_resource_manager_data_stream_result`](../../docs/core_catalog/bindings/audio.lm2#L52968):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_stream_result(input_pDataStream)
  ```

  **Реализация в заголовке:** [miniaudio.h:72707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72707) · [Адаптер LMX: audio.lm2:52961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52961)

  Источник: [miniaudio.h:10599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10599) · [Адаптер LMX: audio.lm2:52961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52961) · [miniaudio.h:10482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10482) · [Адаптер LMX: audio.lm2:52961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52961)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_911e9d75461c84ca).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_stream_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L50406)

  **Форма вызова [`ma_resource_manager_data_stream_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L50406):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_stream_seek_to_pcm_frame(input_pDataStream input_frameIndex)
  ```

  **Реализация в заголовке:** [miniaudio.h:72548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72548) · [Адаптер LMX: audio.lm2:50398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50398)

  Источник: [miniaudio.h:10595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10595) · [Адаптер LMX: audio.lm2:50398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50398) · [miniaudio.h:72548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72548) · [Адаптер LMX: audio.lm2:50398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50398)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_2ab300db27e61655).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_stream_set_looping`](../../docs/core_catalog/bindings/audio.lm2#L50393)

  **Форма вызова [`ma_resource_manager_data_stream_set_looping`](../../docs/core_catalog/bindings/audio.lm2#L50393):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_stream_set_looping(input_pDataStream input_isLooping)
  ```

  **Реализация в заголовке:** [miniaudio.h:72716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72716) · [Адаптер LMX: audio.lm2:50385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50385)

  Источник: [miniaudio.h:10600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10600) · [Адаптер LMX: audio.lm2:50385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50385) · [miniaudio.h:72716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72716) · [Адаптер LMX: audio.lm2:50385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50385)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5451d521e89c6f50).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_stream_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54328)

  **Форма вызова [`ma_resource_manager_data_stream_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54328):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_stream_uninit(input_pDataStream)
  ```

  **Реализация в заголовке:** [miniaudio.h:72263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72263) · [Адаптер LMX: audio.lm2:54322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54322)

  Источник: [miniaudio.h:10593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10593) · [Адаптер LMX: audio.lm2:54322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54322) · [miniaudio.h:10482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10482) · [Адаптер LMX: audio.lm2:54322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54322)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_cb38ce55b7f59d6f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_get_log`](../../docs/core_catalog/bindings/audio.lm2#L54285)

  **Форма вызова [`ma_resource_manager_get_log`](../../docs/core_catalog/bindings/audio.lm2#L54285):**

  ```lm2
  audio\miniaudio\ma_resource_manager_get_log(input_pResourceManager)
  ```

  **Реализация в заголовке:** [miniaudio.h:70414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-70414) · [Адаптер LMX: audio.lm2:54278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54278)

  Источник: [miniaudio.h:10559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10559) · [Адаптер LMX: audio.lm2:54278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54278) · [miniaudio.h:10543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10543) · [Адаптер LMX: audio.lm2:54278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54278)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_c2a42dc8df694861).

  **По теме:** [DevDocs: log (связанная операция C)](https://devdocs.io/c/numeric/math/log) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_init`](../../docs/core_catalog/bindings/audio.lm2#L45949)

  Иниц.

  **Форма вызова [`ma_resource_manager_init`](../../docs/core_catalog/bindings/audio.lm2#L45949):**

  ```lm2
  audio\miniaudio\ma_resource_manager_init(input_pConfig input_pResourceManager)
  ```

  **Реализация в заголовке:** [miniaudio.h:70211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-70211) · [Адаптер LMX: audio.lm2:45937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45937)

  Источник: [miniaudio.h:10556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10556) · [Адаптер LMX: audio.lm2:45937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45937) · [miniaudio.h:10557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10557) · [Адаптер LMX: audio.lm2:45937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45937)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_04b4f340837b9a69).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_next_job`](../../docs/core_catalog/bindings/audio.lm2#L50610)

  **Форма вызова [`ma_resource_manager_next_job`](../../docs/core_catalog/bindings/audio.lm2#L50610):**

  ```lm2
  audio\miniaudio\ma_resource_manager_next_job(input_pResourceManager input_pJob)
  ```

  **Реализация в заголовке:** [miniaudio.h:73038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-73038) · [Адаптер LMX: audio.lm2:50600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50600)

  Источник: [miniaudio.h:10623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10623) · [Адаптер LMX: audio.lm2:50600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50600) · [miniaudio.h:73038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-73038) · [Адаптер LMX: audio.lm2:50600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50600)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5a4edfdafda53281).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_pipeline_notifications_init`](../../docs/core_catalog/bindings/audio.lm2#L52350)

  **Форма вызова [`ma_resource_manager_pipeline_notifications_init`](../../docs/core_catalog/bindings/audio.lm2#L52350):**

  ```lm2
  audio\miniaudio\ma_resource_manager_pipeline_notifications_init()
  ```

  **Реализация в заголовке:** [miniaudio.h:69537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-69537) · [Адаптер LMX: audio.lm2:52345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52345)

  Источник: [miniaudio.h:10355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10355) · [Адаптер LMX: audio.lm2:52345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52345)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_716603b2b9a362f8).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_post_job`](../../docs/core_catalog/bindings/audio.lm2#L50499)

  Управление работой.

  **Форма вызова [`ma_resource_manager_post_job`](../../docs/core_catalog/bindings/audio.lm2#L50499):**

  ```lm2
  audio\miniaudio\ma_resource_manager_post_job(input_pResourceManager input_pJob)
  ```

  **Реализация в заголовке:** [miniaudio.h:73023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-73023) · [Адаптер LMX: audio.lm2:50488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50488)

  Источник: [miniaudio.h:10620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10620) · [Адаптер LMX: audio.lm2:50488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50488) · [miniaudio.h:10621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10621) · [Адаптер LMX: audio.lm2:50488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50488)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_3f820209b455a76b).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_post_job_quit`](../../docs/core_catalog/bindings/audio.lm2#L54265)

  Помощник для размещения информации об увольнении.

  **Форма вызова [`ma_resource_manager_post_job_quit`](../../docs/core_catalog/bindings/audio.lm2#L54265):**

  ```lm2
  audio\miniaudio\ma_resource_manager_post_job_quit(input_pResourceManager)
  ```

  **Реализация в заголовке:** [miniaudio.h:73032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-73032) · [Адаптер LMX: audio.lm2:54257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54257)

  Источник: [miniaudio.h:10622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10622) · [Адаптер LMX: audio.lm2:54257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54257) · [miniaudio.h:10543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10543) · [Адаптер LMX: audio.lm2:54257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54257)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_422648fd7a20aaf0).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_process_job`](../../docs/core_catalog/bindings/audio.lm2#L50620)

  устарел. Используйте ma_job_process(). Будет удалено в версии 0.12.

  **Форма вызова [`ma_resource_manager_process_job`](../../docs/core_catalog/bindings/audio.lm2#L50620):**

  ```lm2
  audio\miniaudio\ma_resource_manager_process_job(input_pResourceManager input_pJob)
  ```

  **Реализация в заголовке:** [miniaudio.h:73652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-73652) · [Адаптер LMX: audio.lm2:50600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50600)

  Источник: [miniaudio.h:10624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10624) · [Адаптер LMX: audio.lm2:50600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50600) · [miniaudio.h:73652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-73652) · [Адаптер LMX: audio.lm2:50600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50600)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_3369cfde910de98a).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_process_next_job`](../../docs/core_catalog/bindings/audio.lm2#L54274)

  Возвращает MA_CANCELLED, если найдено задание MA_JOB_TYPE_QUIT. В неблокирующем режиме возвращает MA_NO_DATA_AVAILABLE, если доступных заданий нет.

  **Форма вызова [`ma_resource_manager_process_next_job`](../../docs/core_catalog/bindings/audio.lm2#L54274):**

  ```lm2
  audio\miniaudio\ma_resource_manager_process_next_job(input_pResourceManager)
  ```

  **Реализация в заголовке:** [miniaudio.h:73661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-73661) · [Адаптер LMX: audio.lm2:54257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54257)

  Источник: [miniaudio.h:10625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10625) · [Адаптер LMX: audio.lm2:54257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54257) · [miniaudio.h:10543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10543) · [Адаптер LMX: audio.lm2:54257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54257)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_ff164d7342f5fe3d).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_register_file`](../../docs/core_catalog/bindings/audio.lm2#L49949)

  Регистрация.

  **Форма вызова [`ma_resource_manager_register_file`](../../docs/core_catalog/bindings/audio.lm2#L49949):**

  ```lm2
  audio\miniaudio\ma_resource_manager_register_file(input_pResourceManager input_pFilePath input_flags)
  ```

  **Реализация в заголовке:** [miniaudio.h:71945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71945) · [Адаптер LMX: audio.lm2:49936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49936)

  Источник: [miniaudio.h:10561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10561) · [Адаптер LMX: audio.lm2:49936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49936) · [miniaudio.h:10562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10562) · [Адаптер LMX: audio.lm2:49936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49936)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_ee14d0e7c4e4e796).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_register_file_w`](../../docs/core_catalog/bindings/audio.lm2#L50105)

  **Форма вызова [`ma_resource_manager_register_file_w`](../../docs/core_catalog/bindings/audio.lm2#L50105):**

  ```lm2
  audio\miniaudio\ma_resource_manager_register_file_w(input_pResourceManager input_pFilePath input_flags)
  ```

  **Реализация в заголовке:** [miniaudio.h:71950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71950) · [Адаптер LMX: audio.lm2:50093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50093)

  Источник: [miniaudio.h:10563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10563) · [Адаптер LMX: audio.lm2:50093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50093) · [miniaudio.h:71950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71950) · [Адаптер LMX: audio.lm2:50093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50093)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_87ce44418ca47515).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54295)

  **Форма вызова [`ma_resource_manager_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54295):**

  ```lm2
  audio\miniaudio\ma_resource_manager_uninit(input_pResourceManager)
  ```

  **Реализация в заголовке:** [miniaudio.h:70359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-70359) · [Адаптер LMX: audio.lm2:54289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54289)

  Источник: [miniaudio.h:10558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10558) · [Адаптер LMX: audio.lm2:54289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54289) · [miniaudio.h:10543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10543) · [Адаптер LMX: audio.lm2:54289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54289)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8d9f4ccd588c1cbe).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_unregister_data`](../../docs/core_catalog/bindings/audio.lm2#L49886)

  **Форма вызова [`ma_resource_manager_unregister_data`](../../docs/core_catalog/bindings/audio.lm2#L49886):**

  ```lm2
  audio\miniaudio\ma_resource_manager_unregister_data(input_pResourceManager input_pName)
  ```

  **Реализация в заголовке:** [miniaudio.h:72016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72016) · [Адаптер LMX: audio.lm2:49877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49877)

  Источник: [miniaudio.h:10570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10570) · [Адаптер LMX: audio.lm2:49877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49877) · [miniaudio.h:72016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72016) · [Адаптер LMX: audio.lm2:49877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49877)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5dd0752cf6fb4cd9).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_unregister_data_w`](../../docs/core_catalog/bindings/audio.lm2#L50045)

  **Форма вызова [`ma_resource_manager_unregister_data_w`](../../docs/core_catalog/bindings/audio.lm2#L50045):**

  ```lm2
  audio\miniaudio\ma_resource_manager_unregister_data_w(input_pResourceManager input_pName)
  ```

  **Реализация в заголовке:** [miniaudio.h:72021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72021) · [Адаптер LMX: audio.lm2:50036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50036)

  Источник: [miniaudio.h:10571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10571) · [Адаптер LMX: audio.lm2:50036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50036) · [miniaudio.h:72021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72021) · [Адаптер LMX: audio.lm2:50036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50036)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_744d869d0bcdd49f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_unregister_file`](../../docs/core_catalog/bindings/audio.lm2#L49873)

  **Форма вызова [`ma_resource_manager_unregister_file`](../../docs/core_catalog/bindings/audio.lm2#L49873):**

  ```lm2
  audio\miniaudio\ma_resource_manager_unregister_file(input_pResourceManager input_pFilePath)
  ```

  **Реализация в заголовке:** [miniaudio.h:72006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72006) · [Адаптер LMX: audio.lm2:49864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49864)

  Источник: [miniaudio.h:10568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10568) · [Адаптер LMX: audio.lm2:49864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49864) · [miniaudio.h:72006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72006) · [Адаптер LMX: audio.lm2:49864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49864)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_bca7437f1af651fe).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_unregister_file_w`](../../docs/core_catalog/bindings/audio.lm2#L50032)

  **Форма вызова [`ma_resource_manager_unregister_file_w`](../../docs/core_catalog/bindings/audio.lm2#L50032):**

  ```lm2
  audio\miniaudio\ma_resource_manager_unregister_file_w(input_pResourceManager input_pFilePath)
  ```

  **Реализация в заголовке:** [miniaudio.h:72011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72011) · [Адаптер LMX: audio.lm2:50023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50023)

  Источник: [miniaudio.h:10569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10569) · [Адаптер LMX: audio.lm2:50023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50023) · [miniaudio.h:72011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72011) · [Адаптер LMX: audio.lm2:50023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50023)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_12267d315e02d9d9).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
