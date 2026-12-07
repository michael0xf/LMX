# Буферы и источники данных

Буферы и источники данных — библиотеки cute_sound и miniaudio.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio`.

Источник данных предоставляет PCM через общий интерфейс чтения и позиционирования. Обычный буфер хранит готовые кадры, кольцевой буфер связывает производителя и потребителя, а менеджер ресурсов управляет загруженными и потоковыми источниками.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cute_sound | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L735) | Загрузка звуковых источников, воспроизведение и микширование через объекты движка. |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L37149) | Создание аудиоустройств и обработка PCM с явным владением. |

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

- [`audio\ma_paged_audio_buffer_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44494)

  Возвращает MA_AT_END, если доступных страниц больше нет.

  **Форма вызова [`ma_paged_audio_buffer_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44494):**

  ```lm2
  audio\miniaudio\ma_paged_audio_buffer_read_pcm_frames(input_pPagedAudioBuffer input_pFramesOut input_frameCount input_pFramesRead)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:6017](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6017) · [miniaudio.h:6017](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6017)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_e174c0ceb881c8ce).

- [`audio\ma_audio_buffer_alloc_and_init`](../../docs/core_catalog/bindings/audio.lm2#L38531)

  Всегда копирует данные. В противном случае использовать это значение не имеет смысла. Используйте ma_audio_buffer_uninit_and_free() для отмены инициализации.

  **Форма вызова [`ma_audio_buffer_alloc_and_init`](../../docs/core_catalog/bindings/audio.lm2#L38531):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_alloc_and_init(input_pConfig input_ppAudioBuffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5947](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5947) · [miniaudio.h:5947](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5947)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_6888888d346f1c09).

- [`audio\ma_audio_buffer_at_end`](../../docs/core_catalog/bindings/audio.lm2#L37167)

  **Форма вызова [`ma_audio_buffer_at_end`](../../docs/core_catalog/bindings/audio.lm2#L37167):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_at_end(input_pAudioBuffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5954](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5954)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a6155d2f4b49b502).

- [`audio\ma_audio_buffer_config_init`](../../docs/core_catalog/bindings/audio.lm2#L41166)

  **Форма вызова [`ma_audio_buffer_config_init`](../../docs/core_catalog/bindings/audio.lm2#L41166):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_config_init(input_format input_channels input_sizeInFrames input_pData input_pAllocationCallbacks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5935](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5935)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_ab3abfe48b476b12).

- [`audio\ma_audio_buffer_get_available_frames`](../../docs/core_catalog/bindings/audio.lm2#L38477)

  **Форма вызова [`ma_audio_buffer_get_available_frames`](../../docs/core_catalog/bindings/audio.lm2#L38477):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_get_available_frames(input_pAudioBuffer input_pAvailableFrames)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5957](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5957)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_edf950815d6cb7f8).

- [`audio\ma_audio_buffer_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L38488)

  **Форма вызова [`ma_audio_buffer_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L38488):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_get_cursor_in_pcm_frames(input_pAudioBuffer input_pCursor)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5955)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_99b57655e3891dd6).

- [`audio\ma_audio_buffer_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L38499)

  **Форма вызова [`ma_audio_buffer_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L38499):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_get_length_in_pcm_frames(input_pAudioBuffer input_pLength)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5956](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5956)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_b126f52c94bace0f).

- [`audio\ma_audio_buffer_init`](../../docs/core_catalog/bindings/audio.lm2#L38511)

  **Форма вызова [`ma_audio_buffer_init`](../../docs/core_catalog/bindings/audio.lm2#L38511):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_init(input_pConfig input_pAudioBuffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5945](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5945)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_31690e9cc7cb1311).

- [`audio\ma_audio_buffer_init_copy`](../../docs/core_catalog/bindings/audio.lm2#L38517)

  **Форма вызова [`ma_audio_buffer_init_copy`](../../docs/core_catalog/bindings/audio.lm2#L38517):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_init_copy(input_pConfig input_pAudioBuffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5946](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5946)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_4eb5add87f0087e1).

- [`audio\ma_audio_buffer_map`](../../docs/core_catalog/bindings/audio.lm2#L42042)

  **Форма вызова [`ma_audio_buffer_map`](../../docs/core_catalog/bindings/audio.lm2#L42042):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_map(input_pAudioBuffer input_ppFramesOut input_pFrameCount)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5952](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5952)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_b3ac6f495583f9c1).

- [`audio\ma_audio_buffer_ref_at_end`](../../docs/core_catalog/bindings/audio.lm2#L37177)

  **Форма вызова [`ma_audio_buffer_ref_at_end`](../../docs/core_catalog/bindings/audio.lm2#L37177):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_ref_at_end(input_pAudioBufferRef)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5918](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5918)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8d49301f8e96c201).

- [`audio\ma_audio_buffer_ref_get_available_frames`](../../docs/core_catalog/bindings/audio.lm2#L38543)

  **Форма вызова [`ma_audio_buffer_ref_get_available_frames`](../../docs/core_catalog/bindings/audio.lm2#L38543):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_ref_get_available_frames(input_pAudioBufferRef input_pAvailableFrames)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5921](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5921)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_40ed8b84bc60f4e8).

- [`audio\ma_audio_buffer_ref_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L38554)

  **Форма вызова [`ma_audio_buffer_ref_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L38554):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_ref_get_cursor_in_pcm_frames(input_pAudioBufferRef input_pCursor)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5919](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5919)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_37e0ae4e7406de3a).

- [`audio\ma_audio_buffer_ref_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L38565)

  **Форма вызова [`ma_audio_buffer_ref_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L38565):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_ref_get_length_in_pcm_frames(input_pAudioBufferRef input_pLength)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5920](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5920)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_183c114d6e77d1bb).

- [`audio\ma_audio_buffer_ref_init`](../../docs/core_catalog/bindings/audio.lm2#L40736)

  **Форма вызова [`ma_audio_buffer_ref_init`](../../docs/core_catalog/bindings/audio.lm2#L40736):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_ref_init(input_format input_channels input_pData input_sizeInFrames input_pAudioBufferRef)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5911)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_dcde4e4616583748).

- [`audio\ma_audio_buffer_ref_map`](../../docs/core_catalog/bindings/audio.lm2#L42056)

  **Форма вызова [`ma_audio_buffer_ref_map`](../../docs/core_catalog/bindings/audio.lm2#L42056):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_ref_map(input_pAudioBufferRef input_ppFramesOut input_pFrameCount)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5916](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5916)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_fe4542228142a115).

- [`audio\ma_audio_buffer_ref_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L42012)

  **Форма вызова [`ma_audio_buffer_ref_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L42012):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_ref_seek_to_pcm_frame(input_pAudioBufferRef input_frameIndex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5915](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5915)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_b120547913871bf7).

- [`audio\ma_audio_buffer_ref_set_data`](../../docs/core_catalog/bindings/audio.lm2#L41988)

  **Форма вызова [`ma_audio_buffer_ref_set_data`](../../docs/core_catalog/bindings/audio.lm2#L41988):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_ref_set_data(input_pAudioBufferRef input_pData input_sizeInFrames)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5913](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5913)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_63bae7c6b1fbf8c6).

- [`audio\ma_audio_buffer_ref_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47339)

  **Форма вызова [`ma_audio_buffer_ref_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47339):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_ref_uninit(input_pAudioBufferRef)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5912](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5912)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a725d87e0b80cab1).

- [`audio\ma_audio_buffer_ref_unmap`](../../docs/core_catalog/bindings/audio.lm2#L42001)

  Возвращает MA_AT_END, если достигнут конец. Это следует считать успешным.

  **Форма вызова [`ma_audio_buffer_ref_unmap`](../../docs/core_catalog/bindings/audio.lm2#L42001):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_ref_unmap(input_pAudioBufferRef input_frameCount)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5917](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5917) · [miniaudio.h:5917](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5917)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8e4a455af36e04ce).

- [`audio\ma_audio_buffer_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L41958)

  **Форма вызова [`ma_audio_buffer_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L41958):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_seek_to_pcm_frame(input_pAudioBuffer input_frameIndex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5951](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5951)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_ef1cc9e27f4c2d21).

- [`audio\ma_audio_buffer_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47325)

  **Форма вызова [`ma_audio_buffer_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47325):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_uninit(input_pAudioBuffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5948](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5948)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_90c702ea82337f4a).

- [`audio\ma_audio_buffer_uninit_and_free`](../../docs/core_catalog/bindings/audio.lm2#L47330)

  **Форма вызова [`ma_audio_buffer_uninit_and_free`](../../docs/core_catalog/bindings/audio.lm2#L47330):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_uninit_and_free(input_pAudioBuffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5949](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5949)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_103913f1b2bfa450).

- [`audio\ma_audio_buffer_unmap`](../../docs/core_catalog/bindings/audio.lm2#L41947)

  Возвращает MA_AT_END, если достигнут конец. Это следует считать успешным.

  **Форма вызова [`ma_audio_buffer_unmap`](../../docs/core_catalog/bindings/audio.lm2#L41947):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_unmap(input_pAudioBuffer input_frameCount)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5953) · [miniaudio.h:5953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5953)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5d8aeb2414cfa73c).

- [`audio\ma_paged_audio_buffer_config_init`](../../docs/core_catalog/bindings/audio.lm2#L47816)

  **Форма вызова [`ma_paged_audio_buffer_config_init`](../../docs/core_catalog/bindings/audio.lm2#L47816):**

  ```lm2
  audio\miniaudio\ma_paged_audio_buffer_config_init(input_pData)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:6003](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6003)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_6a6db5cf77635f7c).

- [`audio\ma_paged_audio_buffer_data_allocate_and_append_page`](../../docs/core_catalog/bindings/audio.lm2#L44421)

  **Форма вызова [`ma_paged_audio_buffer_data_allocate_and_append_page`](../../docs/core_catalog/bindings/audio.lm2#L44421):**

  ```lm2
  audio\miniaudio\ma_paged_audio_buffer_data_allocate_and_append_page(input_pData input_pageSizeInFrames input_pInitialData input_pAllocationCallbacks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5995)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_b5d120344fe6d9b7).

- [`audio\ma_paged_audio_buffer_data_allocate_page`](../../docs/core_catalog/bindings/audio.lm2#L44439)

  **Форма вызова [`ma_paged_audio_buffer_data_allocate_page`](../../docs/core_catalog/bindings/audio.lm2#L44439):**

  ```lm2
  audio\miniaudio\ma_paged_audio_buffer_data_allocate_page(input_pData input_pageSizeInFrames input_pInitialData input_pAllocationCallbacks input_ppPage)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5992](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5992)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_01f3e39be7b5c623).

- [`audio\ma_paged_audio_buffer_data_append_page`](../../docs/core_catalog/bindings/audio.lm2#L44465)

  **Форма вызова [`ma_paged_audio_buffer_data_append_page`](../../docs/core_catalog/bindings/audio.lm2#L44465):**

  ```lm2
  audio\miniaudio\ma_paged_audio_buffer_data_append_page(input_pData input_pPage)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5994](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5994)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_cd8fcc8907ed48de).

- [`audio\ma_paged_audio_buffer_data_free_page`](../../docs/core_catalog/bindings/audio.lm2#L44453)

  **Форма вызова [`ma_paged_audio_buffer_data_free_page`](../../docs/core_catalog/bindings/audio.lm2#L44453):**

  ```lm2
  audio\miniaudio\ma_paged_audio_buffer_data_free_page(input_pData input_pPage input_pAllocationCallbacks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5993](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5993)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8e48ed26a2376a7e).

- [`audio\ma_paged_audio_buffer_data_get_head`](../../docs/core_catalog/bindings/audio.lm2#L47825)

  **Форма вызова [`ma_paged_audio_buffer_data_get_head`](../../docs/core_catalog/bindings/audio.lm2#L47825):**

  ```lm2
  audio\miniaudio\ma_paged_audio_buffer_data_get_head(input_pData)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5989)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_7cb1934445faaf9d).

- [`audio\ma_paged_audio_buffer_data_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44477)

  **Форма вызова [`ma_paged_audio_buffer_data_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44477):**

  ```lm2
  audio\miniaudio\ma_paged_audio_buffer_data_get_length_in_pcm_frames(input_pData input_pLength)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5991](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5991)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_fcf686b6782a4021).

- [`audio\ma_paged_audio_buffer_data_get_tail`](../../docs/core_catalog/bindings/audio.lm2#L47830)

  **Форма вызова [`ma_paged_audio_buffer_data_get_tail`](../../docs/core_catalog/bindings/audio.lm2#L47830):**

  ```lm2
  audio\miniaudio\ma_paged_audio_buffer_data_get_tail(input_pData)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5990)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_fe71806d4b045c62).

- [`audio\ma_paged_audio_buffer_data_init`](../../docs/core_catalog/bindings/audio.lm2#L41222)

  **Форма вызова [`ma_paged_audio_buffer_data_init`](../../docs/core_catalog/bindings/audio.lm2#L41222):**

  ```lm2
  audio\miniaudio\ma_paged_audio_buffer_data_init(input_format input_channels input_pData)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5987](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5987)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_e968363b050ab981).

- [`audio\ma_paged_audio_buffer_data_uninit`](../../docs/core_catalog/bindings/audio.lm2#L44405)

  **Форма вызова [`ma_paged_audio_buffer_data_uninit`](../../docs/core_catalog/bindings/audio.lm2#L44405):**

  ```lm2
  audio\miniaudio\ma_paged_audio_buffer_data_uninit(input_pData input_pAllocationCallbacks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5988](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5988)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_393be112c30d0356).

- [`audio\ma_paged_audio_buffer_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44506)

  **Форма вызова [`ma_paged_audio_buffer_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44506):**

  ```lm2
  audio\miniaudio\ma_paged_audio_buffer_get_cursor_in_pcm_frames(input_pPagedAudioBuffer input_pCursor)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:6019](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6019)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_1d9f78868dd9634e).

- [`audio\ma_paged_audio_buffer_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44517)

  **Форма вызова [`ma_paged_audio_buffer_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44517):**

  ```lm2
  audio\miniaudio\ma_paged_audio_buffer_get_length_in_pcm_frames(input_pPagedAudioBuffer input_pLength)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:6020](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6020)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_d726586a18f7c83c).

- [`audio\ma_paged_audio_buffer_init`](../../docs/core_catalog/bindings/audio.lm2#L40056)

  **Форма вызова [`ma_paged_audio_buffer_init`](../../docs/core_catalog/bindings/audio.lm2#L40056):**

  ```lm2
  audio\miniaudio\ma_paged_audio_buffer_init(input_pConfig input_pPagedAudioBuffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:6015](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6015)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_6c6a0521e15e608b).

- [`audio\ma_paged_audio_buffer_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L44394)

  **Форма вызова [`ma_paged_audio_buffer_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L44394):**

  ```lm2
  audio\miniaudio\ma_paged_audio_buffer_seek_to_pcm_frame(input_pPagedAudioBuffer input_frameIndex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:6018](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6018)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_64b630210a7b7584).

- [`audio\ma_paged_audio_buffer_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47806)

  **Форма вызова [`ma_paged_audio_buffer_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47806):**

  ```lm2
  audio\miniaudio\ma_paged_audio_buffer_uninit(input_pPagedAudioBuffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:6016](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6016)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_494d2625497bd1a8).

<a id="family-audio-memory"></a>
### Память

**Аргументы:** `audio` — Загруженные аудиоданные cute_sound, память которых освобождается этим вызовом.

- [`audio\cs_free_audio_source`](../../docs/core_catalog/bindings/audio.lm2#L1148)

  **Форма вызова [`cs_free_audio_source`](../../docs/core_catalog/bindings/audio.lm2#L1148):**

  ```lm2
  audio\cute_sound\cs_free_audio_source(input_audio)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_sound.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sound.h#L241)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#method-capi_03bdf989d069450c).

<a id="family-audio-buffer-size"></a>
### Размеры и длительность буферов

| Аргументы | Назначение и использование |
| --- | --- |
| `sampleRate`, `nativeSampleRate` | Частоты дискретизации в Hz для перевода между длительностью и числом PCM-кадров. |
| `bufferSizeInMilliseconds`, `bufferSizeInFrames` | Размер буфера в миллисекундах либо PCM-кадрах. |
| `pDescriptor`, `performanceProfile` | Описание устройства и профиль задержки/производительности для выбора размера буфера. |

- [`audio\ma_calculate_buffer_size_in_frames_from_descriptor`](../../docs/core_catalog/bindings/audio.lm2#L39064)

  Вычисляет подходящий размер buffer на основе descriptor, собственной частоты дискретизации и профиля производительности.

  **Форма вызова [`ma_calculate_buffer_size_in_frames_from_descriptor`](../../docs/core_catalog/bindings/audio.lm2#L39064):**

  ```lm2
  audio\miniaudio\ma_calculate_buffer_size_in_frames_from_descriptor(input_pDescriptor input_nativeSampleRate input_performanceProfile)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:9604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9604) · [miniaudio.h:9654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9654)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_42c356f8f75c40ff).

- [`audio\ma_calculate_buffer_size_in_frames_from_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L38282)

  Вычисляет размер buffer в frame на основе указанного количества миллисекунд и частоты дискретизации.

  **Форма вызова [`ma_calculate_buffer_size_in_frames_from_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L38282):**

  ```lm2
  audio\miniaudio\ma_calculate_buffer_size_in_frames_from_milliseconds(input_bufferSizeInMilliseconds input_sampleRate)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:9766](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9766) · [miniaudio.h:9769](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9769)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_68d72b8975512aff).

- [`audio\ma_calculate_buffer_size_in_milliseconds_from_frames`](../../docs/core_catalog/bindings/audio.lm2#L38270)

  Вычисляет размер buffer в миллисекундах (округляется вверх) на основе указанного количества frame и частоты дискретизации.

  **Форма вызова [`ma_calculate_buffer_size_in_milliseconds_from_frames`](../../docs/core_catalog/bindings/audio.lm2#L38270):**

  ```lm2
  audio\miniaudio\ma_calculate_buffer_size_in_milliseconds_from_frames(input_bufferSizeInFrames input_sampleRate)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:9761](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9761) · [miniaudio.h:9764](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9764)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f3e144f008224a39).

<a id="family-audio-source"></a>
### Общий интерфейс источника

| Аргументы | Назначение и использование |
| --- | --- |
| `pDataSource`, `pDataSourceNode`, `pNodeGraph` | Источник PCM, представляющий его узел и граф узла. |
| `frameCount`, `secondCount`, `pFramesSeeked`, `pCursor`, `pLength` | Позиции/длины в PCM-кадрах; `secondCount` отдельно задаёт смещение в секундах. |
| `pLoopBegInFrames`, `pLoopEndInFrames`, `pRangeBegInFrames`, `pRangeEndInFrames`, `isLooping` | Границы доступного участка и повторяемого цикла; `isLooping` включает повторение. |
| `pFormat`, `pChannels`, `pSampleRate`, `pChannelMap`, `channelMapCap` | Выходные свойства PCM; частота — Hz, вместимость карты — число каналов. |
| `pConfig`, `pAllocationCallbacks` | `pConfig` задаёт настройки. `pAllocationCallbacks` управляет выделением памяти; в вариантах с готовым heap размер сначала получают через `pHeapSizeInBytes`. |

- [`audio\ma_data_source_config_init`](../../docs/core_catalog/bindings/audio.lm2#L47188)

  **Форма вызова [`ma_data_source_config_init`](../../docs/core_catalog/bindings/audio.lm2#L47188):**

  ```lm2
  audio\miniaudio\ma_data_source_config_init()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [miniaudio.h:5858](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5858)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_0e264c5be34eb5f9).

- [`audio\ma_data_source_get_current`](../../docs/core_catalog/bindings/audio.lm2#L37250)

  **Форма вызова [`ma_data_source_get_current`](../../docs/core_catalog/bindings/audio.lm2#L37250):**

  ```lm2
  audio\miniaudio\ma_data_source_get_current(input_pDataSource)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5893](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5893)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_830d98de6491c780).

- [`audio\ma_data_source_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L42542)

  **Форма вызова [`ma_data_source_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L42542):**

  ```lm2
  audio\miniaudio\ma_data_source_get_cursor_in_pcm_frames(input_pDataSource input_pCursor)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5882](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5882)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_9a84fdb8dbd6c93f).

- [`audio\ma_data_source_get_cursor_in_seconds`](../../docs/core_catalog/bindings/audio.lm2#L42566)

  **Форма вызова [`ma_data_source_get_cursor_in_seconds`](../../docs/core_catalog/bindings/audio.lm2#L42566):**

  ```lm2
  audio\miniaudio\ma_data_source_get_cursor_in_seconds(input_pDataSource input_pCursor)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5884](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5884)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f4d33f578e4835a4).

- [`audio\ma_data_source_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L42530)

  **Форма вызова [`ma_data_source_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L42530):**

  ```lm2
  audio\miniaudio\ma_data_source_get_data_format(input_pDataSource input_pFormat input_pChannels input_pSampleRate input_pChannelMap input_channelMapCap)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5881](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5881)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_cdd7e82feb7cc423).

- [`audio\ma_data_source_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L42554)

  Возвращает MA_NOT_IMPLEMENTED, если длина неизвестна или не может быть определена. Декодеры могут вернуть это.

  **Форма вызова [`ma_data_source_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L42554):**

  ```lm2
  audio\miniaudio\ma_data_source_get_length_in_pcm_frames(input_pDataSource input_pLength)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5883) · [miniaudio.h:5883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5883)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_e9c35cc6c8729b00).

- [`audio\ma_data_source_get_length_in_seconds`](../../docs/core_catalog/bindings/audio.lm2#L42577)

  **Форма вызова [`ma_data_source_get_length_in_seconds`](../../docs/core_catalog/bindings/audio.lm2#L42577):**

  ```lm2
  audio\miniaudio\ma_data_source_get_length_in_seconds(input_pDataSource input_pLength)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5885](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5885)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_e9147626e6b7883c).

- [`audio\ma_data_source_get_loop_point_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L39011)

  **Форма вызова [`ma_data_source_get_loop_point_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L39011):**

  ```lm2
  audio\miniaudio\ma_data_source_get_loop_point_in_pcm_frames(input_pDataSource input_pLoopBegInFrames input_pLoopEndInFrames)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5891)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_7f015b58b4a84dde).

- [`audio\ma_data_source_get_next`](../../docs/core_catalog/bindings/audio.lm2#L37255)

  **Форма вызова [`ma_data_source_get_next`](../../docs/core_catalog/bindings/audio.lm2#L37255):**

  ```lm2
  audio\miniaudio\ma_data_source_get_next(input_pDataSource)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5895](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5895)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_d2c7e8e6e9ab14a8).

- [`audio\ma_data_source_get_next_callback`](../../docs/core_catalog/bindings/audio.lm2#L37241)

  **Форма вызова [`ma_data_source_get_next_callback`](../../docs/core_catalog/bindings/audio.lm2#L37241):**

  ```lm2
  audio\miniaudio\ma_data_source_get_next_callback(input_pDataSource)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5897](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5897)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_312ef32576c84425).

- [`audio\ma_data_source_get_range_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L39023)

  **Форма вызова [`ma_data_source_get_range_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L39023):**

  ```lm2
  audio\miniaudio\ma_data_source_get_range_in_pcm_frames(input_pDataSource input_pRangeBegInFrames input_pRangeEndInFrames)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5889](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5889)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8bf70697bc470ba7).

- [`audio\ma_data_source_init`](../../docs/core_catalog/bindings/audio.lm2#L39035)

  **Форма вызова [`ma_data_source_init`](../../docs/core_catalog/bindings/audio.lm2#L39035):**

  ```lm2
  audio\miniaudio\ma_data_source_init(input_pConfig input_pDataSource)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5874](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5874)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_ee9cd61e7852b3fd).

- [`audio\ma_data_source_is_looping`](../../docs/core_catalog/bindings/audio.lm2#L37232)

  **Форма вызова [`ma_data_source_is_looping`](../../docs/core_catalog/bindings/audio.lm2#L37232):**

  ```lm2
  audio\miniaudio\ma_data_source_is_looping(input_pDataSource)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5887)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_1304f5be943ba55b).

- [`audio\ma_data_source_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L47422)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Unlicense OR MIT-0. Пример не запускался (NOT_RUN). Условия запуска: Системное аудиоустройство; аргументы указаны в программе. Запуск интерактивный; аудиоустройства при отборе примеров не открывались.

  **Форма вызова [`ma_data_source_node_config_init`](../../docs/core_catalog/bindings/audio.lm2#L47422):**

  ```lm2
  audio\miniaudio\ma_data_source_node_config_init(input_pDataSource)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10877](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10877) · [node_graph.c:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/node_graph.c#L175)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_75c57f33593d66df).

- [`audio\ma_data_source_node_init`](../../docs/core_catalog/bindings/audio.lm2#L44079)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Unlicense OR MIT-0. Пример не запускался (NOT_RUN). Условия запуска: Системное аудиоустройство; аргументы указаны в программе. Запуск интерактивный; аудиоустройства при отборе примеров не открывались.

  **Форма вызова [`ma_data_source_node_init`](../../docs/core_catalog/bindings/audio.lm2#L44079):**

  ```lm2
  audio\miniaudio\ma_data_source_node_init(input_pNodeGraph input_pConfig input_pAllocationCallbacks input_pDataSourceNode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10886](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10886) · [node_graph.c:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/node_graph.c#L177)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_95a4a5ad579f55ff).

- [`audio\ma_data_source_node_is_looping`](../../docs/core_catalog/bindings/audio.lm2#L47440)

  **Форма вызова [`ma_data_source_node_is_looping`](../../docs/core_catalog/bindings/audio.lm2#L47440):**

  ```lm2
  audio\miniaudio\ma_data_source_node_is_looping(input_pDataSourceNode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10889](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10889)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5350d69cce91f1d3).

- [`audio\ma_data_source_node_set_looping`](../../docs/core_catalog/bindings/audio.lm2#L42493)

  **Форма вызова [`ma_data_source_node_set_looping`](../../docs/core_catalog/bindings/audio.lm2#L42493):**

  ```lm2
  audio\miniaudio\ma_data_source_node_set_looping(input_pDataSourceNode input_isLooping)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10888)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_14ea3a094dab56d7).

- [`audio\ma_data_source_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L42481)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Unlicense OR MIT-0. Пример не запускался (NOT_RUN). Условия запуска: Системное аудиоустройство; аргументы указаны в программе. Запуск интерактивный; аудиоустройства при отборе примеров не открывались.

  **Форма вызова [`ma_data_source_node_uninit`](../../docs/core_catalog/bindings/audio.lm2#L42481):**

  ```lm2
  audio\miniaudio\ma_data_source_node_uninit(input_pDataSourceNode input_pAllocationCallbacks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10887) · [node_graph.c:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/node_graph.c#L230)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_ca824ca2262fddea).

- [`audio\ma_data_source_seek_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L42442)

  Могу только стремиться вперед. Эквивалент ma_data_source_read_pcm_frames(pDataSource, NULL, frameCount, &framesRead);

  **Форма вызова [`ma_data_source_seek_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L42442):**

  ```lm2
  audio\miniaudio\ma_data_source_seek_pcm_frames(input_pDataSource input_frameCount input_pFramesSeeked)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5877](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5877) · [miniaudio.h:5877](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5877)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_eeb69a9856c5093d).

- [`audio\ma_data_source_seek_seconds`](../../docs/core_catalog/bindings/audio.lm2#L42470)

  Могу только стремиться вперед. Абстракция к ma_data_source_seek_pcm_frames()

  **Форма вызова [`ma_data_source_seek_seconds`](../../docs/core_catalog/bindings/audio.lm2#L42470):**

  ```lm2
  audio\miniaudio\ma_data_source_seek_seconds(input_pDataSource input_secondCount input_pSecondsSeeked)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5879](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5879) · [miniaudio.h:5879](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5879)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_37acf69b316224e5).

- [`audio\ma_data_source_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L42400)

  **Форма вызова [`ma_data_source_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L42400):**

  ```lm2
  audio\miniaudio\ma_data_source_seek_to_pcm_frame(input_pDataSource input_frameIndex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5878](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5878)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_65c3d39388425f87).

- [`audio\ma_data_source_seek_to_second`](../../docs/core_catalog/bindings/audio.lm2#L42455)

  Абстракция к ma_data_source_seek_to_pcm_frame()

  **Форма вызова [`ma_data_source_seek_to_second`](../../docs/core_catalog/bindings/audio.lm2#L42455):**

  ```lm2
  audio\miniaudio\ma_data_source_seek_to_second(input_pDataSource input_seekPointInSeconds)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5880](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5880) · [miniaudio.h:5880](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5880)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a4ad011330c7bec1).

- [`audio\ma_data_source_set_current`](../../docs/core_catalog/bindings/audio.lm2#L47402)

  **Форма вызова [`ma_data_source_set_current`](../../docs/core_catalog/bindings/audio.lm2#L47402):**

  ```lm2
  audio\miniaudio\ma_data_source_set_current(input_pDataSource input_pCurrentDataSource)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5892](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5892)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_21202c05236bd8b6).

- [`audio\ma_data_source_set_loop_point_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L42414)

  **Форма вызова [`ma_data_source_set_loop_point_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L42414):**

  ```lm2
  audio\miniaudio\ma_data_source_set_loop_point_in_pcm_frames(input_pDataSource input_loopBegInFrames input_loopEndInFrames)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5890](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5890)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_7ae945a9e97cc8c5).

- [`audio\ma_data_source_set_looping`](../../docs/core_catalog/bindings/audio.lm2#L42376)

  **Форма вызова [`ma_data_source_set_looping`](../../docs/core_catalog/bindings/audio.lm2#L42376):**

  ```lm2
  audio\miniaudio\ma_data_source_set_looping(input_pDataSource input_isLooping)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5886](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5886)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5f1a09e4fb0c04f6).

- [`audio\ma_data_source_set_next`](../../docs/core_catalog/bindings/audio.lm2#L47413)

  **Форма вызова [`ma_data_source_set_next`](../../docs/core_catalog/bindings/audio.lm2#L47413):**

  ```lm2
  audio\miniaudio\ma_data_source_set_next(input_pDataSource input_pNextDataSource)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5894](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5894)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_b33d85a8f6c6e094).

- [`audio\ma_data_source_set_next_callback`](../../docs/core_catalog/bindings/audio.lm2#L42388)

  **Форма вызова [`ma_data_source_set_next_callback`](../../docs/core_catalog/bindings/audio.lm2#L42388):**

  ```lm2
  audio\miniaudio\ma_data_source_set_next_callback(input_pDataSource input_onGetNext)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5896](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5896)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_e4117cd50764e9e5).

- [`audio\ma_data_source_set_range_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L42427)

  **Форма вызова [`ma_data_source_set_range_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L42427):**

  ```lm2
  audio\miniaudio\ma_data_source_set_range_in_pcm_frames(input_pDataSource input_rangeBegInFrames input_rangeEndInFrames)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5888)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_440f4223cf4f1fb7).

- [`audio\ma_data_source_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47430)

  **Форма вызова [`ma_data_source_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47430):**

  ```lm2
  audio\miniaudio\ma_data_source_uninit(input_pDataSource)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5875](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5875)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_cb2e57b71e614e99).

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

- [`audio\ma_duplex_rb_init`](../../docs/core_catalog/bindings/audio.lm2#L40837)

  **Форма вызова [`ma_duplex_rb_init`](../../docs/core_catalog/bindings/audio.lm2#L40837):**

  ```lm2
  audio\miniaudio\ma_duplex_rb_init(input_captureFormat input_captureChannels input_sampleRate input_captureInternalSampleRate input_captureInternalPeriodSizeInFrames input_pAllocationCallbacks input_pRB)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:6108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6108)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_3e3ed68c5171484e).

- [`audio\ma_duplex_rb_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47507)

  **Форма вызова [`ma_duplex_rb_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47507):**

  ```lm2
  audio\miniaudio\ma_duplex_rb_uninit(input_pRB)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:6109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6109)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_2a114e96a2bfd9d4).

- [`audio\ma_rb_acquire_read`](../../docs/core_catalog/bindings/audio.lm2#L44772)

  **Форма вызова [`ma_rb_acquire_read`](../../docs/core_catalog/bindings/audio.lm2#L44772):**

  ```lm2
  audio\miniaudio\ma_rb_acquire_read(input_pRB input_pSizeInBytes input_ppBufferOut)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:6046](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6046)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5e262dcf92d8bd74).

- [`audio\ma_rb_acquire_write`](../../docs/core_catalog/bindings/audio.lm2#L44779)

  **Форма вызова [`ma_rb_acquire_write`](../../docs/core_catalog/bindings/audio.lm2#L44779):**

  ```lm2
  audio\miniaudio\ma_rb_acquire_write(input_pRB input_pSizeInBytes input_ppBufferOut)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:6048](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6048)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f35954fd15369554).

- [`audio\ma_rb_available_read`](../../docs/core_catalog/bindings/audio.lm2#L47908)

  **Форма вызова [`ma_rb_available_read`](../../docs/core_catalog/bindings/audio.lm2#L47908):**

  ```lm2
  audio\miniaudio\ma_rb_available_read(input_pRB)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:6053](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6053)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_14e009d41998ae2f).

- [`audio\ma_rb_available_write`](../../docs/core_catalog/bindings/audio.lm2#L47913)

  **Форма вызова [`ma_rb_available_write`](../../docs/core_catalog/bindings/audio.lm2#L47913):**

  ```lm2
  audio\miniaudio\ma_rb_available_write(input_pRB)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:6054](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6054)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_60f8cf2fba5dcaf8).

- [`audio\ma_rb_commit_read`](../../docs/core_catalog/bindings/audio.lm2#L44808)

  **Форма вызова [`ma_rb_commit_read`](../../docs/core_catalog/bindings/audio.lm2#L44808):**

  ```lm2
  audio\miniaudio\ma_rb_commit_read(input_pRB input_sizeInBytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:6047](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6047)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_34e8c7cc9ae41095).

- [`audio\ma_rb_commit_write`](../../docs/core_catalog/bindings/audio.lm2#L44814)

  **Форма вызова [`ma_rb_commit_write`](../../docs/core_catalog/bindings/audio.lm2#L44814):**

  ```lm2
  audio\miniaudio\ma_rb_commit_write(input_pRB input_sizeInBytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:6049](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6049)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_e906679447300bae).

- [`audio\ma_rb_get_subbuffer_offset`](../../docs/core_catalog/bindings/audio.lm2#L44825)

  **Форма вызова [`ma_rb_get_subbuffer_offset`](../../docs/core_catalog/bindings/audio.lm2#L44825):**

  ```lm2
  audio\miniaudio\ma_rb_get_subbuffer_offset(input_pRB input_subbufferIndex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:6057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6057)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_20b034a848325d65).

- [`audio\ma_rb_get_subbuffer_ptr`](../../docs/core_catalog/bindings/audio.lm2#L44839)

  **Форма вызова [`ma_rb_get_subbuffer_ptr`](../../docs/core_catalog/bindings/audio.lm2#L44839):**

  ```lm2
  audio\miniaudio\ma_rb_get_subbuffer_ptr(input_pRB input_subbufferIndex input_pBuffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:6058](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6058)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_468a46d4ab5a6464).

- [`audio\ma_rb_get_subbuffer_size`](../../docs/core_catalog/bindings/audio.lm2#L47922)

  **Форма вызова [`ma_rb_get_subbuffer_size`](../../docs/core_catalog/bindings/audio.lm2#L47922):**

  ```lm2
  audio\miniaudio\ma_rb_get_subbuffer_size(input_pRB)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:6055](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6055)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_9644b098f1389f3a).

- [`audio\ma_rb_get_subbuffer_stride`](../../docs/core_catalog/bindings/audio.lm2#L47927)

  **Форма вызова [`ma_rb_get_subbuffer_stride`](../../docs/core_catalog/bindings/audio.lm2#L47927):**

  ```lm2
  audio\miniaudio\ma_rb_get_subbuffer_stride(input_pRB)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:6056](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6056)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_ea29a5c5088078e0).

- [`audio\ma_rb_init`](../../docs/core_catalog/bindings/audio.lm2#L47118)

  **Форма вызова [`ma_rb_init`](../../docs/core_catalog/bindings/audio.lm2#L47118):**

  ```lm2
  audio\miniaudio\ma_rb_init(input_bufferSizeInBytes input_pOptionalPreallocatedBuffer input_pAllocationCallbacks input_pRB)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:6043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6043)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_0ac98844f57a1b23).

- [`audio\ma_rb_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L47153)

  **Форма вызова [`ma_rb_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L47153):**

  ```lm2
  audio\miniaudio\ma_rb_init_ex(input_subbufferSizeInBytes input_subbufferCount input_subbufferStrideInBytes input_pOptionalPreallocatedBuffer input_pAllocationCallbacks input_pRB)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:6042](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6042)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_d62cd5ba987b4c20).

- [`audio\ma_rb_pointer_distance`](../../docs/core_catalog/bindings/audio.lm2#L47899)

  Возвращает расстояние между pointer записи и pointer чтения. Никогда не должно быть отрицательным для правильной программы. Возвращает количество byte, которые можно прочитать до того, как pointer чтения достигнет pointer записи.

  **Форма вызова [`ma_rb_pointer_distance`](../../docs/core_catalog/bindings/audio.lm2#L47899):**

  ```lm2
  audio\miniaudio\ma_rb_pointer_distance(input_pRB)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:6052](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6052) · [miniaudio.h:6052](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6052)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_453728db6b9a34c6).

- [`audio\ma_rb_reset`](../../docs/core_catalog/bindings/audio.lm2#L47935)

  **Форма вызова [`ma_rb_reset`](../../docs/core_catalog/bindings/audio.lm2#L47935):**

  ```lm2
  audio\miniaudio\ma_rb_reset(input_pRB)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:6045](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6045)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f9dfcb537276dbb2).

- [`audio\ma_rb_seek_read`](../../docs/core_catalog/bindings/audio.lm2#L44791)

  **Форма вызова [`ma_rb_seek_read`](../../docs/core_catalog/bindings/audio.lm2#L44791):**

  ```lm2
  audio\miniaudio\ma_rb_seek_read(input_pRB input_offsetInBytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:6050](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6050)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_e63c29de8c4ea0b8).

- [`audio\ma_rb_seek_write`](../../docs/core_catalog/bindings/audio.lm2#L44797)

  **Форма вызова [`ma_rb_seek_write`](../../docs/core_catalog/bindings/audio.lm2#L44797):**

  ```lm2
  audio\miniaudio\ma_rb_seek_write(input_pRB input_offsetInBytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:6051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6051)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_9f1e590c25b0a09f).

- [`audio\ma_rb_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47940)

  **Форма вызова [`ma_rb_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47940):**

  ```lm2
  audio\miniaudio\ma_rb_uninit(input_pRB)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:6044](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6044)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a76530e8e92930c0).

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

- [`audio\ma_resource_manager_config_init`](../../docs/core_catalog/bindings/audio.lm2#L47228)

  **Форма вызова [`ma_resource_manager_config_init`](../../docs/core_catalog/bindings/audio.lm2#L47228):**

  ```lm2
  audio\miniaudio\ma_resource_manager_config_init()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [miniaudio.h:10541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10541)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_981c83b89b81f0bd).

- [`audio\ma_resource_manager_data_buffer_get_available_frames`](../../docs/core_catalog/bindings/audio.lm2#L45317)

  **Форма вызова [`ma_resource_manager_data_buffer_get_available_frames`](../../docs/core_catalog/bindings/audio.lm2#L45317):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_buffer_get_available_frames(input_pDataBuffer input_pAvailableFrames)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10587)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_7b9c85c74667e01d).

- [`audio\ma_resource_manager_data_buffer_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45328)

  **Форма вызова [`ma_resource_manager_data_buffer_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45328):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_buffer_get_cursor_in_pcm_frames(input_pDataBuffer input_pCursor)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10582)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_1c434c3423dd4e3f).

- [`audio\ma_resource_manager_data_buffer_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L45305)

  **Форма вызова [`ma_resource_manager_data_buffer_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L45305):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_buffer_get_data_format(input_pDataBuffer input_pFormat input_pChannels input_pSampleRate input_pChannelMap input_channelMapCap)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10581)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_48598c95d9d66161).

- [`audio\ma_resource_manager_data_buffer_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45339)

  **Форма вызова [`ma_resource_manager_data_buffer_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45339):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_buffer_get_length_in_pcm_frames(input_pDataBuffer input_pLength)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10583)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_486b62bd6e9dc70e).

- [`audio\ma_resource_manager_data_buffer_init`](../../docs/core_catalog/bindings/audio.lm2#L44954)

  **Форма вызова [`ma_resource_manager_data_buffer_init`](../../docs/core_catalog/bindings/audio.lm2#L44954):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_buffer_init(input_pResourceManager input_pFilePath input_flags input_pNotifications input_pDataBuffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10575)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_584b86f11b4e685e).

- [`audio\ma_resource_manager_data_buffer_init_copy`](../../docs/core_catalog/bindings/audio.lm2#L45101)

  **Форма вызова [`ma_resource_manager_data_buffer_init_copy`](../../docs/core_catalog/bindings/audio.lm2#L45101):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_buffer_init_copy(input_pResourceManager input_pExistingDataBuffer input_pDataBuffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10577](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10577)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_82141192d22ca93d).

- [`audio\ma_resource_manager_data_buffer_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L45073)

  buffer данных.

  **Форма вызова [`ma_resource_manager_data_buffer_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L45073):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_buffer_init_ex(input_pResourceManager input_pConfig input_pDataBuffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10573) · [miniaudio.h:10574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10574)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_4a952968086da918).

- [`audio\ma_resource_manager_data_buffer_init_w`](../../docs/core_catalog/bindings/audio.lm2#L45156)

  **Форма вызова [`ma_resource_manager_data_buffer_init_w`](../../docs/core_catalog/bindings/audio.lm2#L45156):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_buffer_init_w(input_pResourceManager input_pFilePath input_flags input_pNotifications input_pDataBuffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10576)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_2bf65335ee85e4e1).

- [`audio\ma_resource_manager_data_buffer_is_looping`](../../docs/core_catalog/bindings/audio.lm2#L37629)

  **Форма вызова [`ma_resource_manager_data_buffer_is_looping`](../../docs/core_catalog/bindings/audio.lm2#L37629):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_buffer_is_looping(input_pDataBuffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10586](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10586)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_2b2f27bd7674e0e3).

- [`audio\ma_resource_manager_data_buffer_result`](../../docs/core_catalog/bindings/audio.lm2#L37638)

  **Форма вызова [`ma_resource_manager_data_buffer_result`](../../docs/core_catalog/bindings/audio.lm2#L37638):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_buffer_result(input_pDataBuffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10584](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10584)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_d4cce65452e5b30e).

- [`audio\ma_resource_manager_data_buffer_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L45269)

  **Форма вызова [`ma_resource_manager_data_buffer_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L45269):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_buffer_seek_to_pcm_frame(input_pDataBuffer input_frameIndex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10580](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10580)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_7a81f647277a6523).

- [`audio\ma_resource_manager_data_buffer_set_looping`](../../docs/core_catalog/bindings/audio.lm2#L45257)

  **Форма вызова [`ma_resource_manager_data_buffer_set_looping`](../../docs/core_catalog/bindings/audio.lm2#L45257):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_buffer_set_looping(input_pDataBuffer input_isLooping)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10585)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_3a40dcd59dd67e82).

- [`audio\ma_resource_manager_data_buffer_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47996)

  **Форма вызова [`ma_resource_manager_data_buffer_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47996):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_buffer_uninit(input_pDataBuffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10578](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10578)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_9d4260b12c3df761).

- [`audio\ma_resource_manager_data_source_config_init`](../../docs/core_catalog/bindings/audio.lm2#L47236)

  **Форма вызова [`ma_resource_manager_data_source_config_init`](../../docs/core_catalog/bindings/audio.lm2#L47236):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_source_config_init()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [miniaudio.h:10408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10408)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_d30cf2d0160740c5).

- [`audio\ma_resource_manager_data_source_get_available_frames`](../../docs/core_catalog/bindings/audio.lm2#L45411)

  **Форма вызова [`ma_resource_manager_data_source_get_available_frames`](../../docs/core_catalog/bindings/audio.lm2#L45411):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_source_get_available_frames(input_pDataSource input_pAvailableFrames)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10618)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8cd9f0ab16d15483).

- [`audio\ma_resource_manager_data_source_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45422)

  **Форма вызова [`ma_resource_manager_data_source_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45422):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_source_get_cursor_in_pcm_frames(input_pDataSource input_pCursor)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10613](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10613)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_9d08fb4be25ad92b).

- [`audio\ma_resource_manager_data_source_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L45399)

  **Форма вызова [`ma_resource_manager_data_source_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L45399):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_source_get_data_format(input_pDataSource input_pFormat input_pChannels input_pSampleRate input_pChannelMap input_channelMapCap)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10612)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_aaf785cdb82bdd14).

- [`audio\ma_resource_manager_data_source_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45433)

  **Форма вызова [`ma_resource_manager_data_source_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45433):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_source_get_length_in_pcm_frames(input_pDataSource input_pLength)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10614)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_d53fc4438fbefbed).

- [`audio\ma_resource_manager_data_source_init`](../../docs/core_catalog/bindings/audio.lm2#L45030)

  **Форма вызова [`ma_resource_manager_data_source_init`](../../docs/core_catalog/bindings/audio.lm2#L45030):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_source_init(input_pResourceManager input_pName input_flags input_pNotifications input_pDataSource)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10606)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_cc955d8696cb52b4).

- [`audio\ma_resource_manager_data_source_init_copy`](../../docs/core_catalog/bindings/audio.lm2#L45087)

  **Форма вызова [`ma_resource_manager_data_source_init_copy`](../../docs/core_catalog/bindings/audio.lm2#L45087):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_source_init_copy(input_pResourceManager input_pExistingDataSource input_pDataSource)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10608)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_4fcf3d9812fb8d6f).

- [`audio\ma_resource_manager_data_source_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L45058)

  Источники данных.

  **Форма вызова [`ma_resource_manager_data_source_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L45058):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_source_init_ex(input_pResourceManager input_pConfig input_pDataSource)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10604) · [miniaudio.h:10605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10605)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_972e2253ec334bb5).

- [`audio\ma_resource_manager_data_source_init_w`](../../docs/core_catalog/bindings/audio.lm2#L45188)

  **Форма вызова [`ma_resource_manager_data_source_init_w`](../../docs/core_catalog/bindings/audio.lm2#L45188):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_source_init_w(input_pResourceManager input_pName input_flags input_pNotifications input_pDataSource)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10607)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_90e31d07def79f5d).

- [`audio\ma_resource_manager_data_source_is_looping`](../../docs/core_catalog/bindings/audio.lm2#L37648)

  **Форма вызова [`ma_resource_manager_data_source_is_looping`](../../docs/core_catalog/bindings/audio.lm2#L37648):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_source_is_looping(input_pDataSource)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10617)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_6010f2eddf1bf98f).

- [`audio\ma_resource_manager_data_source_result`](../../docs/core_catalog/bindings/audio.lm2#L37657)

  **Форма вызова [`ma_resource_manager_data_source_result`](../../docs/core_catalog/bindings/audio.lm2#L37657):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_source_result(input_pDataSource)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10615)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_69648de60145e242).

- [`audio\ma_resource_manager_data_source_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L45363)

  **Форма вызова [`ma_resource_manager_data_source_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L45363):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_source_seek_to_pcm_frame(input_pDataSource input_frameIndex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10611)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8c7204d312976b6f).

- [`audio\ma_resource_manager_data_source_set_looping`](../../docs/core_catalog/bindings/audio.lm2#L45351)

  **Форма вызова [`ma_resource_manager_data_source_set_looping`](../../docs/core_catalog/bindings/audio.lm2#L45351):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_source_set_looping(input_pDataSource input_isLooping)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10616)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_32837f086fdfb43c).

- [`audio\ma_resource_manager_data_source_uninit`](../../docs/core_catalog/bindings/audio.lm2#L48006)

  **Форма вызова [`ma_resource_manager_data_source_uninit`](../../docs/core_catalog/bindings/audio.lm2#L48006):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_source_uninit(input_pDataSource)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10609)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_e19a969330878cfb).

- [`audio\ma_resource_manager_data_stream_get_available_frames`](../../docs/core_catalog/bindings/audio.lm2#L45505)

  **Форма вызова [`ma_resource_manager_data_stream_get_available_frames`](../../docs/core_catalog/bindings/audio.lm2#L45505):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_stream_get_available_frames(input_pDataStream input_pAvailableFrames)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10602](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10602)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f8f8a85b18ba1bef).

- [`audio\ma_resource_manager_data_stream_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45516)

  **Форма вызова [`ma_resource_manager_data_stream_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45516):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_stream_get_cursor_in_pcm_frames(input_pDataStream input_pCursor)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10597)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a666bbf6686c5697).

- [`audio\ma_resource_manager_data_stream_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L45493)

  **Форма вызова [`ma_resource_manager_data_stream_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L45493):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_stream_get_data_format(input_pDataStream input_pFormat input_pChannels input_pSampleRate input_pChannelMap input_channelMapCap)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10596)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_2499bdaaca76daa9).

- [`audio\ma_resource_manager_data_stream_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45527)

  **Форма вызова [`ma_resource_manager_data_stream_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45527):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_stream_get_length_in_pcm_frames(input_pDataStream input_pLength)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10598)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_4f7bcc5bbda4a5c5).

- [`audio\ma_resource_manager_data_stream_init`](../../docs/core_catalog/bindings/audio.lm2#L45012)

  **Форма вызова [`ma_resource_manager_data_stream_init`](../../docs/core_catalog/bindings/audio.lm2#L45012):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_stream_init(input_pResourceManager input_pFilePath input_flags input_pNotifications input_pDataStream)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10591](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10591)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_92c05683a582090c).

- [`audio\ma_resource_manager_data_stream_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L45116)

  stream данных.

  **Форма вызова [`ma_resource_manager_data_stream_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L45116):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_stream_init_ex(input_pResourceManager input_pConfig input_pDataStream)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10589) · [miniaudio.h:10590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10590)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_7b61d3f476daaebf).

- [`audio\ma_resource_manager_data_stream_init_w`](../../docs/core_catalog/bindings/audio.lm2#L45222)

  **Форма вызова [`ma_resource_manager_data_stream_init_w`](../../docs/core_catalog/bindings/audio.lm2#L45222):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_stream_init_w(input_pResourceManager input_pFilePath input_flags input_pNotifications input_pDataStream)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10592)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_7c3ac67f0bb20a77).

- [`audio\ma_resource_manager_data_stream_is_looping`](../../docs/core_catalog/bindings/audio.lm2#L37667)

  **Форма вызова [`ma_resource_manager_data_stream_is_looping`](../../docs/core_catalog/bindings/audio.lm2#L37667):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_stream_is_looping(input_pDataStream)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10601)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_70bf22e303211ef7).

- [`audio\ma_resource_manager_data_stream_result`](../../docs/core_catalog/bindings/audio.lm2#L37676)

  **Форма вызова [`ma_resource_manager_data_stream_result`](../../docs/core_catalog/bindings/audio.lm2#L37676):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_stream_result(input_pDataStream)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10599)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_911e9d75461c84ca).

- [`audio\ma_resource_manager_data_stream_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L45457)

  **Форма вызова [`ma_resource_manager_data_stream_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L45457):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_stream_seek_to_pcm_frame(input_pDataStream input_frameIndex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10595)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_2ab300db27e61655).

- [`audio\ma_resource_manager_data_stream_set_looping`](../../docs/core_catalog/bindings/audio.lm2#L45445)

  **Форма вызова [`ma_resource_manager_data_stream_set_looping`](../../docs/core_catalog/bindings/audio.lm2#L45445):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_stream_set_looping(input_pDataStream input_isLooping)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10600)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5451d521e89c6f50).

- [`audio\ma_resource_manager_data_stream_uninit`](../../docs/core_catalog/bindings/audio.lm2#L48016)

  **Форма вызова [`ma_resource_manager_data_stream_uninit`](../../docs/core_catalog/bindings/audio.lm2#L48016):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_stream_uninit(input_pDataStream)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10593)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_cb38ce55b7f59d6f).

- [`audio\ma_resource_manager_get_log`](../../docs/core_catalog/bindings/audio.lm2#L47978)

  **Форма вызова [`ma_resource_manager_get_log`](../../docs/core_catalog/bindings/audio.lm2#L47978):**

  ```lm2
  audio\miniaudio\ma_resource_manager_get_log(input_pResourceManager)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10559)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_c2a42dc8df694861).

- [`audio\ma_resource_manager_init`](../../docs/core_catalog/bindings/audio.lm2#L40229)

  Иниц.

  **Форма вызова [`ma_resource_manager_init`](../../docs/core_catalog/bindings/audio.lm2#L40229):**

  ```lm2
  audio\miniaudio\ma_resource_manager_init(input_pConfig input_pResourceManager)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10556) · [miniaudio.h:10557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10557)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_04b4f340837b9a69).

- [`audio\ma_resource_manager_next_job`](../../docs/core_catalog/bindings/audio.lm2#L45539)

  **Форма вызова [`ma_resource_manager_next_job`](../../docs/core_catalog/bindings/audio.lm2#L45539):**

  ```lm2
  audio\miniaudio\ma_resource_manager_next_job(input_pResourceManager input_pJob)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10623)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5a4edfdafda53281).

- [`audio\ma_resource_manager_pipeline_notifications_init`](../../docs/core_catalog/bindings/audio.lm2#L47244)

  **Форма вызова [`ma_resource_manager_pipeline_notifications_init`](../../docs/core_catalog/bindings/audio.lm2#L47244):**

  ```lm2
  audio\miniaudio\ma_resource_manager_pipeline_notifications_init()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [miniaudio.h:10355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10355)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_716603b2b9a362f8).

- [`audio\ma_resource_manager_post_job`](../../docs/core_catalog/bindings/audio.lm2#L45043)

  Управление работой.

  **Форма вызова [`ma_resource_manager_post_job`](../../docs/core_catalog/bindings/audio.lm2#L45043):**

  ```lm2
  audio\miniaudio\ma_resource_manager_post_job(input_pResourceManager input_pJob)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10620) · [miniaudio.h:10621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10621)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_3f820209b455a76b).

- [`audio\ma_resource_manager_post_job_quit`](../../docs/core_catalog/bindings/audio.lm2#L47962)

  Помощник для размещения информации об увольнении.

  **Форма вызова [`ma_resource_manager_post_job_quit`](../../docs/core_catalog/bindings/audio.lm2#L47962):**

  ```lm2
  audio\miniaudio\ma_resource_manager_post_job_quit(input_pResourceManager)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10622) · [miniaudio.h:10622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10622)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_422648fd7a20aaf0).

- [`audio\ma_resource_manager_process_job`](../../docs/core_catalog/bindings/audio.lm2#L45546)

  устарел. Используйте ma_job_process(). Будет удалено в версии 0.12.

  **Форма вызова [`ma_resource_manager_process_job`](../../docs/core_catalog/bindings/audio.lm2#L45546):**

  ```lm2
  audio\miniaudio\ma_resource_manager_process_job(input_pResourceManager input_pJob)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10624](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10624) · [miniaudio.h:10624](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10624)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_3369cfde910de98a).

- [`audio\ma_resource_manager_process_next_job`](../../docs/core_catalog/bindings/audio.lm2#L47969)

  Возвращает MA_CANCELLED, если найдено задание MA_JOB_TYPE_QUIT. В неблокирующем режиме возвращает MA_NO_DATA_AVAILABLE, если доступных заданий нет.

  **Форма вызова [`ma_resource_manager_process_next_job`](../../docs/core_catalog/bindings/audio.lm2#L47969):**

  ```lm2
  audio\miniaudio\ma_resource_manager_process_next_job(input_pResourceManager)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10625](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10625) · [miniaudio.h:10625](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10625)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_ff164d7342f5fe3d).

- [`audio\ma_resource_manager_register_file`](../../docs/core_catalog/bindings/audio.lm2#L44913)

  Регистрация.

  **Форма вызова [`ma_resource_manager_register_file`](../../docs/core_catalog/bindings/audio.lm2#L44913):**

  ```lm2
  audio\miniaudio\ma_resource_manager_register_file(input_pResourceManager input_pFilePath input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10561) · [miniaudio.h:10562](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10562)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_ee14d0e7c4e4e796).

- [`audio\ma_resource_manager_register_file_w`](../../docs/core_catalog/bindings/audio.lm2#L45170)

  **Форма вызова [`ma_resource_manager_register_file_w`](../../docs/core_catalog/bindings/audio.lm2#L45170):**

  ```lm2
  audio\miniaudio\ma_resource_manager_register_file_w(input_pResourceManager input_pFilePath input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10563](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10563)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_87ce44418ca47515).

- [`audio\ma_resource_manager_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47986)

  **Форма вызова [`ma_resource_manager_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47986):**

  ```lm2
  audio\miniaudio\ma_resource_manager_uninit(input_pResourceManager)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10558](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10558)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8d9f4ccd588c1cbe).

- [`audio\ma_resource_manager_unregister_data`](../../docs/core_catalog/bindings/audio.lm2#L44936)

  **Форма вызова [`ma_resource_manager_unregister_data`](../../docs/core_catalog/bindings/audio.lm2#L44936):**

  ```lm2
  audio\miniaudio\ma_resource_manager_unregister_data(input_pResourceManager input_pName)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10570)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5dd0752cf6fb4cd9).

- [`audio\ma_resource_manager_unregister_data_w`](../../docs/core_catalog/bindings/audio.lm2#L45245)

  **Форма вызова [`ma_resource_manager_unregister_data_w`](../../docs/core_catalog/bindings/audio.lm2#L45245):**

  ```lm2
  audio\miniaudio\ma_resource_manager_unregister_data_w(input_pResourceManager input_pName)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10571](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10571)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_744d869d0bcdd49f).

- [`audio\ma_resource_manager_unregister_file`](../../docs/core_catalog/bindings/audio.lm2#L44925)

  **Форма вызова [`ma_resource_manager_unregister_file`](../../docs/core_catalog/bindings/audio.lm2#L44925):**

  ```lm2
  audio\miniaudio\ma_resource_manager_unregister_file(input_pResourceManager input_pFilePath)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10568](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10568)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_bca7437f1af651fe).

- [`audio\ma_resource_manager_unregister_file_w`](../../docs/core_catalog/bindings/audio.lm2#L45234)

  **Форма вызова [`ma_resource_manager_unregister_file_w`](../../docs/core_catalog/bindings/audio.lm2#L45234):**

  ```lm2
  audio\miniaudio\ma_resource_manager_unregister_file_w(input_pResourceManager input_pFilePath)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:10569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10569)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_12267d315e02d9d9).

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
