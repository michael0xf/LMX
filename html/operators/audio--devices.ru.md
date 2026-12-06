# Устройства и потоки

Устройства и потоки — библиотеки miniaudio и SDL 3.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio`.

Устройство связывает PCM-поток с воспроизведением или записью. Выберите направление и формат, подготовьте конфигурацию, инициализируйте устройство и запустите его. После остановки освободите устройство и принадлежащие приложению контексты.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L37149) | Создание аудиоустройств и обработка PCM с явным владением. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L51449) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-devices"></a>
## Устройства и потоки


<a id="family-audio-device"></a>
### Устройство

| Аргументы | Назначение и использование |
| --- | --- |
| `pDevice`, `devid` | Состояние устройства miniaudio либо идентификатор устройства SDL. |
| `stream`, `streams`, `num_streams` | Аудиопоток SDL или массив из `num_streams` потоков для привязки к устройству. |
| `spec`, `src_spec`, `dst_spec`, `pConfig` | Формат, число каналов, частота и настройки устройства/сторон потока. |
| `buf`, `len` | Буфер аудиоданных и его размер в байтах для SDL-потока. |
| `callback`, `userdata` | Callback обработки потока и передаваемые ему пользовательские данные. |
| `chmap`, `count`, `gain` | `chmap` задаёт соответствие каналов, `count` — число записей карты; `gain` — линейное усиление потока. |

- [`audio\AudioDevicePaused`](../../docs/core_catalog/bindings/audio.lm2#L51459)

  Use this function to query if an audio device is paused.

  **Результат:** true if device is valid and paused, false otherwise.

  **Форма вызова:**

  ```lm2
  audio\sdl\AudioDevicePaused(devid := input_devid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_audio.h:837](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L837) · [SDL_audio.h:857](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L857)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e2a3bd8cf223127f).

- [`audio\AudioStreamDevicePaused`](../../docs/core_catalog/bindings/audio.lm2#L52060)

  Use this function to query if an audio device associated with a stream is paused.

  **Результат:** true if device is valid and paused, false otherwise.

  **Форма вызова:**

  ```lm2
  audio\sdl\AudioStreamDevicePaused(stream := input_stream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_audio.h:1771](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L1771) · [SDL_audio.h:1788](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L1788)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2be7209912e320ac).

- [`audio\BindAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L51681)

  Bind a single audio stream to an audio device.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  audio\sdl\BindAudioStream(devid := input_devid; stream := input_stream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_audio.h:978](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L978) · [SDL_audio.h:997](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L997)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_352134462101df2b).

- [`audio\BindAudioStreams`](../../docs/core_catalog/bindings/audio.lm2#L51600)

  Bind a list of audio streams to an audio device.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  audio\sdl\BindAudioStreams(devid := input_devid; streams := input_streams; num_streams := input_num_streams)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_audio.h:938](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L938) · [SDL_audio.h:976](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L976)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fc1fbdc66ccff967).

- [`audio\ClearAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L52067)

  Clear any pending data in the stream.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  audio\sdl\ClearAudioStream(stream := input_stream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_audio.h:1703](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L1703) · [SDL_audio.h:1722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L1722)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_721834a4fde3916c).

- [`audio\CloseAudioDevice`](../../docs/core_catalog/bindings/audio.lm2#L51518)

  Close a previously-opened audio device.

  **Форма вызова:**

  ```lm2
  audio\sdl\CloseAudioDevice(devid := input_devid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_audio.h:917](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L917) · [SDL_audio.h:936](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L936)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a90f4f058356793d).

- [`audio\CreateAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L51556)

  Create a new audio stream.

  **Результат:** a new audio stream on success or NULL on failure; call
  SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  audio\sdl\CreateAudioStream(src_spec := input_src_spec; dst_spec := input_dst_spec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_audio.h:1057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L1057) · [SDL_audio.h:1084](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L1084)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3feb93ecc7182f9f).

- [`audio\DestroyAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L52149)

  Free an audio stream.

  **Форма вызова:**

  ```lm2
  audio\sdl\DestroyAudioStream(stream := input_stream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_audio.h:1988](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L1988) · [SDL_audio.h:2007](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L2007)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bcef1a17fb144cdb).

- [`audio\FlushAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L52075)

  Tell the stream that you're done sending data, and anything being buffered should be converted/resampled and made available immediately.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  audio\sdl\FlushAudioStream(stream := input_stream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_audio.h:1683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L1683) · [SDL_audio.h:1701](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L1701)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b11485df7eac7eef).

- [`audio\GetAudioDeviceChannelMap`](../../docs/core_catalog/bindings/audio.lm2#L51696)

  Get the current channel map of an audio device.

  **Результат:** an array of the current channel mapping, with as many elements as
  the current output spec's channels, or NULL if default. This
  should be freed with SDL_free() when it is no longer needed.

  **Форма вызова:**

  ```lm2
  audio\sdl\GetAudioDeviceChannelMap(devid := input_devid; count := input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_audio.h:640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L640) · [SDL_audio.h:661](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L661)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8e815cdd4ccb7b0e).

- [`audio\GetAudioDeviceFormat`](../../docs/core_catalog/bindings/audio.lm2#L51667)

  Get the current audio format of a specific audio device.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  audio\sdl\GetAudioDeviceFormat(devid := input_devid; spec := input_spec; sample_frames := input_sample_frames)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_audio.h:605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L605) · [SDL_audio.h:638](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L638)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_eefb483c0ed77788).

- [`audio\GetAudioDeviceGain`](../../docs/core_catalog/bindings/audio.lm2#L51509)

  Get the gain of an audio device.

  **Результат:** the gain of the device or -1.0f on failure; call SDL_GetError()
  for more information.

  **Форма вызова:**

  ```lm2
  audio\sdl\GetAudioDeviceGain(devid := input_devid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_audio.h:859](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L859) · [SDL_audio.h:880](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L880)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_06f694c20da42558).

- [`audio\GetAudioDeviceName`](../../docs/core_catalog/bindings/audio.lm2#L51498)

  Get the human-readable name of a specific audio device.

  **Результат:** the name of the audio device, or NULL on failure; call
  SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  audio\sdl\GetAudioDeviceName(devid := input_devid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_audio.h:580](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L580) · [SDL_audio.h:603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L603)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0de607fa1d3848d9).

- [`audio\GetAudioStreamAvailable`](../../docs/core_catalog/bindings/audio.lm2#L52133)

  Get the number of converted/resampled bytes available.

  **Результат:** the number of converted/resampled bytes available or -1 on
  failure; call SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  audio\sdl\GetAudioStreamAvailable(stream := input_stream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_audiocvt.c:1453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/audio/SDL_audiocvt.c#L1453) · [SDL_audio.h:1617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L1617)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e6a6bca08bba3382).

- [`audio\GetAudioStreamData`](../../docs/core_catalog/bindings/audio.lm2#L51920)

  Get converted/resampled data from the stream.

  **Результат:** the number of bytes read from the stream or -1 on failure; call
  SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  audio\sdl\GetAudioStreamData(stream := input_stream; buf := input_buf; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_audio.h:1587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L1587) · [SDL_audio.h:1615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L1615)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_58e07de233ff1fca).

- [`audio\GetAudioStreamDevice`](../../docs/core_catalog/bindings/audio.lm2#L52038)

  Query an audio stream for its currently-bound device.

  **Результат:** the bound audio device, or 0 if not bound or invalid.

  **Форма вызова:**

  ```lm2
  audio\sdl\GetAudioStreamDevice(stream := input_stream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_audio.h:1036](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L1036) · [SDL_audio.h:1055](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L1055)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e183c822a29811f5).

- [`audio\GetAudioStreamFormat`](../../docs/core_catalog/bindings/audio.lm2#L51936)

  Query the current format of an audio stream.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  audio\sdl\GetAudioStreamFormat(stream := input_stream; src_spec := input_src_spec; dst_spec := input_dst_spec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_audio.h:1113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L1113) · [SDL_audio.h:1129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L1129)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5ca5c1e90ba1cd7b).

- [`audio\GetAudioStreamFrequencyRatio`](../../docs/core_catalog/bindings/audio.lm2#L52114)

  Get the frequency ratio of an audio stream.

  **Результат:** the frequency ratio of the stream or 0.0 on failure; call
  SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  audio\sdl\GetAudioStreamFrequencyRatio(stream := input_stream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_audio.h:1171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L1171) · [SDL_audio.h:1185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L1185)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_807695be9d01fa84).

- [`audio\GetAudioStreamGain`](../../docs/core_catalog/bindings/audio.lm2#L52121)

  Get the gain of an audio stream.

  **Результат:** the gain of the stream or -1.0f on failure; call SDL_GetError()
  for more information.

  **Форма вызова:**

  ```lm2
  audio\sdl\GetAudioStreamGain(stream := input_stream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_audio.h:1215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L1215) · [SDL_audio.h:1234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L1234)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d3bbbe9411aab167).

- [`audio\GetAudioStreamInputChannelMap`](../../docs/core_catalog/bindings/audio.lm2#L51951)

  Get the current input channel map of an audio stream.

  **Результат:** an array of the current channel mapping, with as many elements as
  the current output spec's channels, or NULL if default. This
  should be freed with SDL_free() when it is no longer needed.

  **Форма вызова:**

  ```lm2
  audio\sdl\GetAudioStreamInputChannelMap(stream := input_stream; count := input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_audio.h:1261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L1261) · [SDL_audio.h:1283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L1283)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_09297695f2f177ac).

- [`audio\GetAudioStreamOutputChannelMap`](../../docs/core_catalog/bindings/audio.lm2#L51960)

  Get the current output channel map of an audio stream.

  **Результат:** an array of the current channel mapping, with as many elements as
  the current output spec's channels, or NULL if default. This
  should be freed with SDL_free() when it is no longer needed.

  **Форма вызова:**

  ```lm2
  audio\sdl\GetAudioStreamOutputChannelMap(stream := input_stream; count := input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_audio.h:1285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L1285) · [SDL_audio.h:1307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L1307)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c0c27353e1612cc9).

- [`audio\GetAudioStreamProperties`](../../docs/core_catalog/bindings/audio.lm2#L52049)

  Get the properties associated with an audio stream.

  **Результат:** a valid property ID on success or 0 on failure; call
  SDL_GetError() for more information.

  **Форма вызова:**

  ```lm2
  audio\sdl\GetAudioStreamProperties(stream := input_stream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_audio.h:1086](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L1086) · [SDL_audio.h:1108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L1108)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0d9e615170b0fbcc).

- [`audio\GetAudioStreamQueued`](../../docs/core_catalog/bindings/audio.lm2#L52140)

  Get the number of bytes currently queued.

  **Результат:** the number of bytes queued or -1 on failure; call SDL_GetError()
  for more information.

  **Форма вызова:**

  ```lm2
  audio\sdl\GetAudioStreamQueued(stream := input_stream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_audiocvt.c:1479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/audio/SDL_audiocvt.c#L1479) · [SDL_audio.h:1644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L1644)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b65b45676068d07c).

- [`audio\LockAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L52082)

  Lock an audio stream for serialized access.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  audio\sdl\LockAudioStream(stream := input_stream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_audio.h:1791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L1791) · [SDL_audio.h:1827](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L1827)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_10365e8cb5058134).

- [`audio\OpenAudioDevice`](../../docs/core_catalog/bindings/audio.lm2#L51637)

  Open a specific audio device.

  **Результат:** the device ID on success or 0 on failure; call SDL_GetError() for
  more information.

  **Форма вызова:**

  ```lm2
  audio\sdl\OpenAudioDevice(devid := input_devid; spec := input_spec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_audio.h:663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L663) · [SDL_audio.h:737](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L737)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6e1df58e12d81f1d).

- [`audio\OpenAudioDeviceStream`](../../docs/core_catalog/bindings/audio.lm2#L51622)

  Convenience function for straightforward audio init for the common case.

  **Результат:** an audio stream on success, ready to use, or NULL on failure; call
  SDL_GetError() for more information. When done with this stream,
  call SDL_DestroyAudioStream to free resources and close the
  device.

  **Форма вызова:**

  ```lm2
  audio\sdl\OpenAudioDeviceStream(devid := input_devid; spec := input_spec; callback := input_callback; userdata := input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_audio.h:2010](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L2010) · [SDL_audio.h:2070](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L2070)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_030a1c1c74dc9547).

- [`audio\PauseAudioDevice`](../../docs/core_catalog/bindings/audio.lm2#L51480)

  Use this function to pause audio playback on a specified device.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  audio\sdl\PauseAudioDevice(devid := input_devid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_audio.h:778](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L778) · [SDL_audio.h:807](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L807)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_069709219ee901c5).

- [`audio\PauseAudioStreamDevice`](../../docs/core_catalog/bindings/audio.lm2#L52089)

  Use this function to pause audio playback on the audio device associated with an audio stream.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  audio\sdl\PauseAudioStreamDevice(stream := input_stream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_audio.h:1724](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L1724) · [SDL_audio.h:1746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L1746)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9f3b025eea5fc3cc).

- [`audio\PutAudioStreamData`](../../docs/core_catalog/bindings/audio.lm2#L51856)

  Add data to the stream.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  audio\sdl\PutAudioStreamData(stream := input_stream; buf := input_buf; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_audio.h:1427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L1427) · [SDL_audio.h:1455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L1455)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_53bee0a5822b990c).

- [`audio\PutAudioStreamDataNoCopy`](../../docs/core_catalog/bindings/audio.lm2#L51877)

  Add external data to an audio stream without copying it.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  audio\sdl\PutAudioStreamDataNoCopy(stream := input_stream; buf := input_buf; len := input_len; callback := input_callback; userdata := input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_audio.h:1487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L1487) · [SDL_audio.h:1532](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L1532)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_248dfb6c9b07dace).

- [`audio\PutAudioStreamPlanarData`](../../docs/core_catalog/bindings/audio.lm2#L51840)

  Add data to the stream with each channel in a separate array.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  audio\sdl\PutAudioStreamPlanarData(stream := input_stream; channel_buffers := input_channel_buffers; num_channels := input_num_channels; num_samples := input_num_samples)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_audio.h:1534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L1534) · [SDL_audio.h:1585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L1585)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cf3734dde1dcac4f).

- [`audio\ResumeAudioDevice`](../../docs/core_catalog/bindings/audio.lm2#L51487)

  Use this function to unpause audio playback on a specified device.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  audio\sdl\ResumeAudioDevice(devid := input_devid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_audio.h:809](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L809) · [SDL_audio.h:835](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1f905cf48d0568fa).

- [`audio\ResumeAudioStreamDevice`](../../docs/core_catalog/bindings/audio.lm2#L52096)

  Use this function to unpause audio playback on the audio device associated with an audio stream.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  audio\sdl\ResumeAudioStreamDevice(stream := input_stream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_audio.h:1748](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L1748) · [SDL_audio.h:1769](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L1769)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5f55ccfe80d77aa4).

- [`audio\SetAudioDeviceGain`](../../docs/core_catalog/bindings/audio.lm2#L51651)

  Change the gain of an audio device.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  audio\sdl\SetAudioDeviceGain(devid := input_devid; gain := input_gain)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_audio.h:882](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L882) · [SDL_audio.h:915](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L915)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0482e99e3ca0fdfd).

- [`audio\SetAudioStreamFormat`](../../docs/core_catalog/bindings/audio.lm2#L51797)

  Change the input and output formats of an audio stream.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  audio\sdl\SetAudioStreamFormat(stream := input_stream; src_spec := input_src_spec; dst_spec := input_dst_spec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_audio.h:1131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L1131) · [SDL_audio.h:1169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L1169)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c557647347f1f774).

- [`audio\SetAudioStreamFrequencyRatio`](../../docs/core_catalog/bindings/audio.lm2#L51904)

  Change the frequency ratio of an audio stream.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  audio\sdl\SetAudioStreamFrequencyRatio(stream := input_stream; ratio := input_ratio)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_audio.h:1187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L1187) · [SDL_audio.h:1213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L1213)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ab065bda74c7396a).

- [`audio\SetAudioStreamGain`](../../docs/core_catalog/bindings/audio.lm2#L51891)

  Change the gain of an audio stream.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  audio\sdl\SetAudioStreamGain(stream := input_stream; gain := input_gain)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_audio.h:1236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L1236) · [SDL_audio.h:1259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L1259)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3106aed11eff7c6f).

- [`audio\SetAudioStreamGetCallback`](../../docs/core_catalog/bindings/audio.lm2#L51771)

  Set a callback that runs when data is requested from an audio stream.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information. This only fails if `stream` is NULL.

  **Форма вызова:**

  ```lm2
  audio\sdl\SetAudioStreamGetCallback(stream := input_stream; callback := input_callback; userdata := input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_audio.h:1892](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L1892) · [SDL_audio.h:1936](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L1936)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2aacd38e8765af62).

- [`audio\SetAudioStreamInputChannelMap`](../../docs/core_catalog/bindings/audio.lm2#L51813)

  Set the current input channel map of an audio stream.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  audio\sdl\SetAudioStreamInputChannelMap(stream := input_stream; chmap := input_chmap; count := input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_audio.h:1309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L1309) · [SDL_audio.h:1367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L1367)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c4e263c1ff0f975d).

- [`audio\SetAudioStreamOutputChannelMap`](../../docs/core_catalog/bindings/audio.lm2#L51822)

  Set the current output channel map of an audio stream.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  audio\sdl\SetAudioStreamOutputChannelMap(stream := input_stream; chmap := input_chmap; count := input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_audio.h:1369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L1369) · [SDL_audio.h:1425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L1425)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_59f41c6aaa72e909).

- [`audio\SetAudioStreamPutCallback`](../../docs/core_catalog/bindings/audio.lm2#L51781)

  Set a callback that runs when data is added to an audio stream.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information. This only fails if `stream` is NULL.

  **Форма вызова:**

  ```lm2
  audio\sdl\SetAudioStreamPutCallback(stream := input_stream; callback := input_callback; userdata := input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_audio.h:1938](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L1938) · [SDL_audio.h:1985](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L1985)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4d7d37dc7545ff50).

- [`audio\UnbindAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L52155)

  Unbind a single audio stream from its audio device.

  **Форма вызова:**

  ```lm2
  audio\sdl\UnbindAudioStream(stream := input_stream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_audio.h:1020](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L1020) · [SDL_audio.h:1034](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L1034)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_00bc02382f02ca02).

- [`audio\UnbindAudioStreams`](../../docs/core_catalog/bindings/audio.lm2#L51708)

  Unbind a list of audio streams from their audio devices.

  **Форма вызова:**

  ```lm2
  audio\sdl\UnbindAudioStreams(streams := input_streams; num_streams := input_num_streams)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_audio.c:2145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/audio/SDL_audio.c#L2145) · [SDL_audio.h:999](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L999)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5fc10651f364f9d8).

- [`audio\UnlockAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L52103)

  Unlock an audio stream for serialized access.

  **Результат:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Форма вызова:**

  ```lm2
  audio\sdl\UnlockAudioStream(stream := input_stream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_audio.h:1830](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L1830) · [SDL_audio.h:1846](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L1846)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7498fb40e7480943).

- [`audio\ma_device_config_init`](../../docs/core_catalog/bindings/audio.lm2#L38215)

  Initializes a device config with default settings.

  **Фрагмент исходного примера:**

  ```c
  if (ma_encoder_init_file(argv[1], &encoderConfig, &encoder) != MA_SUCCESS) {
      printf("Failed to initialize output file.\n");
      return -1;
  }

  deviceConfig = ma_device_config_init(ma_device_type_capture);
  deviceConfig.capture.format   = encoder.config.format;
  deviceConfig.capture.channels = encoder.config.channels;
  deviceConfig.sampleRate       = encoder.config.sampleRate;
  deviceConfig.dataCallback     = data_callback;
  deviceConfig.pUserData        = &encoder;

  result = ma_device_init(NULL, &deviceConfig, &device);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Unlicense OR MIT-0. Execution: NOT_RUN. Source prerequisites: Устройство ввода; программа пишет WAV по указанному имени.; Интерактивный запуск; аудиоустройства при отборе не открывались.

  Источник: [miniaudio.h:8555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L8555) · [miniaudio.h:8619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L8619)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_43db07900b25f719).

- [`audio\ma_device_get_context`](../../docs/core_catalog/bindings/audio.lm2#L47478)

  Retrieves a pointer to the context that owns the given device.

  **Форма вызова:**

  ```lm2
  audio\miniaudio\ma_device_get_context(pDevice := input_pDevice)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniaudio.h:9047](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9047) · [miniaudio.h:9050](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9050)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_98c66b934f7b05f4).

- [`audio\ma_device_get_info`](../../docs/core_catalog/bindings/audio.lm2#L42793)

  Retrieves information about the device.

  **Форма вызова:**

  ```lm2
  audio\miniaudio\ma_device_get_info(pDevice := input_pDevice; type := input_type; pDeviceInfo := input_pDeviceInfo)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniaudio.h:9058](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9058) · [miniaudio.h:9091](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9091)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6fb6d921517d5e48).

- [`audio\ma_device_get_log`](../../docs/core_catalog/bindings/audio.lm2#L47488)

  Helper function for retrieving the log object associated with the context that owns this device.

  **Форма вызова:**

  ```lm2
  audio\miniaudio\ma_device_get_log(pDevice := input_pDevice)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniaudio.h:9052](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9052) · [miniaudio.h:9055](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9055)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_bee53da4dfd33992).

- [`audio\ma_device_get_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L42915)

  Retrieves the master volume factor for the device.

  **Форма вызова:**

  ```lm2
  audio\miniaudio\ma_device_get_master_volume(pDevice := input_pDevice; pVolume := input_pVolume)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniaudio.h:9422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9422) · [miniaudio.h:9463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9463)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a5676c87f48cec7b).

- [`audio\ma_device_get_master_volume_db`](../../docs/core_catalog/bindings/audio.lm2#L42903)

  Retrieves the master gain in decibels.

  **Форма вызова:**

  ```lm2
  audio\miniaudio\ma_device_get_master_volume_db(pDevice := input_pDevice; pGainDB := input_pGainDB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniaudio.h:9512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9512) · [miniaudio.h:9553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9553)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9ee1f6f91f4b35d0).

- [`audio\ma_device_get_name`](../../docs/core_catalog/bindings/audio.lm2#L42812)

  Retrieves the name of the device.

  **Форма вызова:**

  ```lm2
  audio\miniaudio\ma_device_get_name(pDevice := input_pDevice; type := input_type; pName := input_pName; nameCap := input_nameCap; pLengthNotIncludingNullTerminator := input_pLengthNotIncludingNullTerminator)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniaudio.h:9094](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9094) · [miniaudio.h:9144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9144)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_af89ab1c2928c463).

- [`audio\ma_device_get_state`](../../docs/core_catalog/bindings/audio.lm2#L37316)

  Retrieves the state of the device.

  **Форма вызова:**

  ```lm2
  audio\miniaudio\ma_device_get_state(pDevice := input_pDevice)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniaudio.h:9270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9270) · [miniaudio.h:9322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9322)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_712895690acd6a43).

- [`audio\ma_device_handle_backend_data_callback`](../../docs/core_catalog/bindings/audio.lm2#L42890)

  Called from the data callback of asynchronous backends to allow miniaudio to process the data and fire the miniaudio data callback.

  **Форма вызова:**

  ```lm2
  audio\miniaudio\ma_device_handle_backend_data_callback(pDevice := input_pDevice; pOutput := input_pOutput; pInput := input_pInput; frameCount := input_frameCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniaudio.h:9556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9556) · [miniaudio.h:9601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9601)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0fa2b516b81f75ac).

- [`audio\ma_device_id_equal`](../../docs/core_catalog/bindings/audio.lm2#L37328)

  **Форма вызова:**

  ```lm2
  audio\miniaudio\ma_device_id_equal(pA := input_pA; pB := input_pB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniaudio.h:7072](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L7072)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_78286d8443fa0aef).

- [`audio\ma_device_init`](../../docs/core_catalog/bindings/audio.lm2#L42258)

  Initializes a device.

  **Фрагмент исходного примера:**

  ```c
  deviceConfig.capture.channels = encoder.config.channels;
  deviceConfig.sampleRate       = encoder.config.sampleRate;
  deviceConfig.dataCallback     = data_callback;
  deviceConfig.pUserData        = &encoder;

  result = ma_device_init(NULL, &deviceConfig, &device);
  if (result != MA_SUCCESS) {
      printf("Failed to initialize capture device.\n");
      return -2;
  }

  result = ma_device_start(&device);
  if (result != MA_SUCCESS) {
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Unlicense OR MIT-0. Execution: NOT_RUN. Source prerequisites: Устройство ввода; программа пишет WAV по указанному имени.; Интерактивный запуск; аудиоустройства при отборе не открывались.

  Источник: [miniaudio.h:8622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L8622) · [miniaudio.h:8952](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L8952)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7acfdb504083d35f).

- [`audio\ma_device_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L38585)

  Initializes a device without a context, with extra parameters for controlling the configuration of the internal self-managed context.

  **Форма вызова:**

  ```lm2
  audio\miniaudio\ma_device_init_ex(backends := input_backends; backendCount := input_backendCount; pContextConfig := input_pContextConfig; pConfig := input_pConfig; pDevice := input_pDevice)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniaudio.h:8954](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L8954) · [miniaudio.h:9010](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9010)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8024296783d1dd7c).

- [`audio\ma_device_is_started`](../../docs/core_catalog/bindings/audio.lm2#L37306)

  Determines whether or not the device is started.

  **Форма вызова:**

  ```lm2
  audio\miniaudio\ma_device_is_started(pDevice := input_pDevice)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniaudio.h:9236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9236) · [miniaudio.h:9267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9267)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5119a54921c5d183).

- [`audio\ma_device_job_thread_config_init`](../../docs/core_catalog/bindings/audio.lm2#L47204)

  **Форма вызова:**

  ```lm2
  audio\miniaudio\ma_device_job_thread_config_init()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [miniaudio.h:6759](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6759)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5a4cf8306652e4a9).

- [`audio\ma_device_job_thread_init`](../../docs/core_catalog/bindings/audio.lm2#L39078)

  **Форма вызова:**

  ```lm2
  audio\miniaudio\ma_device_job_thread_init(pConfig := input_pConfig; pAllocationCallbacks := input_pAllocationCallbacks; pJobThread := input_pJobThread)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniaudio.h:6768](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6768)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9ed9d1ba39ada0da).

- [`audio\ma_device_job_thread_next`](../../docs/core_catalog/bindings/audio.lm2#L42872)

  **Форма вызова:**

  ```lm2
  audio\miniaudio\ma_device_job_thread_next(pJobThread := input_pJobThread; pJob := input_pJob)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniaudio.h:6771](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6771)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_cf65e5db2de6e764).

- [`audio\ma_device_job_thread_post`](../../docs/core_catalog/bindings/audio.lm2#L42860)

  **Форма вызова:**

  ```lm2
  audio\miniaudio\ma_device_job_thread_post(pJobThread := input_pJobThread; pJob := input_pJob)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniaudio.h:6770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6770)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_eb7a46ee00bc59db).

- [`audio\ma_device_job_thread_uninit`](../../docs/core_catalog/bindings/audio.lm2#L42848)

  **Форма вызова:**

  ```lm2
  audio\miniaudio\ma_device_job_thread_uninit(pJobThread := input_pJobThread; pAllocationCallbacks := input_pAllocationCallbacks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniaudio.h:6769](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L6769)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a891a2ef1f4d1914).

- [`audio\ma_device_post_init`](../../docs/core_catalog/bindings/audio.lm2#L42778)

  Performs post backend initialization routines for setting up internal data conversion.

  **Форма вызова:**

  ```lm2
  audio\miniaudio\ma_device_post_init(pDevice := input_pDevice; deviceType := input_deviceType; pPlaybackDescriptor := input_pPlaybackDescriptor; pCaptureDescriptor := input_pCaptureDescriptor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniaudio.h:9325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9325) · [miniaudio.h:9371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9371)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4a8e9ecbd1ac208f).

- [`audio\ma_device_set_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L42837)

  Sets the master volume factor for the device.

  **Форма вызова:**

  ```lm2
  audio\miniaudio\ma_device_set_master_volume(pDevice := input_pDevice; volume := input_volume)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniaudio.h:9374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9374) · [miniaudio.h:9420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9420)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_621bf8bc0218852a).

- [`audio\ma_device_set_master_volume_db`](../../docs/core_catalog/bindings/audio.lm2#L42825)

  Sets the master volume for the device as gain in decibels.

  **Форма вызова:**

  ```lm2
  audio\miniaudio\ma_device_set_master_volume_db(pDevice := input_pDevice; gainDB := input_gainDB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniaudio.h:9465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9465) · [miniaudio.h:9510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9510)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7ff739c5279d65a5).

- [`audio\ma_device_start`](../../docs/core_catalog/bindings/audio.lm2#L47462)

  Starts the device. For playback devices this begins playback. For capture devices it begins recording.

  **Фрагмент исходного примера:**

  ```c
  if (result != MA_SUCCESS) {
      printf("Failed to initialize capture device.\n");
      return -2;
  }

  result = ma_device_start(&device);
  if (result != MA_SUCCESS) {
      ma_device_uninit(&device);
      printf("Failed to start device.\n");
      return -3;
  }

  printf("Press Enter to stop recording...\n");
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Unlicense OR MIT-0. Execution: NOT_RUN. Source prerequisites: Устройство ввода; программа пишет WAV по указанному имени.; Интерактивный запуск; аудиоустройства при отборе не открывались.

  Источник: [miniaudio.h:9147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9147) · [miniaudio.h:9188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9188)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8d18e05cf0140d11).

- [`audio\ma_device_stop`](../../docs/core_catalog/bindings/audio.lm2#L47468)

  Stops the device. For playback devices this stops playback. For capture devices it stops recording.

  **Форма вызова:**

  ```lm2
  audio\miniaudio\ma_device_stop(pDevice := input_pDevice)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniaudio.h:9190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9190) · [miniaudio.h:9234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9234)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_30cffd2098af55ee).

- [`audio\ma_device_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47497)

  Uninitializes a device.

  **Фрагмент исходного примера:**

  ```c
      return -2;
  }

  result = ma_device_start(&device);
  if (result != MA_SUCCESS) {
      ma_device_uninit(&device);
      printf("Failed to start device.\n");
      return -3;
  }

  printf("Press Enter to stop recording...\n");
  getchar();

  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Unlicense OR MIT-0. Execution: NOT_RUN. Source prerequisites: Устройство ввода; программа пишет WAV по указанному имени.; Интерактивный запуск; аудиоустройства при отборе не открывались.

  Источник: [miniaudio.h:9012](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9012) · [miniaudio.h:9044](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9044)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_907875b9302d820b).

<a id="family-audio-context"></a>
### Контекст и выбор устройства

| Аргументы | Назначение и использование |
| --- | --- |
| `pContext`, `pConfig`, `backends`, `backendCount` | Контекст miniaudio и его настройки; `backends` перечисляет `backendCount` допустимых backend в порядке выбора. |
| `devid`, `pDeviceID`, `deviceType`, `index` | Идентификатор, тип либо индекс запрашиваемого устройства. |
| `pDeviceInfo`, `ppPlaybackDeviceInfos`, `pPlaybackDeviceCount`, `ppCaptureDeviceInfos`, `pCaptureDeviceCount` | Результаты перечисления: сведения об устройствах воспроизведения/записи и размеры соответствующих массивов. |
| `callback`, `pUserData` | Callback перечисления устройств и пользовательские данные. |

- [`audio\GetAudioDriver`](../../docs/core_catalog/bindings/audio.lm2#L51568)

  Use this function to get the name of a built in audio driver.

  **Результат:** the name of the audio driver at the requested index, or NULL if an
  invalid index was specified.

  **Форма вызова:**

  ```lm2
  audio\sdl\GetAudioDriver(index := input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_audio.h:482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L482) · [SDL_audio.h:504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L504)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_44472fe312568b45).

- [`audio\GetAudioPlaybackDevices`](../../docs/core_catalog/bindings/audio.lm2#L52168)

  Get a list of currently-connected audio playback devices.

  **Результат:** a 0 terminated array of device instance IDs or NULL on error; call
  SDL_GetError() for more information. This should be freed with
  SDL_free() when it is no longer needed.

  **Форма вызова:**

  ```lm2
  audio\sdl\GetAudioPlaybackDevices(count := input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_audio.h:522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L522) · [SDL_audio.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L549)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b47024f170b18490).

- [`audio\GetAudioRecordingDevices`](../../docs/core_catalog/bindings/audio.lm2#L52176)

  Get a list of currently-connected audio recording devices.

  **Результат:** a 0 terminated array of device instance IDs, or NULL on failure;
  call SDL_GetError() for more information. This should be freed
  with SDL_free() when it is no longer needed.

  **Форма вызова:**

  ```lm2
  audio\sdl\GetAudioRecordingDevices(count := input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_audio.h:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L551) · [SDL_audio.h:578](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L578)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_88a2deb17b97a569).

- [`audio\GetCurrentAudioDriver`](../../docs/core_catalog/bindings/audio.lm2#L52016)

  Get the name of the current audio driver.

  **Результат:** the name of the current audio driver or NULL if no driver has been
  initialized.

  **Форма вызова:**

  ```lm2
  audio\sdl\GetCurrentAudioDriver()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_audio.h:506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L506) · [SDL_audio.h:520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L520)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cf0f072da36961f2).

- [`audio\GetNumAudioDrivers`](../../docs/core_catalog/bindings/audio.lm2#L52026)

  Use this function to get the number of built-in audio drivers.

  **Результат:** the number of built-in audio drivers.

  **Форма вызова:**

  ```lm2
  audio\sdl\GetNumAudioDrivers()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [SDL_audio.h:459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L459) · [SDL_audio.h:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L480)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d863c631c07a84cc).

- [`audio\IsAudioDevicePhysical`](../../docs/core_catalog/bindings/audio.lm2#L51466)

  Determine if an audio device is physical (instead of logical).

  **Результат:** true if devid is a physical device, false if it is logical.

  **Форма вызова:**

  ```lm2
  audio\sdl\IsAudioDevicePhysical(devid := input_devid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_audio.h:739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L739) · [SDL_audio.h:762](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L762)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_92a29ba255697a87).

- [`audio\IsAudioDevicePlayback`](../../docs/core_catalog/bindings/audio.lm2#L51473)

  Determine if an audio device is a playback device (instead of recording).

  **Результат:** true if devid is a playback device, false if it is recording.

  **Форма вызова:**

  ```lm2
  audio\sdl\IsAudioDevicePlayback(devid := input_devid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [SDL_audio.h:764](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L764) · [SDL_audio.h:776](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_audio.h#L776)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_39aaab637839f5a6).

- [`audio\ma_context_config_init`](../../docs/core_catalog/bindings/audio.lm2#L47172)

  Initializes a `ma_context_config` object.

  **Форма вызова:**

  ```lm2
  audio\miniaudio\ma_context_config_init()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [miniaudio.h:8087](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L8087) · [miniaudio.h:8108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L8108)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9bb5b483df4261d7).

- [`audio\ma_context_enumerate_devices`](../../docs/core_catalog/bindings/audio.lm2#L42290)

  Enumerates over every device (both playback and capture).

  **Форма вызова:**

  ```lm2
  audio\miniaudio\ma_context_enumerate_devices(pContext := input_pContext; callback := input_callback; pUserData := input_pUserData)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniaudio.h:8373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L8373) · [miniaudio.h:8438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L8438)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c6060b310ac492b5).

- [`audio\ma_context_get_device_info`](../../docs/core_catalog/bindings/audio.lm2#L42275)

  Retrieves information about a device of the given type, with the specified ID and share mode.

  **Форма вызова:**

  ```lm2
  audio\miniaudio\ma_context_get_device_info(pContext := input_pContext; deviceType := input_deviceType; pDeviceID := input_pDeviceID; pDeviceInfo := input_pDeviceInfo)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniaudio.h:8495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L8495) · [miniaudio.h:8535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L8535)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_38e917f76ff09e50).

- [`audio\ma_context_get_devices`](../../docs/core_catalog/bindings/audio.lm2#L42309)

  Retrieves basic information about every active playback and/or capture device.

  **Фрагмент исходного примера:**

  ```c
  if (ma_context_init(NULL, 0, NULL, &context) != MA_SUCCESS) {
      printf("Failed to initialize context.\n");
      return -2;
  }

  result = ma_context_get_devices(&context, &pPlaybackDeviceInfos, &playbackDeviceCount, &pCaptureDeviceInfos, &captureDeviceCount);
  if (result != MA_SUCCESS) {
      printf("Failed to retrieve device information.\n");
      return -3;
  }

  printf("Playback Devices\n");
  for (iDevice = 0; iDevice < playbackDeviceCount; ++iDevice) {
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Unlicense OR MIT-0. Execution: NOT_RUN. Source prerequisites: Доступные системные аудиобэкенды.; Интерактивный запуск; аудиоустройства при отборе не открывались.

  Источник: [miniaudio.h:8440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L8440) · [miniaudio.h:8493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L8493)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ec1384de8c3142ef).

- [`audio\ma_context_get_log`](../../docs/core_catalog/bindings/audio.lm2#L47380)

  Retrieves a pointer to the log object associated with this context.

  **Форма вызова:**

  ```lm2
  audio\miniaudio\ma_context_get_log(pContext := input_pContext)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniaudio.h:8354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L8354) · [miniaudio.h:8371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L8371)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_60d80bb2a68020ec).

- [`audio\ma_context_init`](../../docs/core_catalog/bindings/audio.lm2#L38602)

  Initializes a context.

  **Фрагмент исходного примера:**

  ```c
  ma_uint32 playbackDeviceCount;
  ma_device_info* pCaptureDeviceInfos;
  ma_uint32 captureDeviceCount;
  ma_uint32 iDevice;

  if (ma_context_init(NULL, 0, NULL, &context) != MA_SUCCESS) {
      printf("Failed to initialize context.\n");
      return -2;
  }

  result = ma_context_get_devices(&context, &pPlaybackDeviceInfos, &playbackDeviceCount, &pCaptureDeviceInfos, &captureDeviceCount);
  if (result != MA_SUCCESS) {
      printf("Failed to retrieve device information.\n");
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Unlicense OR MIT-0. Execution: NOT_RUN. Source prerequisites: Доступные системные аудиобэкенды.; Интерактивный запуск; аудиоустройства при отборе не открывались.

  Источник: [miniaudio.h:8110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L8110) · [miniaudio.h:8320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L8320)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5da0b77154ebe0fa).

- [`audio\ma_context_is_loopback_supported`](../../docs/core_catalog/bindings/audio.lm2#L47360)

  Determines if the given context supports loopback mode.

  **Форма вызова:**

  ```lm2
  audio\miniaudio\ma_context_is_loopback_supported(pContext := input_pContext)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniaudio.h:8537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L8537) · [miniaudio.h:8551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L8551)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_67b82b63ddb90591).

- [`audio\ma_context_sizeof`](../../docs/core_catalog/bindings/audio.lm2#L47271)

  Retrieves the size of the ma_context object.

  **Форма вызова:**

  ```lm2
  audio\miniaudio\ma_context_sizeof()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [miniaudio.h:8347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L8347) · [miniaudio.h:8352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L8352)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_796535609c793127).

- [`audio\ma_context_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47370)

  Uninitializes a context.

  **Фрагмент исходного примера:**

  ```c
      for (iDevice = 0; iDevice < captureDeviceCount; ++iDevice) {
          printf("    %u: %s\n", iDevice, pCaptureDeviceInfos[iDevice].name);
      }


      ma_context_uninit(&context);

      (void)argc;
      (void)argv;
      return 0;
  }
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Unlicense OR MIT-0. Execution: NOT_RUN. Source prerequisites: Доступные системные аудиобэкенды.; Интерактивный запуск; аудиоустройства при отборе не открывались.

  Источник: [miniaudio.h:8322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L8322) · [miniaudio.h:8345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L8345)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_91de30e826d10485).

- [`audio\ma_get_backend_from_name`](../../docs/core_catalog/bindings/audio.lm2#L38423)

  Retrieves the backend enum from the given name.

  **Форма вызова:**

  ```lm2
  audio\miniaudio\ma_get_backend_from_name(pBackendName := input_pBackendName; pBackend := input_pBackend)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniaudio.h:9663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9663) · [miniaudio.h:9666](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9666)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6b31b932c6b69d3c).

- [`audio\ma_get_backend_name`](../../docs/core_catalog/bindings/audio.lm2#L38177)

  Retrieves a friendly name for a backend.

  **Форма вызова:**

  ```lm2
  audio\miniaudio\ma_get_backend_name(backend := input_backend)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniaudio.h:9658](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9658) · [miniaudio.h:9661](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9661)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d841b05b7c3681f3).

- [`audio\ma_get_enabled_backends`](../../docs/core_catalog/bindings/audio.lm2#L42071)

  Retrieves compile-time enabled backends.

  **Форма вызова:**

  ```lm2
  audio\miniaudio\ma_get_enabled_backends(pBackends := input_pBackends; backendCap := input_backendCap; pBackendCount := input_pBackendCount)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniaudio.h:9673](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9673) · [miniaudio.h:9744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9744)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d629b941e73aee8e).

- [`audio\ma_is_backend_enabled`](../../docs/core_catalog/bindings/audio.lm2#L38187)

  Determines whether or not the given backend is available by the compilation environment.

  **Форма вызова:**

  ```lm2
  audio\miniaudio\ma_is_backend_enabled(backend := input_backend)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniaudio.h:9668](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9668) · [miniaudio.h:9671](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9671)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_50f6e010e9cfab2d).

- [`audio\ma_is_loopback_supported`](../../docs/core_catalog/bindings/audio.lm2#L38193)

  Determines whether or not loopback mode is support by a backend.

  **Форма вызова:**

  ```lm2
  audio\miniaudio\ma_is_loopback_supported(backend := input_backend)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniaudio.h:9746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9746) · [miniaudio.h:9749](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9749)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_82dffdfe227b15af).

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
