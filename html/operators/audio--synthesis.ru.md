# Синтез и музыкальные инструменты

Синтез и музыкальные инструменты — библиотеки miniaudio и TinySoundFont.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio`.

Генераторы волн и шума создают PCM по параметрам сигнала. SoundFont-синтезатор дополнительно использует банк инструментов и события нот: выбор программы, начало ноты, изменение параметров и завершение ноты предшествуют получению блока звука.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| TinySoundFont | [Справка](../../docs/core_catalog/bindings/media_TinySoundFont.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L14) | TinySoundFont синтезирует звук SoundFont; сопутствующий TinyMidiLoader разбирает MIDI-сообщения из памяти или потоков. |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L37149) | Создание аудиоустройств и обработка PCM с явным владением. |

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

- [`audio\ma_noise_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40754)

  **Форма вызова:**

  ```lm2
  audio\miniaudio\ma_noise_config_init(format := input_format; channels := input_channels; type := input_type; seed := input_seed; amplitude := input_amplitude)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniaudio.h:10273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10273)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_39f3a812761e4cfe).

- [`audio\ma_noise_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L39980)

  **Форма вызова:**

  ```lm2
  audio\miniaudio\ma_noise_get_heap_size(pConfig := input_pConfig; pHeapSizeInBytes := input_pHeapSizeInBytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniaudio.h:10299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10299)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4d1b4a52fac46de4).

- [`audio\ma_noise_init`](../../docs/core_catalog/bindings/audio.lm2#L39954)

  **Форма вызова:**

  ```lm2
  audio\miniaudio\ma_noise_init(pConfig := input_pConfig; pAllocationCallbacks := input_pAllocationCallbacks; pNoise := input_pNoise)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniaudio.h:10301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10301)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b63af06c97c87273).

- [`audio\ma_noise_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L39968)

  **Форма вызова:**

  ```lm2
  audio\miniaudio\ma_noise_init_preallocated(pConfig := input_pConfig; pHeap := input_pHeap; pNoise := input_pNoise)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniaudio.h:10300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10300)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d75ae6c6e28e6147).

- [`audio\ma_noise_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44344)

  **Форма вызова:**

  ```lm2
  audio\miniaudio\ma_noise_read_pcm_frames(pNoise := input_pNoise; pFramesOut := input_pFramesOut; frameCount := input_frameCount; pFramesRead := input_pFramesRead)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniaudio.h:10303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10303)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_2043e1b98b3b57b2).

- [`audio\ma_noise_set_amplitude`](../../docs/core_catalog/bindings/audio.lm2#L44328)

  **Форма вызова:**

  ```lm2
  audio\miniaudio\ma_noise_set_amplitude(pNoise := input_pNoise; amplitude := input_amplitude)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniaudio.h:10304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10304)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5061d543b941e1bf).

- [`audio\ma_noise_set_seed`](../../docs/core_catalog/bindings/audio.lm2#L44304)

  **Форма вызова:**

  ```lm2
  audio\miniaudio\ma_noise_set_seed(pNoise := input_pNoise; seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniaudio.h:10305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10305)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f24c13d834a3ae71).

- [`audio\ma_noise_set_type`](../../docs/core_catalog/bindings/audio.lm2#L44316)

  **Форма вызова:**

  ```lm2
  audio\miniaudio\ma_noise_set_type(pNoise := input_pNoise; type := input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniaudio.h:10306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10306)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f914d289859ad340).

- [`audio\ma_noise_uninit`](../../docs/core_catalog/bindings/audio.lm2#L44292)

  **Форма вызова:**

  ```lm2
  audio\miniaudio\ma_noise_uninit(pNoise := input_pNoise; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniaudio.h:10302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10302)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_bc5fc8bb98bba6dd).

- [`audio\ma_pulsewave_config_init`](../../docs/core_catalog/bindings/audio.lm2#L41053)

  **Форма вызова:**

  ```lm2
  audio\miniaudio\ma_pulsewave_config_init(format := input_format; channels := input_channels; sampleRate := input_sampleRate; dutyCycle := input_dutyCycle; amplitude := input_amplitude; frequency := input_frequency)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniaudio.h:10238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10238)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5e3dd68d78d68e24).

- [`audio\ma_pulsewave_init`](../../docs/core_catalog/bindings/audio.lm2#L40144)

  **Форма вызова:**

  ```lm2
  audio\miniaudio\ma_pulsewave_init(pConfig := input_pConfig; pWaveform := input_pWaveform)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniaudio.h:10246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10246)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c88d38cc4dd9d0e9).

- [`audio\ma_pulsewave_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44758)

  **Форма вызова:**

  ```lm2
  audio\miniaudio\ma_pulsewave_read_pcm_frames(pWaveform := input_pWaveform; pFramesOut := input_pFramesOut; frameCount := input_frameCount; pFramesRead := input_pFramesRead)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniaudio.h:10248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10248)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d95b41a6c83e81c1).

- [`audio\ma_pulsewave_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L44708)

  **Форма вызова:**

  ```lm2
  audio\miniaudio\ma_pulsewave_seek_to_pcm_frame(pWaveform := input_pWaveform; frameIndex := input_frameIndex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniaudio.h:10249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10249)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_f490689842db5ed9).

- [`audio\ma_pulsewave_set_amplitude`](../../docs/core_catalog/bindings/audio.lm2#L44720)

  **Форма вызова:**

  ```lm2
  audio\miniaudio\ma_pulsewave_set_amplitude(pWaveform := input_pWaveform; amplitude := input_amplitude)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniaudio.h:10250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10250)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_bea1be8423bd48ba).

- [`audio\ma_pulsewave_set_duty_cycle`](../../docs/core_catalog/bindings/audio.lm2#L44731)

  **Форма вызова:**

  ```lm2
  audio\miniaudio\ma_pulsewave_set_duty_cycle(pWaveform := input_pWaveform; dutyCycle := input_dutyCycle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniaudio.h:10253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10253)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_fea31f121856cbb0).

- [`audio\ma_pulsewave_set_frequency`](../../docs/core_catalog/bindings/audio.lm2#L44742)

  **Форма вызова:**

  ```lm2
  audio\miniaudio\ma_pulsewave_set_frequency(pWaveform := input_pWaveform; frequency := input_frequency)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniaudio.h:10251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10251)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a96626e101492f65).

- [`audio\ma_pulsewave_set_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L44696)

  **Форма вызова:**

  ```lm2
  audio\miniaudio\ma_pulsewave_set_sample_rate(pWaveform := input_pWaveform; sampleRate := input_sampleRate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniaudio.h:10252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10252)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8201a5286eb08bfe).

- [`audio\ma_pulsewave_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47887)

  **Форма вызова:**

  ```lm2
  audio\miniaudio\ma_pulsewave_uninit(pWaveform := input_pWaveform)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniaudio.h:10247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10247)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d2f944f150cf1b45).

- [`audio\ma_waveform_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40881)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Unlicense OR MIT-0. Execution: NOT_RUN. Source prerequisites: Аудиоустройство воспроизведения; входного файла нет.; Интерактивный запуск; аудиоустройства при отборе не открывались.

  Источник: [miniaudio.h:10209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10209) · [simple_playback_sine.c:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/simple_playback_sine.c#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_30a2834eef0f36b1).

- [`audio\ma_waveform_init`](../../docs/core_catalog/bindings/audio.lm2#L40514)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Unlicense OR MIT-0. Execution: NOT_RUN. Source prerequisites: Аудиоустройство воспроизведения; входного файла нет.; Интерактивный запуск; аудиоустройства при отборе не открывались.

  Источник: [miniaudio.h:10219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10219) · [simple_playback_sine.c:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/simple_playback_sine.c#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_bfdcb24fd0614b79).

- [`audio\ma_waveform_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L46928)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Unlicense OR MIT-0. Execution: NOT_RUN. Source prerequisites: Аудиоустройство воспроизведения; входного файла нет.; Интерактивный запуск; аудиоустройства при отборе не открывались.

  Источник: [miniaudio.h:10221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10221) · [simple_playback_sine.c:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/simple_playback_sine.c#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_84ccfad02287a219).

- [`audio\ma_waveform_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L46877)

  **Форма вызова:**

  ```lm2
  audio\miniaudio\ma_waveform_seek_to_pcm_frame(pWaveform := input_pWaveform; frameIndex := input_frameIndex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniaudio.h:10222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10222)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_72fdfbde4ca0887d).

- [`audio\ma_waveform_set_amplitude`](../../docs/core_catalog/bindings/audio.lm2#L46901)

  **Форма вызова:**

  ```lm2
  audio\miniaudio\ma_waveform_set_amplitude(pWaveform := input_pWaveform; amplitude := input_amplitude)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniaudio.h:10223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10223)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ad84aa0fa174d073).

- [`audio\ma_waveform_set_frequency`](../../docs/core_catalog/bindings/audio.lm2#L46912)

  **Форма вызова:**

  ```lm2
  audio\miniaudio\ma_waveform_set_frequency(pWaveform := input_pWaveform; frequency := input_frequency)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniaudio.h:10224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10224)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_b21cdb4b57877e97).

- [`audio\ma_waveform_set_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L46865)

  **Форма вызова:**

  ```lm2
  audio\miniaudio\ma_waveform_set_sample_rate(pWaveform := input_pWaveform; sampleRate := input_sampleRate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniaudio.h:10226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10226)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9e94555a637e9a31).

- [`audio\ma_waveform_set_type`](../../docs/core_catalog/bindings/audio.lm2#L46889)

  **Форма вызова:**

  ```lm2
  audio\miniaudio\ma_waveform_set_type(pWaveform := input_pWaveform; type := input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniaudio.h:10225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10225)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6c351ae7be280c68).

- [`audio\ma_waveform_uninit`](../../docs/core_catalog/bindings/audio.lm2#L48148)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Unlicense OR MIT-0. Execution: NOT_RUN. Source prerequisites: Аудиоустройство воспроизведения; входного файла нет.; Интерактивный запуск; аудиоустройства при отборе не открывались.

  Источник: [miniaudio.h:10220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L10220) · [simple_playback_sine.c:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/miniaudio/examples/simple_playback_sine.c#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_de1dac66376a8279).

<a id="family-audio-midi"></a>
### Сообщения MIDI

| Аргументы | Назначение и использование |
| --- | --- |
| `filename`, `buffer`, `size`, `stream` | MIDI-файл, буфер размером `size` байтов или поток чтения. |
| `first_message`, `f` | Начало списка разобранных сообщений MIDI. |
| `used_channels`, `used_programs`, `total_notes`, `time_first_note`, `time_length` | Выходная статистика: каналы, программы, ноты; времена — в миллисекундах. |
| `set_tempo_message` | Сообщение MIDI tempo; результат — микросекунды на четвертную ноту. |

- [`audio\tml_free`](../../docs/core_catalog/bindings/audio.lm2#L584)

  Free all the memory of the linked message list (can also call free() manually)

  **Форма вызова:**

  ```lm2
  audio\TinySoundFont\tml_free(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tml.h:140](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L140) · [tml.h:141](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L141)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_5afbbd2e0744d75a).

- [`audio\tml_get_info`](../../docs/core_catalog/bindings/audio.lm2#L164)

  Get infos about this loaded MIDI file, returns the note count NULL can be passed for any output value pointer if not needed. (i.e. 1 if channel 15 is used but no other)

  **Форма вызова:**

  ```lm2
  audio\TinySoundFont\tml_get_info(first_message := input_first_message; used_channels := input_used_channels; used_programs := input_used_programs; total_notes := input_total_notes; time_first_note := input_time_first_note; time_length := input_time_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tml.h:127](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L127) · [tml.h:135](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L135)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_4ad8a8d6d2152512).

- [`audio\tml_get_tempo_value`](../../docs/core_catalog/bindings/audio.lm2#L594)

  Read the tempo (microseconds per quarter note) value from a message with the type TML_SET_TEMPO

  **Форма вызова:**

  ```lm2
  audio\TinySoundFont\tml_get_tempo_value(set_tempo_message := input_set_tempo_message)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tml.h:137](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L137) · [tml.h:138](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L138)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_7a84557756d9192b).

- [`audio\tml_load`](../../docs/core_catalog/bindings/audio.lm2#L55)

  Generic Midi loading method using the stream structure above

  **Форма вызова:**

  ```lm2
  audio\TinySoundFont\tml_load(stream := input_stream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tml.h:153](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L153) · [tml.h:154](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L154)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_ddc63b9a40b06947).

- [`audio\tml_load_filename`](../../docs/core_catalog/bindings/audio.lm2#L23)

  Directly load a MIDI file from a .mid file path

  **Форма вызова:**

  ```lm2
  audio\TinySoundFont\tml_load_filename(filename := input_filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tml.h:120](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L120) · [tml.h:121](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L121)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_c493c7a42dd2b68f).

- [`audio\tml_load_memory`](../../docs/core_catalog/bindings/audio.lm2#L130)

  Load a MIDI file from a block of memory

  **Форма вызова:**

  ```lm2
  audio\TinySoundFont\tml_load_memory(buffer := input_buffer; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tml.h:124](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L124) · [tml.h:125](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L125)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_8f224458342e90f4).

- [`audio\tml_load_tsf_stream`](../../docs/core_catalog/bindings/audio.lm2#L65)

  **Форма вызова:**

  ```lm2
  audio\TinySoundFont\tml_load_tsf_stream(stream := input_stream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tml.h:158](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L158)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_89daeabab65789da).

<a id="example-capi_8f224458342e90f4"></a>
#### Шаблон вызова: `audio\tml_load_memory`

Отклонение 14 нулевых байтов как неверного заголовка MThd.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        c.lmx_media_TinySoundFont_readonly_void_9ac8cb098f: buffer
        int: size
        return: c.lmx_media_TinySoundFont_TMLDEF_tml_message_188e32b0e5
        run:
            return: audio\tml_load_memory(buffer := buffer; size := size)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `buffer` | Exactly 14 readable bytes, all zero. |
| `size` | `14` — Actual input byte count. |

Условия этого примера:

- This call requires the companion TML implementation to be compiled and admitted, not only the TSF synthesizer.

Проверка ожидает нативный результат: `NULL`.

[Пример LMX](../../docs/core_catalog/bindings/media_TinySoundFont.help.lm2#L51) · [Проверка LMX](../../docs/core_catalog/bindings/media_TinySoundFont.help.lm2#L65)

Статус исполнения проверок: `NOT_RUN`.

<a id="family-audio-soundfont"></a>
### Инструменты SoundFont

| Аргументы | Назначение и использование |
| --- | --- |
| `f` | Загруженный SoundFont и состояние его голосов/каналов. |
| `channel`, `bank`, `preset_number`, `preset_index` | Канал синтезатора, банк и номер программы либо индекс preset в файле. |
| `key`, `vel`, `controller`, `control_value` | MIDI-нота, нормированная скорость нажатия `vel` (0–1), номер контроллера и его значение. |
| `buffer`, `samples` | Выходной PCM-буфер и число кадров; размер буфера учитывает моно/стереорежим. |
| `pan`, `pitch_range`, `pitch_wheel`, `tuning`, `volume` | Панорама (0–1), диапазон pitch bend в полутонах, значение pitch wheel, настройка строя и линейная громкость канала. |

- [`audio\tsf_active_voice_count`](../../docs/core_catalog/bindings/audio.lm2#L605)

  Returns the number of active voices

  **Форма вызова:**

  ```lm2
  audio\TinySoundFont\tsf_active_voice_count(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tsf.h:186](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L186) · [tsf.h:187](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L187)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_f2e9ece13cafbdf3).

- [`audio\tsf_bank_get_presetname`](../../docs/core_catalog/bindings/audio.lm2#L117)

  Returns the name of a preset by bank and preset number

  **Форма вызова:**

  ```lm2
  audio\TinySoundFont\tsf_bank_get_presetname(f := input_f; bank := input_bank; preset_number := input_preset_number)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tsf.h:113](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L113) · [tsf.h:114](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L114)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_85175a4c92ab2315).

- [`audio\tsf_bank_note_off`](../../docs/core_catalog/bindings/audio.lm2#L490)

  **Форма вызова:**

  ```lm2
  audio\TinySoundFont\tsf_bank_note_off(f := input_f; bank := input_bank; preset_number := input_preset_number; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tsf.h:181](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L181)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_ffac70403c7a305e).

- [`audio\tsf_bank_note_on`](../../docs/core_catalog/bindings/audio.lm2#L538)

  **Форма вызова:**

  ```lm2
  audio\TinySoundFont\tsf_bank_note_on(f := input_f; bank := input_bank; preset_number := input_preset_number; key := input_key; vel := input_vel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tsf.h:176](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L176)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_ca5d802ff3da1cf9).

- [`audio\tsf_channel_get_pan`](../../docs/core_catalog/bindings/audio.lm2#L206)

  **Форма вызова:**

  ```lm2
  audio\TinySoundFont\tsf_channel_get_pan(f := input_f; channel := input_channel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tsf.h:241](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L241)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_b8797dd94873af92).

- [`audio\tsf_channel_get_pitchrange`](../../docs/core_catalog/bindings/audio.lm2#L212)

  **Форма вызова:**

  ```lm2
  audio\TinySoundFont\tsf_channel_get_pitchrange(f := input_f; channel := input_channel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tsf.h:244](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L244)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_0b936e162d73bae2).

- [`audio\tsf_channel_get_pitchwheel`](../../docs/core_catalog/bindings/audio.lm2#L235)

  **Форма вызова:**

  ```lm2
  audio\TinySoundFont\tsf_channel_get_pitchwheel(f := input_f; channel := input_channel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tsf.h:243](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L243)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_7177723fd49006ad).

- [`audio\tsf_channel_get_preset_bank`](../../docs/core_catalog/bindings/audio.lm2#L241)

  **Форма вызова:**

  ```lm2
  audio\TinySoundFont\tsf_channel_get_preset_bank(f := input_f; channel := input_channel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tsf.h:239](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L239)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_c05fcbbcaabccced).

- [`audio\tsf_channel_get_preset_index`](../../docs/core_catalog/bindings/audio.lm2#L248)

  Get current values set on the channels

  **Форма вызова:**

  ```lm2
  audio\TinySoundFont\tsf_channel_get_preset_index(f := input_f; channel := input_channel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tsf.h:237](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L237) · [tsf.h:238](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L238)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_e497da609bd35e47).

- [`audio\tsf_channel_get_preset_number`](../../docs/core_catalog/bindings/audio.lm2#L254)

  **Форма вызова:**

  ```lm2
  audio\TinySoundFont\tsf_channel_get_preset_number(f := input_f; channel := input_channel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tsf.h:240](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L240)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_054e2cf4591ee664).

- [`audio\tsf_channel_get_tuning`](../../docs/core_catalog/bindings/audio.lm2#L218)

  **Форма вызова:**

  ```lm2
  audio\TinySoundFont\tsf_channel_get_tuning(f := input_f; channel := input_channel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tsf.h:245](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L245)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_a22cdae3eeaf4418).

- [`audio\tsf_channel_get_volume`](../../docs/core_catalog/bindings/audio.lm2#L224)

  **Форма вызова:**

  ```lm2
  audio\TinySoundFont\tsf_channel_get_volume(f := input_f; channel := input_channel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tsf.h:242](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L242)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_4be8b14810c9ad54).

- [`audio\tsf_channel_midi_control`](../../docs/core_catalog/bindings/audio.lm2#L520)

  **Форма вызова:**

  ```lm2
  audio\TinySoundFont\tsf_channel_midi_control(f := input_f; channel := input_channel; controller := input_controller; control_value := input_control_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tsf.h:235](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L235)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_c6546233be2c9254).

- [`audio\tsf_channel_note_off`](../../docs/core_catalog/bindings/audio.lm2#L378)

  **Форма вызова:**

  ```lm2
  audio\TinySoundFont\tsf_channel_note_off(f := input_f; channel := input_channel; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tsf.h:229](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L229)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_194ec59560ebb39f).

- [`audio\tsf_channel_note_off_all`](../../docs/core_catalog/bindings/audio.lm2#L265)

  **Форма вызова:**

  ```lm2
  audio\TinySoundFont\tsf_channel_note_off_all(f := input_f; channel := input_channel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tsf.h:230](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L230)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_3c0f79d2ff75cf11).

- [`audio\tsf_channel_note_on`](../../docs/core_catalog/bindings/audio.lm2#L456)

  Start or stop playing notes on a channel (needs channel preset to be set) (tsf_channel_note_on returns 0 on allocation failure of new voice, otherwise 1)

  **Форма вызова:**

  ```lm2
  audio\TinySoundFont\tsf_channel_note_on(f := input_f; channel := input_channel; key := input_key; vel := input_vel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tsf.h:223](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L223) · [tsf.h:228](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L228)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_b32accd926dcfba4).

- [`audio\tsf_channel_set_bank`](../../docs/core_catalog/bindings/audio.lm2#L352)

  **Форма вызова:**

  ```lm2
  audio\TinySoundFont\tsf_channel_set_bank(f := input_f; channel := input_channel; bank := input_bank)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tsf.h:214](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L214)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_4e5ebb1de501f411).

- [`audio\tsf_channel_set_bank_preset`](../../docs/core_catalog/bindings/audio.lm2#L505)

  **Форма вызова:**

  ```lm2
  audio\TinySoundFont\tsf_channel_set_bank_preset(f := input_f; channel := input_channel; bank := input_bank; preset_number := input_preset_number)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tsf.h:215](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L215)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_a524fcfe5fcab86e).

- [`audio\tsf_channel_set_pan`](../../docs/core_catalog/bindings/audio.lm2#L299)

  **Форма вызова:**

  ```lm2
  audio\TinySoundFont\tsf_channel_set_pan(f := input_f; channel := input_channel; pan := input_pan)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tsf.h:216](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L216)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_04728fc46dade23e).

- [`audio\tsf_channel_set_pitchrange`](../../docs/core_catalog/bindings/audio.lm2#L312)

  **Форма вызова:**

  ```lm2
  audio\TinySoundFont\tsf_channel_set_pitchrange(f := input_f; channel := input_channel; pitch_range := input_pitch_range)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tsf.h:219](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L219)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_85d6991570e2b95d).

- [`audio\tsf_channel_set_pitchwheel`](../../docs/core_catalog/bindings/audio.lm2#L391)

  **Форма вызова:**

  ```lm2
  audio\TinySoundFont\tsf_channel_set_pitchwheel(f := input_f; channel := input_channel; pitch_wheel := input_pitch_wheel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tsf.h:218](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L218)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_146b47c5e1f98ed6).

- [`audio\tsf_channel_set_presetindex`](../../docs/core_catalog/bindings/audio.lm2#L408)

  Higher level channel based functions, set up channel parameters preset_number: preset number (alternative to preset_index) flag_mididrums: 0 for normal channels, otherwise apply MIDI drum channel rules bank: instrument bank number (alternative to preset_index) pan: stereo panning value from 0.0 (left) to 1.0 (right) (default 0.5 center) volume: linear volume scale factor (default 1.0 full) pitch_wheel: pitch wheel position 0 to 16383 (default 8192 unpitched) pitch_range: range of the pitch wheel in semitones (default 2.0, total +/- 2 semitones) tuning: tuning of all playing voices in semitones (default 0.0, standard (A440) tuning) flag_sustain: 0 to end notes that were held sustained and disable holding sustain otherwise enable it (tsf_set_preset_number and set_bank_preset return 0 if preset does not exist, otherwise 1) (tsf_channel_set_... return 0 if a new channel needed allocation and that failed, otherwise 1)

  **Форма вызова:**

  ```lm2
  audio\TinySoundFont\tsf_channel_set_presetindex(f := input_f; channel := input_channel; preset_index := input_preset_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tsf.h:198](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L198) · [tsf.h:212](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L212)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_3516db733864dbaa).

- [`audio\tsf_channel_set_presetnumber`](../../docs/core_catalog/bindings/audio.lm2#L438)

  **Форма вызова:**

  ```lm2
  audio\TinySoundFont\tsf_channel_set_presetnumber(f := input_f; channel := input_channel; preset_number := input_preset_number; CPP_DEFAULT0 := input_CPP_DEFAULT0)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tsf.h:213](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L213)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_d6e4eae2c1006f2f).

- [`audio\tsf_channel_set_sustain`](../../docs/core_catalog/bindings/audio.lm2#L365)

  **Форма вызова:**

  ```lm2
  audio\TinySoundFont\tsf_channel_set_sustain(f := input_f; channel := input_channel; flag_sustain := input_flag_sustain)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tsf.h:221](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L221)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_1bde72d49baceb0f).

- [`audio\tsf_channel_set_tuning`](../../docs/core_catalog/bindings/audio.lm2#L325)

  **Форма вызова:**

  ```lm2
  audio\TinySoundFont\tsf_channel_set_tuning(f := input_f; channel := input_channel; tuning := input_tuning)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tsf.h:220](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L220)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_881b6b9fbdd9bf25).

- [`audio\tsf_channel_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L338)

  **Форма вызова:**

  ```lm2
  audio\TinySoundFont\tsf_channel_set_volume(f := input_f; channel := input_channel; volume := input_volume)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tsf.h:217](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L217)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_e0247e4e8de2c29a).

- [`audio\tsf_channel_sounds_off_all`](../../docs/core_catalog/bindings/audio.lm2#L271)

  **Форма вызова:**

  ```lm2
  audio\TinySoundFont\tsf_channel_sounds_off_all(f := input_f; channel := input_channel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tsf.h:231](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L231)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_de912829bc4d2845).

- [`audio\tsf_close`](../../docs/core_catalog/bindings/audio.lm2#L627)

  Free the memory related to this tsf instance

  **Форма вызова:**

  ```lm2
  audio\TinySoundFont\tsf_close(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tsf.h:98](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L98) · [tsf.h:99](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L99)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_25392c31f14654c5).

- [`audio\tsf_copy`](../../docs/core_catalog/bindings/audio.lm2#L617)

  Copy a tsf instance from an existing one, use tsf_close to close it as well. All copied tsf instances and their original instance are linked, and share the underlying soundfont. This allows loading a soundfont only once, but using it for multiple independent playbacks. (This function isn't thread-safe without locking.)

  **Форма вызова:**

  ```lm2
  audio\TinySoundFont\tsf_copy(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tsf.h:92](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L92) · [tsf.h:96](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L96)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_df9a966c4510b295).

- [`audio\tsf_get_presetcount`](../../docs/core_catalog/bindings/audio.lm2#L44)

  Returns the number of presets in the loaded SoundFont

  **Форма вызова:**

  ```lm2
  audio\TinySoundFont\tsf_get_presetcount(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tsf.h:107](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L107) · [tsf.h:108](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L108)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_1c8aa7870cef8a56).

- [`audio\tsf_get_presetindex`](../../docs/core_catalog/bindings/audio.lm2#L103)

  Returns the preset index from a bank and preset number, or -1 if it does not exist in the loaded SoundFont

  **Форма вызова:**

  ```lm2
  audio\TinySoundFont\tsf_get_presetindex(f := input_f; bank := input_bank; preset_number := input_preset_number)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tsf.h:104](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L104) · [tsf.h:105](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L105)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_486b056f147d2cf9).

- [`audio\tsf_get_presetname`](../../docs/core_catalog/bindings/audio.lm2#L88)

  Returns the name of a preset index >= 0 and < tsf_get_presetcount()

  **Форма вызова:**

  ```lm2
  audio\TinySoundFont\tsf_get_presetname(f := input_f; preset_index := input_preset_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tsf.h:110](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L110) · [tsf.h:111](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L111)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_8a4eb5f102dd917f).

- [`audio\tsf_load`](../../docs/core_catalog/bindings/audio.lm2#L75)

  Generic SoundFont loading method using the stream structure above

  **Форма вызова:**

  ```lm2
  audio\TinySoundFont\tsf_load(stream := input_stream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tsf.h:89](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L89) · [tsf.h:90](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L90)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_2d1cec361388f64c).

- [`audio\tsf_load_filename`](../../docs/core_catalog/bindings/audio.lm2#L33)

  Directly load a SoundFont from a .sf2 file path

  **Форма вызова:**

  ```lm2
  audio\TinySoundFont\tsf_load_filename(filename := input_filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tsf.h:69](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L69) · [tsf.h:70](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_eff01f1da4cf7ae6).

- [`audio\tsf_load_memory`](../../docs/core_catalog/bindings/audio.lm2#L142)

  Load a SoundFont from a block of memory

  **Форма вызова:**

  ```lm2
  audio\TinySoundFont\tsf_load_memory(buffer := input_buffer; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tsf.h:73](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L73) · [tsf.h:74](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_bc1551804c844b00).

- [`audio\tsf_note_off`](../../docs/core_catalog/bindings/audio.lm2#L422)

  Stop playing a note (bank_note_off returns 0 if preset does not exist, otherwise 1)

  **Форма вызова:**

  ```lm2
  audio\TinySoundFont\tsf_note_off(f := input_f; preset_index := input_preset_index; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tsf.h:178](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L178) · [tsf.h:180](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L180)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_e7488aa46dd5910f).

- [`audio\tsf_note_off_all`](../../docs/core_catalog/bindings/audio.lm2#L633)

  Stop playing all notes (end with sustain and release)

  **Форма вызова:**

  ```lm2
  audio\TinySoundFont\tsf_note_off_all(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tsf.h:183](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L183) · [tsf.h:184](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L184)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_7b29f6374cd9f265).

- [`audio\tsf_note_on`](../../docs/core_catalog/bindings/audio.lm2#L474)

  Start playing a note bank: instrument bank number (alternative to preset_index) preset_number: preset number (alternative to preset_index) (tsf_note_on returns 0 if the allocation of a new voice failed, otherwise 1) (tsf_bank_note_on returns 0 if preset does not exist or allocation failed, otherwise 1)

  **Форма вызова:**

  ```lm2
  audio\TinySoundFont\tsf_note_on(f := input_f; preset_index := input_preset_index; key := input_key; vel := input_vel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tsf.h:167](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L167) · [tsf.h:175](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L175)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_ed4d04c2447d0540).

- [`audio\tsf_render_float`](../../docs/core_catalog/bindings/audio.lm2#L573)

  **Форма вызова:**

  ```lm2
  audio\TinySoundFont\tsf_render_float(f := input_f; buffer := input_buffer; samples := input_samples; CPP_DEFAULT0 := input_CPP_DEFAULT0)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tsf.h:196](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L196)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_eb73428d6a125c45).

- [`audio\tsf_render_short`](../../docs/core_catalog/bindings/audio.lm2#L557)

  Render output samples into a buffer You can either render as signed 16-bit values (tsf_render_short) or as 32-bit float values (tsf_render_float) flag_mixing: if 0 clear the buffer first, otherwise mix into existing data

  **Форма вызова:**

  ```lm2
  audio\TinySoundFont\tsf_render_short(f := input_f; buffer := input_buffer; samples := input_samples; CPP_DEFAULT0 := input_CPP_DEFAULT0)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tsf.h:189](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L189) · [tsf.h:195](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L195)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_35a64b7fc0b0dff8).

- [`audio\tsf_reset`](../../docs/core_catalog/bindings/audio.lm2#L639)

  Stop all playing notes immediately and reset all channel parameters

  **Форма вызова:**

  ```lm2
  audio\TinySoundFont\tsf_reset(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tsf.h:101](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L101) · [tsf.h:102](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_67ce18d22980401c).

- [`audio\tsf_set_max_voices`](../../docs/core_catalog/bindings/audio.lm2#L285)

  Set the maximum number of voices to play simultaneously Depending on the soundfond, one note can cause many new voices to be started, so don't keep this number too low or otherwise sounds may not play. (tsf_set_max_voices returns 0 if allocation failed, otherwise 1)

  **Форма вызова:**

  ```lm2
  audio\TinySoundFont\tsf_set_max_voices(f := input_f; max_voices := input_max_voices)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tsf.h:160](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L160) · [tsf.h:165](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L165)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_bcd2e06d1ba68838).

- [`audio\tsf_set_output`](../../docs/core_catalog/bindings/audio.lm2#L181)

  Thread safety:

  **Форма вызова:**

  ```lm2
  audio\TinySoundFont\tsf_set_output(f := input_f; outputmode := input_outputmode; samplerate := input_samplerate; CPP_DEFAULT0 := input_CPP_DEFAULT0)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tsf.h:127](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L127) · [tsf.h:154](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L154)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_7119b990a0e5d12c).

- [`audio\tsf_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L194)

  Set the global gain as a volume factor

  **Форма вызова:**

  ```lm2
  audio\TinySoundFont\tsf_set_volume(f := input_f; global_gain := input_global_gain)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tsf.h:156](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L156) · [tsf.h:158](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L158)

  [Полная справка](../../docs/core_catalog/bindings/help/media_TinySoundFont.md#method-capi_0427211921e9adb4).

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
