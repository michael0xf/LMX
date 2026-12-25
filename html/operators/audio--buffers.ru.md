# Буферы и источники данных

Буферы и источники данных — библиотеки cute_sound и miniaudio.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `audio`.

Источник данных предоставляет PCM через общий интерфейс чтения и позиционирования. Обычный буфер хранит готовые кадры, кольцевой буфер связывает производителя и потребителя, а менеджер ресурсов управляет загруженными и потоковыми источниками.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| cute_sound | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L883) | Загрузка звуковых источников, воспроизведение и микширование через объекты движка. |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L39572) | Создание аудиоустройств и обработка PCM с явным владением. |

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

- [`audio.ma_paged_audio_buffer_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46801)

  Возвращает MA_AT_END, если доступных страниц больше нет.

  **Форма вызова [`ma_paged_audio_buffer_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46801):**

  ```lm2
  audio.miniaudio\ma_paged_audio_buffer_read_pcm_frames(input_pPagedAudioBuffer input_pFramesOut input_frameCount input_pFramesRead)
  ```

  **Реализация в заголовке:** [miniaudio.h:60977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60977) · [LMX adapter: audio.lm2:46786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46786)

  Источник: [miniaudio.h:6017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6017) · [LMX adapter: audio.lm2:46786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46786) · [miniaudio.h:60977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60977) · [LMX adapter: audio.lm2:46786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46786)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_e174c0ceb881c8ce).

  <a id="reading-method-capi_e174c0ceb881c8ce"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_audio_buffer_alloc_and_init`](../../docs/core_catalog/bindings/audio.lm2#L41397)

  Всегда копирует данные. В противном случае использовать это значение не имеет смысла. Используйте ma_audio_buffer_uninit_and_free() для отмены инициализации.

  **Форма вызова [`ma_audio_buffer_alloc_and_init`](../../docs/core_catalog/bindings/audio.lm2#L41397):**

  ```lm2
  audio.miniaudio\ma_audio_buffer_alloc_and_init(input_pConfig input_ppAudioBuffer)
  ```

  **Реализация в заголовке:** [miniaudio.h:60570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60570) · [LMX adapter: audio.lm2:41386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41386)

  Источник: [miniaudio.h:5947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5947) · [LMX adapter: audio.lm2:41386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41386) · [miniaudio.h:60570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60570) · [LMX adapter: audio.lm2:41386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41386)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_6888888d346f1c09).

  <a id="reading-method-capi_6888888d346f1c09"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_audio_buffer_at_end`](../../docs/core_catalog/bindings/audio.lm2#L49761)

  **Форма вызова [`ma_audio_buffer_at_end`](../../docs/core_catalog/bindings/audio.lm2#L49761):**

  ```lm2
  audio.miniaudio\ma_audio_buffer_at_end(input_pAudioBuffer)
  ```

  **Реализация в заголовке:** [miniaudio.h:60673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60673) · [LMX adapter: audio.lm2:49755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49755)

  Источник: [miniaudio.h:5954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5954) · [LMX adapter: audio.lm2:49755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49755) · [miniaudio.h:60673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60673) · [LMX adapter: audio.lm2:49755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49755)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a6155d2f4b49b502).

  <a id="reading-method-capi_a6155d2f4b49b502"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_audio_buffer_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40555)

  **Форма вызова [`ma_audio_buffer_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40555):**

  ```lm2
  audio.miniaudio\ma_audio_buffer_config_init(input_format input_channels input_sizeInFrames input_pData input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [miniaudio.h:60470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60470) · [LMX adapter: audio.lm2:40541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40541)

  Источник: [miniaudio.h:5935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5935) · [LMX adapter: audio.lm2:40541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40541) · [miniaudio.h:60470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60470) · [LMX adapter: audio.lm2:40541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40541)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_ab3abfe48b476b12).

  <a id="reading-method-capi_ab3abfe48b476b12"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_audio_buffer_get_available_frames`](../../docs/core_catalog/bindings/audio.lm2#L41410)

  **Форма вызова [`ma_audio_buffer_get_available_frames`](../../docs/core_catalog/bindings/audio.lm2#L41410):**

  ```lm2
  audio.miniaudio\ma_audio_buffer_get_available_frames(input_pAudioBuffer input_pAvailableFrames)
  ```

  **Реализация в заголовке:** [miniaudio.h:60700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60700) · [LMX adapter: audio.lm2:41402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41402)

  Источник: [miniaudio.h:5957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5957) · [LMX adapter: audio.lm2:41402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41402) · [miniaudio.h:60700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60700) · [LMX adapter: audio.lm2:41402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41402)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_edf950815d6cb7f8).

  <a id="reading-method-capi_edf950815d6cb7f8"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_audio_buffer_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L41422)

  **Форма вызова [`ma_audio_buffer_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L41422):**

  ```lm2
  audio.miniaudio\ma_audio_buffer_get_cursor_in_pcm_frames(input_pAudioBuffer input_pCursor)
  ```

  **Реализация в заголовке:** [miniaudio.h:60682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60682) · [LMX adapter: audio.lm2:41414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41414)

  Источник: [miniaudio.h:5955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5955) · [LMX adapter: audio.lm2:41414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41414) · [miniaudio.h:60682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60682) · [LMX adapter: audio.lm2:41414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41414)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_99b57655e3891dd6).

  <a id="reading-method-capi_99b57655e3891dd6"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_audio_buffer_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L41434)

  **Форма вызова [`ma_audio_buffer_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L41434):**

  ```lm2
  audio.miniaudio\ma_audio_buffer_get_length_in_pcm_frames(input_pAudioBuffer input_pLength)
  ```

  <a id="worked-capi_b126f52c94bace0f"></a>
  **Пример на LMX · `ma_audio_buffer_get_length_in_pcm_frames`**

  В стереобуфере записано 960 отсчётов. В каждом кадре по одному отсчёту левого и правого каналов.

  ```lm2
  BufferFrames:
      const: sound :@audio.miniaudio\ma_audio_buffer
      frames :@audio.miniaudio\ma_uint64
      return: audio.miniaudio\ma_result
      run:
          return: audio.miniaudio\ma_audio_buffer_get_length_in_pcm_frames(sound frames)
  ```

  При коде 0 в поле длины получим 480 кадров.

  **Реализация в заголовке:** [miniaudio.h:60691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60691) · [LMX adapter: audio.lm2:41426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41426)

  Источник: [miniaudio.h:5956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5956) · [LMX adapter: audio.lm2:41426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41426) · [miniaudio.h:60691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60691) · [LMX adapter: audio.lm2:41426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41426)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_b126f52c94bace0f).

  <a id="reading-method-capi_b126f52c94bace0f"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_audio_buffer_init`](../../docs/core_catalog/bindings/audio.lm2#L41373)

  **Форма вызова [`ma_audio_buffer_init`](../../docs/core_catalog/bindings/audio.lm2#L41373):**

  ```lm2
  audio.miniaudio\ma_audio_buffer_init(input_pConfig input_pAudioBuffer)
  ```

  **Реализация в заголовке:** [miniaudio.h:60560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60560) · [LMX adapter: audio.lm2:41364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41364)

  Источник: [miniaudio.h:5945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5945) · [LMX adapter: audio.lm2:41364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41364) · [miniaudio.h:60560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60560) · [LMX adapter: audio.lm2:41364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41364)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_31690e9cc7cb1311).

  <a id="reading-method-capi_31690e9cc7cb1311"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_audio_buffer_init_copy`](../../docs/core_catalog/bindings/audio.lm2#L41381)

  **Форма вызова [`ma_audio_buffer_init_copy`](../../docs/core_catalog/bindings/audio.lm2#L41381):**

  ```lm2
  audio.miniaudio\ma_audio_buffer_init_copy(input_pConfig input_pAudioBuffer)
  ```

  **Реализация в заголовке:** [miniaudio.h:60565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60565) · [LMX adapter: audio.lm2:41364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41364)

  Источник: [miniaudio.h:5946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5946) · [LMX adapter: audio.lm2:41364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41364) · [miniaudio.h:60565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60565) · [LMX adapter: audio.lm2:41364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41364)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_4eb5add87f0087e1).

  <a id="reading-method-capi_4eb5add87f0087e1"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_audio_buffer_map`](../../docs/core_catalog/bindings/audio.lm2#L43978)

  **Форма вызова [`ma_audio_buffer_map`](../../docs/core_catalog/bindings/audio.lm2#L43978):**

  ```lm2
  audio.miniaudio\ma_audio_buffer_map(input_pAudioBuffer input_ppFramesOut input_pFrameCount)
  ```

  **Реализация в заголовке:** [miniaudio.h:60647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60647) · [LMX adapter: audio.lm2:43967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43967)

  Источник: [miniaudio.h:5952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5952) · [LMX adapter: audio.lm2:43967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43967) · [miniaudio.h:60647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60647) · [LMX adapter: audio.lm2:43967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43967)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_b3ac6f495583f9c1).

  <a id="reading-method-capi_b3ac6f495583f9c1"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_audio_buffer_ref_at_end`](../../docs/core_catalog/bindings/audio.lm2#L49772)

  **Форма вызова [`ma_audio_buffer_ref_at_end`](../../docs/core_catalog/bindings/audio.lm2#L49772):**

  ```lm2
  audio.miniaudio\ma_audio_buffer_ref_at_end(input_pAudioBufferRef)
  ```

  **Реализация в заголовке:** [miniaudio.h:60403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60403) · [LMX adapter: audio.lm2:49766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49766)

  Источник: [miniaudio.h:5918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5918) · [LMX adapter: audio.lm2:49766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49766) · [miniaudio.h:60403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60403) · [LMX adapter: audio.lm2:49766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49766)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8d49301f8e96c201).

  <a id="reading-method-capi_8d49301f8e96c201"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_audio_buffer_ref_get_available_frames`](../../docs/core_catalog/bindings/audio.lm2#L41447)

  **Форма вызова [`ma_audio_buffer_ref_get_available_frames`](../../docs/core_catalog/bindings/audio.lm2#L41447):**

  ```lm2
  audio.miniaudio\ma_audio_buffer_ref_get_available_frames(input_pAudioBufferRef input_pAvailableFrames)
  ```

  **Реализация в заголовке:** [miniaudio.h:60446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60446) · [LMX adapter: audio.lm2:41439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41439)

  Источник: [miniaudio.h:5921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5921) · [LMX adapter: audio.lm2:41439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41439) · [miniaudio.h:60446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60446) · [LMX adapter: audio.lm2:41439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41439)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_40ed8b84bc60f4e8).

  <a id="reading-method-capi_40ed8b84bc60f4e8"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_audio_buffer_ref_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L41459)

  **Форма вызова [`ma_audio_buffer_ref_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L41459):**

  ```lm2
  audio.miniaudio\ma_audio_buffer_ref_get_cursor_in_pcm_frames(input_pAudioBufferRef input_pCursor)
  ```

  **Реализация в заголовке:** [miniaudio.h:60412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60412) · [LMX adapter: audio.lm2:41451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41451)

  Источник: [miniaudio.h:5919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5919) · [LMX adapter: audio.lm2:41451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41451) · [miniaudio.h:60412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60412) · [LMX adapter: audio.lm2:41451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41451)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_37e0ae4e7406de3a).

  <a id="reading-method-capi_37e0ae4e7406de3a"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_audio_buffer_ref_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L41471)

  **Форма вызова [`ma_audio_buffer_ref_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L41471):**

  ```lm2
  audio.miniaudio\ma_audio_buffer_ref_get_length_in_pcm_frames(input_pAudioBufferRef input_pLength)
  ```

  **Реализация в заголовке:** [miniaudio.h:60429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60429) · [LMX adapter: audio.lm2:41463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41463)

  Источник: [miniaudio.h:5920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5920) · [LMX adapter: audio.lm2:41463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41463) · [miniaudio.h:60429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60429) · [LMX adapter: audio.lm2:41463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41463)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_183c114d6e77d1bb).

  <a id="reading-method-capi_183c114d6e77d1bb"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_audio_buffer_ref_init`](../../docs/core_catalog/bindings/audio.lm2#L40130)

  **Форма вызова [`ma_audio_buffer_ref_init`](../../docs/core_catalog/bindings/audio.lm2#L40130):**

  ```lm2
  audio.miniaudio\ma_audio_buffer_ref_init(input_format input_channels input_pData input_sizeInFrames input_pAudioBufferRef)
  ```

  **Реализация в заголовке:** [miniaudio.h:60243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60243) · [LMX adapter: audio.lm2:40116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40116)

  Источник: [miniaudio.h:5911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5911) · [LMX adapter: audio.lm2:40116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40116) · [miniaudio.h:60243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60243) · [LMX adapter: audio.lm2:40116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40116)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_dcde4e4616583748).

  <a id="reading-method-capi_dcde4e4616583748"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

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
          samples :[]short [10 20 30 40]
          output :[6]short
          buffer :audio.miniaudio\ma_audio_buffer_ref
          standard.assert(audio.miniaudio\ma_audio_buffer_ref_init(media_miniaudio.ma_format_s16() 1 @samples[0] 4 @buffer) = media_miniaudio.MA_SUCCESS())
          standard.assert(audio.miniaudio\ma_audio_buffer_ref_read_pcm_frames(@buffer @output[0] 6 media_miniaudio.MA_TRUE()) = 6)
          i :int 0
          while: i < 6
              standard.assert(output[i] = samples[i % 4])
              i += 1
          standard.assert(audio.miniaudio\ma_audio_buffer_ref_seek_to_pcm_frame(@buffer 3) = media_miniaudio.MA_SUCCESS())
          standard.assert(audio.miniaudio\ma_audio_buffer_ref_read_pcm_frames(@buffer @output[0] 2 media_miniaudio.MA_FALSE()) = 1 && output[0] = 40)
          audio.miniaudio\ma_audio_buffer_ref_uninit(@buffer)
          standard.puts("looped PCM = 10, 20, 30, 40, 10, 20")
          return: 0
  ```

  Чтение шести кадров с повтором выдаёт 10, 20, 30, 40, 10, 20. После перехода к четвёртому кадру обычное чтение возвращает только один оставшийся кадр.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_audio_buffer_loop.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_audio_buffer_loop.lm3&lang=ru&ref=main#line-1)

- [`audio.ma_audio_buffer_ref_map`](../../docs/core_catalog/bindings/audio.lm2#L43994)

  **Форма вызова [`ma_audio_buffer_ref_map`](../../docs/core_catalog/bindings/audio.lm2#L43994):**

  ```lm2
  audio.miniaudio\ma_audio_buffer_ref_map(input_pAudioBufferRef input_ppFramesOut input_pFrameCount)
  ```

  **Реализация в заголовке:** [miniaudio.h:60352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60352) · [LMX adapter: audio.lm2:43983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43983)

  Источник: [miniaudio.h:5916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5916) · [LMX adapter: audio.lm2:43983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43983) · [miniaudio.h:60352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60352) · [LMX adapter: audio.lm2:43983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43983)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_fe4542228142a115).

  <a id="reading-method-capi_fe4542228142a115"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_audio_buffer_ref_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L43943)

  **Форма вызова [`ma_audio_buffer_ref_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L43943):**

  ```lm2
  audio.miniaudio\ma_audio_buffer_ref_seek_to_pcm_frame(input_pAudioBufferRef input_frameIndex)
  ```

  **Реализация в заголовке:** [miniaudio.h:60337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60337) · [LMX adapter: audio.lm2:43935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43935)

  Источник: [miniaudio.h:5915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5915) · [LMX adapter: audio.lm2:43935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43935) · [miniaudio.h:60337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60337) · [LMX adapter: audio.lm2:43935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43935)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_b120547913871bf7).

  <a id="reading-method-capi_b120547913871bf7"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_audio_buffer_ref_set_data`](../../docs/core_catalog/bindings/audio.lm2#L43917)

  **Форма вызова [`ma_audio_buffer_ref_set_data`](../../docs/core_catalog/bindings/audio.lm2#L43917):**

  ```lm2
  audio.miniaudio\ma_audio_buffer_ref_set_data(input_pAudioBufferRef input_pData input_sizeInFrames)
  ```

  **Реализация в заголовке:** [miniaudio.h:60281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60281) · [LMX adapter: audio.lm2:43907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43907)

  Источник: [miniaudio.h:5913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5913) · [LMX adapter: audio.lm2:43907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43907) · [miniaudio.h:60281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60281) · [LMX adapter: audio.lm2:43907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43907)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_63bae7c6b1fbf8c6).

  <a id="reading-method-capi_63bae7c6b1fbf8c6"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_audio_buffer_ref_uninit`](../../docs/core_catalog/bindings/audio.lm2#L50944)

  **Форма вызова [`ma_audio_buffer_ref_uninit`](../../docs/core_catalog/bindings/audio.lm2#L50944):**

  ```lm2
  audio.miniaudio\ma_audio_buffer_ref_uninit(input_pAudioBufferRef)
  ```

  **Реализация в заголовке:** [miniaudio.h:60272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60272) · [LMX adapter: audio.lm2:50939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50939)

  Источник: [miniaudio.h:5912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5912) · [LMX adapter: audio.lm2:50939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50939) · [miniaudio.h:60272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60272) · [LMX adapter: audio.lm2:50939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50939)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a725d87e0b80cab1).

  <a id="reading-method-capi_a725d87e0b80cab1"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_audio_buffer_ref_unmap`](../../docs/core_catalog/bindings/audio.lm2#L43931)

  Возвращает MA_AT_END, если достигнут конец. Это следует считать успешным.

  **Форма вызова [`ma_audio_buffer_ref_unmap`](../../docs/core_catalog/bindings/audio.lm2#L43931):**

  ```lm2
  audio.miniaudio\ma_audio_buffer_ref_unmap(input_pAudioBufferRef input_frameCount)
  ```

  **Реализация в заголовке:** [miniaudio.h:60381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60381) · [LMX adapter: audio.lm2:43922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43922)

  Источник: [miniaudio.h:5917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5917) · [LMX adapter: audio.lm2:43922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43922) · [miniaudio.h:60381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60381) · [LMX adapter: audio.lm2:43922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43922)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8e4a455af36e04ce).

  <a id="reading-method-capi_8e4a455af36e04ce"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_audio_buffer_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L43883)

  **Форма вызова [`ma_audio_buffer_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L43883):**

  ```lm2
  audio.miniaudio\ma_audio_buffer_seek_to_pcm_frame(input_pAudioBuffer input_frameIndex)
  ```

  **Реализация в заголовке:** [miniaudio.h:60638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60638) · [LMX adapter: audio.lm2:43875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43875)

  Источник: [miniaudio.h:5951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5951) · [LMX adapter: audio.lm2:43875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43875) · [miniaudio.h:60638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60638) · [LMX adapter: audio.lm2:43875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43875)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_ef1cc9e27f4c2d21).

  <a id="reading-method-capi_ef1cc9e27f4c2d21"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_audio_buffer_uninit`](../../docs/core_catalog/bindings/audio.lm2#L50928)

  **Форма вызова [`ma_audio_buffer_uninit`](../../docs/core_catalog/bindings/audio.lm2#L50928):**

  ```lm2
  audio.miniaudio\ma_audio_buffer_uninit(input_pAudioBuffer)
  ```

  **Реализация в заголовке:** [miniaudio.h:60619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60619) · [LMX adapter: audio.lm2:50923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50923)

  Источник: [miniaudio.h:5948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5948) · [LMX adapter: audio.lm2:50923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50923) · [miniaudio.h:60619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60619) · [LMX adapter: audio.lm2:50923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50923)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_90c702ea82337f4a).

  <a id="reading-method-capi_90c702ea82337f4a"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_audio_buffer_uninit_and_free`](../../docs/core_catalog/bindings/audio.lm2#L50934)

  **Форма вызова [`ma_audio_buffer_uninit_and_free`](../../docs/core_catalog/bindings/audio.lm2#L50934):**

  ```lm2
  audio.miniaudio\ma_audio_buffer_uninit_and_free(input_pAudioBuffer)
  ```

  **Реализация в заголовке:** [miniaudio.h:60624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60624) · [LMX adapter: audio.lm2:50923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50923)

  Источник: [miniaudio.h:5949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5949) · [LMX adapter: audio.lm2:50923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50923) · [miniaudio.h:60624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60624) · [LMX adapter: audio.lm2:50923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50923)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_103913f1b2bfa450).

  <a id="reading-method-capi_103913f1b2bfa450"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_audio_buffer_unmap`](../../docs/core_catalog/bindings/audio.lm2#L43871)

  Возвращает MA_AT_END, если достигнут конец. Это следует считать успешным.

  **Форма вызова [`ma_audio_buffer_unmap`](../../docs/core_catalog/bindings/audio.lm2#L43871):**

  ```lm2
  audio.miniaudio\ma_audio_buffer_unmap(input_pAudioBuffer input_frameCount)
  ```

  **Реализация в заголовке:** [miniaudio.h:60664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60664) · [LMX adapter: audio.lm2:43862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43862)

  Источник: [miniaudio.h:5953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5953) · [LMX adapter: audio.lm2:43862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43862) · [miniaudio.h:60664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60664) · [LMX adapter: audio.lm2:43862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43862)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5d8aeb2414cfa73c).

  <a id="reading-method-capi_5d8aeb2414cfa73c"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_paged_audio_buffer_config_init`](../../docs/core_catalog/bindings/audio.lm2#L51458)

  **Форма вызова [`ma_paged_audio_buffer_config_init`](../../docs/core_catalog/bindings/audio.lm2#L51458):**

  ```lm2
  audio.miniaudio\ma_paged_audio_buffer_config_init(input_pData)
  ```

  **Реализация в заголовке:** [miniaudio.h:60878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60878) · [LMX adapter: audio.lm2:51452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51452)

  Источник: [miniaudio.h:6003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6003) · [LMX adapter: audio.lm2:51452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51452) · [miniaudio.h:60878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60878) · [LMX adapter: audio.lm2:51452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51452)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_6a6db5cf77635f7c).

  <a id="reading-method-capi_6a6db5cf77635f7c"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_paged_audio_buffer_data_allocate_and_append_page`](../../docs/core_catalog/bindings/audio.lm2#L46689)

  **Форма вызова [`ma_paged_audio_buffer_data_allocate_and_append_page`](../../docs/core_catalog/bindings/audio.lm2#L46689):**

  ```lm2
  audio.miniaudio\ma_paged_audio_buffer_data_allocate_and_append_page(input_pData input_pageSizeInFrames input_pInitialData input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [miniaudio.h:60864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60864) · [LMX adapter: audio.lm2:46675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46675)

  Источник: [miniaudio.h:5995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5995) · [LMX adapter: audio.lm2:46675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46675) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [LMX adapter: audio.lm2:46675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46675)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_b5d120344fe6d9b7).

  <a id="reading-method-capi_b5d120344fe6d9b7"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_paged_audio_buffer_data_allocate_page`](../../docs/core_catalog/bindings/audio.lm2#L46711)

  **Форма вызова [`ma_paged_audio_buffer_data_allocate_page`](../../docs/core_catalog/bindings/audio.lm2#L46711):**

  ```lm2
  audio.miniaudio\ma_paged_audio_buffer_data_allocate_page(input_pData input_pageSizeInFrames input_pInitialData input_pAllocationCallbacks input_ppPage)
  ```

  **Реализация в заголовке:** [miniaudio.h:60792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60792) · [LMX adapter: audio.lm2:46694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46694)

  Источник: [miniaudio.h:5992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5992) · [LMX adapter: audio.lm2:46694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46694) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [LMX adapter: audio.lm2:46694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46694)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_01f3e39be7b5c623).

  <a id="reading-method-capi_01f3e39be7b5c623"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_paged_audio_buffer_data_append_page`](../../docs/core_catalog/bindings/audio.lm2#L46738)

  **Форма вызова [`ma_paged_audio_buffer_data_append_page`](../../docs/core_catalog/bindings/audio.lm2#L46738):**

  ```lm2
  audio.miniaudio\ma_paged_audio_buffer_data_append_page(input_pData input_pPage)
  ```

  **Реализация в заголовке:** [miniaudio.h:60841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60841) · [LMX adapter: audio.lm2:46729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46729)

  Источник: [miniaudio.h:5994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5994) · [LMX adapter: audio.lm2:46729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46729) · [miniaudio.h:60841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60841) · [LMX adapter: audio.lm2:46729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46729)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_cd8fcc8907ed48de).

  <a id="reading-method-capi_cd8fcc8907ed48de"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_paged_audio_buffer_data_free_page`](../../docs/core_catalog/bindings/audio.lm2#L46755)

  **Форма вызова [`ma_paged_audio_buffer_data_free_page`](../../docs/core_catalog/bindings/audio.lm2#L46755):**

  ```lm2
  audio.miniaudio\ma_paged_audio_buffer_data_free_page(input_pData input_pPage input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [miniaudio.h:60829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60829) · [LMX adapter: audio.lm2:46743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46743)

  Источник: [miniaudio.h:5993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5993) · [LMX adapter: audio.lm2:46743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46743) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [LMX adapter: audio.lm2:46743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46743)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8e48ed26a2376a7e).

  <a id="reading-method-capi_8e48ed26a2376a7e"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_paged_audio_buffer_data_get_head`](../../docs/core_catalog/bindings/audio.lm2#L51468)

  **Форма вызова [`ma_paged_audio_buffer_data_get_head`](../../docs/core_catalog/bindings/audio.lm2#L51468):**

  ```lm2
  audio.miniaudio\ma_paged_audio_buffer_data_get_head(input_pData)
  ```

  **Реализация в заголовке:** [miniaudio.h:60752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60752) · [LMX adapter: audio.lm2:51462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51462)

  Источник: [miniaudio.h:5989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5989) · [LMX adapter: audio.lm2:51462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51462) · [miniaudio.h:60752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60752) · [LMX adapter: audio.lm2:51462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51462)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_7cb1934445faaf9d).

  <a id="reading-method-capi_7cb1934445faaf9d"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_paged_audio_buffer_data_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46768)

  **Форма вызова [`ma_paged_audio_buffer_data_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46768):**

  ```lm2
  audio.miniaudio\ma_paged_audio_buffer_data_get_length_in_pcm_frames(input_pData input_pLength)
  ```

  **Реализация в заголовке:** [miniaudio.h:60770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60770) · [LMX adapter: audio.lm2:46760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46760)

  Источник: [miniaudio.h:5991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5991) · [LMX adapter: audio.lm2:46760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46760) · [miniaudio.h:60770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60770) · [LMX adapter: audio.lm2:46760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46760)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_fcf686b6782a4021).

  <a id="reading-method-capi_fcf686b6782a4021"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_paged_audio_buffer_data_get_tail`](../../docs/core_catalog/bindings/audio.lm2#L51474)

  **Форма вызова [`ma_paged_audio_buffer_data_get_tail`](../../docs/core_catalog/bindings/audio.lm2#L51474):**

  ```lm2
  audio.miniaudio\ma_paged_audio_buffer_data_get_tail(input_pData)
  ```

  **Реализация в заголовке:** [miniaudio.h:60761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60761) · [LMX adapter: audio.lm2:51462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51462)

  Источник: [miniaudio.h:5990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5990) · [LMX adapter: audio.lm2:51462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51462) · [miniaudio.h:60761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60761) · [LMX adapter: audio.lm2:51462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51462)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_fe71806d4b045c62).

  <a id="reading-method-capi_fe71806d4b045c62"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_paged_audio_buffer_data_init`](../../docs/core_catalog/bindings/audio.lm2#L40610)

  **Форма вызова [`ma_paged_audio_buffer_data_init`](../../docs/core_catalog/bindings/audio.lm2#L40610):**

  ```lm2
  audio.miniaudio\ma_paged_audio_buffer_data_init(input_format input_channels input_pData)
  ```

  **Реализация в заголовке:** [miniaudio.h:60719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60719) · [LMX adapter: audio.lm2:40600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40600)

  Источник: [miniaudio.h:5987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5987) · [LMX adapter: audio.lm2:40600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40600) · [miniaudio.h:60719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60719) · [LMX adapter: audio.lm2:40600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40600)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_e968363b050ab981).

  <a id="reading-method-capi_e968363b050ab981"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_paged_audio_buffer_data_uninit`](../../docs/core_catalog/bindings/audio.lm2#L46724)

  **Форма вызова [`ma_paged_audio_buffer_data_uninit`](../../docs/core_catalog/bindings/audio.lm2#L46724):**

  ```lm2
  audio.miniaudio\ma_paged_audio_buffer_data_uninit(input_pData input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [miniaudio.h:60734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60734) · [LMX adapter: audio.lm2:46716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46716)

  Источник: [miniaudio.h:5988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5988) · [LMX adapter: audio.lm2:46716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46716) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [LMX adapter: audio.lm2:46716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46716)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_393be112c30d0356).

  <a id="reading-method-capi_393be112c30d0356"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_paged_audio_buffer_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46814)

  **Форма вызова [`ma_paged_audio_buffer_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46814):**

  ```lm2
  audio.miniaudio\ma_paged_audio_buffer_get_cursor_in_pcm_frames(input_pPagedAudioBuffer input_pCursor)
  ```

  **Реализация в заголовке:** [miniaudio.h:61079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-61079) · [LMX adapter: audio.lm2:46806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46806)

  Источник: [miniaudio.h:6019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6019) · [LMX adapter: audio.lm2:46806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46806) · [miniaudio.h:61079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-61079) · [LMX adapter: audio.lm2:46806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46806)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_1d9f78868dd9634e).

  <a id="reading-method-capi_1d9f78868dd9634e"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_paged_audio_buffer_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46826)

  **Форма вызова [`ma_paged_audio_buffer_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46826):**

  ```lm2
  audio.miniaudio\ma_paged_audio_buffer_get_length_in_pcm_frames(input_pPagedAudioBuffer input_pLength)
  ```

  **Реализация в заголовке:** [miniaudio.h:61096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-61096) · [LMX adapter: audio.lm2:46818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46818)

  Источник: [miniaudio.h:6020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6020) · [LMX adapter: audio.lm2:46818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46818) · [miniaudio.h:61096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-61096) · [LMX adapter: audio.lm2:46818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46818)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_d726586a18f7c83c).

  <a id="reading-method-capi_d726586a18f7c83c"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_paged_audio_buffer_init`](../../docs/core_catalog/bindings/audio.lm2#L43166)

  **Форма вызова [`ma_paged_audio_buffer_init`](../../docs/core_catalog/bindings/audio.lm2#L43166):**

  ```lm2
  audio.miniaudio\ma_paged_audio_buffer_init(input_pConfig input_pPagedAudioBuffer)
  ```

  **Реализация в заголовке:** [miniaudio.h:60932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60932) · [LMX adapter: audio.lm2:43157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43157)

  Источник: [miniaudio.h:6015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6015) · [LMX adapter: audio.lm2:43157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43157) · [miniaudio.h:60932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60932) · [LMX adapter: audio.lm2:43157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43157)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_6c6a0521e15e608b).

  <a id="reading-method-capi_6c6a0521e15e608b"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_paged_audio_buffer_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L46781)

  **Форма вызова [`ma_paged_audio_buffer_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L46781):**

  ```lm2
  audio.miniaudio\ma_paged_audio_buffer_seek_to_pcm_frame(input_pPagedAudioBuffer input_frameIndex)
  ```

  **Реализация в заголовке:** [miniaudio.h:61031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-61031) · [LMX adapter: audio.lm2:46773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46773)

  Источник: [miniaudio.h:6018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6018) · [LMX adapter: audio.lm2:46773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46773) · [miniaudio.h:61031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-61031) · [LMX adapter: audio.lm2:46773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46773)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_64b630210a7b7584).

  <a id="reading-method-capi_64b630210a7b7584"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_paged_audio_buffer_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51447)

  **Форма вызова [`ma_paged_audio_buffer_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51447):**

  ```lm2
  audio.miniaudio\ma_paged_audio_buffer_uninit(input_pPagedAudioBuffer)
  ```

  **Реализация в заголовке:** [miniaudio.h:60968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60968) · [LMX adapter: audio.lm2:51442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51442)

  Источник: [miniaudio.h:6016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6016) · [LMX adapter: audio.lm2:51442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51442) · [miniaudio.h:60968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60968) · [LMX adapter: audio.lm2:51442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51442)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_494d2625497bd1a8).

  <a id="reading-method-capi_494d2625497bd1a8"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

<a id="family-audio-memory"></a>
### Память

**Аргументы:** `audio` — Загруженные аудиоданные cute_sound, память которых освобождается этим вызовом.

- [`audio.cs_free_audio_source`](../../docs/core_catalog/bindings/audio.lm2#L1326)

  **Форма вызова [`cs_free_audio_source`](../../docs/core_catalog/bindings/audio.lm2#L1326):**

  ```lm2
  audio.cute_sound\cs_free_audio_source(input_audio)
  ```

  <a id="worked-capi_03bdf989d069450c"></a>
  **Пример на LMX · `cs_free_audio_source`**

  При закрытии сцены освободим звуковой ресурс один раз, даже если код завершения выполняется повторно.

  ```lm2
  if: ownsSource
      audio.cute_sound\cs_free_audio_source(soundSource)
      ownsSource := 0
  ```

  После первого вызова сцена больше не владеет источником. Если звук ещё воспроизводится, библиотека откладывает освобождение памяти.

  **Реализация в заголовке:** [cute_sound.h:1712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1712) · [LMX adapter: audio.lm2:1322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1322)

  Источник: [cute_sound.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-241) · [LMX adapter: audio.lm2:1322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1322)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#method-capi_03bdf989d069450c).

  <a id="reading-method-capi_03bdf989d069450c"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

<a id="family-audio-buffer-size"></a>
### Размеры и длительность буферов

| Аргументы | Назначение и использование |
| --- | --- |
| `sampleRate`, `nativeSampleRate` | Частоты дискретизации в Hz для перевода между длительностью и числом PCM-кадров. |
| `bufferSizeInMilliseconds`, `bufferSizeInFrames` | Размер буфера в миллисекундах либо PCM-кадрах. |
| `pDescriptor`, `performanceProfile` | Описание устройства и профиль задержки/производительности для выбора размера буфера. |

- [`audio.ma_calculate_buffer_size_in_frames_from_descriptor`](../../docs/core_catalog/bindings/audio.lm2#L42013)

  Вычисляет подходящий размер buffer на основе descriptor, собственной частоты дискретизации и профиля производительности.

  **Форма вызова [`ma_calculate_buffer_size_in_frames_from_descriptor`](../../docs/core_catalog/bindings/audio.lm2#L42013):**

  ```lm2
  audio.miniaudio\ma_calculate_buffer_size_in_frames_from_descriptor(input_pDescriptor input_nativeSampleRate input_performanceProfile)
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

  **Реализация в заголовке:** [miniaudio.h:44725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-44725) · [LMX adapter: audio.lm2:41998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41998)

  Источник: [miniaudio.h:9604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9604) · [LMX adapter: audio.lm2:41998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41998) · [miniaudio.h:9654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9654) · [LMX adapter: audio.lm2:41998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41998)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_42c356f8f75c40ff).

  <a id="reading-method-capi_42c356f8f75c40ff"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_calculate_buffer_size_in_frames_from_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L39708)

  Вычисляет размер buffer в frame на основе указанного количества миллисекунд и частоты дискретизации.

  **Форма вызова [`ma_calculate_buffer_size_in_frames_from_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L39708):**

  ```lm2
  audio.miniaudio\ma_calculate_buffer_size_in_frames_from_milliseconds(input_bufferSizeInMilliseconds input_sampleRate)
  ```

  <a id="worked-capi_68d72b8975512aff"></a>
  **Пример на LMX · `ma_calculate_buffer_size_in_frames_from_milliseconds`**

  Устройство воспроизводит 48 000 кадров в секунду. Сколько кадров поместится в буфере на 10 миллисекунд?

  ```lm2
  TenMilliseconds:
      return: audio.miniaudio\ma_uint32
      run:
          duration :audio.miniaudio\ma_uint32 10
          rate :audio.miniaudio\ma_uint32 48000
          return: audio.miniaudio\ma_calculate_buffer_size_in_frames_from_milliseconds(duration rate)
  ```

  Получим 480 кадров. Для стереозвука это 960 отсчётов.

  **Реализация в заголовке:** [miniaudio.h:44773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-44773) · [LMX adapter: audio.lm2:39700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-39700)

  Источник: [miniaudio.h:9766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9766) · [LMX adapter: audio.lm2:39700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-39700) · [miniaudio.h:9769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9769) · [LMX adapter: audio.lm2:39700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-39700)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_68d72b8975512aff).

  <a id="reading-method-capi_68d72b8975512aff"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_calculate_buffer_size_in_milliseconds_from_frames`](../../docs/core_catalog/bindings/audio.lm2#L39696)

  Вычисляет размер buffer в миллисекундах (округляется вверх) на основе указанного количества frame и частоты дискретизации.

  **Форма вызова [`ma_calculate_buffer_size_in_milliseconds_from_frames`](../../docs/core_catalog/bindings/audio.lm2#L39696):**

  ```lm2
  audio.miniaudio\ma_calculate_buffer_size_in_milliseconds_from_frames(input_bufferSizeInFrames input_sampleRate)
  ```

  **Реализация в заголовке:** [miniaudio.h:44763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-44763) · [LMX adapter: audio.lm2:39689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-39689)

  Источник: [miniaudio.h:9761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9761) · [LMX adapter: audio.lm2:39689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-39689) · [miniaudio.h:9764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9764) · [LMX adapter: audio.lm2:39689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-39689)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f3e144f008224a39).

  <a id="reading-method-capi_f3e144f008224a39"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

<a id="family-audio-source"></a>
### Общий интерфейс источника

| Аргументы | Назначение и использование |
| --- | --- |
| `pDataSource`, `pDataSourceNode`, `pNodeGraph` | Источник PCM, представляющий его узел и граф узла. |
| `frameCount`, `secondCount`, `pFramesSeeked`, `pCursor`, `pLength` | Позиции/длины в PCM-кадрах; `secondCount` отдельно задаёт смещение в секундах. |
| `pLoopBegInFrames`, `pLoopEndInFrames`, `pRangeBegInFrames`, `pRangeEndInFrames`, `isLooping` | Границы доступного участка и повторяемого цикла; `isLooping` включает повторение. |
| `pFormat`, `pChannels`, `pSampleRate`, `pChannelMap`, `channelMapCap` | Выходные свойства PCM; частота — Hz, вместимость карты — число каналов. |
| `pConfig`, `pAllocationCallbacks` | `pConfig` задаёт настройки. `pAllocationCallbacks` управляет выделением памяти; в вариантах с готовым heap размер сначала получают через `pHeapSizeInBytes`. |

- [`audio.ma_data_source_config_init`](../../docs/core_catalog/bindings/audio.lm2#L49656)

  **Форма вызова [`ma_data_source_config_init`](../../docs/core_catalog/bindings/audio.lm2#L49656):**

  ```lm2
  audio.miniaudio\ma_data_source_config_init()
  ```

  **Реализация в заголовке:** [miniaudio.h:59327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59327) · [LMX adapter: audio.lm2:49651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49651)

  Источник: [miniaudio.h:5858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5858) · [LMX adapter: audio.lm2:49651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49651)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_0e264c5be34eb5f9).

  <a id="reading-method-capi_0e264c5be34eb5f9"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_data_source_get_current`](../../docs/core_catalog/bindings/audio.lm2#L49853)

  **Форма вызова [`ma_data_source_get_current`](../../docs/core_catalog/bindings/audio.lm2#L49853):**

  ```lm2
  audio.miniaudio\ma_data_source_get_current(input_pDataSource)
  ```

  **Реализация в заголовке:** [miniaudio.h:60121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60121) · [LMX adapter: audio.lm2:49847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49847)

  Источник: [miniaudio.h:5893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5893) · [LMX adapter: audio.lm2:49847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49847) · [miniaudio.h:5872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5872) · [LMX adapter: audio.lm2:49847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49847)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_830d98de6491c780).

  <a id="reading-method-capi_830d98de6491c780"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_data_source_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44563)

  **Форма вызова [`ma_data_source_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44563):**

  ```lm2
  audio.miniaudio\ma_data_source_get_cursor_in_pcm_frames(input_pDataSource input_pCursor)
  ```

  **Реализация в заголовке:** [miniaudio.h:59805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59805) · [LMX adapter: audio.lm2:44555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44555)

  Источник: [miniaudio.h:5882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5882) · [LMX adapter: audio.lm2:44555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44555) · [miniaudio.h:59805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59805) · [LMX adapter: audio.lm2:44555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44555)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_9a84fdb8dbd6c93f).

  <a id="reading-method-capi_9a84fdb8dbd6c93f"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_data_source_get_cursor_in_seconds`](../../docs/core_catalog/bindings/audio.lm2#L44518)

  **Форма вызова [`ma_data_source_get_cursor_in_seconds`](../../docs/core_catalog/bindings/audio.lm2#L44518):**

  ```lm2
  audio.miniaudio\ma_data_source_get_cursor_in_seconds(input_pDataSource input_pCursor)
  ```

  **Реализация в заголовке:** [miniaudio.h:59879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59879) · [LMX adapter: audio.lm2:44510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44510)

  Источник: [miniaudio.h:5884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5884) · [LMX adapter: audio.lm2:44510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44510) · [miniaudio.h:59879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59879) · [LMX adapter: audio.lm2:44510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44510)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f4d33f578e4835a4).

  <a id="reading-method-capi_f4d33f578e4835a4"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_data_source_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L44550)

  **Форма вызова [`ma_data_source_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L44550):**

  ```lm2
  audio.miniaudio\ma_data_source_get_data_format(input_pDataSource input_pFormat input_pChannels input_pSampleRate input_pChannelMap input_channelMapCap)
  ```

  **Реализация в заголовке:** [miniaudio.h:59753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59753) · [LMX adapter: audio.lm2:44535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44535)

  Источник: [miniaudio.h:5881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5881) · [LMX adapter: audio.lm2:44535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44535) · [miniaudio.h:59753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59753) · [LMX adapter: audio.lm2:44535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44535)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_cdd7e82feb7cc423).

  <a id="reading-method-capi_cdd7e82feb7cc423"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_data_source_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44576)

  Возвращает MA_NOT_IMPLEMENTED, если длина неизвестна или не может быть определена. Декодеры могут вернуть это.

  **Форма вызова [`ma_data_source_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44576):**

  ```lm2
  audio.miniaudio\ma_data_source_get_length_in_pcm_frames(input_pDataSource input_pLength)
  ```

  <a id="worked-capi_e9c35cc6c8729b00"></a>
  **Пример на LMX · `ma_data_source_get_length_in_pcm_frames`**

  Двухсекундная запись при 44 100 Гц открыта как источник данных. Подготовим место для длины в кадрах.

  ```lm2
  TrackLength:
      source :@audio.miniaudio\ma_data_source
      frames :@audio.miniaudio\ma_uint64
      return: audio.miniaudio\ma_result
      run:
          return: audio.miniaudio\ma_data_source_get_length_in_pcm_frames(source frames)
  ```

  При успехе получим 88 200 кадров. У непрерывного потока длина может быть неизвестна, поэтому сначала проверяем код возврата.

  **Реализация в заголовке:** [miniaudio.h:59842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59842) · [LMX adapter: audio.lm2:44567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44567)

  Источник: [miniaudio.h:5883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5883) · [LMX adapter: audio.lm2:44567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44567) · [miniaudio.h:5872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5872) · [LMX adapter: audio.lm2:44567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44567)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_e9c35cc6c8729b00).

  <a id="reading-method-capi_e9c35cc6c8729b00"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_data_source_get_length_in_seconds`](../../docs/core_catalog/bindings/audio.lm2#L44530)

  **Форма вызова [`ma_data_source_get_length_in_seconds`](../../docs/core_catalog/bindings/audio.lm2#L44530):**

  ```lm2
  audio.miniaudio\ma_data_source_get_length_in_seconds(input_pDataSource input_pLength)
  ```

  **Реализация в заголовке:** [miniaudio.h:59907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59907) · [LMX adapter: audio.lm2:44522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44522)

  Источник: [miniaudio.h:5885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5885) · [LMX adapter: audio.lm2:44522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44522) · [miniaudio.h:5872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5872) · [LMX adapter: audio.lm2:44522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44522)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_e9147626e6b7883c).

  <a id="reading-method-capi_e9147626e6b7883c"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_data_source_get_loop_point_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L41963)

  **Форма вызова [`ma_data_source_get_loop_point_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L41963):**

  ```lm2
  audio.miniaudio\ma_data_source_get_loop_point_in_pcm_frames(input_pDataSource input_pLoopBegInFrames input_pLoopEndInFrames)
  ```

  **Реализация в заголовке:** [miniaudio.h:60084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60084) · [LMX adapter: audio.lm2:41954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41954)

  Источник: [miniaudio.h:5891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5891) · [LMX adapter: audio.lm2:41954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41954) · [miniaudio.h:5872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5872) · [LMX adapter: audio.lm2:41954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41954)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_7f015b58b4a84dde).

  <a id="reading-method-capi_7f015b58b4a84dde"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_data_source_get_next`](../../docs/core_catalog/bindings/audio.lm2#L49859)

  **Форма вызова [`ma_data_source_get_next`](../../docs/core_catalog/bindings/audio.lm2#L49859):**

  ```lm2
  audio.miniaudio\ma_data_source_get_next(input_pDataSource)
  ```

  **Реализация в заголовке:** [miniaudio.h:60145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60145) · [LMX adapter: audio.lm2:49847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49847)

  Источник: [miniaudio.h:5895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5895) · [LMX adapter: audio.lm2:49847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49847) · [miniaudio.h:5872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5872) · [LMX adapter: audio.lm2:49847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49847)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_d2c7e8e6e9ab14a8).

  <a id="reading-method-capi_d2c7e8e6e9ab14a8"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_data_source_get_next_callback`](../../docs/core_catalog/bindings/audio.lm2#L49843)

  **Форма вызова [`ma_data_source_get_next_callback`](../../docs/core_catalog/bindings/audio.lm2#L49843):**

  ```lm2
  audio.miniaudio\ma_data_source_get_next_callback(input_pDataSource)
  ```

  **Реализация в заголовке:** [miniaudio.h:60169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60169) · [LMX adapter: audio.lm2:49837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49837)

  Источник: [miniaudio.h:5897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5897) · [LMX adapter: audio.lm2:49837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49837) · [miniaudio.h:5872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5872) · [LMX adapter: audio.lm2:49837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49837)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_312ef32576c84425).

  <a id="reading-method-capi_312ef32576c84425"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_data_source_get_range_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L41976)

  **Форма вызова [`ma_data_source_get_range_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L41976):**

  ```lm2
  audio.miniaudio\ma_data_source_get_range_in_pcm_frames(input_pDataSource input_pRangeBegInFrames input_pRangeEndInFrames)
  ```

  **Реализация в заголовке:** [miniaudio.h:60033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60033) · [LMX adapter: audio.lm2:41967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41967)

  Источник: [miniaudio.h:5889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5889) · [LMX adapter: audio.lm2:41967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41967) · [miniaudio.h:5872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5872) · [LMX adapter: audio.lm2:41967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41967)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8bf70697bc470ba7).

  <a id="reading-method-capi_8bf70697bc470ba7"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_data_source_init`](../../docs/core_catalog/bindings/audio.lm2#L41949)

  **Форма вызова [`ma_data_source_init`](../../docs/core_catalog/bindings/audio.lm2#L41949):**

  ```lm2
  audio.miniaudio\ma_data_source_init(input_pConfig input_pDataSource)
  ```

  **Реализация в заголовке:** [miniaudio.h:59337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59337) · [LMX adapter: audio.lm2:41940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41940)

  Источник: [miniaudio.h:5874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5874) · [LMX adapter: audio.lm2:41940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41940) · [miniaudio.h:5856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5856) · [LMX adapter: audio.lm2:41940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41940)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_ee9cd61e7852b3fd).

  <a id="reading-method-capi_ee9cd61e7852b3fd"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_data_source_is_looping`](../../docs/core_catalog/bindings/audio.lm2#L49833)

  **Форма вызова [`ma_data_source_is_looping`](../../docs/core_catalog/bindings/audio.lm2#L49833):**

  ```lm2
  audio.miniaudio\ma_data_source_is_looping(input_pDataSource)
  ```

  **Реализация в заголовке:** [miniaudio.h:59955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59955) · [LMX adapter: audio.lm2:49827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49827)

  Источник: [miniaudio.h:5887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5887) · [LMX adapter: audio.lm2:49827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49827) · [miniaudio.h:5872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5872) · [LMX adapter: audio.lm2:49827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49827)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_1304f5be943ba55b).

  <a id="reading-method-capi_1304f5be943ba55b"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_data_source_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L51034)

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

  **Форма вызова [`ma_data_source_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L51034):**

  ```lm2
  audio.miniaudio\ma_data_source_node_config_init(input_pDataSource)
  ```

  **Реализация в заголовке:** [miniaudio.h:75698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-75698) · [LMX adapter: audio.lm2:51028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51028)

  Источник: [miniaudio.h:10877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10877) · [LMX adapter: audio.lm2:51028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51028) · [node_graph.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fnode_graph.c&lang=ru#line-175)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_75c57f33593d66df).

  <a id="reading-method-capi_75c57f33593d66df"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_data_source_node_init`](../../docs/core_catalog/bindings/audio.lm2#L46236)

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

  **Форма вызова [`ma_data_source_node_init`](../../docs/core_catalog/bindings/audio.lm2#L46236):**

  ```lm2
  audio.miniaudio\ma_data_source_node_init(input_pNodeGraph input_pConfig input_pAllocationCallbacks input_pDataSourceNode)
  ```

  **Реализация в заголовке:** [miniaudio.h:75752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-75752) · [LMX adapter: audio.lm2:46221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46221)

  Источник: [miniaudio.h:10886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10886) · [LMX adapter: audio.lm2:46221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46221) · [node_graph.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fnode_graph.c&lang=ru#line-177)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_95a4a5ad579f55ff).

  <a id="reading-method-capi_95a4a5ad579f55ff"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_data_source_node_is_looping`](../../docs/core_catalog/bindings/audio.lm2#L51054)

  **Форма вызова [`ma_data_source_node_is_looping`](../../docs/core_catalog/bindings/audio.lm2#L51054):**

  ```lm2
  audio.miniaudio\ma_data_source_node_is_looping(input_pDataSourceNode)
  ```

  **Реализация в заголовке:** [miniaudio.h:75820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-75820) · [LMX adapter: audio.lm2:51048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51048)

  Источник: [miniaudio.h:10889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10889) · [LMX adapter: audio.lm2:51048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51048) · [miniaudio.h:75820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-75820) · [LMX adapter: audio.lm2:51048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51048)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5350d69cce91f1d3).

  <a id="reading-method-capi_5350d69cce91f1d3"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_data_source_node_set_looping`](../../docs/core_catalog/bindings/audio.lm2#L44472)

  **Форма вызова [`ma_data_source_node_set_looping`](../../docs/core_catalog/bindings/audio.lm2#L44472):**

  ```lm2
  audio.miniaudio\ma_data_source_node_set_looping(input_pDataSourceNode input_isLooping)
  ```

  **Реализация в заголовке:** [miniaudio.h:75811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-75811) · [LMX adapter: audio.lm2:44464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44464)

  Источник: [miniaudio.h:10888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10888) · [LMX adapter: audio.lm2:44464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44464) · [miniaudio.h:75811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-75811) · [LMX adapter: audio.lm2:44464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44464)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_14ea3a094dab56d7).

  <a id="reading-method-capi_14ea3a094dab56d7"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_data_source_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L44485)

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

  **Форма вызова [`ma_data_source_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L44485):**

  ```lm2
  audio.miniaudio\ma_data_source_node_uninit(input_pDataSourceNode input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [miniaudio.h:75806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-75806) · [LMX adapter: audio.lm2:44477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44477)

  Источник: [miniaudio.h:10887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10887) · [LMX adapter: audio.lm2:44477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44477) · [node_graph.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fnode_graph.c&lang=ru#line-230)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_ca824ca2262fddea).

  <a id="reading-method-capi_ca824ca2262fddea"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_data_source_seek_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44459)

  Могу только стремиться вперед. Эквивалент ma_data_source_read_pcm_frames(pDataSource, NULL, frameCount, &framesRead);

  **Форма вызова [`ma_data_source_seek_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44459):**

  ```lm2
  audio.miniaudio\ma_data_source_seek_pcm_frames(input_pDataSource input_frameCount input_pFramesSeeked)
  ```

  **Реализация в заголовке:** [miniaudio.h:59680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59680) · [LMX adapter: audio.lm2:44447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44447)

  Источник: [miniaudio.h:5877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5877) · [LMX adapter: audio.lm2:44447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44447) · [miniaudio.h:59680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59680) · [LMX adapter: audio.lm2:44447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44447)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_eeb69a9856c5093d).

  <a id="reading-method-capi_eeb69a9856c5093d"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_data_source_seek_seconds`](../../docs/core_catalog/bindings/audio.lm2#L44374)

  Могу только стремиться вперед. Абстракция к ma_data_source_seek_pcm_frames()

  **Форма вызова [`ma_data_source_seek_seconds`](../../docs/core_catalog/bindings/audio.lm2#L44374):**

  ```lm2
  audio.miniaudio\ma_data_source_seek_seconds(input_pDataSource input_secondCount input_pSecondsSeeked)
  ```

  **Реализация в заголовке:** [miniaudio.h:59706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59706) · [LMX adapter: audio.lm2:44363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44363)

  Источник: [miniaudio.h:5879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5879) · [LMX adapter: audio.lm2:44363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44363) · [miniaudio.h:5872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5872) · [LMX adapter: audio.lm2:44363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44363)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_37acf69b316224e5).

  <a id="reading-method-capi_37acf69b316224e5"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_data_source_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L44413)

  **Форма вызова [`ma_data_source_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L44413):**

  ```lm2
  audio.miniaudio\ma_data_source_seek_to_pcm_frame(input_pDataSource input_frameIndex)
  ```

  **Реализация в заголовке:** [miniaudio.h:59685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59685) · [LMX adapter: audio.lm2:44405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44405)

  Источник: [miniaudio.h:5878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5878) · [LMX adapter: audio.lm2:44405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44405) · [miniaudio.h:59685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59685) · [LMX adapter: audio.lm2:44405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44405)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_65c3d39388425f87).

  <a id="reading-method-capi_65c3d39388425f87"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_data_source_seek_to_second`](../../docs/core_catalog/bindings/audio.lm2#L44358)

  Абстракция к ma_data_source_seek_to_pcm_frame()

  **Форма вызова [`ma_data_source_seek_to_second`](../../docs/core_catalog/bindings/audio.lm2#L44358):**

  ```lm2
  audio.miniaudio\ma_data_source_seek_to_second(input_pDataSource input_seekPointInSeconds)
  ```

  **Реализация в заголовке:** [miniaudio.h:59732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59732) · [LMX adapter: audio.lm2:44349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44349)

  Источник: [miniaudio.h:5880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5880) · [LMX adapter: audio.lm2:44349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44349) · [miniaudio.h:5872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5872) · [LMX adapter: audio.lm2:44349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44349)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a4ad011330c7bec1).

  <a id="reading-method-capi_a4ad011330c7bec1"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_data_source_set_current`](../../docs/core_catalog/bindings/audio.lm2#L51012)

  **Форма вызова [`ma_data_source_set_current`](../../docs/core_catalog/bindings/audio.lm2#L51012):**

  ```lm2
  audio.miniaudio\ma_data_source_set_current(input_pDataSource input_pCurrentDataSource)
  ```

  **Реализация в заголовке:** [miniaudio.h:60108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60108) · [LMX adapter: audio.lm2:51004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51004)

  Источник: [miniaudio.h:5892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5892) · [LMX adapter: audio.lm2:51004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51004) · [miniaudio.h:5872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5872) · [LMX adapter: audio.lm2:51004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51004)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_21202c05236bd8b6).

  <a id="reading-method-capi_21202c05236bd8b6"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_data_source_set_loop_point_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44428)

  **Форма вызова [`ma_data_source_set_loop_point_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44428):**

  ```lm2
  audio.miniaudio\ma_data_source_set_loop_point_in_pcm_frames(input_pDataSource input_loopBegInFrames input_loopEndInFrames)
  ```

  **Реализация в заголовке:** [miniaudio.h:60057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60057) · [LMX adapter: audio.lm2:44418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44418)

  Источник: [miniaudio.h:5890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5890) · [LMX adapter: audio.lm2:44418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44418) · [miniaudio.h:60057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60057) · [LMX adapter: audio.lm2:44418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44418)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_7ae945a9e97cc8c5).

  <a id="reading-method-capi_7ae945a9e97cc8c5"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_data_source_set_looping`](../../docs/core_catalog/bindings/audio.lm2#L44387)

  **Форма вызова [`ma_data_source_set_looping`](../../docs/core_catalog/bindings/audio.lm2#L44387):**

  ```lm2
  audio.miniaudio\ma_data_source_set_looping(input_pDataSource input_isLooping)
  ```

  **Реализация в заголовке:** [miniaudio.h:59935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59935) · [LMX adapter: audio.lm2:44379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44379)

  Источник: [miniaudio.h:5886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5886) · [LMX adapter: audio.lm2:44379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44379) · [miniaudio.h:59935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59935) · [LMX adapter: audio.lm2:44379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44379)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5f1a09e4fb0c04f6).

  <a id="reading-method-capi_5f1a09e4fb0c04f6"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_data_source_set_next`](../../docs/core_catalog/bindings/audio.lm2#L51024)

  **Форма вызова [`ma_data_source_set_next`](../../docs/core_catalog/bindings/audio.lm2#L51024):**

  ```lm2
  audio.miniaudio\ma_data_source_set_next(input_pDataSource input_pNextDataSource)
  ```

  **Реализация в заголовке:** [miniaudio.h:60132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60132) · [LMX adapter: audio.lm2:51016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51016)

  Источник: [miniaudio.h:5894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5894) · [LMX adapter: audio.lm2:51016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51016) · [miniaudio.h:5872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5872) · [LMX adapter: audio.lm2:51016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51016)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_b33d85a8f6c6e094).

  <a id="reading-method-capi_b33d85a8f6c6e094"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_data_source_set_next_callback`](../../docs/core_catalog/bindings/audio.lm2#L44400)

  **Форма вызова [`ma_data_source_set_next_callback`](../../docs/core_catalog/bindings/audio.lm2#L44400):**

  ```lm2
  audio.miniaudio\ma_data_source_set_next_callback(input_pDataSource input_onGetNext)
  ```

  **Реализация в заголовке:** [miniaudio.h:60156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60156) · [LMX adapter: audio.lm2:44392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44392)

  Источник: [miniaudio.h:5896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5896) · [LMX adapter: audio.lm2:44392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44392) · [miniaudio.h:60156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60156) · [LMX adapter: audio.lm2:44392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44392)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_e4117cd50764e9e5).

  <a id="reading-method-capi_e4117cd50764e9e5"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_data_source_set_range_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44442)

  **Форма вызова [`ma_data_source_set_range_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44442):**

  ```lm2
  audio.miniaudio\ma_data_source_set_range_in_pcm_frames(input_pDataSource input_rangeBegInFrames input_rangeEndInFrames)
  ```

  **Реализация в заголовке:** [miniaudio.h:59966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59966) · [LMX adapter: audio.lm2:44432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44432)

  Источник: [miniaudio.h:5888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5888) · [LMX adapter: audio.lm2:44432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44432) · [miniaudio.h:5872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5872) · [LMX adapter: audio.lm2:44432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44432)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_440f4223cf4f1fb7).

  <a id="reading-method-capi_440f4223cf4f1fb7"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_data_source_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51043)

  **Форма вызова [`ma_data_source_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51043):**

  ```lm2
  audio.miniaudio\ma_data_source_uninit(input_pDataSource)
  ```

  **Реализация в заголовке:** [miniaudio.h:59367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59367) · [LMX adapter: audio.lm2:51038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51038)

  Источник: [miniaudio.h:5875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5875) · [LMX adapter: audio.lm2:51038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51038) · [miniaudio.h:5872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5872) · [LMX adapter: audio.lm2:51038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51038)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_cb2e57b71e614e99).

  <a id="reading-method-capi_cb2e57b71e614e99"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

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

- [`audio.ma_duplex_rb_init`](../../docs/core_catalog/bindings/audio.lm2#L40477)

  **Форма вызова [`ma_duplex_rb_init`](../../docs/core_catalog/bindings/audio.lm2#L40477):**

  ```lm2
  audio.miniaudio\ma_duplex_rb_init(input_captureFormat input_captureChannels input_sampleRate input_captureInternalSampleRate input_captureInternalPeriodSizeInFrames input_pAllocationCallbacks input_pRB)
  ```

  **Реализация в заголовке:** [miniaudio.h:59091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59091) · [LMX adapter: audio.lm2:40461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40461)

  Источник: [miniaudio.h:6108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6108) · [LMX adapter: audio.lm2:40461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40461) · [miniaudio.h:59091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59091) · [LMX adapter: audio.lm2:40461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40461)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_3e3ed68c5171484e).

  <a id="reading-method-capi_3e3ed68c5171484e"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_duplex_rb_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51124)

  **Форма вызова [`ma_duplex_rb_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51124):**

  ```lm2
  audio.miniaudio\ma_duplex_rb_uninit(input_pRB)
  ```

  **Реализация в заголовке:** [miniaudio.h:59112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59112) · [LMX adapter: audio.lm2:51119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51119)

  Источник: [miniaudio.h:6109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6109) · [LMX adapter: audio.lm2:51119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51119) · [miniaudio.h:59112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59112) · [LMX adapter: audio.lm2:51119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51119)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_2a114e96a2bfd9d4).

  <a id="reading-method-capi_2a114e96a2bfd9d4"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_rb_acquire_read`](../../docs/core_catalog/bindings/audio.lm2#L47114)

  **Форма вызова [`ma_rb_acquire_read`](../../docs/core_catalog/bindings/audio.lm2#L47114):**

  ```lm2
  audio.miniaudio\ma_rb_acquire_read(input_pRB input_pSizeInBytes input_ppBufferOut)
  ```

  **Реализация в заголовке:** [miniaudio.h:58415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58415) · [LMX adapter: audio.lm2:47103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47103)

  Источник: [miniaudio.h:6046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6046) · [LMX adapter: audio.lm2:47103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47103) · [miniaudio.h:6040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6040) · [LMX adapter: audio.lm2:47103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47103)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5e262dcf92d8bd74).

  <a id="reading-method-capi_5e262dcf92d8bd74"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_rb_acquire_write`](../../docs/core_catalog/bindings/audio.lm2#L47123)

  **Форма вызова [`ma_rb_acquire_write`](../../docs/core_catalog/bindings/audio.lm2#L47123):**

  ```lm2
  audio.miniaudio\ma_rb_acquire_write(input_pRB input_pSizeInBytes input_ppBufferOut)
  ```

  **Реализация в заголовке:** [miniaudio.h:58491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58491) · [LMX adapter: audio.lm2:47103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47103)

  Источник: [miniaudio.h:6048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6048) · [LMX adapter: audio.lm2:47103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47103) · [miniaudio.h:6040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6040) · [LMX adapter: audio.lm2:47103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47103)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f35954fd15369554).

  <a id="reading-method-capi_f35954fd15369554"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_rb_available_read`](../../docs/core_catalog/bindings/audio.lm2#L51562)

  **Форма вызова [`ma_rb_available_read`](../../docs/core_catalog/bindings/audio.lm2#L51562):**

  ```lm2
  audio.miniaudio\ma_rb_available_read(input_pRB)
  ```

  **Реализация в заголовке:** [miniaudio.h:58687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58687) · [LMX adapter: audio.lm2:51556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51556)

  Источник: [miniaudio.h:6053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6053) · [LMX adapter: audio.lm2:51556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51556) · [miniaudio.h:6040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6040) · [LMX adapter: audio.lm2:51556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51556)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_14e009d41998ae2f).

  <a id="reading-method-capi_14e009d41998ae2f"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_rb_available_write`](../../docs/core_catalog/bindings/audio.lm2#L51568)

  **Форма вызова [`ma_rb_available_write`](../../docs/core_catalog/bindings/audio.lm2#L51568):**

  ```lm2
  audio.miniaudio\ma_rb_available_write(input_pRB)
  ```

  **Реализация в заголовке:** [miniaudio.h:58703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58703) · [LMX adapter: audio.lm2:51556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51556)

  Источник: [miniaudio.h:6054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6054) · [LMX adapter: audio.lm2:51556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51556) · [miniaudio.h:6040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6040) · [LMX adapter: audio.lm2:51556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51556)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_60f8cf2fba5dcaf8).

  <a id="reading-method-capi_60f8cf2fba5dcaf8"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_rb_commit_read`](../../docs/core_catalog/bindings/audio.lm2#L47155)

  **Форма вызова [`ma_rb_commit_read`](../../docs/core_catalog/bindings/audio.lm2#L47155):**

  ```lm2
  audio.miniaudio\ma_rb_commit_read(input_pRB input_sizeInBytes)
  ```

  **Реализация в заголовке:** [miniaudio.h:58458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58458) · [LMX adapter: audio.lm2:47147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47147)

  Источник: [miniaudio.h:6047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6047) · [LMX adapter: audio.lm2:47147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47147) · [miniaudio.h:6040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6040) · [LMX adapter: audio.lm2:47147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47147)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_34e8c7cc9ae41095).

  <a id="reading-method-capi_34e8c7cc9ae41095"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_rb_commit_write`](../../docs/core_catalog/bindings/audio.lm2#L47162)

  **Форма вызова [`ma_rb_commit_write`](../../docs/core_catalog/bindings/audio.lm2#L47162):**

  ```lm2
  audio.miniaudio\ma_rb_commit_write(input_pRB input_sizeInBytes)
  ```

  **Реализация в заголовке:** [miniaudio.h:58540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58540) · [LMX adapter: audio.lm2:47147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47147)

  Источник: [miniaudio.h:6049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6049) · [LMX adapter: audio.lm2:47147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47147) · [miniaudio.h:6040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6040) · [LMX adapter: audio.lm2:47147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47147)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_e906679447300bae).

  <a id="reading-method-capi_e906679447300bae"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_rb_get_subbuffer_offset`](../../docs/core_catalog/bindings/audio.lm2#L47174)

  **Форма вызова [`ma_rb_get_subbuffer_offset`](../../docs/core_catalog/bindings/audio.lm2#L47174):**

  ```lm2
  audio.miniaudio\ma_rb_get_subbuffer_offset(input_pRB input_subbufferIndex)
  ```

  **Реализация в заголовке:** [miniaudio.h:58734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58734) · [LMX adapter: audio.lm2:47166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47166)

  Источник: [miniaudio.h:6057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6057) · [LMX adapter: audio.lm2:47166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47166) · [miniaudio.h:6040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6040) · [LMX adapter: audio.lm2:47166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47166)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_20b034a848325d65).

  <a id="reading-method-capi_20b034a848325d65"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_rb_get_subbuffer_ptr`](../../docs/core_catalog/bindings/audio.lm2#L47189)

  **Форма вызова [`ma_rb_get_subbuffer_ptr`](../../docs/core_catalog/bindings/audio.lm2#L47189):**

  ```lm2
  audio.miniaudio\ma_rb_get_subbuffer_ptr(input_pRB input_subbufferIndex input_pBuffer)
  ```

  **Реализация в заголовке:** [miniaudio.h:58743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58743) · [LMX adapter: audio.lm2:47179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47179)

  Источник: [miniaudio.h:6058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6058) · [LMX adapter: audio.lm2:47179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47179) · [miniaudio.h:58743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58743) · [LMX adapter: audio.lm2:47179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47179)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_468a46d4ab5a6464).

  <a id="reading-method-capi_468a46d4ab5a6464"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_rb_get_subbuffer_size`](../../docs/core_catalog/bindings/audio.lm2#L51578)

  **Форма вызова [`ma_rb_get_subbuffer_size`](../../docs/core_catalog/bindings/audio.lm2#L51578):**

  ```lm2
  audio.miniaudio\ma_rb_get_subbuffer_size(input_pRB)
  ```

  <a id="worked-capi_9644b098f1389f3a"></a>
  **Пример на LMX · `ma_rb_get_subbuffer_size`**

  В кольцевом буфере четыре блока по 512 байтов. Вычислим суммарный объём полезных данных.

  ```lm2
  RingCapacity:
      ring :@audio.miniaudio\ma_rb
      return: size_t
      run:
          blockBytes :size_t audio.miniaudio\ma_rb_get_subbuffer_size(ring)
          return: blockBytes * 4
  ```

  Четыре блока вмещают 2048 байтов. Возможные промежутки между ними в это число не входят.

  **Реализация в заголовке:** [miniaudio.h:58712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58712) · [LMX adapter: audio.lm2:51572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51572)

  Источник: [miniaudio.h:6055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6055) · [LMX adapter: audio.lm2:51572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51572) · [miniaudio.h:6040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6040) · [LMX adapter: audio.lm2:51572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51572)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_9644b098f1389f3a).

  <a id="reading-method-capi_9644b098f1389f3a"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_rb_get_subbuffer_stride`](../../docs/core_catalog/bindings/audio.lm2#L51584)

  **Форма вызова [`ma_rb_get_subbuffer_stride`](../../docs/core_catalog/bindings/audio.lm2#L51584):**

  ```lm2
  audio.miniaudio\ma_rb_get_subbuffer_stride(input_pRB)
  ```

  **Реализация в заголовке:** [miniaudio.h:58721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58721) · [LMX adapter: audio.lm2:51572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51572)

  Источник: [miniaudio.h:6056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6056) · [LMX adapter: audio.lm2:51572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51572) · [miniaudio.h:6040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6040) · [LMX adapter: audio.lm2:51572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51572)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_ea29a5c5088078e0).

  <a id="reading-method-capi_ea29a5c5088078e0"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_rb_init`](../../docs/core_catalog/bindings/audio.lm2#L49563)

  **Форма вызова [`ma_rb_init`](../../docs/core_catalog/bindings/audio.lm2#L49563):**

  ```lm2
  audio.miniaudio\ma_rb_init(input_bufferSizeInBytes input_pOptionalPreallocatedBuffer input_pAllocationCallbacks input_pRB)
  ```

  **Реализация в заголовке:** [miniaudio.h:58389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58389) · [LMX adapter: audio.lm2:49549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49549)

  Источник: [miniaudio.h:6043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6043) · [LMX adapter: audio.lm2:49549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49549) · [miniaudio.h:58389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58389) · [LMX adapter: audio.lm2:49549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49549)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_0ac98844f57a1b23).

  <a id="reading-method-capi_0ac98844f57a1b23"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_rb_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L49621)

  **Форма вызова [`ma_rb_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L49621):**

  ```lm2
  audio.miniaudio\ma_rb_init_ex(input_subbufferSizeInBytes input_subbufferCount input_subbufferStrideInBytes input_pOptionalPreallocatedBuffer input_pAllocationCallbacks input_pRB)
  ```

  **Реализация в заголовке:** [miniaudio.h:58336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58336) · [LMX adapter: audio.lm2:49605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49605)

  Источник: [miniaudio.h:6042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6042) · [LMX adapter: audio.lm2:49605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49605) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [LMX adapter: audio.lm2:49605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49605)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_d62cd5ba987b4c20).

  <a id="reading-method-capi_d62cd5ba987b4c20"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_rb_pointer_distance`](../../docs/core_catalog/bindings/audio.lm2#L51552)

  Возвращает расстояние между pointer записи и pointer чтения. Никогда не должно быть отрицательным для правильной программы. Возвращает количество byte, которые можно прочитать до того, как pointer чтения достигнет pointer записи.

  **Форма вызова [`ma_rb_pointer_distance`](../../docs/core_catalog/bindings/audio.lm2#L51552):**

  ```lm2
  audio.miniaudio\ma_rb_pointer_distance(input_pRB)
  ```

  **Реализация в заголовке:** [miniaudio.h:58661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58661) · [LMX adapter: audio.lm2:51544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51544)

  Источник: [miniaudio.h:6052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6052) · [LMX adapter: audio.lm2:51544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51544) · [miniaudio.h:6040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6040) · [LMX adapter: audio.lm2:51544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51544)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_453728db6b9a34c6).

  <a id="reading-method-capi_453728db6b9a34c6"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_rb_reset`](../../docs/core_catalog/bindings/audio.lm2#L51593)

  **Форма вызова [`ma_rb_reset`](../../docs/core_catalog/bindings/audio.lm2#L51593):**

  ```lm2
  audio.miniaudio\ma_rb_reset(input_pRB)
  ```

  **Реализация в заголовке:** [miniaudio.h:58405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58405) · [LMX adapter: audio.lm2:51588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51588)

  Источник: [miniaudio.h:6045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6045) · [LMX adapter: audio.lm2:51588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51588) · [miniaudio.h:6040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6040) · [LMX adapter: audio.lm2:51588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51588)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f9dfcb537276dbb2).

  <a id="reading-method-capi_f9dfcb537276dbb2"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_rb_seek_read`](../../docs/core_catalog/bindings/audio.lm2#L47136)

  **Форма вызова [`ma_rb_seek_read`](../../docs/core_catalog/bindings/audio.lm2#L47136):**

  ```lm2
  audio.miniaudio\ma_rb_seek_read(input_pRB input_offsetInBytes)
  ```

  **Реализация в заголовке:** [miniaudio.h:58573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58573) · [LMX adapter: audio.lm2:47128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47128)

  Источник: [miniaudio.h:6050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6050) · [LMX adapter: audio.lm2:47128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47128) · [miniaudio.h:58573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58573) · [LMX adapter: audio.lm2:47128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47128)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_e63c29de8c4ea0b8).

  <a id="reading-method-capi_e63c29de8c4ea0b8"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_rb_seek_write`](../../docs/core_catalog/bindings/audio.lm2#L47143)

  **Форма вызова [`ma_rb_seek_write`](../../docs/core_catalog/bindings/audio.lm2#L47143):**

  ```lm2
  audio.miniaudio\ma_rb_seek_write(input_pRB input_offsetInBytes)
  ```

  **Реализация в заголовке:** [miniaudio.h:58617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58617) · [LMX adapter: audio.lm2:47128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47128)

  Источник: [miniaudio.h:6051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6051) · [LMX adapter: audio.lm2:47128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47128) · [miniaudio.h:58617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58617) · [LMX adapter: audio.lm2:47128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47128)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_9f1e590c25b0a09f).

  <a id="reading-method-capi_9f1e590c25b0a09f"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_rb_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51599)

  **Форма вызова [`ma_rb_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51599):**

  ```lm2
  audio.miniaudio\ma_rb_uninit(input_pRB)
  ```

  **Реализация в заголовке:** [miniaudio.h:58394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58394) · [LMX adapter: audio.lm2:51588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51588)

  Источник: [miniaudio.h:6044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6044) · [LMX adapter: audio.lm2:51588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51588) · [miniaudio.h:6040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6040) · [LMX adapter: audio.lm2:51588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51588)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a76530e8e92930c0).

  <a id="reading-method-capi_a76530e8e92930c0"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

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

- [`audio.ma_resource_manager_config_init`](../../docs/core_catalog/bindings/audio.lm2#L49696)

  **Форма вызова [`ma_resource_manager_config_init`](../../docs/core_catalog/bindings/audio.lm2#L49696):**

  ```lm2
  audio.miniaudio\ma_resource_manager_config_init()
  ```

  **Реализация в заголовке:** [miniaudio.h:70185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-70185) · [LMX adapter: audio.lm2:49691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49691)

  Источник: [miniaudio.h:10541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10541) · [LMX adapter: audio.lm2:49691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49691)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_981c83b89b81f0bd).

  <a id="reading-method-capi_981c83b89b81f0bd"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_resource_manager_data_buffer_get_available_frames`](../../docs/core_catalog/bindings/audio.lm2#L47646)

  **Форма вызова [`ma_resource_manager_data_buffer_get_available_frames`](../../docs/core_catalog/bindings/audio.lm2#L47646):**

  ```lm2
  audio.miniaudio\ma_resource_manager_data_buffer_get_available_frames(input_pDataBuffer input_pAvailableFrames)
  ```

  **Реализация в заголовке:** [miniaudio.h:71890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71890) · [LMX adapter: audio.lm2:47638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47638)

  Источник: [miniaudio.h:10587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10587) · [LMX adapter: audio.lm2:47638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47638) · [miniaudio.h:71890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71890) · [LMX adapter: audio.lm2:47638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47638)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_7b9c85c74667e01d).

  <a id="reading-method-capi_7b9c85c74667e01d"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_resource_manager_data_buffer_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47658)

  **Форма вызова [`ma_resource_manager_data_buffer_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47658):**

  ```lm2
  audio.miniaudio\ma_resource_manager_data_buffer_get_cursor_in_pcm_frames(input_pDataBuffer input_pCursor)
  ```

  **Реализация в заголовке:** [miniaudio.h:71815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71815) · [LMX adapter: audio.lm2:47650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47650)

  Источник: [miniaudio.h:10582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10582) · [LMX adapter: audio.lm2:47650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47650) · [miniaudio.h:71815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71815) · [LMX adapter: audio.lm2:47650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47650)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_1c434c3423dd4e3f).

  <a id="reading-method-capi_1c434c3423dd4e3f"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_resource_manager_data_buffer_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L47633)

  **Форма вызова [`ma_resource_manager_data_buffer_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L47633):**

  ```lm2
  audio.miniaudio\ma_resource_manager_data_buffer_get_data_format(input_pDataBuffer input_pFormat input_pChannels input_pSampleRate input_pChannelMap input_channelMapCap)
  ```

  **Реализация в заголовке:** [miniaudio.h:71772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71772) · [LMX adapter: audio.lm2:47618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47618)

  Источник: [miniaudio.h:10581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10581) · [LMX adapter: audio.lm2:47618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47618) · [miniaudio.h:71772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71772) · [LMX adapter: audio.lm2:47618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47618)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_48598c95d9d66161).

  <a id="reading-method-capi_48598c95d9d66161"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_resource_manager_data_buffer_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47670)

  **Форма вызова [`ma_resource_manager_data_buffer_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47670):**

  ```lm2
  audio.miniaudio\ma_resource_manager_data_buffer_get_length_in_pcm_frames(input_pDataBuffer input_pLength)
  ```

  <a id="worked-capi_486b62bd6e9dc70e"></a>
  **Пример на LMX · `ma_resource_manager_data_buffer_get_length_in_pcm_frames`**

  Дождёмся загрузки короткой заставки длиной полсекунды при 48 000 Гц. Запросим её длину у менеджера ресурсов.

  ```lm2
  ClipLength:
      clip :@audio.miniaudio\ma_resource_manager_data_buffer
      frames :@audio.miniaudio\ma_uint64
      return: audio.miniaudio\ma_result
      run:
          return: audio.miniaudio\ma_resource_manager_data_buffer_get_length_in_pcm_frames(clip frames)
  ```

  Код 0 разрешает читать результат. Длина заставки равна 24 000 кадров.

  **Реализация в заголовке:** [miniaudio.h:71855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71855) · [LMX adapter: audio.lm2:47662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47662)

  Источник: [miniaudio.h:10583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10583) · [LMX adapter: audio.lm2:47662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47662) · [miniaudio.h:10461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10461) · [LMX adapter: audio.lm2:47662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47662)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_486b62bd6e9dc70e).

  <a id="reading-method-capi_486b62bd6e9dc70e"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_resource_manager_data_buffer_init`](../../docs/core_catalog/bindings/audio.lm2#L47413)

  **Форма вызова [`ma_resource_manager_data_buffer_init`](../../docs/core_catalog/bindings/audio.lm2#L47413):**

  ```lm2
  audio.miniaudio\ma_resource_manager_data_buffer_init(input_pResourceManager input_pFilePath input_flags input_pNotifications input_pDataBuffer)
  ```

  **Реализация в заголовке:** [miniaudio.h:71513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71513) · [LMX adapter: audio.lm2:47395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47395)

  Источник: [miniaudio.h:10575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10575) · [LMX adapter: audio.lm2:47395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47395) · [miniaudio.h:71513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71513) · [LMX adapter: audio.lm2:47395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47395)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_584b86f11b4e685e).

  <a id="reading-method-capi_584b86f11b4e685e"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_resource_manager_data_buffer_init_copy`](../../docs/core_catalog/bindings/audio.lm2#L47908)

  **Форма вызова [`ma_resource_manager_data_buffer_init_copy`](../../docs/core_catalog/bindings/audio.lm2#L47908):**

  ```lm2
  audio.miniaudio\ma_resource_manager_data_buffer_init_copy(input_pResourceManager input_pExistingDataBuffer input_pDataBuffer)
  ```

  **Реализация в заголовке:** [miniaudio.h:71537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71537) · [LMX adapter: audio.lm2:47895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47895)

  Источник: [miniaudio.h:10577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10577) · [LMX adapter: audio.lm2:47895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47895) · [miniaudio.h:10461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10461) · [LMX adapter: audio.lm2:47895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47895)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_82141192d22ca93d).

  <a id="reading-method-capi_82141192d22ca93d"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_resource_manager_data_buffer_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L47986)

  buffer данных.

  **Форма вызова [`ma_resource_manager_data_buffer_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L47986):**

  ```lm2
  audio.miniaudio\ma_resource_manager_data_buffer_init_ex(input_pResourceManager input_pConfig input_pDataBuffer)
  ```

  **Реализация в заголовке:** [miniaudio.h:71508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71508) · [LMX adapter: audio.lm2:47971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47971)

  Источник: [miniaudio.h:10573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10573) · [LMX adapter: audio.lm2:47971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47971) · [miniaudio.h:10574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10574) · [LMX adapter: audio.lm2:47971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47971)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_4a952968086da918).

  <a id="reading-method-capi_4a952968086da918"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_resource_manager_data_buffer_init_w`](../../docs/core_catalog/bindings/audio.lm2#L47568)

  **Форма вызова [`ma_resource_manager_data_buffer_init_w`](../../docs/core_catalog/bindings/audio.lm2#L47568):**

  ```lm2
  audio.miniaudio\ma_resource_manager_data_buffer_init_w(input_pResourceManager input_pFilePath input_flags input_pNotifications input_pDataBuffer)
  ```

  **Реализация в заголовке:** [miniaudio.h:71525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71525) · [LMX adapter: audio.lm2:47550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47550)

  Источник: [miniaudio.h:10576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10576) · [LMX adapter: audio.lm2:47550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47550) · [miniaudio.h:71525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71525) · [LMX adapter: audio.lm2:47550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47550)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_2bf65335ee85e4e1).

  <a id="reading-method-capi_2bf65335ee85e4e1"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_resource_manager_data_buffer_is_looping`](../../docs/core_catalog/bindings/audio.lm2#L50275)

  **Форма вызова [`ma_resource_manager_data_buffer_is_looping`](../../docs/core_catalog/bindings/audio.lm2#L50275):**

  ```lm2
  audio.miniaudio\ma_resource_manager_data_buffer_is_looping(input_pDataBuffer)
  ```

  **Реализация в заголовке:** [miniaudio.h:71885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71885) · [LMX adapter: audio.lm2:50269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50269)

  Источник: [miniaudio.h:10586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10586) · [LMX adapter: audio.lm2:50269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50269) · [miniaudio.h:10461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10461) · [LMX adapter: audio.lm2:50269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50269)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_2b2f27bd7674e0e3).

  <a id="reading-method-capi_2b2f27bd7674e0e3"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_resource_manager_data_buffer_result`](../../docs/core_catalog/bindings/audio.lm2#L50285)

  **Форма вызова [`ma_resource_manager_data_buffer_result`](../../docs/core_catalog/bindings/audio.lm2#L50285):**

  ```lm2
  audio.miniaudio\ma_resource_manager_data_buffer_result(input_pDataBuffer)
  ```

  **Реализация в заголовке:** [miniaudio.h:71871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71871) · [LMX adapter: audio.lm2:50279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50279)

  Источник: [miniaudio.h:10584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10584) · [LMX adapter: audio.lm2:50279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50279) · [miniaudio.h:10461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10461) · [LMX adapter: audio.lm2:50279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50279)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_d4cce65452e5b30e).

  <a id="reading-method-capi_d4cce65452e5b30e"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_resource_manager_data_buffer_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L47594)

  **Форма вызова [`ma_resource_manager_data_buffer_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L47594):**

  ```lm2
  audio.miniaudio\ma_resource_manager_data_buffer_seek_to_pcm_frame(input_pDataBuffer input_frameIndex)
  ```

  **Реализация в заголовке:** [miniaudio.h:71747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71747) · [LMX adapter: audio.lm2:47586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47586)

  Источник: [miniaudio.h:10580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10580) · [LMX adapter: audio.lm2:47586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47586) · [miniaudio.h:71747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71747) · [LMX adapter: audio.lm2:47586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47586)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_7a81f647277a6523).

  <a id="reading-method-capi_7a81f647277a6523"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_resource_manager_data_buffer_set_looping`](../../docs/core_catalog/bindings/audio.lm2#L47581)

  **Форма вызова [`ma_resource_manager_data_buffer_set_looping`](../../docs/core_catalog/bindings/audio.lm2#L47581):**

  ```lm2
  audio.miniaudio\ma_resource_manager_data_buffer_set_looping(input_pDataBuffer input_isLooping)
  ```

  **Реализация в заголовке:** [miniaudio.h:71880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71880) · [LMX adapter: audio.lm2:47573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47573)

  Источник: [miniaudio.h:10585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10585) · [LMX adapter: audio.lm2:47573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47573) · [miniaudio.h:71880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71880) · [LMX adapter: audio.lm2:47573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47573)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_3a40dcd59dd67e82).

  <a id="reading-method-capi_3a40dcd59dd67e82"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_resource_manager_data_buffer_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51665)

  **Форма вызова [`ma_resource_manager_data_buffer_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51665):**

  ```lm2
  audio.miniaudio\ma_resource_manager_data_buffer_uninit(input_pDataBuffer)
  ```

  **Реализация в заголовке:** [miniaudio.h:71569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71569) · [LMX adapter: audio.lm2:51659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51659)

  Источник: [miniaudio.h:10578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10578) · [LMX adapter: audio.lm2:51659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51659) · [miniaudio.h:10461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10461) · [LMX adapter: audio.lm2:51659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51659)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_9d4260b12c3df761).

  <a id="reading-method-capi_9d4260b12c3df761"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_resource_manager_data_source_config_init`](../../docs/core_catalog/bindings/audio.lm2#L49704)

  **Форма вызова [`ma_resource_manager_data_source_config_init`](../../docs/core_catalog/bindings/audio.lm2#L49704):**

  ```lm2
  audio.miniaudio\ma_resource_manager_data_source_config_init()
  ```

  **Реализация в заголовке:** [miniaudio.h:70425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-70425) · [LMX adapter: audio.lm2:49699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49699)

  Источник: [miniaudio.h:10408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10408) · [LMX adapter: audio.lm2:49699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49699)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_d30cf2d0160740c5).

  <a id="reading-method-capi_d30cf2d0160740c5"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_resource_manager_data_source_get_available_frames`](../../docs/core_catalog/bindings/audio.lm2#L47748)

  **Форма вызова [`ma_resource_manager_data_source_get_available_frames`](../../docs/core_catalog/bindings/audio.lm2#L47748):**

  ```lm2
  audio.miniaudio\ma_resource_manager_data_source_get_available_frames(input_pDataSource input_pAvailableFrames)
  ```

  **Реализация в заголовке:** [miniaudio.h:73003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-73003) · [LMX adapter: audio.lm2:47740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47740)

  Источник: [miniaudio.h:10618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10618) · [LMX adapter: audio.lm2:47740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47740) · [miniaudio.h:73003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-73003) · [LMX adapter: audio.lm2:47740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47740)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8cd9f0ab16d15483).

  <a id="reading-method-capi_8cd9f0ab16d15483"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_resource_manager_data_source_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47760)

  **Форма вызова [`ma_resource_manager_data_source_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47760):**

  ```lm2
  audio.miniaudio\ma_resource_manager_data_source_get_cursor_in_pcm_frames(input_pDataSource input_pCursor)
  ```

  **Реализация в заголовке:** [miniaudio.h:72938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72938) · [LMX adapter: audio.lm2:47752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47752)

  Источник: [miniaudio.h:10613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10613) · [LMX adapter: audio.lm2:47752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47752) · [miniaudio.h:72938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72938) · [LMX adapter: audio.lm2:47752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47752)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_9d08fb4be25ad92b).

  <a id="reading-method-capi_9d08fb4be25ad92b"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_resource_manager_data_source_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L47735)

  **Форма вызова [`ma_resource_manager_data_source_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L47735):**

  ```lm2
  audio.miniaudio\ma_resource_manager_data_source_get_data_format(input_pDataSource input_pFormat input_pChannels input_pSampleRate input_pChannelMap input_channelMapCap)
  ```

  **Реализация в заголовке:** [miniaudio.h:72925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72925) · [LMX adapter: audio.lm2:47720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47720)

  Источник: [miniaudio.h:10612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10612) · [LMX adapter: audio.lm2:47720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47720) · [miniaudio.h:72925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72925) · [LMX adapter: audio.lm2:47720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47720)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_aaf785cdb82bdd14).

  <a id="reading-method-capi_aaf785cdb82bdd14"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_resource_manager_data_source_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47772)

  **Форма вызова [`ma_resource_manager_data_source_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47772):**

  ```lm2
  audio.miniaudio\ma_resource_manager_data_source_get_length_in_pcm_frames(input_pDataSource input_pLength)
  ```

  **Реализация в заголовке:** [miniaudio.h:72951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72951) · [LMX adapter: audio.lm2:47764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47764)

  Источник: [miniaudio.h:10614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10614) · [LMX adapter: audio.lm2:47764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47764) · [miniaudio.h:10510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10510) · [LMX adapter: audio.lm2:47764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47764)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_d53fc4438fbefbed).

  <a id="reading-method-capi_d53fc4438fbefbed"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_resource_manager_data_source_init`](../../docs/core_catalog/bindings/audio.lm2#L47367)

  **Форма вызова [`ma_resource_manager_data_source_init`](../../docs/core_catalog/bindings/audio.lm2#L47367):**

  ```lm2
  audio.miniaudio\ma_resource_manager_data_source_init(input_pResourceManager input_pName input_flags input_pNotifications input_pDataSource)
  ```

  **Реализация в заголовке:** [miniaudio.h:72805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72805) · [LMX adapter: audio.lm2:47349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47349)

  Источник: [miniaudio.h:10606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10606) · [LMX adapter: audio.lm2:47349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47349) · [miniaudio.h:72805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72805) · [LMX adapter: audio.lm2:47349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47349)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_cc955d8696cb52b4).

  <a id="reading-method-capi_cc955d8696cb52b4"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_resource_manager_data_source_init_copy`](../../docs/core_catalog/bindings/audio.lm2#L47966)

  **Форма вызова [`ma_resource_manager_data_source_init_copy`](../../docs/core_catalog/bindings/audio.lm2#L47966):**

  ```lm2
  audio.miniaudio\ma_resource_manager_data_source_init_copy(input_pResourceManager input_pExistingDataSource input_pDataSource)
  ```

  **Реализация в заголовке:** [miniaudio.h:72829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72829) · [LMX adapter: audio.lm2:47953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47953)

  Источник: [miniaudio.h:10608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10608) · [LMX adapter: audio.lm2:47953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47953) · [miniaudio.h:10510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10510) · [LMX adapter: audio.lm2:47953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47953)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_4fcf3d9812fb8d6f).

  <a id="reading-method-capi_4fcf3d9812fb8d6f"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_resource_manager_data_source_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L47948)

  Источники данных.

  **Форма вызова [`ma_resource_manager_data_source_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L47948):**

  ```lm2
  audio.miniaudio\ma_resource_manager_data_source_init_ex(input_pResourceManager input_pConfig input_pDataSource)
  ```

  **Реализация в заголовке:** [miniaudio.h:72788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72788) · [LMX adapter: audio.lm2:47933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47933)

  Источник: [miniaudio.h:10604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10604) · [LMX adapter: audio.lm2:47933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47933) · [miniaudio.h:10605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10605) · [LMX adapter: audio.lm2:47933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47933)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_972e2253ec334bb5).

  <a id="reading-method-capi_972e2253ec334bb5"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_resource_manager_data_source_init_w`](../../docs/core_catalog/bindings/audio.lm2#L47522)

  **Форма вызова [`ma_resource_manager_data_source_init_w`](../../docs/core_catalog/bindings/audio.lm2#L47522):**

  ```lm2
  audio.miniaudio\ma_resource_manager_data_source_init_w(input_pResourceManager input_pName input_flags input_pNotifications input_pDataSource)
  ```

  **Реализация в заголовке:** [miniaudio.h:72817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72817) · [LMX adapter: audio.lm2:47504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47504)

  Источник: [miniaudio.h:10607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10607) · [LMX adapter: audio.lm2:47504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47504) · [miniaudio.h:72817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72817) · [LMX adapter: audio.lm2:47504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47504)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_90e31d07def79f5d).

  <a id="reading-method-capi_90e31d07def79f5d"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_resource_manager_data_source_is_looping`](../../docs/core_catalog/bindings/audio.lm2#L50296)

  **Форма вызова [`ma_resource_manager_data_source_is_looping`](../../docs/core_catalog/bindings/audio.lm2#L50296):**

  ```lm2
  audio.miniaudio\ma_resource_manager_data_source_is_looping(input_pDataSource)
  ```

  **Реализация в заголовке:** [miniaudio.h:72990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72990) · [LMX adapter: audio.lm2:50290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50290)

  Источник: [miniaudio.h:10617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10617) · [LMX adapter: audio.lm2:50290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50290) · [miniaudio.h:10510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10510) · [LMX adapter: audio.lm2:50290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50290)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_6010f2eddf1bf98f).

  <a id="reading-method-capi_6010f2eddf1bf98f"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_resource_manager_data_source_result`](../../docs/core_catalog/bindings/audio.lm2#L50306)

  **Форма вызова [`ma_resource_manager_data_source_result`](../../docs/core_catalog/bindings/audio.lm2#L50306):**

  ```lm2
  audio.miniaudio\ma_resource_manager_data_source_result(input_pDataSource)
  ```

  **Реализация в заголовке:** [miniaudio.h:72964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72964) · [LMX adapter: audio.lm2:50300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50300)

  Источник: [miniaudio.h:10615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10615) · [LMX adapter: audio.lm2:50300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50300) · [miniaudio.h:10510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10510) · [LMX adapter: audio.lm2:50300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50300)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_69648de60145e242).

  <a id="reading-method-capi_69648de60145e242"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_resource_manager_data_source_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L47696)

  **Форма вызова [`ma_resource_manager_data_source_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L47696):**

  ```lm2
  audio.miniaudio\ma_resource_manager_data_source_seek_to_pcm_frame(input_pDataSource input_frameIndex)
  ```

  **Реализация в заголовке:** [miniaudio.h:72886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72886) · [LMX adapter: audio.lm2:47688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47688)

  Источник: [miniaudio.h:10611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10611) · [LMX adapter: audio.lm2:47688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47688) · [miniaudio.h:72886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72886) · [LMX adapter: audio.lm2:47688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47688)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8c7204d312976b6f).

  <a id="reading-method-capi_8c7204d312976b6f"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_resource_manager_data_source_set_looping`](../../docs/core_catalog/bindings/audio.lm2#L47683)

  **Форма вызова [`ma_resource_manager_data_source_set_looping`](../../docs/core_catalog/bindings/audio.lm2#L47683):**

  ```lm2
  audio.miniaudio\ma_resource_manager_data_source_set_looping(input_pDataSource input_isLooping)
  ```

  **Реализация в заголовке:** [miniaudio.h:72977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72977) · [LMX adapter: audio.lm2:47675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47675)

  Источник: [miniaudio.h:10616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10616) · [LMX adapter: audio.lm2:47675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47675) · [miniaudio.h:72977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72977) · [LMX adapter: audio.lm2:47675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47675)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_32837f086fdfb43c).

  <a id="reading-method-capi_32837f086fdfb43c"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_resource_manager_data_source_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51676)

  **Форма вызова [`ma_resource_manager_data_source_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51676):**

  ```lm2
  audio.miniaudio\ma_resource_manager_data_source_uninit(input_pDataSource)
  ```

  **Реализация в заголовке:** [miniaudio.h:72854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72854) · [LMX adapter: audio.lm2:51670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51670)

  Источник: [miniaudio.h:10609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10609) · [LMX adapter: audio.lm2:51670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51670) · [miniaudio.h:10510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10510) · [LMX adapter: audio.lm2:51670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51670)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_e19a969330878cfb).

  <a id="reading-method-capi_e19a969330878cfb"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_resource_manager_data_stream_get_available_frames`](../../docs/core_catalog/bindings/audio.lm2#L47850)

  **Форма вызова [`ma_resource_manager_data_stream_get_available_frames`](../../docs/core_catalog/bindings/audio.lm2#L47850):**

  ```lm2
  audio.miniaudio\ma_resource_manager_data_stream_get_available_frames(input_pDataStream input_pAvailableFrames)
  ```

  **Реализация в заголовке:** [miniaudio.h:72730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72730) · [LMX adapter: audio.lm2:47842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47842)

  Источник: [miniaudio.h:10602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10602) · [LMX adapter: audio.lm2:47842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47842) · [miniaudio.h:72730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72730) · [LMX adapter: audio.lm2:47842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47842)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f8f8a85b18ba1bef).

  <a id="reading-method-capi_f8f8a85b18ba1bef"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_resource_manager_data_stream_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47862)

  **Форма вызова [`ma_resource_manager_data_stream_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47862):**

  ```lm2
  audio.miniaudio\ma_resource_manager_data_stream_get_cursor_in_pcm_frames(input_pDataStream input_pCursor)
  ```

  **Реализация в заголовке:** [miniaudio.h:72640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72640) · [LMX adapter: audio.lm2:47854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47854)

  Источник: [miniaudio.h:10597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10597) · [LMX adapter: audio.lm2:47854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47854) · [miniaudio.h:72640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72640) · [LMX adapter: audio.lm2:47854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47854)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a666bbf6686c5697).

  <a id="reading-method-capi_a666bbf6686c5697"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_resource_manager_data_stream_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L47837)

  **Форма вызова [`ma_resource_manager_data_stream_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L47837):**

  ```lm2
  audio.miniaudio\ma_resource_manager_data_stream_get_data_format(input_pDataStream input_pFormat input_pChannels input_pSampleRate input_pChannelMap input_channelMapCap)
  ```

  **Реализация в заголовке:** [miniaudio.h:72604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72604) · [LMX adapter: audio.lm2:47822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47822)

  Источник: [miniaudio.h:10596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10596) · [LMX adapter: audio.lm2:47822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47822) · [miniaudio.h:72604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72604) · [LMX adapter: audio.lm2:47822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47822)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_2499bdaaca76daa9).

  <a id="reading-method-capi_2499bdaaca76daa9"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_resource_manager_data_stream_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47874)

  **Форма вызова [`ma_resource_manager_data_stream_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47874):**

  ```lm2
  audio.miniaudio\ma_resource_manager_data_stream_get_length_in_pcm_frames(input_pDataStream input_pLength)
  ```

  **Реализация в заголовке:** [miniaudio.h:72672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72672) · [LMX adapter: audio.lm2:47866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47866)

  Источник: [miniaudio.h:10598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10598) · [LMX adapter: audio.lm2:47866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47866) · [miniaudio.h:10482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10482) · [LMX adapter: audio.lm2:47866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47866)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_4f7bcc5bbda4a5c5).

  <a id="reading-method-capi_4f7bcc5bbda4a5c5"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_resource_manager_data_stream_init`](../../docs/core_catalog/bindings/audio.lm2#L47390)

  **Форма вызова [`ma_resource_manager_data_stream_init`](../../docs/core_catalog/bindings/audio.lm2#L47390):**

  ```lm2
  audio.miniaudio\ma_resource_manager_data_stream_init(input_pResourceManager input_pFilePath input_flags input_pNotifications input_pDataStream)
  ```

  **Реализация в заголовке:** [miniaudio.h:72239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72239) · [LMX adapter: audio.lm2:47372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47372)

  Источник: [miniaudio.h:10591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10591) · [LMX adapter: audio.lm2:47372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47372) · [miniaudio.h:72239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72239) · [LMX adapter: audio.lm2:47372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47372)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_92c05683a582090c).

  <a id="reading-method-capi_92c05683a582090c"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_resource_manager_data_stream_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L47928)

  stream данных.

  **Форма вызова [`ma_resource_manager_data_stream_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L47928):**

  ```lm2
  audio.miniaudio\ma_resource_manager_data_stream_init_ex(input_pResourceManager input_pConfig input_pDataStream)
  ```

  **Реализация в заголовке:** [miniaudio.h:72102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72102) · [LMX adapter: audio.lm2:47913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47913)

  Источник: [miniaudio.h:10589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10589) · [LMX adapter: audio.lm2:47913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47913) · [miniaudio.h:10590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10590) · [LMX adapter: audio.lm2:47913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47913)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_7b61d3f476daaebf).

  <a id="reading-method-capi_7b61d3f476daaebf"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_resource_manager_data_stream_init_w`](../../docs/core_catalog/bindings/audio.lm2#L47545)

  **Форма вызова [`ma_resource_manager_data_stream_init_w`](../../docs/core_catalog/bindings/audio.lm2#L47545):**

  ```lm2
  audio.miniaudio\ma_resource_manager_data_stream_init_w(input_pResourceManager input_pFilePath input_flags input_pNotifications input_pDataStream)
  ```

  **Реализация в заголовке:** [miniaudio.h:72251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72251) · [LMX adapter: audio.lm2:47527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47527)

  Источник: [miniaudio.h:10592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10592) · [LMX adapter: audio.lm2:47527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47527) · [miniaudio.h:72251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72251) · [LMX adapter: audio.lm2:47527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47527)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_7c3ac67f0bb20a77).

  <a id="reading-method-capi_7c3ac67f0bb20a77"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_resource_manager_data_stream_is_looping`](../../docs/core_catalog/bindings/audio.lm2#L50318)

  **Форма вызова [`ma_resource_manager_data_stream_is_looping`](../../docs/core_catalog/bindings/audio.lm2#L50318):**

  ```lm2
  audio.miniaudio\ma_resource_manager_data_stream_is_looping(input_pDataStream)
  ```

  **Реализация в заголовке:** [miniaudio.h:72721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72721) · [LMX adapter: audio.lm2:50311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50311)

  Источник: [miniaudio.h:10601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10601) · [LMX adapter: audio.lm2:50311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50311) · [miniaudio.h:10482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10482) · [LMX adapter: audio.lm2:50311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50311)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_70bf22e303211ef7).

  <a id="reading-method-capi_70bf22e303211ef7"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_resource_manager_data_stream_result`](../../docs/core_catalog/bindings/audio.lm2#L50329)

  **Форма вызова [`ma_resource_manager_data_stream_result`](../../docs/core_catalog/bindings/audio.lm2#L50329):**

  ```lm2
  audio.miniaudio\ma_resource_manager_data_stream_result(input_pDataStream)
  ```

  **Реализация в заголовке:** [miniaudio.h:72707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72707) · [LMX adapter: audio.lm2:50322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50322)

  Источник: [miniaudio.h:10599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10599) · [LMX adapter: audio.lm2:50322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50322) · [miniaudio.h:10482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10482) · [LMX adapter: audio.lm2:50322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50322)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_911e9d75461c84ca).

  <a id="reading-method-capi_911e9d75461c84ca"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_resource_manager_data_stream_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L47798)

  **Форма вызова [`ma_resource_manager_data_stream_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L47798):**

  ```lm2
  audio.miniaudio\ma_resource_manager_data_stream_seek_to_pcm_frame(input_pDataStream input_frameIndex)
  ```

  **Реализация в заголовке:** [miniaudio.h:72548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72548) · [LMX adapter: audio.lm2:47790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47790)

  Источник: [miniaudio.h:10595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10595) · [LMX adapter: audio.lm2:47790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47790) · [miniaudio.h:72548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72548) · [LMX adapter: audio.lm2:47790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47790)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_2ab300db27e61655).

  <a id="reading-method-capi_2ab300db27e61655"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_resource_manager_data_stream_set_looping`](../../docs/core_catalog/bindings/audio.lm2#L47785)

  **Форма вызова [`ma_resource_manager_data_stream_set_looping`](../../docs/core_catalog/bindings/audio.lm2#L47785):**

  ```lm2
  audio.miniaudio\ma_resource_manager_data_stream_set_looping(input_pDataStream input_isLooping)
  ```

  **Реализация в заголовке:** [miniaudio.h:72716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72716) · [LMX adapter: audio.lm2:47777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47777)

  Источник: [miniaudio.h:10600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10600) · [LMX adapter: audio.lm2:47777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47777) · [miniaudio.h:72716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72716) · [LMX adapter: audio.lm2:47777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47777)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5451d521e89c6f50).

  <a id="reading-method-capi_5451d521e89c6f50"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_resource_manager_data_stream_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51687)

  **Форма вызова [`ma_resource_manager_data_stream_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51687):**

  ```lm2
  audio.miniaudio\ma_resource_manager_data_stream_uninit(input_pDataStream)
  ```

  **Реализация в заголовке:** [miniaudio.h:72263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72263) · [LMX adapter: audio.lm2:51681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51681)

  Источник: [miniaudio.h:10593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10593) · [LMX adapter: audio.lm2:51681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51681) · [miniaudio.h:10482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10482) · [LMX adapter: audio.lm2:51681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51681)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_cb38ce55b7f59d6f).

  <a id="reading-method-capi_cb38ce55b7f59d6f"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_resource_manager_get_log`](../../docs/core_catalog/bindings/audio.lm2#L51644)

  **Форма вызова [`ma_resource_manager_get_log`](../../docs/core_catalog/bindings/audio.lm2#L51644):**

  ```lm2
  audio.miniaudio\ma_resource_manager_get_log(input_pResourceManager)
  ```

  **Реализация в заголовке:** [miniaudio.h:70414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-70414) · [LMX adapter: audio.lm2:51637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51637)

  Источник: [miniaudio.h:10559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10559) · [LMX adapter: audio.lm2:51637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51637) · [miniaudio.h:10543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10543) · [LMX adapter: audio.lm2:51637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51637)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_c2a42dc8df694861).

  <a id="reading-method-capi_c2a42dc8df694861"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_resource_manager_init`](../../docs/core_catalog/bindings/audio.lm2#L43372)

  Иниц.

  **Форма вызова [`ma_resource_manager_init`](../../docs/core_catalog/bindings/audio.lm2#L43372):**

  ```lm2
  audio.miniaudio\ma_resource_manager_init(input_pConfig input_pResourceManager)
  ```

  **Реализация в заголовке:** [miniaudio.h:70211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-70211) · [LMX adapter: audio.lm2:43360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43360)

  Источник: [miniaudio.h:10556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10556) · [LMX adapter: audio.lm2:43360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43360) · [miniaudio.h:10557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10557) · [LMX adapter: audio.lm2:43360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43360)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_04b4f340837b9a69).

  <a id="reading-method-capi_04b4f340837b9a69"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_resource_manager_next_job`](../../docs/core_catalog/bindings/audio.lm2#L48001)

  **Форма вызова [`ma_resource_manager_next_job`](../../docs/core_catalog/bindings/audio.lm2#L48001):**

  ```lm2
  audio.miniaudio\ma_resource_manager_next_job(input_pResourceManager input_pJob)
  ```

  **Реализация в заголовке:** [miniaudio.h:73038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-73038) · [LMX adapter: audio.lm2:47991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47991)

  Источник: [miniaudio.h:10623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10623) · [LMX adapter: audio.lm2:47991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47991) · [miniaudio.h:73038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-73038) · [LMX adapter: audio.lm2:47991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47991)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5a4edfdafda53281).

  <a id="reading-method-capi_5a4edfdafda53281"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`audio.ma_resource_manager_pipeline_notifications_init`](../../docs/core_catalog/bindings/audio.lm2#L49712)

  **Форма вызова [`ma_resource_manager_pipeline_notifications_init`](../../docs/core_catalog/bindings/audio.lm2#L49712):**

  ```lm2
  audio.miniaudio\ma_resource_manager_pipeline_notifications_init()
  ```

  **Реализация в заголовке:** [miniaudio.h:69537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-69537) · [LMX adapter: audio.lm2:49707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49707)

  Источник: [miniaudio.h:10355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10355) · [LMX adapter: audio.lm2:49707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49707)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_716603b2b9a362f8).

  <a id="reading-method-capi_716603b2b9a362f8"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`audio.ma_resource_manager_post_job`](../../docs/core_catalog/bindings/audio.lm2#L47890)

  Управление работой.

  **Форма вызова [`ma_resource_manager_post_job`](../../docs/core_catalog/bindings/audio.lm2#L47890):**

  ```lm2
  audio.miniaudio\ma_resource_manager_post_job(input_pResourceManager input_pJob)
  ```

  **Реализация в заголовке:** [miniaudio.h:73023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-73023) · [LMX adapter: audio.lm2:47879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47879)

  Источник: [miniaudio.h:10620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10620) · [LMX adapter: audio.lm2:47879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47879) · [miniaudio.h:10621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10621) · [LMX adapter: audio.lm2:47879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47879)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_3f820209b455a76b).

  <a id="reading-method-capi_3f820209b455a76b"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`audio.ma_resource_manager_post_job_quit`](../../docs/core_catalog/bindings/audio.lm2#L51624)

  Помощник для размещения информации об увольнении.

  **Форма вызова [`ma_resource_manager_post_job_quit`](../../docs/core_catalog/bindings/audio.lm2#L51624):**

  ```lm2
  audio.miniaudio\ma_resource_manager_post_job_quit(input_pResourceManager)
  ```

  **Реализация в заголовке:** [miniaudio.h:73032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-73032) · [LMX adapter: audio.lm2:51616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51616)

  Источник: [miniaudio.h:10622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10622) · [LMX adapter: audio.lm2:51616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51616) · [miniaudio.h:10543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10543) · [LMX adapter: audio.lm2:51616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51616)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_422648fd7a20aaf0).

  <a id="reading-method-capi_422648fd7a20aaf0"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`audio.ma_resource_manager_process_job`](../../docs/core_catalog/bindings/audio.lm2#L48011)

  устарел. Используйте ma_job_process(). Будет удалено в версии 0.12.

  **Форма вызова [`ma_resource_manager_process_job`](../../docs/core_catalog/bindings/audio.lm2#L48011):**

  ```lm2
  audio.miniaudio\ma_resource_manager_process_job(input_pResourceManager input_pJob)
  ```

  **Реализация в заголовке:** [miniaudio.h:73652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-73652) · [LMX adapter: audio.lm2:47991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47991)

  Источник: [miniaudio.h:10624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10624) · [LMX adapter: audio.lm2:47991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47991) · [miniaudio.h:73652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-73652) · [LMX adapter: audio.lm2:47991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47991)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_3369cfde910de98a).

  <a id="reading-method-capi_3369cfde910de98a"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`audio.ma_resource_manager_process_next_job`](../../docs/core_catalog/bindings/audio.lm2#L51633)

  Возвращает MA_CANCELLED, если найдено задание MA_JOB_TYPE_QUIT. В неблокирующем режиме возвращает MA_NO_DATA_AVAILABLE, если доступных заданий нет.

  **Форма вызова [`ma_resource_manager_process_next_job`](../../docs/core_catalog/bindings/audio.lm2#L51633):**

  ```lm2
  audio.miniaudio\ma_resource_manager_process_next_job(input_pResourceManager)
  ```

  **Реализация в заголовке:** [miniaudio.h:73661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-73661) · [LMX adapter: audio.lm2:51616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51616)

  Источник: [miniaudio.h:10625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10625) · [LMX adapter: audio.lm2:51616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51616) · [miniaudio.h:10543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10543) · [LMX adapter: audio.lm2:51616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51616)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_ff164d7342f5fe3d).

  <a id="reading-method-capi_ff164d7342f5fe3d"></a>

  [По теме: Как threads согласуют доступ к shared memory](../read.html?doc=html/reading/threads-locks.ru.md&lang=ru)

- [`audio.ma_resource_manager_register_file`](../../docs/core_catalog/bindings/audio.lm2#L47344)

  Регистрация.

  **Форма вызова [`ma_resource_manager_register_file`](../../docs/core_catalog/bindings/audio.lm2#L47344):**

  ```lm2
  audio.miniaudio\ma_resource_manager_register_file(input_pResourceManager input_pFilePath input_flags)
  ```

  **Реализация в заголовке:** [miniaudio.h:71945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71945) · [LMX adapter: audio.lm2:47331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47331)

  Источник: [miniaudio.h:10561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10561) · [LMX adapter: audio.lm2:47331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47331) · [miniaudio.h:10562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10562) · [LMX adapter: audio.lm2:47331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47331)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_ee14d0e7c4e4e796).

  <a id="reading-method-capi_ee14d0e7c4e4e796"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_resource_manager_register_file_w`](../../docs/core_catalog/bindings/audio.lm2#L47499)

  **Форма вызова [`ma_resource_manager_register_file_w`](../../docs/core_catalog/bindings/audio.lm2#L47499):**

  ```lm2
  audio.miniaudio\ma_resource_manager_register_file_w(input_pResourceManager input_pFilePath input_flags)
  ```

  **Реализация в заголовке:** [miniaudio.h:71950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71950) · [LMX adapter: audio.lm2:47487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47487)

  Источник: [miniaudio.h:10563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10563) · [LMX adapter: audio.lm2:47487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47487) · [miniaudio.h:71950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71950) · [LMX adapter: audio.lm2:47487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47487)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_87ce44418ca47515).

  <a id="reading-method-capi_87ce44418ca47515"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_resource_manager_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51654)

  **Форма вызова [`ma_resource_manager_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51654):**

  ```lm2
  audio.miniaudio\ma_resource_manager_uninit(input_pResourceManager)
  ```

  **Реализация в заголовке:** [miniaudio.h:70359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-70359) · [LMX adapter: audio.lm2:51648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51648)

  Источник: [miniaudio.h:10558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10558) · [LMX adapter: audio.lm2:51648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51648) · [miniaudio.h:10543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10543) · [LMX adapter: audio.lm2:51648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51648)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8d9f4ccd588c1cbe).

  <a id="reading-method-capi_8d9f4ccd588c1cbe"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_resource_manager_unregister_data`](../../docs/core_catalog/bindings/audio.lm2#L47282)

  **Форма вызова [`ma_resource_manager_unregister_data`](../../docs/core_catalog/bindings/audio.lm2#L47282):**

  ```lm2
  audio.miniaudio\ma_resource_manager_unregister_data(input_pResourceManager input_pName)
  ```

  **Реализация в заголовке:** [miniaudio.h:72016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72016) · [LMX adapter: audio.lm2:47273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47273)

  Источник: [miniaudio.h:10570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10570) · [LMX adapter: audio.lm2:47273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47273) · [miniaudio.h:72016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72016) · [LMX adapter: audio.lm2:47273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47273)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5dd0752cf6fb4cd9).

  <a id="reading-method-capi_5dd0752cf6fb4cd9"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_resource_manager_unregister_data_w`](../../docs/core_catalog/bindings/audio.lm2#L47440)

  **Форма вызова [`ma_resource_manager_unregister_data_w`](../../docs/core_catalog/bindings/audio.lm2#L47440):**

  ```lm2
  audio.miniaudio\ma_resource_manager_unregister_data_w(input_pResourceManager input_pName)
  ```

  **Реализация в заголовке:** [miniaudio.h:72021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72021) · [LMX adapter: audio.lm2:47431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47431)

  Источник: [miniaudio.h:10571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10571) · [LMX adapter: audio.lm2:47431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47431) · [miniaudio.h:72021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72021) · [LMX adapter: audio.lm2:47431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47431)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_744d869d0bcdd49f).

  <a id="reading-method-capi_744d869d0bcdd49f"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_resource_manager_unregister_file`](../../docs/core_catalog/bindings/audio.lm2#L47269)

  **Форма вызова [`ma_resource_manager_unregister_file`](../../docs/core_catalog/bindings/audio.lm2#L47269):**

  ```lm2
  audio.miniaudio\ma_resource_manager_unregister_file(input_pResourceManager input_pFilePath)
  ```

  **Реализация в заголовке:** [miniaudio.h:72006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72006) · [LMX adapter: audio.lm2:47260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47260)

  Источник: [miniaudio.h:10568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10568) · [LMX adapter: audio.lm2:47260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47260) · [miniaudio.h:72006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72006) · [LMX adapter: audio.lm2:47260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47260)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_bca7437f1af651fe).

  <a id="reading-method-capi_bca7437f1af651fe"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_resource_manager_unregister_file_w`](../../docs/core_catalog/bindings/audio.lm2#L47427)

  **Форма вызова [`ma_resource_manager_unregister_file_w`](../../docs/core_catalog/bindings/audio.lm2#L47427):**

  ```lm2
  audio.miniaudio\ma_resource_manager_unregister_file_w(input_pResourceManager input_pFilePath)
  ```

  **Реализация в заголовке:** [miniaudio.h:72011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72011) · [LMX adapter: audio.lm2:47418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47418)

  Источник: [miniaudio.h:10569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10569) · [LMX adapter: audio.lm2:47418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47418) · [miniaudio.h:72011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72011) · [LMX adapter: audio.lm2:47418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47418)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_12267d315e02d9d9).

  <a id="reading-method-capi_12267d315e02d9d9"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
