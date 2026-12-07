# Форматы сэмплов и каналы

Форматы сэмплов и каналы — библиотеки miniaudio и SDL 3.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio`.

Преобразование формата меняет представление отсчёта; преобразование каналов меняет их число или порядок. Общий преобразователь данных объединяет эти шаги с изменением частоты дискретизации и сообщает, сколько входных и выходных кадров обработано.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L37149) | Создание аудиоустройств и обработка PCM с явным владением. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L51449) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-conversion"></a>
## Форматы сэмплов и каналы


<a id="family-audio-convert"></a>
### Формат отсчётов

| Аргументы | Назначение и использование |
| --- | --- |
| `pFramesIn`, `pFramesOut`, `pIn`, `pOut` | Входные и выходные PCM-данные; буферы готовят под формат, число каналов и запрошенное число кадров или отсчётов. |
| `format`, `formatIn`, `formatOut`, `channels`, `channelsIn`, `channelsOut`, `sampleRateIn`, `sampleRateOut` | Формат одного отсчёта, число каналов и частота дискретизации в Hz; варианты In/Out задают стороны преобразования. |
| `count`, `frameCount`, `frameCountIn`, `frameCountOut`, `offsetInFrames` | `count` в преобразованиях формата считает отдельные отсчёты; параметры с `Frames` и `frameCount` — PCM-кадры. |
| `ditherMode` | Режим dithering при уменьшении разрядности. |
| `pConverter`, `pConfig` | Состояние преобразователя и настройки входного/выходного форматов. |

- [`audio\ConvertAudioSamples`](../../docs/core_catalog/bindings/audio.lm2#L51731)

  Преобразовать аудиоданные из одного format в другой.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_ConvertAudioSamples`](../../docs/core_catalog/bindings/audio.lm2#L51731):**

  ```lm2
  audio\sdl\ConvertAudioSamples(input_src_spec input_src_data input_src_len input_dst_spec input_dst_data input_dst_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_audio.h:2316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L2316) · [SDL_audio.h:2344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L2344)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9cb12c8871cecc3c).

- [`audio\GetAudioFormatName`](../../docs/core_catalog/bindings/audio.lm2#L51531)

  Получите удобочитаемое имя аудиоформата.

  **Результат:** удобочитаемое имя указанного аудиоформата или "SDL_AUDIO_UNKNOWN", если format не распознается.

  **Форма вызова [`SDL_GetAudioFormatName`](../../docs/core_catalog/bindings/audio.lm2#L51531):**

  ```lm2
  audio\sdl\GetAudioFormatName(input_format)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_audio.h:2346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L2346) · [SDL_audio.h:2357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L2357)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_86a51f523f2d286f).

- [`audio\GetSilenceValueForFormat`](../../docs/core_catalog/bindings/audio.lm2#L51542)

  Получите подходящее значение memset для отключения аудиоформата.

  **Результат:** байтовое значение, которое можно передать в memset.

  **Форма вызова [`SDL_GetSilenceValueForFormat`](../../docs/core_catalog/bindings/audio.lm2#L51542):**

  ```lm2
  audio\sdl\GetSilenceValueForFormat(input_format)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_audio.h:2359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L2359) · [SDL_audio.h:2373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L2373)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5b7be9bd8d64f605).

- [`audio\ma_convert_frames`](../../docs/core_catalog/bindings/audio.lm2#L41874)

  Высокоуровневый помощник для полноформатного преобразования за один раз. Возвращает количество выходных frame. Вызовите это с pOut, установленным в NULL, чтобы определить необходимый размер output buffer. frameCountOut должен быть установлен на емкость pOut. Если pOut равен NULL, frameCountOut , он игнорируется.

  **Форма вызова [`ma_convert_frames`](../../docs/core_catalog/bindings/audio.lm2#L41874):**

  ```lm2
  audio\miniaudio\ma_convert_frames(input_pOut input_frameCountOut input_formatOut input_channelsOut input_sampleRateOut input_pIn input_frameCountIn input_formatIn input_channelsIn input_sampleRateIn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5818](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5818) · [miniaudio.h:5827](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5827)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5e6f1206e72fb813).

- [`audio\ma_convert_frames_ex`](../../docs/core_catalog/bindings/audio.lm2#L41811)

  **Форма вызова [`ma_convert_frames_ex`](../../docs/core_catalog/bindings/audio.lm2#L41811):**

  ```lm2
  audio\miniaudio\ma_convert_frames_ex(input_pOut input_frameCountOut input_pIn input_frameCountIn input_pConfig)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5828](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5828)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_2461eaba8175d5db).

- [`audio\ma_convert_pcm_frames_format`](../../docs/core_catalog/bindings/audio.lm2#L41774)

  **Форма вызова [`ma_convert_pcm_frames_format`](../../docs/core_catalog/bindings/audio.lm2#L41774):**

  ```lm2
  audio\miniaudio\ma_convert_pcm_frames_format(input_pOut input_formatOut input_pIn input_formatIn input_frameCount input_channels input_ditherMode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5693](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5693)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_66b2a2671c7008d3).

- [`audio\ma_data_converter_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40664)

  **Форма вызова [`ma_data_converter_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40664):**

  ```lm2
  audio\miniaudio\ma_data_converter_config_init(input_formatIn input_formatOut input_channelsIn input_channelsOut input_sampleRateIn input_sampleRateOut)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5615)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_126e7a85ec00ee8d).

- [`audio\ma_data_converter_config_init_default`](../../docs/core_catalog/bindings/audio.lm2#L47180)

  **Форма вызова [`ma_data_converter_config_init_default`](../../docs/core_catalog/bindings/audio.lm2#L47180):**

  ```lm2
  audio\miniaudio\ma_data_converter_config_init_default()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [miniaudio.h:5614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5614)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_22240a743103803e).

- [`audio\ma_data_converter_get_expected_output_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L38924)

  **Форма вызова [`ma_data_converter_get_expected_output_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L38924):**

  ```lm2
  audio\miniaudio\ma_data_converter_get_expected_output_frame_count(input_pConverter input_inputFrameCount input_pOutputFrameCount)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5661](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5661)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_391cd3982ecf5b43).

- [`audio\ma_data_converter_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L38970)

  **Форма вызова [`ma_data_converter_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L38970):**

  ```lm2
  audio\miniaudio\ma_data_converter_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5651)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_7e5e80db8fafa0ef).

- [`audio\ma_data_converter_get_input_channel_map`](../../docs/core_catalog/bindings/audio.lm2#L38951)

  **Форма вызова [`ma_data_converter_get_input_channel_map`](../../docs/core_catalog/bindings/audio.lm2#L38951):**

  ```lm2
  audio\miniaudio\ma_data_converter_get_input_channel_map(input_pConverter input_pChannelMap input_channelMapCap)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5662](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5662)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_7b229c35ba1a0e9a).

- [`audio\ma_data_converter_get_input_latency`](../../docs/core_catalog/bindings/audio.lm2#L37217)

  **Форма вызова [`ma_data_converter_get_input_latency`](../../docs/core_catalog/bindings/audio.lm2#L37217):**

  ```lm2
  audio\miniaudio\ma_data_converter_get_input_latency(input_pConverter)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5658](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5658)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_d5ff357022ae1027).

- [`audio\ma_data_converter_get_output_channel_map`](../../docs/core_catalog/bindings/audio.lm2#L38958)

  **Форма вызова [`ma_data_converter_get_output_channel_map`](../../docs/core_catalog/bindings/audio.lm2#L38958):**

  ```lm2
  audio\miniaudio\ma_data_converter_get_output_channel_map(input_pConverter input_pChannelMap input_channelMapCap)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5663)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f6e9b2d375109494).

- [`audio\ma_data_converter_get_output_latency`](../../docs/core_catalog/bindings/audio.lm2#L37222)

  **Форма вызова [`ma_data_converter_get_output_latency`](../../docs/core_catalog/bindings/audio.lm2#L37222):**

  ```lm2
  audio\miniaudio\ma_data_converter_get_output_latency(input_pConverter)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5659](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5659)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_624b784615bcccef).

- [`audio\ma_data_converter_get_required_input_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L38937)

  **Форма вызова [`ma_data_converter_get_required_input_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L38937):**

  ```lm2
  audio\miniaudio\ma_data_converter_get_required_input_frame_count(input_pConverter input_outputFrameCount input_pInputFrameCount)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5660](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5660)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_dbdfafca42c1705a).

- [`audio\ma_data_converter_init`](../../docs/core_catalog/bindings/audio.lm2#L38984)

  **Форма вызова [`ma_data_converter_init`](../../docs/core_catalog/bindings/audio.lm2#L38984):**

  ```lm2
  audio\miniaudio\ma_data_converter_init(input_pConfig input_pAllocationCallbacks input_pConverter)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5653)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_b2614997da3a33f3).

- [`audio\ma_data_converter_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L38998)

  **Форма вызова [`ma_data_converter_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L38998):**

  ```lm2
  audio\miniaudio\ma_data_converter_init_preallocated(input_pConfig input_pHeap input_pConverter)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5652)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_616003e9f91f8d0a).

- [`audio\ma_data_converter_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L42338)

  **Форма вызова [`ma_data_converter_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L42338):**

  ```lm2
  audio\miniaudio\ma_data_converter_process_pcm_frames(input_pConverter input_pFramesIn input_pFrameCountIn input_pFramesOut input_pFrameCountOut)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5655)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_cade5e71f4e6d5dd).

- [`audio\ma_data_converter_reset`](../../docs/core_catalog/bindings/audio.lm2#L47390)

  **Форма вызова [`ma_data_converter_reset`](../../docs/core_catalog/bindings/audio.lm2#L47390):**

  ```lm2
  audio\miniaudio\ma_data_converter_reset(input_pConverter)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5664](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5664)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_073638e002e969f5).

- [`audio\ma_data_converter_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L42352)

  **Форма вызова [`ma_data_converter_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L42352):**

  ```lm2
  audio\miniaudio\ma_data_converter_set_rate(input_pConverter input_sampleRateIn input_sampleRateOut)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5656)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_71e067d40fedecd5).

- [`audio\ma_data_converter_set_rate_ratio`](../../docs/core_catalog/bindings/audio.lm2#L42364)

  **Форма вызова [`ma_data_converter_set_rate_ratio`](../../docs/core_catalog/bindings/audio.lm2#L42364):**

  ```lm2
  audio\miniaudio\ma_data_converter_set_rate_ratio(input_pConverter input_ratioInOut)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5657](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5657)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5b8f4b59d5195812).

- [`audio\ma_data_converter_uninit`](../../docs/core_catalog/bindings/audio.lm2#L42320)

  **Форма вызова [`ma_data_converter_uninit`](../../docs/core_catalog/bindings/audio.lm2#L42320):**

  ```lm2
  audio\miniaudio\ma_data_converter_uninit(input_pConverter input_pAllocationCallbacks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5654)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_4cc6fb9c99f70f7a).

- [`audio\ma_deinterleave_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L41184)

  Деинтерлевирует чередующийся buffer.

  **Форма вызова [`ma_deinterleave_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L41184):**

  ```lm2
  audio\miniaudio\ma_deinterleave_pcm_frames(input_format input_channels input_frameCount input_pInterleavedPCMFrames input_ppDeinterleavedPCMFrames)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5695) · [miniaudio.h:5698](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5698)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_394b040aa097b11b).

- [`audio\ma_get_bytes_per_frame`](../../docs/core_catalog/bindings/audio.lm2#L40687)

  **Фрагмент исходного примера:**

  ```c
      if (pDevice->capture.format != pDevice->playback.format || pDevice->capture.channels != pDevice->playback.channels) {
          return;
      }

      /* In this example the format and channel count are the same for both input and output which means we can just memcpy(). */
      MA_COPY_MEMORY(pOutput, pInput, frameCount * ma_get_bytes_per_frame(pDevice->capture.format, pDevice->capture.channels));
  }

  int main(int argc, char** argv)
  {
      ma_result result;
      ma_device_config deviceConfig;
      ma_device device;
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Unlicense OR MIT-0. Пример не запускался (NOT_RUN). Условия запуска: Устройства ввода и вывода; возможна акустическая обратная связь. Запуск интерактивный; аудиоустройства при отборе примеров не открывались.

  **Форма вызова [`ma_get_bytes_per_frame`](../../docs/core_catalog/bindings/audio.lm2#L40687):**

  ```lm2
  audio\miniaudio\ma_get_bytes_per_frame(input_format input_channels)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:6171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6171) · [simple_duplex.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/simple_duplex.c#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_9bc853bf24f69354).

- [`audio\ma_get_bytes_per_sample`](../../docs/core_catalog/bindings/audio.lm2#L38236)

  Получает размер выборки в byte для данного format.

  **Форма вызова [`ma_get_bytes_per_sample`](../../docs/core_catalog/bindings/audio.lm2#L38236):**

  ```lm2
  audio\miniaudio\ma_get_bytes_per_sample(input_format)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:6162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6162) · [miniaudio.h:6170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6170)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_29630daf3106a875).

- [`audio\ma_get_format_name`](../../docs/core_catalog/bindings/audio.lm2#L38226)

  Получает понятное имя для format.

  **Форма вызова [`ma_get_format_name`](../../docs/core_catalog/bindings/audio.lm2#L38226):**

  ```lm2
  audio\miniaudio\ma_get_format_name(input_format)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:6152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6152) · [miniaudio.h:6155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6155)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_e95fcbaa4f92c409).

- [`audio\ma_interleave_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L41148)

  Перемежает группу buffer с обращенным чередованием.

  **Форма вызова [`ma_interleave_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L41148):**

  ```lm2
  audio\miniaudio\ma_interleave_pcm_frames(input_format input_channels input_frameCount input_ppDeinterleavedPCMFrames input_pInterleavedPCMFrames)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5700](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5700) · [miniaudio.h:5703](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5703)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_eb4349b5ce3dd0eb).

- [`audio\ma_offset_pcm_frames_const_ptr`](../../docs/core_catalog/bindings/audio.lm2#L40530)

  **Форма вызова [`ma_offset_pcm_frames_const_ptr`](../../docs/core_catalog/bindings/audio.lm2#L40530):**

  ```lm2
  audio\miniaudio\ma_offset_pcm_frames_const_ptr(input_p input_offsetInFrames input_format input_channels)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:9791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9791)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_1d40ef3cec8eb76a).

- [`audio\ma_offset_pcm_frames_const_ptr_f32`](../../docs/core_catalog/bindings/audio.lm2#L38453)

  **Форма вызова [`ma_offset_pcm_frames_const_ptr_f32`](../../docs/core_catalog/bindings/audio.lm2#L38453):**

  ```lm2
  audio\miniaudio\ma_offset_pcm_frames_const_ptr_f32(input_p input_offsetInFrames input_channels)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:9793](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9793)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_b8ac8404dc2ec5fa).

- [`audio\ma_offset_pcm_frames_ptr`](../../docs/core_catalog/bindings/audio.lm2#L41843)

  Смещает pointer на указанное количество frame PCM.

  **Форма вызова [`ma_offset_pcm_frames_ptr`](../../docs/core_catalog/bindings/audio.lm2#L41843):**

  ```lm2
  audio\miniaudio\ma_offset_pcm_frames_ptr(input_p input_offsetInFrames input_format input_channels)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:9787](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9787) · [miniaudio.h:9790](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9790)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_9638d8363d26d36a).

- [`audio\ma_offset_pcm_frames_ptr_f32`](../../docs/core_catalog/bindings/audio.lm2#L47036)

  **Форма вызова [`ma_offset_pcm_frames_ptr_f32`](../../docs/core_catalog/bindings/audio.lm2#L47036):**

  ```lm2
  audio\miniaudio\ma_offset_pcm_frames_ptr_f32(input_p input_offsetInFrames input_channels)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:9792](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9792)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_9f6fb63d7d848b17).

- [`audio\ma_pcm_convert`](../../docs/core_catalog/bindings/audio.lm2#L41793)

  **Форма вызова [`ma_pcm_convert`](../../docs/core_catalog/bindings/audio.lm2#L41793):**

  ```lm2
  audio\miniaudio\ma_pcm_convert(input_pOut input_formatOut input_pIn input_formatIn input_sampleCount input_ditherMode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5692)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_cd2c6afe83b7a5f0).

- [`audio\ma_pcm_f32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L41496)

  **Форма вызова [`ma_pcm_f32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L41496):**

  ```lm2
  audio\miniaudio\ma_pcm_f32_to_s16(input_pOut input_pIn input_count input_ditherMode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5689)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8e999a32ced34a2f).

- [`audio\ma_pcm_f32_to_s24`](../../docs/core_catalog/bindings/audio.lm2#L41504)

  **Форма вызова [`ma_pcm_f32_to_s24`](../../docs/core_catalog/bindings/audio.lm2#L41504):**

  ```lm2
  audio\miniaudio\ma_pcm_f32_to_s24(input_pOut input_pIn input_count input_ditherMode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5690)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_25c4a812a1db2cf5).

- [`audio\ma_pcm_f32_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L41512)

  **Форма вызова [`ma_pcm_f32_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L41512):**

  ```lm2
  audio\miniaudio\ma_pcm_f32_to_s32(input_pOut input_pIn input_count input_ditherMode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5691](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5691)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_933872d5a7abe0a9).

- [`audio\ma_pcm_f32_to_u8`](../../docs/core_catalog/bindings/audio.lm2#L41520)

  **Форма вызова [`ma_pcm_f32_to_u8`](../../docs/core_catalog/bindings/audio.lm2#L41520):**

  ```lm2
  audio\miniaudio\ma_pcm_f32_to_u8(input_pOut input_pIn input_count input_ditherMode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5688](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5688)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_6a886a39ffe12fc1).

- [`audio\ma_pcm_s16_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L41528)

  **Форма вызова [`ma_pcm_s16_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L41528):**

  ```lm2
  audio\miniaudio\ma_pcm_s16_to_f32(input_pOut input_pIn input_count input_ditherMode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5679)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a3d66da510f6a014).

- [`audio\ma_pcm_s16_to_s24`](../../docs/core_catalog/bindings/audio.lm2#L41536)

  **Форма вызова [`ma_pcm_s16_to_s24`](../../docs/core_catalog/bindings/audio.lm2#L41536):**

  ```lm2
  audio\miniaudio\ma_pcm_s16_to_s24(input_pOut input_pIn input_count input_ditherMode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5677](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5677)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_d35864aa3545c915).

- [`audio\ma_pcm_s16_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L41544)

  **Форма вызова [`ma_pcm_s16_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L41544):**

  ```lm2
  audio\miniaudio\ma_pcm_s16_to_s32(input_pOut input_pIn input_count input_ditherMode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5678)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8549e05bd79c906a).

- [`audio\ma_pcm_s16_to_u8`](../../docs/core_catalog/bindings/audio.lm2#L41552)

  **Форма вызова [`ma_pcm_s16_to_u8`](../../docs/core_catalog/bindings/audio.lm2#L41552):**

  ```lm2
  audio\miniaudio\ma_pcm_s16_to_u8(input_pOut input_pIn input_count input_ditherMode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5676](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5676)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_e500b7b12b867423).

- [`audio\ma_pcm_s24_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L41560)

  **Форма вызова [`ma_pcm_s24_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L41560):**

  ```lm2
  audio\miniaudio\ma_pcm_s24_to_f32(input_pOut input_pIn input_count input_ditherMode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5683)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8565d975f8d3b7b6).

- [`audio\ma_pcm_s24_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L41568)

  **Форма вызова [`ma_pcm_s24_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L41568):**

  ```lm2
  audio\miniaudio\ma_pcm_s24_to_s16(input_pOut input_pIn input_count input_ditherMode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5681](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5681)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_0a20b2e857ed6301).

- [`audio\ma_pcm_s24_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L41576)

  **Форма вызова [`ma_pcm_s24_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L41576):**

  ```lm2
  audio\miniaudio\ma_pcm_s24_to_s32(input_pOut input_pIn input_count input_ditherMode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5682](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5682)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5fc4dd45a62a4b8b).

- [`audio\ma_pcm_s24_to_u8`](../../docs/core_catalog/bindings/audio.lm2#L41584)

  **Форма вызова [`ma_pcm_s24_to_u8`](../../docs/core_catalog/bindings/audio.lm2#L41584):**

  ```lm2
  audio\miniaudio\ma_pcm_s24_to_u8(input_pOut input_pIn input_count input_ditherMode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5680](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5680)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_fb7dd4ef2ca19af7).

- [`audio\ma_pcm_s32_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L41592)

  **Форма вызова [`ma_pcm_s32_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L41592):**

  ```lm2
  audio\miniaudio\ma_pcm_s32_to_f32(input_pOut input_pIn input_count input_ditherMode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5687)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_00b4bd3b6f0f022d).

- [`audio\ma_pcm_s32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L41600)

  **Форма вызова [`ma_pcm_s32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L41600):**

  ```lm2
  audio\miniaudio\ma_pcm_s32_to_s16(input_pOut input_pIn input_count input_ditherMode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5685)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_161eace448134bb4).

- [`audio\ma_pcm_s32_to_s24`](../../docs/core_catalog/bindings/audio.lm2#L41608)

  **Форма вызова [`ma_pcm_s32_to_s24`](../../docs/core_catalog/bindings/audio.lm2#L41608):**

  ```lm2
  audio\miniaudio\ma_pcm_s32_to_s24(input_pOut input_pIn input_count input_ditherMode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5686](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5686)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_af2b7a23252abd33).

- [`audio\ma_pcm_s32_to_u8`](../../docs/core_catalog/bindings/audio.lm2#L41616)

  **Форма вызова [`ma_pcm_s32_to_u8`](../../docs/core_catalog/bindings/audio.lm2#L41616):**

  ```lm2
  audio\miniaudio\ma_pcm_s32_to_u8(input_pOut input_pIn input_count input_ditherMode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5684](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5684)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_fa6b1ce3de3681c4).

- [`audio\ma_pcm_u8_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L41624)

  **Форма вызова [`ma_pcm_u8_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L41624):**

  ```lm2
  audio\miniaudio\ma_pcm_u8_to_f32(input_pOut input_pIn input_count input_ditherMode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5675](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5675)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_6d720cff7fab4914).

- [`audio\ma_pcm_u8_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L41634)

  *********************************************************************************************************************************************************

  **Форма вызова [`ma_pcm_u8_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L41634):**

  ```lm2
  audio\miniaudio\ma_pcm_u8_to_s16(input_pOut input_pIn input_count input_ditherMode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5667) · [miniaudio.h:5672](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5672)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5f42fafeb9fdcd56).

- [`audio\ma_pcm_u8_to_s24`](../../docs/core_catalog/bindings/audio.lm2#L41642)

  **Форма вызова [`ma_pcm_u8_to_s24`](../../docs/core_catalog/bindings/audio.lm2#L41642):**

  ```lm2
  audio\miniaudio\ma_pcm_u8_to_s24(input_pOut input_pIn input_count input_ditherMode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5673](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5673)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_d0b21a1aa66f3516).

- [`audio\ma_pcm_u8_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L41650)

  **Форма вызова [`ma_pcm_u8_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L41650):**

  ```lm2
  audio\miniaudio\ma_pcm_u8_to_s32(input_pOut input_pIn input_count input_ditherMode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5674](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5674)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_9d4254086306c2b7).

- [`audio\ma_silence_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L41827)

  Копирует тихие frame в заданный buffer.

  **Форма вызова [`ma_silence_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L41827):**

  ```lm2
  audio\miniaudio\ma_silence_pcm_frames(input_p input_frameCount input_format input_channels)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:9776](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9776) · [miniaudio.h:9784](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9784)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_04dd5e75af3c3e93).

<a id="family-audio-channels"></a>
### Каналы и их расположение

| Аргументы | Назначение и использование |
| --- | --- |
| `pConverter`, `pConfig` | Состояние и настройки преобразования каналов. |
| `channels`, `channelsIn`, `channelsOut` | Число каналов исходного и результирующего PCM. |
| `pChannelMap`, `pChannelMapIn`, `pChannelMapOut`, `channelMapCap`, `channelMapCapOut` | Массивы назначений каналов и их вместимость в элементах. |
| `pIn`, `pOut`, `pFramesIn`, `pFramesOut`, `frameCount` | Буферы и число PCM-кадров; каждый входной/выходной кадр имеет своё число каналов. |
| `mixingMode` | Правило смешивания при несовпадении состава каналов. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` задаёт настройки. `pAllocationCallbacks` управляет выделением памяти; в вариантах с готовым heap размер сначала получают через `pHeapSizeInBytes`. |

- [`audio\ma_channel_converter_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40718)

  **Форма вызова [`ma_channel_converter_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40718):**

  ```lm2
  audio\miniaudio\ma_channel_converter_config_init(input_format input_channelsIn input_pChannelMapIn input_channelsOut input_pChannelMapOut input_mixingMode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5559)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_fc2812b670d6f0f6).

- [`audio\ma_channel_converter_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L38882)

  **Форма вызова [`ma_channel_converter_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L38882):**

  ```lm2
  audio\miniaudio\ma_channel_converter_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5582)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_326141c75acdce34).

- [`audio\ma_channel_converter_get_input_channel_map`](../../docs/core_catalog/bindings/audio.lm2#L38863)

  **Форма вызова [`ma_channel_converter_get_input_channel_map`](../../docs/core_catalog/bindings/audio.lm2#L38863):**

  ```lm2
  audio\miniaudio\ma_channel_converter_get_input_channel_map(input_pConverter input_pChannelMap input_channelMapCap)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5587)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_34673c88dec3f746).

- [`audio\ma_channel_converter_get_output_channel_map`](../../docs/core_catalog/bindings/audio.lm2#L38870)

  **Форма вызова [`ma_channel_converter_get_output_channel_map`](../../docs/core_catalog/bindings/audio.lm2#L38870):**

  ```lm2
  audio\miniaudio\ma_channel_converter_get_output_channel_map(input_pConverter input_pChannelMap input_channelMapCap)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5588)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5f5e00030f802ab2).

- [`audio\ma_channel_converter_init`](../../docs/core_catalog/bindings/audio.lm2#L38910)

  **Форма вызова [`ma_channel_converter_init`](../../docs/core_catalog/bindings/audio.lm2#L38910):**

  ```lm2
  audio\miniaudio\ma_channel_converter_init(input_pConfig input_pAllocationCallbacks input_pConverter)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5584](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5584)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_56abce5bb2587d6e).

- [`audio\ma_channel_converter_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L38896)

  **Форма вызова [`ma_channel_converter_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L38896):**

  ```lm2
  audio\miniaudio\ma_channel_converter_init_preallocated(input_pConfig input_pHeap input_pConverter)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5583)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_2887493a5bf4d5dc).

- [`audio\ma_channel_converter_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L42227)

  **Форма вызова [`ma_channel_converter_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L42227):**

  ```lm2
  audio\miniaudio\ma_channel_converter_process_pcm_frames(input_pConverter input_pFramesOut input_pFramesIn input_frameCount)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5586](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5586)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f0190f294b278d58).

- [`audio\ma_channel_converter_uninit`](../../docs/core_catalog/bindings/audio.lm2#L42211)

  **Форма вызова [`ma_channel_converter_uninit`](../../docs/core_catalog/bindings/audio.lm2#L42211):**

  ```lm2
  audio\miniaudio\ma_channel_converter_uninit(input_pConverter input_pAllocationCallbacks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5585)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_15552b2816fc2802).

- [`audio\ma_channel_map_copy`](../../docs/core_catalog/bindings/audio.lm2#L42188)

  Копирует карту каналов.

  **Форма вызова [`ma_channel_map_copy`](../../docs/core_catalog/bindings/audio.lm2#L42188):**

  ```lm2
  audio\miniaudio\ma_channel_map_copy(input_pOut input_pIn input_channels)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5737](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5737) · [miniaudio.h:5742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5742)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_efa6d241bb2f6453).

- [`audio\ma_channel_map_copy_or_default`](../../docs/core_catalog/bindings/audio.lm2#L42243)

  Копирует карту каналов, если она указана, в противном случае копирует карту каналов по умолчанию.

  **Форма вызова [`ma_channel_map_copy_or_default`](../../docs/core_catalog/bindings/audio.lm2#L42243):**

  ```lm2
  audio\miniaudio\ma_channel_map_copy_or_default(input_pOut input_channelMapCapOut input_pIn input_channels)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5744) · [miniaudio.h:5749](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5749)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_1bf02d754ff00fc6).

- [`audio\ma_channel_map_get_channel`](../../docs/core_catalog/bindings/audio.lm2#L38832)

  Получает позицию указанного канала в данной карте каналов.

  **Форма вызова [`ma_channel_map_get_channel`](../../docs/core_catalog/bindings/audio.lm2#L38832):**

  ```lm2
  audio\miniaudio\ma_channel_map_get_channel(input_pChannelMap input_channelCount input_channelIndex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5716](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5716) · [miniaudio.h:5721](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5721)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_edd011c5e0a69b0a).

- [`audio\ma_channel_map_init_blank`](../../docs/core_catalog/bindings/audio.lm2#L42200)

  Инициализирует пустую карту каналов.

  **Форма вызова [`ma_channel_map_init_blank`](../../docs/core_catalog/bindings/audio.lm2#L42200):**

  ```lm2
  audio\miniaudio\ma_channel_map_init_blank(input_pChannelMap input_channels)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5723](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5723) · [miniaudio.h:5728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5728)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_c5564ab36c4e0f70).

- [`audio\ma_channel_map_init_standard`](../../docs/core_catalog/bindings/audio.lm2#L41250)

  Помощник для получения стандартной карты каналов.

  **Форма вызова [`ma_channel_map_init_standard`](../../docs/core_catalog/bindings/audio.lm2#L41250):**

  ```lm2
  audio\miniaudio\ma_channel_map_init_standard(input_standardChannelMap input_pChannelMap input_channelMapCap input_channels)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5730](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5730) · [miniaudio.h:5735](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5735)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_dca82a74f9b4fc9c).

- [`audio\ma_channel_map_is_blank`](../../docs/core_catalog/bindings/audio.lm2#L38810)

  Помощник для определения того, пуста ли карта каналов (все каналы установлены на MA_CHANNEL_NONE).

  **Форма вызова [`ma_channel_map_is_blank`](../../docs/core_catalog/bindings/audio.lm2#L38810):**

  ```lm2
  audio\miniaudio\ma_channel_map_is_blank(input_pChannelMap input_channels)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5775](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5775) · [miniaudio.h:5780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5780)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_305929552a68ebdb).

- [`audio\ma_channel_map_is_equal`](../../docs/core_catalog/bindings/audio.lm2#L38797)

  Помощник для сравнения двух карт каналов на равенство.

  **Форма вызова [`ma_channel_map_is_equal`](../../docs/core_catalog/bindings/audio.lm2#L38797):**

  ```lm2
  audio\miniaudio\ma_channel_map_is_equal(input_pChannelMapA input_pChannelMapB input_channels)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5766](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5766) · [miniaudio.h:5773](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5773)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a5ffd0e9ea594999).

- [`audio\ma_channel_map_is_valid`](../../docs/core_catalog/bindings/audio.lm2#L38817)

  Определяет, действительна ли карта каналов.

  **Форма вызова [`ma_channel_map_is_valid`](../../docs/core_catalog/bindings/audio.lm2#L38817):**

  ```lm2
  audio\miniaudio\ma_channel_map_is_valid(input_pChannelMap input_channels)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5752](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5752) · [miniaudio.h:5764](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5764)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_ce852d3ca5f802ad).

- [`audio\ma_channel_map_to_string`](../../docs/core_catalog/bindings/audio.lm2#L38849)

  Генерирует string, представляющую данную карту каналов.

  **Форма вызова [`ma_channel_map_to_string`](../../docs/core_catalog/bindings/audio.lm2#L38849):**

  ```lm2
  audio\miniaudio\ma_channel_map_to_string(input_pChannelMap input_channels input_pBufferOut input_bufferCap)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:5797](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5797) · [miniaudio.h:5804](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L5804)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_114c27d6adf6aa75).

<a id="family-audio-ring"></a>
### Кольцевые буферы

| Аргументы | Назначение и использование |
| --- | --- |
| `pRB` | Состояние кольцевого буфера с отдельными позициями чтения и записи. |
| `bufferSizeInFrames`, `sizeInFrames`, `subbufferSizeInFrames`, `subbufferStrideInFrames`, `offsetInFrames` | Размеры, смещения и шаг между подбуферами выражены в PCM-кадрах. |
| `ppBufferOut`, `pSizeInFrames` | `acquire` получает запрошенный размер, возвращает доступный непрерывный участок и его фактический размер. |
| `pBuffer` | В `commit` передаётся участок, полученный от `acquire`; указанное количество сдвигает позицию чтения или записи. |
| `subbufferCount`, `subbufferIndex` | Количество подбуферов и индекс нужного подбуфера. |
| `pOptionalPreallocatedBuffer`, `pAllocationCallbacks` | Готовая память буфера либо функции для её выделения. |
| `format`, `channels`, `sampleRate` | Формат одного отсчёта, число каналов и частота дискретизации в Hz; варианты In/Out задают стороны преобразования. |

- [`audio\ma_pcm_rb_acquire_read`](../../docs/core_catalog/bindings/audio.lm2#L44639)

  **Форма вызова [`ma_pcm_rb_acquire_read`](../../docs/core_catalog/bindings/audio.lm2#L44639):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_acquire_read(input_pRB input_pSizeInFrames input_ppBufferOut)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:6074](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6074)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_098f61642b54c374).

- [`audio\ma_pcm_rb_acquire_write`](../../docs/core_catalog/bindings/audio.lm2#L44646)

  **Форма вызова [`ma_pcm_rb_acquire_write`](../../docs/core_catalog/bindings/audio.lm2#L44646):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_acquire_write(input_pRB input_pSizeInFrames input_ppBufferOut)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:6076](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6076)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_7f1d4d8552f35585).

- [`audio\ma_pcm_rb_available_read`](../../docs/core_catalog/bindings/audio.lm2#L47850)

  **Форма вызова [`ma_pcm_rb_available_read`](../../docs/core_catalog/bindings/audio.lm2#L47850):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_available_read(input_pRB)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:6081](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6081)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_ea16f71192d78354).

- [`audio\ma_pcm_rb_available_write`](../../docs/core_catalog/bindings/audio.lm2#L47855)

  **Форма вызова [`ma_pcm_rb_available_write`](../../docs/core_catalog/bindings/audio.lm2#L47855):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_available_write(input_pRB)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:6082](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6082)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_63b50e0dd42fc101).

- [`audio\ma_pcm_rb_commit_read`](../../docs/core_catalog/bindings/audio.lm2#L44594)

  **Форма вызова [`ma_pcm_rb_commit_read`](../../docs/core_catalog/bindings/audio.lm2#L44594):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_commit_read(input_pRB input_sizeInFrames)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:6075](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6075)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_86ac906066ee0dd4).

- [`audio\ma_pcm_rb_commit_write`](../../docs/core_catalog/bindings/audio.lm2#L44600)

  **Форма вызова [`ma_pcm_rb_commit_write`](../../docs/core_catalog/bindings/audio.lm2#L44600):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_commit_write(input_pRB input_sizeInFrames)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:6077](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6077)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8ad1a4940b240302).

- [`audio\ma_pcm_rb_get_channels`](../../docs/core_catalog/bindings/audio.lm2#L37587)

  **Форма вызова [`ma_pcm_rb_get_channels`](../../docs/core_catalog/bindings/audio.lm2#L37587):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_get_channels(input_pRB)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:6088](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6088)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_6ad21ced9f9935d6).

- [`audio\ma_pcm_rb_get_format`](../../docs/core_catalog/bindings/audio.lm2#L37578)

  **Форма вызова [`ma_pcm_rb_get_format`](../../docs/core_catalog/bindings/audio.lm2#L37578):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_get_format(input_pRB)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:6087](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6087)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_49a9a5de852f8553).

- [`audio\ma_pcm_rb_get_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L37592)

  **Форма вызова [`ma_pcm_rb_get_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L37592):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_get_sample_rate(input_pRB)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:6089](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6089)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a45ba938780a4e12).

- [`audio\ma_pcm_rb_get_subbuffer_offset`](../../docs/core_catalog/bindings/audio.lm2#L44611)

  **Форма вызова [`ma_pcm_rb_get_subbuffer_offset`](../../docs/core_catalog/bindings/audio.lm2#L44611):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_get_subbuffer_offset(input_pRB input_subbufferIndex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:6085](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6085)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_478970b80cb586fe).

- [`audio\ma_pcm_rb_get_subbuffer_ptr`](../../docs/core_catalog/bindings/audio.lm2#L44625)

  **Форма вызова [`ma_pcm_rb_get_subbuffer_ptr`](../../docs/core_catalog/bindings/audio.lm2#L44625):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_get_subbuffer_ptr(input_pRB input_subbufferIndex input_pBuffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:6086](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6086)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_18e07f8b696dcae7).

- [`audio\ma_pcm_rb_get_subbuffer_size`](../../docs/core_catalog/bindings/audio.lm2#L47860)

  **Форма вызова [`ma_pcm_rb_get_subbuffer_size`](../../docs/core_catalog/bindings/audio.lm2#L47860):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_get_subbuffer_size(input_pRB)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:6083](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6083)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_9927186683cdf563).

- [`audio\ma_pcm_rb_get_subbuffer_stride`](../../docs/core_catalog/bindings/audio.lm2#L47865)

  **Форма вызова [`ma_pcm_rb_get_subbuffer_stride`](../../docs/core_catalog/bindings/audio.lm2#L47865):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_get_subbuffer_stride(input_pRB)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:6084](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6084)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_3e09ce6812136d1f).

- [`audio\ma_pcm_rb_init`](../../docs/core_catalog/bindings/audio.lm2#L41130)

  **Форма вызова [`ma_pcm_rb_init`](../../docs/core_catalog/bindings/audio.lm2#L41130):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_init(input_format input_channels input_bufferSizeInFrames input_pOptionalPreallocatedBuffer input_pAllocationCallbacks input_pRB)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:6071](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6071)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_33a4e9ea92cc5e32).

- [`audio\ma_pcm_rb_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L40861)

  **Форма вызова [`ma_pcm_rb_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L40861):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_init_ex(input_format input_channels input_subbufferSizeInFrames input_subbufferCount input_subbufferStrideInFrames input_pOptionalPreallocatedBuffer input_pAllocationCallbacks input_pRB)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:6070](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6070)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_26fe79bb2b8cdbe1).

- [`audio\ma_pcm_rb_pointer_distance`](../../docs/core_catalog/bindings/audio.lm2#L47841)

  return value находится в frame.

  **Форма вызова [`ma_pcm_rb_pointer_distance`](../../docs/core_catalog/bindings/audio.lm2#L47841):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_pointer_distance(input_pRB)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:6080](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6080) · [miniaudio.h:6080](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6080)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8209251af42d9d8c).

- [`audio\ma_pcm_rb_reset`](../../docs/core_catalog/bindings/audio.lm2#L47873)

  **Форма вызова [`ma_pcm_rb_reset`](../../docs/core_catalog/bindings/audio.lm2#L47873):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_reset(input_pRB)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:6073](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6073)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_76b0aedfae49951c).

- [`audio\ma_pcm_rb_seek_read`](../../docs/core_catalog/bindings/audio.lm2#L44567)

  **Форма вызова [`ma_pcm_rb_seek_read`](../../docs/core_catalog/bindings/audio.lm2#L44567):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_seek_read(input_pRB input_offsetInFrames)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:6078](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6078)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_0076d2076e6175bb).

- [`audio\ma_pcm_rb_seek_write`](../../docs/core_catalog/bindings/audio.lm2#L44573)

  **Форма вызова [`ma_pcm_rb_seek_write`](../../docs/core_catalog/bindings/audio.lm2#L44573):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_seek_write(input_pRB input_offsetInFrames)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:6079](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6079)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_2da58dce52a4c178).

- [`audio\ma_pcm_rb_set_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L44583)

  **Форма вызова [`ma_pcm_rb_set_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L44583):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_set_sample_rate(input_pRB input_sampleRate)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:6090](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6090)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_cdf6d4eccb74b81d).

- [`audio\ma_pcm_rb_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47878)

  **Форма вызова [`ma_pcm_rb_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47878):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_uninit(input_pRB)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniaudio.h:6072](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6072)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_7f8b11772d67c583).

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
