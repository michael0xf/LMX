# Чтение и декодирование

Чтение и декодирование — библиотеки cute_sound, dr_flac, dr_mp3, dr_wav, miniaudio, minimp3 и SDL 3.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `audio`.

Декодер получает сжатые байты из памяти, файла или методов чтения и записывает PCM в выходной буфер. Число возвращённых кадров показывает фактически полученный объём; следующее чтение продолжает работу с состоянием того же декодера.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| cute_sound | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L883) | Загрузка звуковых источников, воспроизведение и микширование через объекты движка. |
| dr_flac | [Справка](../../docs/core_catalog/bindings/media_dr_flac.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L1469) | Декодирование FLAC из явных потоков или памяти. |
| dr_mp3 | [Справка](../../docs/core_catalog/bindings/media_dr_mp3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L2232) | Декодирование MPEG-аудиокадров с явным состоянием декодера и PCM-буфером вызывающего. |
| dr_wav | [Справка](../../docs/core_catalog/bindings/media_dr_wav.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L2904) | Чтение и запись WAV и преобразование упакованных отсчётов независимо от порядка байтов платформы. |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L39572) | Создание аудиоустройств и обработка PCM с явным владением. |
| minimp3 | [Справка](../../docs/core_catalog/bindings/media_minimp3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/media_minimp3.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L55371) | Обнаружение и декодирование MPEG-аудио из явных буферов памяти или потоков. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L57300) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-decoding"></a>
## Чтение и декодирование


<a id="family-audio-decoder"></a>
### Общий интерфейс декодирования

| Аргументы | Назначение и использование |
| --- | --- |
| `pDecoder`, `pConfig` | Состояние декодера и выбранные настройки выходного PCM. |
| `pFilePath`, `pVFS`, `pData`, `dataSize` | Файл либо закодированные байты в памяти; `dataSize` — размер в байтах. |
| `preferredFormat`, `outputFormat`, `outputChannels`, `outputSampleRate` | Желаемый формат, число каналов и частота выхода в Hz. |
| `ppPCMFramesOut`, `pFrameCountOut` | Выделенный буфер всего декодированного PCM и число PCM-кадров в нём. |
| `pAvailableFrames`, `pCursor`, `pFormat`, `pChannels`, `pSampleRate`, `pChannelMap`, `channelMapCap` | Места для текущих свойств декодера; позиция и остаток — в PCM-кадрах, `channelMapCap` — вместимость карты каналов. |

- [`audio.ma_decoding_backend_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40111)

  **Форма вызова [`ma_decoding_backend_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40111):**

  ```lm2
  audio.miniaudio\ma_decoding_backend_config_init(input_preferredFormat input_seekPointCount)
  ```

  **Реализация в заголовке:** [miniaudio.h:63087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-63087) · [LMX adapter: audio.lm2:40103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40103)

  Источник: [miniaudio.h:9967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9967) · [LMX adapter: audio.lm2:40103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40103) · [miniaudio.h:63087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-63087) · [LMX adapter: audio.lm2:40103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40103)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_96dc4eaa8fa25a04).

  <a id="reading-method-capi_96dc4eaa8fa25a04"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_decode_file`](../../docs/core_catalog/bindings/audio.lm2#L39849)

  **Форма вызова [`ma_decode_file`](../../docs/core_catalog/bindings/audio.lm2#L39849):**

  ```lm2
  audio.miniaudio\ma_decode_file(input_pFilePath input_pConfig input_pFrameCountOut input_ppPCMFramesOut)
  ```

  **Реализация в заголовке:** [miniaudio.h:68015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68015) · [LMX adapter: audio.lm2:39836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-39836)

  Источник: [miniaudio.h:10120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10120) · [LMX adapter: audio.lm2:39836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-39836) · [miniaudio.h:10011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10011) · [LMX adapter: audio.lm2:39836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-39836)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_91b60f0ddd265fcb).

  <a id="reading-method-capi_91b60f0ddd265fcb"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_decode_from_vfs`](../../docs/core_catalog/bindings/audio.lm2#L49286)

  Помощник для открытия и декодирования файла в выделенный в heap блок memory. Освободите возвращенный pointer с помощью ma_free(). При вводе pConfig должно быть установлено то, что вы хотите. На выходе будет установлено то, что вы получили.

  **Форма вызова [`ma_decode_from_vfs`](../../docs/core_catalog/bindings/audio.lm2#L49286):**

  ```lm2
  audio.miniaudio\ma_decode_from_vfs(input_pVFS input_pFilePath input_pConfig input_pFrameCountOut input_ppPCMFramesOut)
  ```

  **Реализация в заголовке:** [miniaudio.h:67990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-67990) · [LMX adapter: audio.lm2:49268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49268)

  Источник: [miniaudio.h:10115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10115) · [LMX adapter: audio.lm2:49268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49268) · [miniaudio.h:10119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10119) · [LMX adapter: audio.lm2:49268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49268)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a348ed08f04d9605).

  <a id="reading-method-capi_a348ed08f04d9605"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_decode_memory`](../../docs/core_catalog/bindings/audio.lm2#L39958)

  **Форма вызова [`ma_decode_memory`](../../docs/core_catalog/bindings/audio.lm2#L39958):**

  ```lm2
  audio.miniaudio\ma_decode_memory(input_pData input_dataSize input_pConfig input_pFrameCountOut input_ppPCMFramesOut)
  ```

  **Реализация в заголовке:** [miniaudio.h:68020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68020) · [LMX adapter: audio.lm2:39943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-39943)

  Источник: [miniaudio.h:10121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10121) · [LMX adapter: audio.lm2:39943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-39943) · [miniaudio.h:68020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68020) · [LMX adapter: audio.lm2:39943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-39943)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f5901d21eedef23b).

  <a id="reading-method-capi_f5901d21eedef23b"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_decoder_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40198)

  **Фрагмент исходного примера:**

  ```c
  g_decoderCount   = argc-1;
  g_pDecoders      = (ma_decoder*)malloc(sizeof(*g_pDecoders)      * g_decoderCount);
  g_pDecodersAtEnd = (ma_bool32*) malloc(sizeof(*g_pDecodersAtEnd) * g_decoderCount);

  /* In this example, all decoders need to have the same output format. */
  decoderConfig = ma_decoder_config_init(SAMPLE_FORMAT, CHANNEL_COUNT, SAMPLE_RATE);
  for (iDecoder = 0; iDecoder < g_decoderCount; ++iDecoder) {
      result = ma_decoder_init_file(argv[1+iDecoder], &decoderConfig, &g_pDecoders[iDecoder]);
      if (result != MA_SUCCESS) {
          ma_uint32 iDecoder2;
          for (iDecoder2 = 0; iDecoder2 < iDecoder; ++iDecoder2) {
              ma_decoder_uninit(&g_pDecoders[iDecoder2]);
          }
  ```

  Укажите звуковые файлы и выберите устройство воспроизведения. Лицензия примера — Unlicense OR MIT-0.

  **Форма вызова [`ma_decoder_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40198):**

  ```lm2
  audio.miniaudio\ma_decoder_config_init(input_outputFormat input_outputChannels input_outputSampleRate)
  ```

  **Реализация в заголовке:** [miniaudio.h:63099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-63099) · [LMX adapter: audio.lm2:40190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40190)

  Источник: [miniaudio.h:10049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10049) · [LMX adapter: audio.lm2:40190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40190) · [simple_mixing.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fsimple_mixing.c&lang=ru#line-129)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_20b67e7955ddb3b7).

  <a id="reading-method-capi_20b67e7955ddb3b7"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_decoder_config_init_default`](../../docs/core_catalog/bindings/audio.lm2#L49664)

  **Форма вызова [`ma_decoder_config_init_default`](../../docs/core_catalog/bindings/audio.lm2#L49664):**

  ```lm2
  audio.miniaudio\ma_decoder_config_init_default()
  ```

  **Реализация в заголовке:** [miniaudio.h:63114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-63114) · [LMX adapter: audio.lm2:49659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49659)

  Источник: [miniaudio.h:10050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10050) · [LMX adapter: audio.lm2:49659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49659)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_46eb0b0aa08e46d6).

  <a id="reading-method-capi_46eb0b0aa08e46d6"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_decoder_get_available_frames`](../../docs/core_catalog/bindings/audio.lm2#L44647)

  Получает количество frame, которые можно прочитать до достижения конца.

  **Форма вызова [`ma_decoder_get_available_frames`](../../docs/core_catalog/bindings/audio.lm2#L44647):**

  ```lm2
  audio.miniaudio\ma_decoder_get_available_frames(input_pDecoder input_pAvailableFrames)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это вызывает `ma_decoder_get_length_in_pcm_frames()`, поэтому вам необходимо знать правила для этой function, в частности, следить за тем, чтобы вы не вызывали ее в stream неопределенной длины, таких как интернет-радио.

  Если общую длину декодера невозможно получить, например, в случае с декодерами Vorbis, будет возвращен `MA_NOT_IMPLEMENTED`.

  </details>

  **Реализация в заголовке:** [miniaudio.h:67881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-67881) · [LMX adapter: audio.lm2:44638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44638)

  Источник: [miniaudio.h:10104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10104) · [LMX adapter: audio.lm2:44638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44638) · [miniaudio.h:10113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10113) · [LMX adapter: audio.lm2:44638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44638)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8f2313698877c114).

  <a id="reading-method-capi_8f2313698877c114"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_decoder_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44660)

  Получает текущую позицию курсора чтения в frame PCM.

  **Форма вызова [`ma_decoder_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44660):**

  ```lm2
  audio.miniaudio\ma_decoder_get_cursor_in_pcm_frames(input_pDecoder input_pCursor)
  ```

  **Реализация в заголовке:** [miniaudio.h:67825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-67825) · [LMX adapter: audio.lm2:44651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44651)

  Источник: [miniaudio.h:10083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10083) · [LMX adapter: audio.lm2:44651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44651) · [miniaudio.h:10086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10086) · [LMX adapter: audio.lm2:44651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44651)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f91692c53f2c7b62).

  <a id="reading-method-capi_f91692c53f2c7b62"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_decoder_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L44633)

  Получает format выходных данных декодера.

  **Форма вызова [`ma_decoder_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L44633):**

  ```lm2
  audio.miniaudio\ma_decoder_get_data_format(input_pDecoder input_pFormat input_pChannels input_pSampleRate input_pChannelMap input_channelMapCap)
  ```

  **Реализация в заголовке:** [miniaudio.h:67800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-67800) · [LMX adapter: audio.lm2:44617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44617)

  Источник: [miniaudio.h:10078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10078) · [LMX adapter: audio.lm2:44617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44617) · [miniaudio.h:10081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10081) · [LMX adapter: audio.lm2:44617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44617)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_05d1a92e63d6736c).

  <a id="reading-method-capi_05d1a92e63d6736c"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_decoder_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44673)

  Получает длину декодера в frame PCM.

  **Форма вызова [`ma_decoder_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44673):**

  ```lm2
  audio.miniaudio\ma_decoder_get_length_in_pcm_frames(input_pDecoder input_pLength)
  ```

  <a id="worked-capi_f6ef15ef3ff2a9e5"></a>
  **Пример на LMX · `ma_decoder_get_length_in_pcm_frames`**

  Декодер читает WAV с 16 000 кадрами в секунду. Запись длится три секунды. Передадим место для числа декодированных кадров.

  ```lm2
  DecodedLength:
      decoder :@audio.miniaudio\ma_decoder
      frames :@audio.miniaudio\ma_uint64
      return: audio.miniaudio\ma_result
      run:
          return: audio.miniaudio\ma_decoder_get_length_in_pcm_frames(decoder frames)
  ```

  При коде 0 длина равна 48 000 кадров. По ней можно оценить размер выходного массива.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Не вызывайте это для потоков неопределенной длины, таких как интернет-радио.

  Если длина неизвестна или произошла ошибка, будет возвращен 0.

  Это всегда будет возвращать 0 для декодеров Vorbis. Это связано с ограничением stb_vorbis в режиме push, который miniaudio использует внутри себя.

  Для MP3 это будет декодировать весь файл. Не вызывайте это в сценариях, критичных по времени.

  Эта function не является thread-safe без вашей собственной синхронизации.

  </details>

  **Реализация в заголовке:** [miniaudio.h:67842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-67842) · [LMX adapter: audio.lm2:44664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44664)

  Источник: [miniaudio.h:10088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10088) · [LMX adapter: audio.lm2:44664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44664) · [miniaudio.h:10102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10102) · [LMX adapter: audio.lm2:44664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44664)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f6ef15ef3ff2a9e5).

  <a id="reading-method-capi_f6ef15ef3ff2a9e5"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_decoder_init`](../../docs/core_catalog/bindings/audio.lm2#L40025)

  **Форма вызова [`ma_decoder_init`](../../docs/core_catalog/bindings/audio.lm2#L40025):**

  ```lm2
  audio.miniaudio\ma_decoder_init(input_onRead input_onSeek input_pUserData input_pConfig input_pDecoder)
  ```

  **Реализация в заголовке:** [miniaudio.h:66581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-66581) · [LMX adapter: audio.lm2:40009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40009)

  Источник: [miniaudio.h:10052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10052) · [LMX adapter: audio.lm2:40009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40009) · [miniaudio.h:66581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-66581) · [LMX adapter: audio.lm2:40009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40009)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_2ba8b20bfd0e7977).

  <a id="reading-method-capi_2ba8b20bfd0e7977"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_decoder_init_file`](../../docs/core_catalog/bindings/audio.lm2#L39802)

  **Фрагмент исходного примера:**

  ```c
  if (argc < 2) {
      printf("No input file.\n");
      return -1;
  }

  result = ma_decoder_init_file(argv[1], NULL, &decoder);
  if (result != MA_SUCCESS) {
      printf("Could not load file: %s\n", argv[1]);
      return -2;
  }

  deviceConfig = ma_device_config_init(ma_device_type_playback);
  deviceConfig.playback.format   = decoder.outputFormat;
  ```

  Подготовьте звуковой файл и устройство воспроизведения. Лицензия примера — Unlicense OR MIT-0.

  **Форма вызова [`ma_decoder_init_file`](../../docs/core_catalog/bindings/audio.lm2#L39802):**

  ```lm2
  audio.miniaudio\ma_decoder_init_file(input_pFilePath input_pConfig input_pDecoder)
  ```

  **Реализация в заголовке:** [miniaudio.h:67295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-67295) · [LMX adapter: audio.lm2:39790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-39790)

  Источник: [miniaudio.h:10056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10056) · [LMX adapter: audio.lm2:39790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-39790) · [simple_playback.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fsimple_playback.c&lang=ru#line-41)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_1cecd47770daf344).

  <a id="reading-method-capi_1cecd47770daf344"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_decoder_init_file_w`](../../docs/core_catalog/bindings/audio.lm2#L39975)

  **Форма вызова [`ma_decoder_init_file_w`](../../docs/core_catalog/bindings/audio.lm2#L39975):**

  ```lm2
  audio.miniaudio\ma_decoder_init_file_w(input_pFilePath input_pConfig input_pDecoder)
  ```

  **Реализация в заголовке:** [miniaudio.h:67437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-67437) · [LMX adapter: audio.lm2:39963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-39963)

  Источник: [miniaudio.h:10057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10057) · [LMX adapter: audio.lm2:39963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-39963) · [miniaudio.h:10011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10011) · [LMX adapter: audio.lm2:39963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-39963)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_ab434cf2dc14a3ff).

  <a id="reading-method-capi_ab434cf2dc14a3ff"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_decoder_init_memory`](../../docs/core_catalog/bindings/audio.lm2#L39938)

  **Форма вызова [`ma_decoder_init_memory`](../../docs/core_catalog/bindings/audio.lm2#L39938):**

  ```lm2
  audio.miniaudio\ma_decoder_init_memory(input_pData input_dataSize input_pConfig input_pDecoder)
  ```

  **Реализация в заголовке:** [miniaudio.h:66700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-66700) · [LMX adapter: audio.lm2:39924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-39924)

  Источник: [miniaudio.h:10053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10053) · [LMX adapter: audio.lm2:39924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-39924) · [miniaudio.h:66700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-66700) · [LMX adapter: audio.lm2:39924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-39924)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_0581f1c5e110282b).

  <a id="reading-method-capi_0581f1c5e110282b"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_decoder_init_vfs`](../../docs/core_catalog/bindings/audio.lm2#L49244)

  **Форма вызова [`ma_decoder_init_vfs`](../../docs/core_catalog/bindings/audio.lm2#L49244):**

  ```lm2
  audio.miniaudio\ma_decoder_init_vfs(input_pVFS input_pFilePath input_pConfig input_pDecoder)
  ```

  **Реализация в заголовке:** [miniaudio.h:67045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-67045) · [LMX adapter: audio.lm2:49229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49229)

  Источник: [miniaudio.h:10054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10054) · [LMX adapter: audio.lm2:49229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49229) · [miniaudio.h:10011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10011) · [LMX adapter: audio.lm2:49229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49229)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_899020f987b6a9a6).

  <a id="reading-method-capi_899020f987b6a9a6"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_decoder_init_vfs_w`](../../docs/core_catalog/bindings/audio.lm2#L49344)

  **Форма вызова [`ma_decoder_init_vfs_w`](../../docs/core_catalog/bindings/audio.lm2#L49344):**

  ```lm2
  audio.miniaudio\ma_decoder_init_vfs_w(input_pVFS input_pFilePath input_pConfig input_pDecoder)
  ```

  **Реализация в заголовке:** [miniaudio.h:67176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-67176) · [LMX adapter: audio.lm2:49329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49329)

  Источник: [miniaudio.h:10055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10055) · [LMX adapter: audio.lm2:49329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49329) · [miniaudio.h:10011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10011) · [LMX adapter: audio.lm2:49329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49329)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_002ba43ed9701840).

  <a id="reading-method-capi_002ba43ed9701840"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_decoder_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44612)

  Считывает frame PCM из данного декодера.

  **Фрагмент исходного примера:**

  ```c
      ma_decoder* pDecoder = (ma_decoder*)pDevice->pUserData;
      if (pDecoder == NULL) {
          return;
      }

      ma_decoder_read_pcm_frames(pDecoder, pOutput, frameCount, NULL);

      (void)pInput;
  }

  int main(int argc, char** argv)
  {
      ma_result result;
  ```

  Подготовьте звуковой файл и устройство воспроизведения. Лицензия примера — Unlicense OR MIT-0.

  **Форма вызова [`ma_decoder_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44612):**

  ```lm2
  audio.miniaudio\ma_decoder_read_pcm_frames(input_pDecoder input_pFramesOut input_frameCount input_pFramesRead)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это не является thread-safe без вашей собственной синхронизации.

  </details>

  **Реализация в заголовке:** [miniaudio.h:67590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-67590) · [LMX adapter: audio.lm2:44595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44595)

  Источник: [miniaudio.h:10064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10064) · [LMX adapter: audio.lm2:44595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44595) · [miniaudio.h:10069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10069) · [LMX adapter: audio.lm2:44595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44595)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_b17b92db3bb2d1d9).

  <a id="reading-method-capi_b17b92db3bb2d1d9"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_decoder_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L44590)

  Ищет frame PCM на основе его абсолютного index.

  **Форма вызова [`ma_decoder_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L44590):**

  ```lm2
  audio.miniaudio\ma_decoder_seek_to_pcm_frame(input_pDecoder input_frameIndex)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это не является thread-safe без вашей собственной синхронизации.

  </details>

  **Реализация в заголовке:** [miniaudio.h:67758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-67758) · [LMX adapter: audio.lm2:44581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44581)

  Источник: [miniaudio.h:10071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10071) · [LMX adapter: audio.lm2:44581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44581) · [miniaudio.h:10076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10076) · [LMX adapter: audio.lm2:44581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44581)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a10f3dcaf3f9b603).

  <a id="reading-method-capi_a10f3dcaf3f9b603"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_decoder_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51066)

  Деинициализирует декодер.

  **Фрагмент исходного примера:**

  ```c
  deviceConfig.dataCallback      = data_callback;
  deviceConfig.pUserData         = &decoder;

  if (ma_device_init(NULL, &deviceConfig, &device) != MA_SUCCESS) {
      printf("Failed to open playback device.\n");
      ma_decoder_uninit(&decoder);
      return -3;
  }

  if (ma_device_start(&device) != MA_SUCCESS) {
      printf("Failed to start playback device.\n");
      ma_device_uninit(&device);
      ma_decoder_uninit(&decoder);
  ```

  Подготовьте звуковой файл и устройство воспроизведения. Лицензия примера — Unlicense OR MIT-0.

  **Форма вызова [`ma_decoder_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51066):**

  ```lm2
  audio.miniaudio\ma_decoder_uninit(input_pDecoder)
  ```

  **Реализация в заголовке:** [miniaudio.h:67563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-67563) · [LMX adapter: audio.lm2:51059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51059)

  Источник: [miniaudio.h:10059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10059) · [LMX adapter: audio.lm2:51059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51059) · [miniaudio.h:10062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10062) · [LMX adapter: audio.lm2:51059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51059)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_b8ccdd0c02ce05d8).

  <a id="reading-method-capi_b8ccdd0c02ce05d8"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

<a id="family-audio-wav"></a>
### Данные WAV

| Аргументы | Назначение и использование |
| --- | --- |
| `pWav`, `framesToRead`, `pBufferOut` | Открытый WAV, запрошенное число PCM-кадров и выходной буфер, достаточный для всех каналов. |
| `filename`, `path`, `data`, `dataSize`, `src` | Файл, закодированный WAV в памяти или поток SDL; `dataSize` — размер в байтах. |
| `channelsOut`, `sampleRateOut`, `totalFrameCountOut` | Выходные свойства: число каналов, частота в Hz и общее число PCM-кадров. |
| `spec`, `audio_buf`, `audio_len` | SDL возвращает формат, выделенный PCM-буфер и его размер в байтах. |
| `onRead`, `onSeek`, `onTell`, `pUserData`, `pAllocationCallbacks` | Callback ввода и управления памятью; пользовательские данные передаются callback. |

- [`audio.LoadWAV`](../../docs/core_catalog/bindings/audio.lm2#L57677)

  Загружает WAV из пути к файлу.

  **Результат:** правда об успехе. `audio_buf` будет заполнен pointer на выделенный buffer, содержащий аудиоданные, а `audio_len` будет заполнен длиной этого аудиобуфера в byte.

  Эта function возвращает значение false, если файл .WAV не может быть открыт, использует неизвестный format данных или поврежден; вызовите SDL_GetError() для получения дополнительной информации.

  Когда приложение закончит работу с данными, возвращенными в `audio_buf`, оно должно вызвать SDL_free(), чтобы избавиться от них.

  **Форма вызова [`SDL_LoadWAV`](../../docs/core_catalog/bindings/audio.lm2#L57677):**

  ```lm2
  audio.sdl\LoadWAV(input_path input_spec input_audio_buf input_audio_len)
  ```

  <a id="worked-capi_0c91dc97821361fb"></a>
  **Пример на LMX · `SDL_LoadWAV`**

  Откроем файл звонка WAV. Передадим имя строкой C, место для описания формата, пустого указателя на звук и длины в байтах.

  ```lm2
  LoadChime:
      const: filename :@char
      format :@audio.sdl\SDL_AudioSpec
      data :@@audio.sdl\Uint8
      bytes :@audio.sdl\Uint32
      return: native_bool
      run:
          return: audio.sdl\LoadWAV(filename format data bytes)
  ```

  При успехе SDL заполняет все три поля. После воспроизведения освободите полученный буфер через SDL_free.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это удобная function, которая по сути аналогична:

  ```c
  SDL_LoadWAV_IO(SDL_IOFromFile(path, "rb"), true, spec, audio_buf, audio_len);
  ```

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_free
  са: SDL_LoadWAV_IO

  </details>

  **Реализация C:** [SDL_wave.c:2146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_wave.c&lang=ru#line-2146)

  Источник: [SDL_audio.h:2244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-2244) · [LMX adapter: audio.lm2:57659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57659) · [SDL_audio.h:2278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-2278) · [LMX adapter: audio.lm2:57659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57659)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0c91dc97821361fb).

  <a id="reading-method-capi_0c91dc97821361fb"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.LoadWAV_IO`](../../docs/core_catalog/bindings/audio.lm2#L57917)

  Загрузите аудиоданные файла WAVE в memory.

  **Результат:** правда об успехе. `audio_buf` будет заполнен pointer на выделенный buffer, содержащий аудиоданные, а `audio_len` будет заполнен длиной этого аудиобуфера в byte.

  Эта function возвращает значение false, если файл .WAV не может быть открыт, использует неизвестный format данных или поврежден; вызовите SDL_GetError() для получения дополнительной информации.

  Когда приложение закончит работу с данными, возвращенными в `audio_buf`, оно должно вызвать SDL_free(), чтобы избавиться от них.

  **Форма вызова [`SDL_LoadWAV_IO`](../../docs/core_catalog/bindings/audio.lm2#L57917):**

  ```lm2
  audio.sdl\LoadWAV_IO(input_src input_closeio input_spec input_audio_buf input_audio_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Для загрузки файла WAVE требуется, чтобы `src`, `spec`, `audio_buf`  и `audio_len` были действительными pointer. Вся часть данных файла затем загружается в memory и при необходимости декодируется.

  Поддерживаемые format: файлы RIFF WAVE  с bit format PCM (8, 16, 24,  и 32), IEEE с плавающей запятой (bit 32), Microsoft ADPCM и IMA ADPCM (4 bits), а также A-law и mu-law. (bit 8). Другие format в настоящее время не поддерживаются и вызывают ошибку.

  Если эта function завершается успешно, return value равно нулю, а pointer на аудиоданные, выделенные function, записывается в `audio_buf`, а его длина в byte — в `audio_len`. member SDL_AudioSpec `freq`,
  `channels`,  и `format` присваиваются значения аудиоданных в buffer.

  Необходимо использовать SDL_free(), чтобы освободить аудиоданные, возвращенные в `audio_buf`, когда они больше не используются.

  Из-за недостаточной спецификации format .WAV существует множество проблемных файлов, которые вызывают проблемы со строгими декодерами. Чтобы обеспечить совместимость с этими файлами, этот декодер снисходителен к усечению файла, фрагменту фактов и размеру фрагмента RIFF. Подсказки `SDL_HINT_WAVE_RIFF_CHUNK_SIZE`,
  `SDL_HINT_WAVE_TRUNCATION`,  и `SDL_HINT_WAVE_FACT_CHUNK` можно использовать для настройки поведения процесса загрузки.

  Любой файл, который является недействительным (из-за усечения, повреждения или неправильных значений в заголовках), слишком большим или неподдерживаемым, вызывает ошибку. Кроме того, любая критическая ошибка ввода-вывода из источника данных приведет к завершению процесса загрузки с ошибкой. function возвращает NULL в случае ошибки, и во всех случаях (за исключением `src`, являющегося NULL) будет установлено соответствующее сообщение об ошибке.

  Требуется, чтобы источник данных поддерживал поиск.

  Пример:

  ```c
  SDL_LoadWAV_IO(SDL_IOFromFile("sample.wav", "rb"), true, &spec, &buf, &len);
  ```

  Обратите внимание, что function SDL_LoadWAV делает то же самое, но менее запутанным способом:

  ```c
  SDL_LoadWAV("sample.wav", &spec, &buf, &len);
  ```

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_free
  са: SDL_LoadWAV

  </details>

  **Реализация C:** [SDL_wave.c:2088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_wave.c&lang=ru#line-2088)

  Источник: [SDL_audio.h:2164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-2164) · [LMX adapter: audio.lm2:57897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57897) · [SDL_audio.h:2242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-2242) · [LMX adapter: audio.lm2:57897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57897)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e1d97068500936de).

  <a id="reading-method-capi_e1d97068500936de"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.cs_load_wav`](../../docs/core_catalog/bindings/audio.lm2#L1048)

  Загрузите файл WAV с диска или memory.

  **Форма вызова [`cs_load_wav`](../../docs/core_catalog/bindings/audio.lm2#L1048):**

  ```lm2
  audio.cute_sound\cs_load_wav(input_path input_err)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Поддерживаемые format WAV:
  - PCM 8-bit без знака
  - PCM 16-bit подписан
  - PCM 24-bit подписан
  - PCM 32-bit подписан
  - IEEE float 32-bit
  - IEEE float 64-bit

  Поддерживаются только конфигурации моно- и стереоканалов.

  </details>

  **Реализация в заголовке:** [cute_sound.h:1573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1573) · [LMX adapter: audio.lm2:1033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1033)

  Источник: [cute_sound.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-226) · [LMX adapter: audio.lm2:1033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1033) · [cute_sound.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-239) · [LMX adapter: audio.lm2:1033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1033)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#method-capi_0e9a258fd43788d6).

  <a id="reading-method-capi_0e9a258fd43788d6"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.cs_load_wav_rw`](../../docs/core_catalog/bindings/audio.lm2#L1180)

  Предоставляет возможность использовать cs_load_wav с object SDL_RWops.

  **Форма вызова [`cs_load_wav_rw`](../../docs/core_catalog/bindings/audio.lm2#L1180):**

  ```lm2
  audio.cute_sound\cs_load_wav_rw(input_context input_err)
  ```

  **Реализация в заголовке:** [cute_sound.h:1783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1783) · [LMX adapter: audio.lm2:1172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1172)

  Источник: [cute_sound.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-255) · [LMX adapter: audio.lm2:1172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1172) · [cute_sound.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-256) · [LMX adapter: audio.lm2:1172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1172)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#method-capi_1bd191ee30ad090b).

  <a id="reading-method-capi_1bd191ee30ad090b"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.cs_read_mem_wav`](../../docs/core_catalog/bindings/audio.lm2#L1070)

  **Форма вызова [`cs_read_mem_wav`](../../docs/core_catalog/bindings/audio.lm2#L1070):**

  ```lm2
  audio.cute_sound\cs_read_mem_wav(input_memory input_size input_err)
  ```

  **Реализация в заголовке:** [cute_sound.h:1592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1592) · [LMX adapter: audio.lm2:1053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1053)

  Источник: [cute_sound.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-240) · [LMX adapter: audio.lm2:1053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1053)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#method-capi_f27bdb9f5215efae).

  <a id="reading-method-capi_f27bdb9f5215efae"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

  <a id="scenario-more_systems_cute_sound_wav"></a>
  **Загрузить WAV-источник без звукового устройства**

  Прочитаем из памяти WAV с четырьмя монофоническими отсчётами. Загрузка источника отдельно от воспроизведения позволяет подготовить звук заранее.

  ```lm3
  include: "../bindings/audio.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/bundles_extra_cute_sound.lm2"
  include: "fixtures/more_systems_media.lm3"

  MoreSystemsCuteSoundWav:
      return: int
      run:
          error :audio.cute_sound\cs_error_t
          source :@audio.cute_sound\cs_audio_source_t audio.cute_sound\cs_read_mem_wav(@(more_systems_media.SystemsFixtures\wav[0]) length(more_systems_media.SystemsFixtures\wav) @error)
          standard.assert(source != 0 && error = bundles_extra_cute_sound.CUTE_SOUND_ERROR_NONE())
          standard.assert(audio.cute_sound\cs_get_sample_rate(source) = 8000 && audio.cute_sound\cs_get_channel_count(source) = 1)
          standard.assert(audio.cute_sound\cs_get_sample_count(source) = 4)
          audio.cute_sound\cs_free_audio_source(source)
          standard.assert(audio.cute_sound\cs_read_mem_wav(@(more_systems_media.SystemsFixtures\wav[0]) 8 @error) = 0)
          standard.assert(error = bundles_extra_cute_sound.CUTE_SOUND_ERROR_THE_FILE_IS_NOT_A_WAV_FILE())
          standard.puts("cute_sound source: 8000 Hz, mono, 4 samples")
          return: 0
  ```

  Источник сообщает частоту 8000 Гц, один канал и четыре отсчёта. Обрезанный заголовок отвергается; успешный источник освобождается без запуска устройства.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_cute_sound_wav.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_cute_sound_wav.lm3&lang=ru&ref=main#line-1)

- [`audio.drwav_open_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L3130)

  **Форма вызова [`drwav_open_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L3130):**

  ```lm2
  audio.dr_wav\drwav_open_and_read_pcm_frames_f32(input_onRead input_onSeek input_onTell input_pUserData input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_wav.h:8332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8332) · [LMX adapter: audio.lm2:3109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3109)

  Источник: [dr_wav.h:1302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1302) · [LMX adapter: audio.lm2:3109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3109)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_f5fcd4760cf15ddf).

  <a id="reading-method-capi_f5fcd4760cf15ddf"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.drwav_open_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L3156)

  Открывает и читает весь WAV-файл за одну операцию.

  **Форма вызова [`drwav_open_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L3156):**

  ```lm2
  audio.dr_wav\drwav_open_and_read_pcm_frames_s16(input_onRead input_onSeek input_onTell input_pUserData input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  return value — это выделенный в heap buffer, содержащий аудиоданные. Используйте drwav_free(), чтобы освободить buffer.

  </details>

  **Реализация в заголовке:** [dr_wav.h:8311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8311) · [LMX adapter: audio.lm2:3134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3134)

  Источник: [dr_wav.h:1296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1296) · [LMX adapter: audio.lm2:3134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3134) · [dr_wav.h:1301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1301) · [LMX adapter: audio.lm2:3134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3134)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_77ff4621b798a080).

  <a id="reading-method-capi_77ff4621b798a080"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.drwav_open_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L3105)

  **Форма вызова [`drwav_open_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L3105):**

  ```lm2
  audio.dr_wav\drwav_open_and_read_pcm_frames_s32(input_onRead input_onSeek input_onTell input_pUserData input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_wav.h:8353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8353) · [LMX adapter: audio.lm2:3084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3084)

  Источник: [dr_wav.h:1303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1303) · [LMX adapter: audio.lm2:3084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3084)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_167eb6d7fe93afa5).

  <a id="reading-method-capi_167eb6d7fe93afa5"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.drwav_open_file_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2968)

  **Форма вызова [`drwav_open_file_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2968):**

  ```lm2
  audio.dr_wav\drwav_open_file_and_read_pcm_frames_f32(input_filename input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_wav.h:8396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8396) · [LMX adapter: audio.lm2:2955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2955)

  Источник: [dr_wav.h:1311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1311) · [LMX adapter: audio.lm2:2955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2955)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_f35251402823d34b).

  <a id="reading-method-capi_f35251402823d34b"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.drwav_open_file_and_read_pcm_frames_f32_w`](../../docs/core_catalog/bindings/audio.lm2#L3079)

  **Форма вызова [`drwav_open_file_and_read_pcm_frames_f32_w`](../../docs/core_catalog/bindings/audio.lm2#L3079):**

  ```lm2
  audio.dr_wav\drwav_open_file_and_read_pcm_frames_f32_w(input_filename input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_wav.h:8461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8461) · [LMX adapter: audio.lm2:3066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3066)

  Источник: [dr_wav.h:1314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1314) · [LMX adapter: audio.lm2:3066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3066)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_ca17a62c788ce4c2).

  <a id="reading-method-capi_ca17a62c788ce4c2"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.drwav_open_file_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2951)

  Открывает и декодирует весь WAV-файл за одну операцию.

  **Форма вызова [`drwav_open_file_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2951):**

  ```lm2
  audio.dr_wav\drwav_open_file_and_read_pcm_frames_s16(input_filename input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  return value — это выделенный в heap buffer, содержащий аудиоданные. Используйте drwav_free(), чтобы освободить buffer.

  </details>

  **Реализация в заголовке:** [dr_wav.h:8375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8375) · [LMX adapter: audio.lm2:2937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2937)

  Источник: [dr_wav.h:1305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1305) · [LMX adapter: audio.lm2:2937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2937) · [dr_wav.h:1310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1310) · [LMX adapter: audio.lm2:2937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2937)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_74821280f041fba7).

  <a id="reading-method-capi_74821280f041fba7"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.drwav_open_file_and_read_pcm_frames_s16_w`](../../docs/core_catalog/bindings/audio.lm2#L3062)

  **Форма вызова [`drwav_open_file_and_read_pcm_frames_s16_w`](../../docs/core_catalog/bindings/audio.lm2#L3062):**

  ```lm2
  audio.dr_wav\drwav_open_file_and_read_pcm_frames_s16_w(input_filename input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_wav.h:8440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8440) · [LMX adapter: audio.lm2:3049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3049)

  Источник: [dr_wav.h:1313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1313) · [LMX adapter: audio.lm2:3049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3049)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_c1af2b5ae0c356ca).

  <a id="reading-method-capi_c1af2b5ae0c356ca"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.drwav_open_file_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L2933)

  **Форма вызова [`drwav_open_file_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L2933):**

  ```lm2
  audio.dr_wav\drwav_open_file_and_read_pcm_frames_s32(input_filename input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_wav.h:8417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8417) · [LMX adapter: audio.lm2:2920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2920)

  Источник: [dr_wav.h:1312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1312) · [LMX adapter: audio.lm2:2920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2920)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_6052c3db8740cc7b).

  <a id="reading-method-capi_6052c3db8740cc7b"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.drwav_open_file_and_read_pcm_frames_s32_w`](../../docs/core_catalog/bindings/audio.lm2#L3045)

  **Форма вызова [`drwav_open_file_and_read_pcm_frames_s32_w`](../../docs/core_catalog/bindings/audio.lm2#L3045):**

  ```lm2
  audio.dr_wav\drwav_open_file_and_read_pcm_frames_s32_w(input_filename input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_wav.h:8482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8482) · [LMX adapter: audio.lm2:3032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3032)

  Источник: [dr_wav.h:1315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1315) · [LMX adapter: audio.lm2:3032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3032)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_eed503c64fe737a3).

  <a id="reading-method-capi_eed503c64fe737a3"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.drwav_open_memory_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L3008)

  **Форма вызова [`drwav_open_memory_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L3008):**

  ```lm2
  audio.dr_wav\drwav_open_memory_and_read_pcm_frames_f32(input_data input_dataSize input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_wav.h:8526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8526) · [LMX adapter: audio.lm2:2993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2993)

  Источник: [dr_wav.h:1323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1323) · [LMX adapter: audio.lm2:2993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2993)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_0c84cea94cae767c).

  <a id="reading-method-capi_0c84cea94cae767c"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.drwav_open_memory_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2989)

  Открывает и декодирует весь WAV-файл из блока memory за одну операцию.

  **Форма вызова [`drwav_open_memory_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2989):**

  ```lm2
  audio.dr_wav\drwav_open_memory_and_read_pcm_frames_s16(input_data input_dataSize input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  return value — это выделенный в heap buffer, содержащий аудиоданные. Используйте drwav_free(), чтобы освободить buffer.

  </details>

  **Реализация в заголовке:** [dr_wav.h:8505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8505) · [LMX adapter: audio.lm2:2973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2973)

  Источник: [dr_wav.h:1317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1317) · [LMX adapter: audio.lm2:2973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2973) · [dr_wav.h:1322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1322) · [LMX adapter: audio.lm2:2973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2973)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_117d7d0a27773e19).

  <a id="reading-method-capi_117d7d0a27773e19"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.drwav_open_memory_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L3027)

  **Форма вызова [`drwav_open_memory_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L3027):**

  ```lm2
  audio.dr_wav\drwav_open_memory_and_read_pcm_frames_s32(input_data input_dataSize input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_wav.h:8547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8547) · [LMX adapter: audio.lm2:3012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3012)

  Источник: [dr_wav.h:1324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1324) · [LMX adapter: audio.lm2:3012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3012)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_913fb1d9b85f4ca0).

  <a id="reading-method-capi_913fb1d9b85f4ca0"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.drwav_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L3644)

  Считывает указанное количество frame PCM из файла WAV.

  **Форма вызова [`drwav_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L3644):**

  ```lm2
  audio.dr_wav\drwav_read_pcm_frames(input_pWav input_framesToRead input_pBufferOut)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Выходные данные будут иметь внутренний format файла, преобразованный в собственный byte order. Используйте drwav_read_pcm_frames_s16/f32/s32() для чтения данных в определенном format.

  Если return value меньше <framesToRead>, это означает, что достигнут конец файла или вы запросили больше frame PCM, чем может поместиться в output buffer.

  Эта function будет работать только в том случае, если выборочные данные имеют фиксированный размер и несжаты. Если вы используете сжатый format, рассмотрите возможность использования drwav_read_raw() или drwav_read_pcm_frames_s16/s32/f32().

  pBufferOut может быть NULL, и в этом случае будет выполнен поиск.

  </details>

  **Реализация в заголовке:** [dr_wav.h:6067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-6067) · [LMX adapter: audio.lm2:3632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3632)

  Источник: [dr_wav.h:1072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1072) · [LMX adapter: audio.lm2:3632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3632) · [dr_wav.h:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1086) · [LMX adapter: audio.lm2:3632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3632)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_3a67d69966095e3f).

  <a id="reading-method-capi_3a67d69966095e3f"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.drwav_read_pcm_frames_be`](../../docs/core_catalog/bindings/audio.lm2#L3653)

  **Форма вызова [`drwav_read_pcm_frames_be`](../../docs/core_catalog/bindings/audio.lm2#L3653):**

  ```lm2
  audio.dr_wav\drwav_read_pcm_frames_be(input_pWav input_framesToRead input_pBufferOut)
  ```

  **Реализация в заголовке:** [dr_wav.h:6051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-6051) · [LMX adapter: audio.lm2:3632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3632)

  Источник: [dr_wav.h:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1088) · [LMX adapter: audio.lm2:3632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3632)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_ddb265b12d242270).

  <a id="reading-method-capi_ddb265b12d242270"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.drwav_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L3749)

  Считывает фрагмент аудиоданных и преобразует его в образцы с плавающей запятой IEEE 32-bit.

  **Форма вызова [`drwav_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L3749):**

  ```lm2
  audio.dr_wav\drwav_read_pcm_frames_f32(input_pWav input_framesToRead input_pBufferOut)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  pBufferOut может быть NULL, и в этом случае будет выполнен поиск.

  Возвращает количество фактически прочитанных frame PCM.

  Если return value меньше <framesToRead>, это означает, что достигнут конец файла.

  </details>

  **Реализация в заголовке:** [dr_wav.h:7566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7566) · [LMX adapter: audio.lm2:3737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3737)

  Источник: [dr_wav.h:1165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1165) · [LMX adapter: audio.lm2:3737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3737) · [dr_wav.h:1174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1174) · [LMX adapter: audio.lm2:3737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3737)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_22fbebefbef5e9eb).

  <a id="reading-method-capi_22fbebefbef5e9eb"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.drwav_read_pcm_frames_f32be`](../../docs/core_catalog/bindings/audio.lm2#L3758)

  **Форма вызова [`drwav_read_pcm_frames_f32be`](../../docs/core_catalog/bindings/audio.lm2#L3758):**

  ```lm2
  audio.dr_wav\drwav_read_pcm_frames_f32be(input_pWav input_framesToRead input_pBufferOut)
  ```

  **Реализация в заголовке:** [dr_wav.h:7614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7614) · [LMX adapter: audio.lm2:3737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3737)

  Источник: [dr_wav.h:1176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1176) · [LMX adapter: audio.lm2:3737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3737)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_12f5ed0e72f48cf0).

  <a id="reading-method-capi_12f5ed0e72f48cf0"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.drwav_read_pcm_frames_f32le`](../../docs/core_catalog/bindings/audio.lm2#L3767)

  **Форма вызова [`drwav_read_pcm_frames_f32le`](../../docs/core_catalog/bindings/audio.lm2#L3767):**

  ```lm2
  audio.dr_wav\drwav_read_pcm_frames_f32le(input_pWav input_framesToRead input_pBufferOut)
  ```

  **Реализация в заголовке:** [dr_wav.h:7604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7604) · [LMX adapter: audio.lm2:3737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3737)

  Источник: [dr_wav.h:1175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1175) · [LMX adapter: audio.lm2:3737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3737)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_90046c70917c294d).

  <a id="reading-method-capi_90046c70917c294d"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.drwav_read_pcm_frames_le`](../../docs/core_catalog/bindings/audio.lm2#L3662)

  **Форма вызова [`drwav_read_pcm_frames_le`](../../docs/core_catalog/bindings/audio.lm2#L3662):**

  ```lm2
  audio.dr_wav\drwav_read_pcm_frames_le(input_pWav input_framesToRead input_pBufferOut)
  ```

  **Реализация в заголовке:** [dr_wav.h:6009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-6009) · [LMX adapter: audio.lm2:3632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3632)

  Источник: [dr_wav.h:1087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1087) · [LMX adapter: audio.lm2:3632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3632)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_85c25c75e85248bb).

  <a id="reading-method-capi_85c25c75e85248bb"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.drwav_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L3679)

  Считывает фрагмент аудиоданных и преобразует его в подписанные 16-битные сэмплы PCM.

  **Форма вызова [`drwav_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L3679):**

  ```lm2
  audio.dr_wav\drwav_read_pcm_frames_s16(input_pWav input_framesToRead input_pBufferOut)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  pBufferOut может быть NULL, и в этом случае будет выполнен поиск.

  Возвращает количество фактически прочитанных frame PCM.

  Если return value меньше <framesToRead>, это означает, что достигнут конец файла.

  </details>

  **Реализация в заголовке:** [dr_wav.h:7121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7121) · [LMX adapter: audio.lm2:3667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3667)

  Источник: [dr_wav.h:1130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1130) · [LMX adapter: audio.lm2:3667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3667) · [dr_wav.h:1139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1139) · [LMX adapter: audio.lm2:3667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3667)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_320367d21209cd34).

  <a id="reading-method-capi_320367d21209cd34"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.drwav_read_pcm_frames_s16be`](../../docs/core_catalog/bindings/audio.lm2#L3688)

  **Форма вызова [`drwav_read_pcm_frames_s16be`](../../docs/core_catalog/bindings/audio.lm2#L3688):**

  ```lm2
  audio.dr_wav\drwav_read_pcm_frames_s16be(input_pWav input_framesToRead input_pBufferOut)
  ```

  **Реализация в заголовке:** [dr_wav.h:7173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7173) · [LMX adapter: audio.lm2:3667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3667)

  Источник: [dr_wav.h:1141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1141) · [LMX adapter: audio.lm2:3667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3667)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_eea3e89123a29b8f).

  <a id="reading-method-capi_eea3e89123a29b8f"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.drwav_read_pcm_frames_s16le`](../../docs/core_catalog/bindings/audio.lm2#L3697)

  **Форма вызова [`drwav_read_pcm_frames_s16le`](../../docs/core_catalog/bindings/audio.lm2#L3697):**

  ```lm2
  audio.dr_wav\drwav_read_pcm_frames_s16le(input_pWav input_framesToRead input_pBufferOut)
  ```

  **Реализация в заголовке:** [dr_wav.h:7163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7163) · [LMX adapter: audio.lm2:3667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3667)

  Источник: [dr_wav.h:1140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1140) · [LMX adapter: audio.lm2:3667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3667)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_6fd5eea3255302be).

  <a id="reading-method-capi_6fd5eea3255302be"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.drwav_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L3714)

  Считывает фрагмент аудиоданных и преобразует его в подписанные 32-битные семплы PCM.

  **Форма вызова [`drwav_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L3714):**

  ```lm2
  audio.dr_wav\drwav_read_pcm_frames_s32(input_pWav input_framesToRead input_pBufferOut)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  pBufferOut может быть NULL, и в этом случае будет выполнен поиск.

  Возвращает количество фактически прочитанных frame PCM.

  Если return value меньше <framesToRead>, это означает, что достигнут конец файла.

  </details>

  **Реализация в заголовке:** [dr_wav.h:8005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8005) · [LMX adapter: audio.lm2:3702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3702)

  Источник: [dr_wav.h:1200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1200) · [LMX adapter: audio.lm2:3702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3702) · [dr_wav.h:1209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1209) · [LMX adapter: audio.lm2:3702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3702)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_9752ad971985c899).

  <a id="reading-method-capi_9752ad971985c899"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.drwav_read_pcm_frames_s32be`](../../docs/core_catalog/bindings/audio.lm2#L3723)

  **Форма вызова [`drwav_read_pcm_frames_s32be`](../../docs/core_catalog/bindings/audio.lm2#L3723):**

  ```lm2
  audio.dr_wav\drwav_read_pcm_frames_s32be(input_pWav input_framesToRead input_pBufferOut)
  ```

  **Реализация в заголовке:** [dr_wav.h:8053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8053) · [LMX adapter: audio.lm2:3702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3702)

  Источник: [dr_wav.h:1211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1211) · [LMX adapter: audio.lm2:3702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3702)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_db39b5f2ce2827fb).

  <a id="reading-method-capi_db39b5f2ce2827fb"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.drwav_read_pcm_frames_s32le`](../../docs/core_catalog/bindings/audio.lm2#L3732)

  **Форма вызова [`drwav_read_pcm_frames_s32le`](../../docs/core_catalog/bindings/audio.lm2#L3732):**

  ```lm2
  audio.dr_wav\drwav_read_pcm_frames_s32le(input_pWav input_framesToRead input_pBufferOut)
  ```

  **Реализация в заголовке:** [dr_wav.h:8043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8043) · [LMX adapter: audio.lm2:3702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3702)

  Источник: [dr_wav.h:1210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1210) · [LMX adapter: audio.lm2:3702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3702)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_6fe3860e12a2027f).

  <a id="reading-method-capi_6fe3860e12a2027f"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.drwav_read_raw`](../../docs/core_catalog/bindings/audio.lm2#L4156)

  Считывает необработанные аудиоданные.

  **Форма вызова [`drwav_read_raw`](../../docs/core_catalog/bindings/audio.lm2#L4156):**

  ```lm2
  audio.dr_wav\drwav_read_raw(input_pWav input_bytesToRead input_pBufferOut)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это function самого низкого уровня для чтения аудиоданных. Он просто считывает заданное количество byte необработанных данных внутренней выборки.

  Рассмотрите возможность использования drwav_read_pcm_frames_s16(), drwav_read_pcm_frames_s32() или drwav_read_pcm_frames_f32() для чтения выборочных данных в согласованном format.

  pBufferOut может быть NULL, и в этом случае будет выполнен поиск.

  Возвращает количество фактически прочитанных byte.

  </details>

  **Реализация в заголовке:** [dr_wav.h:5943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5943) · [LMX adapter: audio.lm2:4145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4145)

  Источник: [dr_wav.h:1057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1057) · [LMX adapter: audio.lm2:4145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4145) · [dr_wav.h:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1070) · [LMX adapter: audio.lm2:4145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4145)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_9fc407beecafe0c6).

  <a id="reading-method-capi_9fc407beecafe0c6"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

<a id="family-audio-ogg"></a>
### Данные Ogg

| Аргументы | Назначение и использование |
| --- | --- |
| `path`, `rw`, `memory`, `size` | Источник Ogg: файл, поток SDL либо буфер `memory` размером `size` байтов. |
| `err` | Место для сообщения об ошибке; успешный вызов возвращает загруженные аудиоданные. |

- [`audio.cs_load_ogg`](../../docs/core_catalog/bindings/audio.lm2#L1041)

  Если stb_vorbis был включен *до* cute_sound, создайте несколько function для работы с файлами OGG.

  **Форма вызова [`cs_load_ogg`](../../docs/core_catalog/bindings/audio.lm2#L1041):**

  ```lm2
  audio.cute_sound\cs_load_ogg(input_path input_err)
  ```

  <a id="worked-capi_4ad2585d388c7fbc"></a>
  **Пример на LMX · `cs_load_ogg`**

  Сохраним адрес, возвращённый `cs_load_ogg`, и проверим его перед обращением к данным.

  ```lm2
  address :@audio.cute_sound\cs_audio_source_t audio.cute_sound\cs_load_ogg(path err)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация в заголовке:** [cute_sound.h:1872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1872) · [LMX adapter: audio.lm2:1033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1033)

  Источник: [cute_sound.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-243) · [LMX adapter: audio.lm2:1033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1033) · [cute_sound.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-247) · [LMX adapter: audio.lm2:1033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1033)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#method-capi_4ad2585d388c7fbc).

  <a id="reading-method-capi_4ad2585d388c7fbc"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.cs_load_ogg_rw`](../../docs/core_catalog/bindings/audio.lm2#L1192)

  Предоставляет возможность использовать cs_load_ogg с object SDL_RWops.

  **Форма вызова [`cs_load_ogg_rw`](../../docs/core_catalog/bindings/audio.lm2#L1192):**

  ```lm2
  audio.cute_sound\cs_load_ogg_rw(input_rw input_err)
  ```

  **Реализация в заголовке:** [cute_sound.h:1884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1884) · [LMX adapter: audio.lm2:1184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1184)

  Источник: [cute_sound.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-260) · [LMX adapter: audio.lm2:1184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1184) · [cute_sound.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-261) · [LMX adapter: audio.lm2:1184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1184)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#method-capi_9b6f2eef056c4204).

  <a id="reading-method-capi_9b6f2eef056c4204"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.cs_read_mem_ogg`](../../docs/core_catalog/bindings/audio.lm2#L1063)

  Если stb_vorbis был включен *до* cute_sound, создайте несколько function для работы с файлами OGG.

  **Форма вызова [`cs_read_mem_ogg`](../../docs/core_catalog/bindings/audio.lm2#L1063):**

  ```lm2
  audio.cute_sound\cs_read_mem_ogg(input_memory input_size input_err)
  ```

  **Реализация в заголовке:** [cute_sound.h:1799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1799) · [LMX adapter: audio.lm2:1053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1053)

  Источник: [cute_sound.h:1795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1795) · [LMX adapter: audio.lm2:1053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1053) · [cute_sound.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-248) · [LMX adapter: audio.lm2:1053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1053)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#method-capi_8168050afbc0dc42).

  <a id="reading-method-capi_8168050afbc0dc42"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

<a id="family-audio-flac"></a>
### Данные FLAC

| Аргументы | Назначение и использование |
| --- | --- |
| `pFlac` | Открытый декодер FLAC с текущей позицией. |
| `pFileName`, `filename`, `data`, `pData`, `dataSize` | Имя файла либо закодированный буфер и его размер в байтах. |
| `framesToRead`, `pBufferOut` | Число запрошенных PCM-кадров и выходной буфер для всех каналов. |
| `channels`, `sampleRate`, `totalPCMFrameCount` | При полном декодировании — выходные число каналов, частота в Hz и число PCM-кадров. |
| `onRead`, `onSeek`, `onTell`, `onMeta`, `pUserData` | Callback чтения, позиционирования и метаданных; `pUserData` передаётся им. |
| `pAllocationCallbacks` | Функции выделения/освобождения памяти декодера и результатов. |

- [`audio.drflac_close`](../../docs/core_catalog/bindings/audio.lm2#L2006)

  Закрывает данный декодер FLAC.

  **Форма вызова [`drflac_close`](../../docs/core_catalog/bindings/audio.lm2#L2006):**

  ```lm2
  audio.dr_flac\drflac_close(input_pFlac)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter
  ---------- pFlac (in)
  Декодер закрыть.

  Примечания
  ------- Это уничтожит object декодера.

  См. также
  -------- drflac_open()
  drflac_open_with_metadata()
  drflac_open_file()
  drflac_open_file_w()
  drflac_open_file_with_metadata()
  drflac_open_file_with_metadata_w()
  drflac_open_memory()
  drflac_open_memory_with_metadata()

  </details>

  **Реализация в заголовке:** [dr_flac.h:9587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-9587) · [LMX adapter: audio.lm2:2001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2001)

  Источник: [dr_flac.h:877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-877) · [LMX adapter: audio.lm2:2001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2001) · [dr_flac.h:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-903) · [LMX adapter: audio.lm2:2001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2001)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_fd74c21c47a41fe2).

  <a id="reading-method-capi_fd74c21c47a41fe2"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.drflac_free`](../../docs/core_catalog/bindings/audio.lm2#L1865)

  Освобождает memory, выделенную внутри dr_flac.

  **Форма вызова [`drflac_free`](../../docs/core_catalog/bindings/audio.lm2#L1865):**

  ```lm2
  audio.dr_flac\drflac_free(input_p input_pAllocationCallbacks)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите для pAllocationCallbacks тот же object, который был передан в drflac_open_*_and_read_pcm_frames_*(). . Если вы изначально передали NULL, передайте для этого NULL.

  </details>

  **Реализация в заголовке:** [dr_flac.h:12946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12946) · [LMX adapter: audio.lm2:1857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1857)

  Источник: [dr_flac.h:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1201) · [LMX adapter: audio.lm2:1857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1857) · [dr_flac.h:1206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1206) · [LMX adapter: audio.lm2:1857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1857)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_b8ac4e94f7c1f22e).

  <a id="reading-method-capi_b8ac4e94f7c1f22e"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.drflac_init_cuesheet_track_iterator`](../../docs/core_catalog/bindings/audio.lm2#L1881)

  Инициализирует iterator дорожки таблицы меток. Это можно использовать для перебора дорожек таблицы меток в блоке метаданных CUESHEET.

  **Форма вызова [`drflac_init_cuesheet_track_iterator`](../../docs/core_catalog/bindings/audio.lm2#L1881):**

  ```lm2
  audio.dr_flac\drflac_init_cuesheet_track_iterator(input_pIter input_trackCount input_pTrackData)
  ```

  **Реализация в заголовке:** [dr_flac.h:12999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12999) · [LMX adapter: audio.lm2:1870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1870)

  Источник: [dr_flac.h:1255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1255) · [LMX adapter: audio.lm2:1870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1870) · [dr_flac.h:1259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1259) · [LMX adapter: audio.lm2:1870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1870)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_9a30ab5a82f773fb).

  <a id="reading-method-capi_9a30ab5a82f773fb"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.drflac_init_vorbis_comment_iterator`](../../docs/core_catalog/bindings/audio.lm2#L1971)

  Инициализирует iterator комментариев vorbis. Это можно использовать для перебора комментариев vorbis в блоке метаданных VORBIS_COMMENT.

  **Форма вызова [`drflac_init_vorbis_comment_iterator`](../../docs/core_catalog/bindings/audio.lm2#L1971):**

  ```lm2
  audio.dr_flac\drflac_init_vorbis_comment_iterator(input_pIter input_commentCount input_pComments)
  ```

  **Реализация в заголовке:** [dr_flac.h:12958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12958) · [LMX adapter: audio.lm2:1960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1960)

  Источник: [dr_flac.h:1216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1216) · [LMX adapter: audio.lm2:1960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1960) · [dr_flac.h:1220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1220) · [LMX adapter: audio.lm2:1960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1960)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_af1c823c0d985232).

  <a id="reading-method-capi_af1c823c0d985232"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.drflac_next_cuesheet_track`](../../docs/core_catalog/bindings/audio.lm2#L1897)

  Переходит к следующей дорожке таблицы Cue в данном iterator. Если возвращается DRFLAC_FALSE, это означает, что комментариев больше нет.

  **Форма вызова [`drflac_next_cuesheet_track`](../../docs/core_catalog/bindings/audio.lm2#L1897):**

  ```lm2
  audio.dr_flac\drflac_next_cuesheet_track(input_pIter input_pCuesheetTrack)
  ```

  **Реализация в заголовке:** [dr_flac.h:13009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-13009) · [LMX adapter: audio.lm2:1886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1886)

  Источник: [dr_flac.h:1261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1261) · [LMX adapter: audio.lm2:1886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1886) · [dr_flac.h:1262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1262) · [LMX adapter: audio.lm2:1886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1886)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_a992fafae4402adf).

  <a id="reading-method-capi_a992fafae4402adf"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.drflac_next_vorbis_comment`](../../docs/core_catalog/bindings/audio.lm2#L1987)

  Переходит к следующему комментарию vorbis в данном iterator. Если возвращается ноль, это означает, что комментариев больше нет. Возвращенная string не завершается нулем.

  **Форма вызова [`drflac_next_vorbis_comment`](../../docs/core_catalog/bindings/audio.lm2#L1987):**

  ```lm2
  audio.dr_flac\drflac_next_vorbis_comment(input_pIter input_pCommentLengthOut)
  ```

  **Реализация в заголовке:** [dr_flac.h:12968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12968) · [LMX adapter: audio.lm2:1976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1976)

  Источник: [dr_flac.h:1222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1222) · [LMX adapter: audio.lm2:1976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1976) · [dr_flac.h:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1226) · [LMX adapter: audio.lm2:1976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1976)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_f8b08c531ffee621).

  <a id="reading-method-capi_f8b08c531ffee621"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.drflac_open`](../../docs/core_catalog/bindings/audio.lm2#L1778)

  Открывает декодер FLAC.

  **Форма вызова [`drflac_open`](../../docs/core_catalog/bindings/audio.lm2#L1778):**

  ```lm2
  audio.dr_flac\drflac_open(input_onRead input_onSeek input_onTell input_pUserData input_pAllocationCallbacks)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter
  ---------- onRead (in)
  function, вызываемая, когда данные необходимо прочитать с клиента.

  onSeek (in)
  function, вызываемая при необходимости перемещения позиции чтения клиентских данных.

  onTell (in)
  function, вызываемая, когда необходимо запросить позицию чтения клиента.

  pUserData (в, необязательно) pointer на определенные приложением данные, которые будут переданы в onRead и onSeek.

  pAllocationCallbacks (in, необязательно) pointer на определенные приложением callback для управления распределением memory.

  return value
  ------------ Возвращает pointer на object, представляющий декодер.

  Примечания
  ------- Закройте декодер с помощью `drflac_close()`.

  `pAllocationCallbacks` , может быть NULL, и в этом случае он будет использовать `DRFLAC_MALLOC`, `DRFLAC_REALLOC`  и `DRFLAC_FREE`.

  Эта function автоматически определит, пытаетесь ли вы открыть собственный или инкапсулированный в Ogg FLAC, оба из которых должны работать без каких-либо ручных вмешательств. Инкапсуляция Ogg также работает с мультиплексированными stream, что по сути означает, что он может воспроизводить в видео аудиодорожки в кодировке FLAC.

  Это function самого низкого уровня для открытия stream FLAC. Вы также можете использовать `drflac_open_file()` и `drflac_open_memory()`, чтобы открыть stream из файла или из блока memory соответственно.

  Для успеха должен присутствовать блок STREAMINFO. Используйте `drflac_open_relaxed()`, чтобы открыть stream FLAC, в котором заголовок может отсутствовать.

  Используйте `drflac_open_with_metadata()`, если вам нужен доступ к метаданным.

  Ищите также
  --------- drflac_open_file()
  drflac_open_memory()
  drflac_open_with_metadata()
  drflac_close()

  </details>

  **Реализация в заголовке:** [dr_flac.h:9569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-9569) · [LMX adapter: audio.lm2:1763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1763)

  Источник: [dr_flac.h:710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-710) · [LMX adapter: audio.lm2:1763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1763) · [dr_flac.h:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-761) · [LMX adapter: audio.lm2:1763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1763)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_e55c01161d8af916).

  <a id="reading-method-capi_e55c01161d8af916"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.drflac_open_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L1852)

  То же, что и drflac_open_and_read_pcm_frames_s32(), за исключением того, что возвращает 32-битные выборки с плавающей запятой.

  **Форма вызова [`drflac_open_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L1852):**

  ```lm2
  audio.dr_flac\drflac_open_and_read_pcm_frames_f32(input_onRead input_onSeek input_onTell input_pUserData input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_flac.h:12789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12789) · [LMX adapter: audio.lm2:1832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1832)

  Источник: [dr_flac.h:1178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1178) · [LMX adapter: audio.lm2:1832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1832) · [dr_flac.h:1179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1179) · [LMX adapter: audio.lm2:1832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1832)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_89b4dc8f781f88b4).

  <a id="reading-method-capi_89b4dc8f781f88b4"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.drflac_open_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L1803)

  То же, что и drflac_open_and_read_pcm_frames_s32(), за исключением того, что возвращает integer со знаком 16-bit.

  **Форма вызова [`drflac_open_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L1803):**

  ```lm2
  audio.dr_flac\drflac_open_and_read_pcm_frames_s16(input_onRead input_onSeek input_onTell input_pUserData input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_flac.h:12767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12767) · [LMX adapter: audio.lm2:1783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1783)

  Источник: [dr_flac.h:1175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1175) · [LMX adapter: audio.lm2:1783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1783) · [dr_flac.h:1176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1176) · [LMX adapter: audio.lm2:1783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1783)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_1100b14cd28755b1).

  <a id="reading-method-capi_1100b14cd28755b1"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.drflac_open_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L1828)

  Открывает stream FLAC из заданных callback и полностью декодирует его за одну операцию. return value представляет собой pointer на выборку данных в виде чередующихся signed 32-bit PCM. Возвращенные данные необходимо освободить с помощью drflac_free().

  **Форма вызова [`drflac_open_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L1828):**

  ```lm2
  audio.dr_flac\drflac_open_and_read_pcm_frames_s32(input_onRead input_onSeek input_onTell input_pUserData input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вы можете передать собственные callback memory allocation через parameter pAllocationCallbacks. Это может быть NULL, и в этом случае будут использоваться DRFLAC_MALLOC, DRFLAC_REALLOC  и DRFLAC_FREE.

  Иногда файл FLAC не отслеживает общее количество образцов. В этой ситуации function будет непрерывно считывать выборки в buffer динамического размера в heap до тех пор, пока не останется образцов.

  Не вызывайте эту function для stream широковещательного type (например, stream интернет-радио и т. д.).

  </details>

  **Реализация в заголовке:** [dr_flac.h:12745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12745) · [LMX adapter: audio.lm2:1807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1807)

  Источник: [dr_flac.h:1161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1161) · [LMX adapter: audio.lm2:1807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1807) · [dr_flac.h:1173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1173) · [LMX adapter: audio.lm2:1807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1807)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_d0eded0a34f584ee).

  <a id="reading-method-capi_d0eded0a34f584ee"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.drflac_open_file`](../../docs/core_catalog/bindings/audio.lm2#L1503)

  Открывает декодер FLAC из файла по указанному пути.

  **Форма вызова [`drflac_open_file`](../../docs/core_catalog/bindings/audio.lm2#L1503):**

  ```lm2
  audio.dr_flac\drflac_open_file(input_pFileName input_pAllocationCallbacks)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter
  ---------- pFileName (in)
  Путь к открываемому файлу, абсолютный или относительный к текущему каталогу.

  pAllocationCallbacks (в, необязательно) pointer на определенные приложением callback для управления распределением memory.

  return value
  ------------ pointer на object, представляющий декодер.

  Примечания
  ------- Закройте декодер с помощью drflac_close().

  Примечания
  ------- Здесь будет храниться handle файла до тех пор, пока декодер не будет закрыт с помощью drflac_close(). Некоторые платформы ограничивают количество файлов, которые процесс может открыть в любой момент времени, поэтому имейте это в виду, если у вас одновременно открыто много декодеров.

  См. также
  -------- drflac_open_file_with_metadata()
  drflac_open()
  drflac_close()

  </details>

  **Реализация в заголовке:** [dr_flac.h:9364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-9364) · [LMX adapter: audio.lm2:1493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1493)

  Источник: [dr_flac.h:1014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1014) · [LMX adapter: audio.lm2:1493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1493) · [dr_flac.h:1049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1049) · [LMX adapter: audio.lm2:1493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1493)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_541b7bb70ab5f213).

  <a id="reading-method-capi_541b7bb70ab5f213"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.drflac_open_file_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L1558)

  То же, что и drflac_open_file_and_read_pcm_frames_s32(), за исключением того, что возвращает 32-битные выборки с плавающей запятой.

  **Форма вызова [`drflac_open_file_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L1558):**

  ```lm2
  audio.dr_flac\drflac_open_file_and_read_pcm_frames_f32(input_filename input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_flac.h:12856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12856) · [LMX adapter: audio.lm2:1544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1544)

  Источник: [dr_flac.h:1188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1188) · [LMX adapter: audio.lm2:1544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1544) · [dr_flac.h:1189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1189) · [LMX adapter: audio.lm2:1544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1544)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_7aaf991770aa51a3).

  <a id="reading-method-capi_7aaf991770aa51a3"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.drflac_open_file_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L1522)

  То же, что и drflac_open_file_and_read_pcm_frames_s32(), за исключением того, что возвращает integer со знаком 16-bit.

  **Форма вызова [`drflac_open_file_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L1522):**

  ```lm2
  audio.dr_flac\drflac_open_file_and_read_pcm_frames_s16(input_filename input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_flac.h:12834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12834) · [LMX adapter: audio.lm2:1508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1508)

  Источник: [dr_flac.h:1185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1185) · [LMX adapter: audio.lm2:1508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1508) · [dr_flac.h:1186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1186) · [LMX adapter: audio.lm2:1508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1508)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_154eaa19d93be1fa).

  <a id="reading-method-capi_154eaa19d93be1fa"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.drflac_open_file_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L1540)

  То же, что drflac_open_and_read_pcm_frames_s32(), но открывает декодер из файла.

  **Форма вызова [`drflac_open_file_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L1540):**

  ```lm2
  audio.dr_flac\drflac_open_file_and_read_pcm_frames_s32(input_filename input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_flac.h:12812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12812) · [LMX adapter: audio.lm2:1526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1526)

  Источник: [dr_flac.h:1182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1182) · [LMX adapter: audio.lm2:1526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1526) · [dr_flac.h:1183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1183) · [LMX adapter: audio.lm2:1526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1526)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_494f31faa603ddb6).

  <a id="reading-method-capi_494f31faa603ddb6"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.drflac_open_file_w`](../../docs/core_catalog/bindings/audio.lm2#L1686)

  **Форма вызова [`drflac_open_file_w`](../../docs/core_catalog/bindings/audio.lm2#L1686):**

  ```lm2
  audio.dr_flac\drflac_open_file_w(input_pFileName input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_flac.h:9383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-9383) · [LMX adapter: audio.lm2:1678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1678)

  Источник: [dr_flac.h:1050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1050) · [LMX adapter: audio.lm2:1678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1678)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_346e0280b5c335c6).

  <a id="reading-method-capi_346e0280b5c335c6"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.drflac_open_file_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L1488)

  Открывает декодер FLAC из файла по заданному пути и уведомляет вызывающую сторону о фрагментах метаданных (обложка альбома и т. д.).

  **Форма вызова [`drflac_open_file_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L1488):**

  ```lm2
  audio.dr_flac\drflac_open_file_with_metadata(input_pFileName input_onMeta input_pUserData input_pAllocationCallbacks)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter
  ---------- pFileName (in)
  Путь к открываемому файлу, абсолютный или относительный к текущему каталогу.

  pAllocationCallbacks (в, необязательно) pointer на определенные приложением callback для управления распределением memory.

  onMeta (in)
  callback, запускаемый для каждого блока метаданных.

  pUserData (in)
  A pointer на пользовательские данные для передачи в callback метаданных.

  pAllocationCallbacks (in)
  A pointer на определенные приложением callback для управления распределением memory.

  Примечания
  ------- Дополнительную информацию о том, как обрабатываются метаданные, см. в документации по drflac_open_with_metadata().

  См. также
  -------- drflac_open_with_metadata()
  drflac_open()
  drflac_close()

  </details>

  **Реализация в заголовке:** [dr_flac.h:9402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-9402) · [LMX adapter: audio.lm2:1473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1473)

  Источник: [dr_flac.h:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1052) · [LMX adapter: audio.lm2:1473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1473) · [dr_flac.h:1085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1085) · [LMX adapter: audio.lm2:1473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1473)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_c8ef8cb4e9b58217).

  <a id="reading-method-capi_c8ef8cb4e9b58217"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.drflac_open_file_with_metadata_w`](../../docs/core_catalog/bindings/audio.lm2#L1673)

  **Форма вызова [`drflac_open_file_with_metadata_w`](../../docs/core_catalog/bindings/audio.lm2#L1673):**

  ```lm2
  audio.dr_flac\drflac_open_file_with_metadata_w(input_pFileName input_onMeta input_pUserData input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_flac.h:9421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-9421) · [LMX adapter: audio.lm2:1661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1661)

  Источник: [dr_flac.h:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1086) · [LMX adapter: audio.lm2:1661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1661)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_a1f14027539b1d43).

  <a id="reading-method-capi_a1f14027539b1d43"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.drflac_open_memory`](../../docs/core_catalog/bindings/audio.lm2#L1595)

  Открывает декодер FLAC из заранее выделенного блока memory.

  **Форма вызова [`drflac_open_memory`](../../docs/core_catalog/bindings/audio.lm2#L1595):**

  ```lm2
  audio.dr_flac\drflac_open_memory(input_pData input_dataSize input_pAllocationCallbacks)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter
  ---------- pData (in)
  A pointer на необработанные закодированные данные FLAC.

  dataSize (in)
  Размер в byte pointer `data`.

  pAllocationCallbacks (in)
  A на определенные приложением callback для управления распределением memory.

  return value
  ------------ pointer на object, представляющий декодер.

  Примечания
  ------- Копия данных не создается. Приложение должно гарантировать, что buffer остается действительным в течение всего срока службы декодера.

  См. также
  -------- drflac_open()
  drflac_close()

  </details>

  **Реализация в заголовке:** [dr_flac.h:9505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-9505) · [LMX adapter: audio.lm2:1584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1584)

  Источник: [dr_flac.h:1089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1089) · [LMX adapter: audio.lm2:1584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1584) · [dr_flac.h:1120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1120) · [LMX adapter: audio.lm2:1584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1584)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_69054cdaa7adc713).

  <a id="reading-method-capi_69054cdaa7adc713"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

  <a id="scenario-more_systems_flac_samples"></a>
  **Восстановить четыре отсчёта FLAC**

  Декодируем из памяти короткий FLAC с монофоническим звуком 8000 Гц. FLAC сохраняет целые звуковые отсчёты без потерь.

  ```lm3
  include: "../bindings/audio.lm2"
  include: "../bindings/standard.lm2"
  include: "fixtures/more_systems_media.lm3"

  MoreSystemsFlacSamples:
      return: int
      run:
          decoder :@audio.dr_flac\drflac audio.dr_flac\drflac_open_memory(@(more_systems_media.SystemsFixtures\flac[0]) length(more_systems_media.SystemsFixtures\flac) 0)
          standard.assert(decoder != 0 && decoder\channels = 1 && decoder\sampleRate = 8000)
          pcm :[4]short
          standard.assert(audio.dr_flac\drflac_read_pcm_frames_s16(decoder 4 @pcm[0]) = 4)
          standard.assert(pcm[0] = -1000 && pcm[1] = 0 && pcm[2] = 1000 && pcm[3] = 2000)
          standard.assert(audio.dr_flac\drflac_read_pcm_frames_s16(decoder 1 @pcm[0]) = 0)
          audio.dr_flac\drflac_close(decoder)
          standard.puts("FLAC samples = -1000, 0, 1000, 2000")
          return: 0
  ```

  Чтение выдаёт −1000, 0, 1000 и 2000; следующее чтение возвращает ноль кадров. Закроем декодер после проверки конца потока.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_flac_samples.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_flac_samples.lm3&lang=ru&ref=main#line-1)

- [`audio.drflac_open_memory_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L1656)

  То же, что и drflac_open_memory_and_read_pcm_frames_s32(), за исключением того, что возвращает 32-битные выборки с плавающей запятой.

  **Форма вызова [`drflac_open_memory_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L1656):**

  ```lm2
  audio.dr_flac\drflac_open_memory_and_read_pcm_frames_f32(input_data input_dataSize input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_flac.h:12923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12923) · [LMX adapter: audio.lm2:1640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1640)

  Источник: [dr_flac.h:1198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1198) · [LMX adapter: audio.lm2:1640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1640) · [dr_flac.h:1199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1199) · [LMX adapter: audio.lm2:1640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1640)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_0aaa806ba95cd1a4).

  <a id="reading-method-capi_0aaa806ba95cd1a4"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.drflac_open_memory_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L1616)

  То же, что и drflac_open_memory_and_read_pcm_frames_s32(), за исключением того, что возвращает integer со знаком 16-bit.

  **Форма вызова [`drflac_open_memory_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L1616):**

  ```lm2
  audio.dr_flac\drflac_open_memory_and_read_pcm_frames_s16(input_data input_dataSize input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_flac.h:12901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12901) · [LMX adapter: audio.lm2:1600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1600)

  Источник: [dr_flac.h:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1195) · [LMX adapter: audio.lm2:1600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1600) · [dr_flac.h:1196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1196) · [LMX adapter: audio.lm2:1600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1600)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_379b9e7fbd87a999).

  <a id="reading-method-capi_379b9e7fbd87a999"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.drflac_open_memory_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L1636)

  То же, что drflac_open_and_read_pcm_frames_s32(), но открывает декодер из блока memory.

  **Форма вызова [`drflac_open_memory_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L1636):**

  ```lm2
  audio.dr_flac\drflac_open_memory_and_read_pcm_frames_s32(input_data input_dataSize input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_flac.h:12879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12879) · [LMX adapter: audio.lm2:1620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1620)

  Источник: [dr_flac.h:1192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1192) · [LMX adapter: audio.lm2:1620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1620) · [dr_flac.h:1193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1193) · [LMX adapter: audio.lm2:1620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1620)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_4675971f7bda25b4).

  <a id="reading-method-capi_4675971f7bda25b4"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.drflac_open_memory_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L1579)

  Открывает декодер FLAC из заранее выделенного блока memory и уведомляет вызывающую сторону о фрагментах метаданных (обложки альбомов и т. д.).

  **Форма вызова [`drflac_open_memory_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L1579):**

  ```lm2
  audio.dr_flac\drflac_open_memory_with_metadata(input_pData input_dataSize input_onMeta input_pUserData input_pAllocationCallbacks)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter
  ---------- pData (in)
  A pointer на необработанные закодированные данные FLAC.

  dataSize (in)
  Размер в byte `data`.

  onMeta (in)
  callback, запускаемый для каждого блока метаданных.

  pUserData (in)
  A pointer на пользовательские данные для передачи в callback метаданных.

  pAllocationCallbacks (in)
  A pointer на определенные приложением callback для управления распределением memory.

  Примечания
  ------- Дополнительную информацию о том, как обрабатываются метаданные, см. в документации по drflac_open_with_metadata().

  См. также
  ------- drflac_open_with_metadata()
  drflac_open()
  drflac_close()

  </details>

  **Реализация в заголовке:** [dr_flac.h:9536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-9536) · [LMX adapter: audio.lm2:1563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1563)

  Источник: [dr_flac.h:1122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1122) · [LMX adapter: audio.lm2:1563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1563) · [dr_flac.h:1155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1155) · [LMX adapter: audio.lm2:1563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1563)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_5d7ff0d83c29226a).

  <a id="reading-method-capi_5d7ff0d83c29226a"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.drflac_open_relaxed`](../../docs/core_catalog/bindings/audio.lm2#L1709)

  Открывает stream FLAC с упрощенной проверкой блока заголовка.

  **Форма вызова [`drflac_open_relaxed`](../../docs/core_catalog/bindings/audio.lm2#L1709):**

  ```lm2
  audio.dr_flac\drflac_open_relaxed(input_onRead input_onSeek input_onTell input_container input_pUserData input_pAllocationCallbacks)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter
  ---------- onRead (in)
  function, вызываемая, когда данные необходимо прочитать с клиента.

  onSeek (in)
  function, вызываемая при необходимости перемещения позиции чтения клиентских данных.

  onTell (in)
  function, вызываемая, когда необходимо запросить позицию чтения клиента.

  контейнер (in) Определяет, инкапсулирован ли stream FLAC с использованием стандартной инкапсуляции FLAC или инкапсуляции Ogg.

  pUserData (в, необязательно) pointer на определенные приложением данные, которые будут переданы в onRead и onSeek.

  pAllocationCallbacks (in, необязательно) pointer на определенные приложением callback для управления распределением memory.

  return value
  ------------ pointer на object, представляющий декодер.

  Примечания
  ------- То же, что drflac_open(), за исключением попыток открыть stream, даже если блок заголовка отсутствует.

  Поскольку заголовок не обязательно доступен, вызывающая сторона должна явно определить контейнер (Native или Ogg). Не устанавливайте для этого parameter значение `drflac_container_unknown`, поскольку оно предназначено только для внутреннего использования.

  При открытии в расслабленном режиме чтение данных из onRead будет продолжаться до тех пор, пока не будет найден действительный frame. Если frame так и не найден, он будет продолжаться вечно. Чтобы прервать выполнение, заставьте свой callback `onRead` вернуть 0, который dr_flac будет использовать в качестве индикатора того, что найден конец stream.

  Используйте `drflac_open_with_metadata_relaxed()`, если вам нужен доступ к метаданным.

  </details>

  **Реализация в заголовке:** [dr_flac.h:9573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-9573) · [LMX adapter: audio.lm2:1691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1691)

  Источник: [dr_flac.h:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-763) · [LMX adapter: audio.lm2:1691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1691) · [dr_flac.h:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-805) · [LMX adapter: audio.lm2:1691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1691)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_c6d3b855e5f36436).

  <a id="reading-method-capi_c6d3b855e5f36436"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.drflac_open_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L1732)

  Открывает декодер FLAC и уведомляет вызывающую сторону о фрагментах метаданных (обложке альбома и т. д.).

  **Форма вызова [`drflac_open_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L1732):**

  ```lm2
  audio.dr_flac\drflac_open_with_metadata(input_onRead input_onSeek input_onTell input_onMeta input_pUserData input_pAllocationCallbacks)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter
  ---------- onRead (in)
  function, вызываемая, когда данные необходимо прочитать с клиента.

  onSeek (in)
  function, вызываемая при необходимости перемещения позиции чтения клиентских данных.

  onTell (in)
  function, вызываемая, когда необходимо запросить позицию чтения клиента.

  onMeta (in)
  function, вызываемая для каждого блока метаданных.

  pUserData (в, необязательно) pointer на определенные приложением данные, которые будут переданы в onRead, onSeek  и onMeta.

  pAllocationCallbacks (in, необязательно) pointer на определенные приложением callback для управления распределением memory.

  return value
  ------------ pointer на object, представляющий декодер.

  Примечания
  ------- Закройте декодер с помощью `drflac_close()`.

  `pAllocationCallbacks` , может быть NULL, и в этом случае он будет использовать `DRFLAC_MALLOC`, `DRFLAC_REALLOC`  и `DRFLAC_FREE`.

  Это медленнее, чем `drflac_open()`, поэтому избегайте этого, если вам не нужны метаданные. Внутренне это выделит и освободит memory в heap для каждого блока метаданных, за исключением блоков STREAMINFO и PADDING.

  Вызывающий уведомляется о метаданных посредством callback `onMeta`. Все блоки метаданных будут обработаны до возврата function. Этот callback принимает pointer на object `drflac_metadata`, который представляет собой объединение, содержащее данные всех соответствующих блоков метаданных. Используйте элемент `type`, чтобы различать разные type метаданных.

  Для успеха должен присутствовать блок STREAMINFO. Используйте `drflac_open_with_metadata_relaxed()`, чтобы открыть stream FLAC, в котором заголовок может отсутствовать.

  Обратите внимание, что это будет вести себя несовместимо с `drflac_open()`, если stream является инкапсулированным stream Ogg и блок метаданных поврежден. Это связано со способом восстановления stream Ogg после поврежденных страниц. Когда используется `drflac_open_with_metadata()`, открытая процедура попытается прочитать содержимое блока метаданных, тогда как `drflac_open()` просто будет искать его (в целях эффективности). Это несоответствие может привести к тому, что разные образцы будут
  возвращается в зависимости от того, открывается ли stream с метаданными.

  Ищите также
  --------- drflac_open_file_with_metadata()
  drflac_open_memory_with_metadata()
  drflac_open()
  drflac_close()

  </details>

  **Реализация в заголовке:** [dr_flac.h:9578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-9578) · [LMX adapter: audio.lm2:1714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1714)

  Источник: [dr_flac.h:807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-807) · [LMX adapter: audio.lm2:1714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1714) · [dr_flac.h:865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-865) · [LMX adapter: audio.lm2:1714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1714)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_9705b14678078375).

  <a id="reading-method-capi_9705b14678078375"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.drflac_open_with_metadata_relaxed`](../../docs/core_catalog/bindings/audio.lm2#L1758)

  То же, что drflac_open_with_metadata(), за исключением попыток открыть stream, даже если блок заголовка отсутствует.

  **Форма вызова [`drflac_open_with_metadata_relaxed`](../../docs/core_catalog/bindings/audio.lm2#L1758):**

  ```lm2
  audio.dr_flac\drflac_open_with_metadata_relaxed(input_onRead input_onSeek input_onTell input_onMeta input_container input_pUserData input_pAllocationCallbacks)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  См. также
  -------- drflac_open_with_metadata()
  drflac_open_relaxed()

  </details>

  **Реализация в заголовке:** [dr_flac.h:9582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-9582) · [LMX adapter: audio.lm2:1737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1737)

  Источник: [dr_flac.h:867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-867) · [LMX adapter: audio.lm2:1737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1737) · [dr_flac.h:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-875) · [LMX adapter: audio.lm2:1737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1737)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_5c14b0e462217f26).

  <a id="reading-method-capi_5c14b0e462217f26"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.drflac_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L1955)

  Считывает выборочные данные из заданного декодера FLAC, выводит их в виде чередующихся bit 32 с плавающей запятой PCM.

  **Форма вызова [`drflac_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L1955):**

  ```lm2
  audio.dr_flac\drflac_read_pcm_frames_f32(input_pFlac input_framesToRead input_pBufferOut)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter
  ---------- pFlac (in)
   Декодер.

  framesToRead (in)
  Количество frame PCM для чтения.

  pBufferOut (выходной, необязательный) pointer на buffer, который будет принимать декодированные выборки.

  return value
  ------------ Возвращает количество фактически прочитанных frame PCM. Если return value меньше `framesToRead`, значит, достигнут конец.

  Примечания
  ------- pBufferOut может иметь значение null, в этом случае вызов будет действовать как поиск, а return value будет количество искомых frame.

  Обратите внимание, что это следует считать потерей из-за того, что числа с плавающей запятой не могут точно представлять все возможные числа.

  </details>

  **Реализация в заголовке:** [dr_flac.h:12530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12530) · [LMX adapter: audio.lm2:1945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1945)

  Источник: [dr_flac.h:963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-963) · [LMX adapter: audio.lm2:1945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1945) · [dr_flac.h:990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-990) · [LMX adapter: audio.lm2:1945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1945)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_3be7058dbe806c2e).

  <a id="reading-method-capi_3be7058dbe806c2e"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.drflac_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L1925)

  Считывает выборочные данные из данного декодера FLAC, выводит их в виде чередующихся signed bit 16 PCM.

  **Форма вызова [`drflac_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L1925):**

  ```lm2
  audio.dr_flac\drflac_read_pcm_frames_s16(input_pFlac input_framesToRead input_pBufferOut)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter
  ---------- pFlac (in)
   Декодер.

  framesToRead (in)
  Количество frame PCM для чтения.

  pBufferOut (выходной, необязательный) pointer на buffer, который будет принимать декодированные выборки.

  return value
  ------------ Возвращает количество фактически прочитанных frame PCM. Если return value меньше `framesToRead`, значит, достигнут конец.

  Примечания
  ------- pBufferOut может иметь значение null, в этом случае вызов будет действовать как поиск, а return value будет количество искомых frame.

  Обратите внимание, что это приводит к потерям для stream, где количество bit на выборку превышает 16.

  </details>

  **Реализация в заголовке:** [dr_flac.h:11584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-11584) · [LMX adapter: audio.lm2:1915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1915)

  Источник: [dr_flac.h:934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-934) · [LMX adapter: audio.lm2:1915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1915) · [dr_flac.h:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-961) · [LMX adapter: audio.lm2:1915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1915)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_155ab251e562252f).

  <a id="reading-method-capi_155ab251e562252f"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.drflac_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L1940)

  Считывает выборочные данные из данного декодера FLAC, выводит их в виде чередующихся signed bit 32 PCM.

  **Форма вызова [`drflac_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L1940):**

  ```lm2
  audio.dr_flac\drflac_read_pcm_frames_s32(input_pFlac input_framesToRead input_pBufferOut)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter
  ---------- pFlac (in)
   Декодер.

  framesToRead (in)
  Количество frame PCM для чтения.

  pBufferOut (выходной, необязательный) pointer на buffer, который будет принимать декодированные выборки.

  return value
  ------------ Возвращает количество фактически прочитанных frame PCM. Если return value меньше `framesToRead`, значит, достигнут конец.

  Примечания
  ------- pBufferOut может иметь значение null, в этом случае вызов будет действовать как поиск, а return value будет количество искомых frame.

  </details>

  **Реализация в заголовке:** [dr_flac.h:10610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-10610) · [LMX adapter: audio.lm2:1930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1930)

  Источник: [dr_flac.h:906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-906) · [LMX adapter: audio.lm2:1930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1930) · [dr_flac.h:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-931) · [LMX adapter: audio.lm2:1930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1930)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_693467a90ba19824).

  <a id="reading-method-capi_693467a90ba19824"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.drflac_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L1910)

  Ищет frame PCM по заданному index.

  **Форма вызова [`drflac_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L1910):**

  ```lm2
  audio.dr_flac\drflac_seek_to_pcm_frame(input_pFlac input_pcmFrameIndex)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter
  ---------- pFlac (in)
   Декодер.

  pcmFrameIndex (in)
  index frame PCM, который необходимо найти. См. примечания ниже.

  return value
  ------------- `DRFLAC_TRUE` в случае успеха; `DRFLAC_FALSE` иначе.

  </details>

  **Реализация в заголовке:** [dr_flac.h:12578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12578) · [LMX adapter: audio.lm2:1902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1902)

  Источник: [dr_flac.h:992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-992) · [LMX adapter: audio.lm2:1902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1902) · [dr_flac.h:1009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1009) · [LMX adapter: audio.lm2:1902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1902)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_f08afdc52770e901).

  <a id="reading-method-capi_f08afdc52770e901"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.drflac_version`](../../docs/core_catalog/bindings/audio.lm2#L2017)

  **Форма вызова [`drflac_version`](../../docs/core_catalog/bindings/audio.lm2#L2017):**

  ```lm2
  audio.dr_flac\drflac_version(input_pMajor input_pMinor input_pRevision)
  ```

  **Реализация в заголовке:** [dr_flac.h:1656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1656) · [LMX adapter: audio.lm2:2011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2011)

  Источник: [dr_flac.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-215) · [LMX adapter: audio.lm2:2011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2011)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_6c7fa1baa53efea3).

  <a id="reading-method-capi_6c7fa1baa53efea3"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.drflac_version_string`](../../docs/core_catalog/bindings/audio.lm2#L1996)

  **Форма вызова [`drflac_version_string`](../../docs/core_catalog/bindings/audio.lm2#L1996):**

  ```lm2
  audio.dr_flac\drflac_version_string()
  ```

  <a id="worked-capi_c0e6c38a3e9ff2aa"></a>
  **Пример на LMX · `drflac_version_string`**

  Сохраним адрес, возвращённый `drflac_version_string`, и проверим его перед обращением к данным.

  ```lm2
  const: address :@char audio.dr_flac\drflac_version_string()
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация в заголовке:** [dr_flac.h:1671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1671) · [LMX adapter: audio.lm2:1991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1991)

  Источник: [dr_flac.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-216) · [LMX adapter: audio.lm2:1991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1991)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_c0e6c38a3e9ff2aa).

  <a id="reading-method-capi_c0e6c38a3e9ff2aa"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

<a id="example-capi_f08afdc52770e901"></a>
#### Пример на LMX · `drflac_seek_to_pcm_frame`

Откроем FLAC из доступного для перемотки буфера и прочитаем один звуковой кадр. Вернёмся к началу записи.

```lm2
RestartFlac:
    decoder :@audio.dr_flac\drflac
    return: audio.dr_flac\drflac_bool32
    run:
        firstFrame :audio.dr_flac\drflac_uint64 0
        return: audio.dr_flac\drflac_seek_to_pcm_frame(decoder firstFrame)
```

Успешный переход даёт 1. Следующее чтение начнётся с кадра 0. Храните буфер до закрытия декодера.

[`drflac_seek_to_pcm_frame`](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_f08afdc52770e901) · [Исходные данные](../../docs/core_catalog/bindings/media_dr_flac.help.lm2#L57) · [Проверка вызова](../../docs/core_catalog/bindings/media_dr_flac.help.lm2#L77)

**Практические примеры**

- [Восстановить четыре отсчёта FLAC](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#scenario-more_systems_flac_samples)

<a id="family-audio-mp3"></a>
### Данные MPEG Audio

| Аргументы | Назначение и использование |
| --- | --- |
| `pMP3`, `dec` | Состояние декодера dr_mp3 либо minimp3. |
| `pFilePath`, `file_name`, `pData`, `dataSize`, `buf`, `buf_size` | Файл или буфер закодированных MPEG-данных; размеры буферов задаются в байтах. |
| `pConfig`, `info`, `pTotalFrameCount` | Выходной формат dr_mp3, сведения о кадре minimp3 и число PCM-кадров полного результата. |
| `pBufferOut`, `framesToRead`, `pcm`, `samples` | Выходные PCM-данные; `framesToRead` считает кадры всех каналов, а `samples` в `mp3dec_ex_read` — отдельные отсчёты. |
| `onRead`, `onSeek`, `onTell`, `onMeta`, `io`, `callback`, `progress_cb`, `pUserData`, `user_data` | Callback ввода, метаданных или прогресса с пользовательскими данными. |
| `flags`, `pAllocationCallbacks` | Режим декодирования и функции управления памятью. |

- [`audio.drmp3_bind_seek_table`](../../docs/core_catalog/bindings/audio.lm2#L2522)

  Привязывает таблицу поиска к декодеру.

  **Форма вызова [`drmp3_bind_seek_table`](../../docs/core_catalog/bindings/audio.lm2#L2522):**

  ```lm2
  audio.dr_mp3\drmp3_bind_seek_table(input_pMP3 input_seekPointCount input_pSeekPoints)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это делает _not_ копией pSeekPoints - он только ссылается на него. Приложение должно гарантировать, что это остается действительным, пока оно привязано к декодеру.

  Используйте drmp3_calculate_seek_points() для расчета точек поиска.

  </details>

  **Реализация в заголовке:** [dr_mp3.h:4927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-4927) · [LMX adapter: audio.lm2:2511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2511)

  Источник: [dr_mp3.h:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-544) · [LMX adapter: audio.lm2:2511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2511) · [dr_mp3.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-552) · [LMX adapter: audio.lm2:2511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2511)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_ffb82c47e638cc0a).

  <a id="reading-method-capi_ffb82c47e638cc0a"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.drmp3_calculate_seek_points`](../../docs/core_catalog/bindings/audio.lm2#L2585)

  Вычисляет точки поиска на основе frame PCM. Это медленно.

  **Форма вызова [`drmp3_calculate_seek_points`](../../docs/core_catalog/bindings/audio.lm2#L2585):**

  ```lm2
  audio.dr_mp3\drmp3_calculate_seek_points(input_pMP3 input_pSeekPointCount input_pSeekPoints)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  pSeekpoint count — это pointer на uint32, содержащий количество точек поиска. На входе он содержит желаемое количество.
  На выходе он содержит фактическое количество. Причина такой конструкции заключается в том, что клиент может запросить слишком много точек поиска, и в этом случае dr_mp3 вернет исправленное количество.

  Обратите внимание, что поиск по таблице поиска не совсем точен, когда stream MP3 содержит противоречивые частоты дискретизации.

  </details>

  **Реализация в заголовке:** [dr_mp3.h:4817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-4817) · [LMX adapter: audio.lm2:2573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2573)

  Источник: [dr_mp3.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-533) · [LMX adapter: audio.lm2:2573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2573) · [dr_mp3.h:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-542) · [LMX adapter: audio.lm2:2573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2573)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_02b6cd57bf5d28c2).

  <a id="reading-method-capi_02b6cd57bf5d28c2"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.drmp3_free`](../../docs/core_catalog/bindings/audio.lm2#L2374)

  Освобождает всю memory, выделенную общедоступным drmp3 API.

  **Форма вызова [`drmp3_free`](../../docs/core_catalog/bindings/audio.lm2#L2374):**

  ```lm2
  audio.dr_mp3\drmp3_free(input_p input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_mp3.h:5159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-5159) · [LMX adapter: audio.lm2:2366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2366)

  Источник: [dr_mp3.h:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-578) · [LMX adapter: audio.lm2:2366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2366) · [dr_mp3.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-581) · [LMX adapter: audio.lm2:2366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2366)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_dca02f86a9ac18f9).

  <a id="reading-method-capi_dca02f86a9ac18f9"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.drmp3_get_mp3_and_pcm_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L2600)

  Вычисляет общее количество frame MP3 и PCM в stream MP3. Невозможно использовать для бесконечных stream, таких как интернет-радио. Работает в линейном времени. Возвращает 0 в случае ошибки.

  **Форма вызова [`drmp3_get_mp3_and_pcm_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L2600):**

  ```lm2
  audio.dr_mp3\drmp3_get_mp3_and_pcm_frame_count(input_pMP3 input_pMP3FrameCount input_pPCMFrameCount)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это эквивалентно вызову drmp3_get_mp3_frame_count() и drmp3_get_pcm_frame_count(), но более эффективно.

  </details>

  **Реализация в заголовке:** [dr_mp3.h:4690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-4690) · [LMX adapter: audio.lm2:2590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2590)

  Источник: [dr_mp3.h:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-525) · [LMX adapter: audio.lm2:2590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2590) · [dr_mp3.h:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-531) · [LMX adapter: audio.lm2:2590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2590)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_5b23779478a1ccfb).

  <a id="reading-method-capi_5b23779478a1ccfb"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.drmp3_get_mp3_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L2655)

  Вычисляет общее количество frame MP3 в stream MP3. Невозможно использовать для бесконечных stream, таких как интернет-радио. Работает в линейном времени. В случае ошибки возвращает 0.

  **Форма вызова [`drmp3_get_mp3_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L2655):**

  ```lm2
  audio.dr_mp3\drmp3_get_mp3_frame_count(input_pMP3)
  ```

  <a id="worked-capi_3af2fcdadc405762"></a>
  **Пример на LMX · `drmp3_get_mp3_frame_count`**

  Соберём входные данные для `drmp3_get_mp3_frame_count` в одном описании метода.

  ```lm2
  ReadDrmp3GetMp3FrameCount:
      pMP3 :@audio.dr_mp3\drmp3
      return: audio.dr_mp3\drmp3_uint64
      run:
          return: audio.dr_mp3\drmp3_get_mp3_frame_count(pMP3)
  ```

  При вызове `run` получим значение типа `drmp3_uint64`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [dr_mp3.h:4785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-4785) · [LMX adapter: audio.lm2:2648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2648)

  Источник: [dr_mp3.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-519) · [LMX adapter: audio.lm2:2648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2648) · [dr_mp3.h:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-523) · [LMX adapter: audio.lm2:2648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2648)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_3af2fcdadc405762).

  <a id="reading-method-capi_3af2fcdadc405762"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.drmp3_get_pcm_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L2663)

  Вычисляет общее количество frame PCM в stream MP3. Невозможно использовать для бесконечных stream, таких как интернет-радио. Следует считать подсказкой. Ненадежно для некорректных stream. Работает в линейном времени. В случае ошибки возвращает 0.

  **Форма вызова [`drmp3_get_pcm_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L2663):**

  ```lm2
  audio.dr_mp3\drmp3_get_pcm_frame_count(input_pMP3)
  ```

  **Реализация в заголовке:** [dr_mp3.h:4751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-4751) · [LMX adapter: audio.lm2:2648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2648)

  Источник: [dr_mp3.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-513) · [LMX adapter: audio.lm2:2648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2648) · [dr_mp3.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-517) · [LMX adapter: audio.lm2:2648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2648)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_d184673810071299).

  <a id="reading-method-capi_d184673810071299"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.drmp3_init`](../../docs/core_catalog/bindings/audio.lm2#L2506)

  Инициализирует декодер MP3.

  **Форма вызова [`drmp3_init`](../../docs/core_catalog/bindings/audio.lm2#L2506):**

  ```lm2
  audio.dr_mp3\drmp3_init(input_pMP3 input_onRead input_onSeek input_onTell input_onMeta input_pUserData input_pAllocationCallbacks)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  onRead    [in]           function, вызываемая, когда данные необходимо прочитать с клиента.
  onSeek    [in]           function, вызываемая при необходимости перемещения позиции чтения клиентских данных.
  onTell    [in]           function, вызываемая, когда необходимо получить позицию чтения клиентских данных.
  pUserData [in, необязательно] pointer на данные, определенные приложением, которые будут переданы в onRead и onSeek.

  Возвращает true в случае успеха; ложь в противном случае.

  Закройте loader с помощью drmp3_uninit().

  См. также: drmp3_init_file(), drmp3_init_memory(), drmp3_uninit()

  </details>

  **Реализация в заголовке:** [dr_mp3.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-3463) · [LMX adapter: audio.lm2:2487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2487)

  Источник: [dr_mp3.h:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-445) · [LMX adapter: audio.lm2:2487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2487) · [dr_mp3.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-459) · [LMX adapter: audio.lm2:2487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2487)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_e085bfdfad662f72).

  <a id="reading-method-capi_e085bfdfad662f72"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.drmp3_init_file`](../../docs/core_catalog/bindings/audio.lm2#L2409)

  **Форма вызова [`drmp3_init_file`](../../docs/core_catalog/bindings/audio.lm2#L2409):**

  ```lm2
  audio.dr_mp3\drmp3_init_file(input_pMP3 input_pFilePath input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_mp3.h:4237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-4237) · [LMX adapter: audio.lm2:2399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2399)

  Источник: [dr_mp3.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-483) · [LMX adapter: audio.lm2:2399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2399)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_4e5b4cd0e49f2b71).

  <a id="reading-method-capi_4e5b4cd0e49f2b71"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.drmp3_init_file_w`](../../docs/core_catalog/bindings/audio.lm2#L2482)

  **Форма вызова [`drmp3_init_file_w`](../../docs/core_catalog/bindings/audio.lm2#L2482):**

  ```lm2
  audio.dr_mp3\drmp3_init_file_w(input_pMP3 input_pFilePath input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_mp3.h:4242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-4242) · [LMX adapter: audio.lm2:2472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2472)

  Источник: [dr_mp3.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-484) · [LMX adapter: audio.lm2:2472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2472)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_e2badf4fd026a58a).

  <a id="reading-method-capi_e2badf4fd026a58a"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.drmp3_init_file_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L2394)

  Инициализирует декодер MP3 из файла.

  **Форма вызова [`drmp3_init_file_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L2394):**

  ```lm2
  audio.dr_mp3\drmp3_init_file_with_metadata(input_pMP3 input_pFilePath input_onMeta input_pUserDataMeta input_pAllocationCallbacks)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Он удерживает внутренний object FILE до вызова drmp3_uninit(). Имейте это в виду, если вы кэшируете object drmp3, поскольку операционная система может ограничить количество file handle, которые приложение может открыть в любой момент времени.

  </details>

  **Реализация в заголовке:** [dr_mp3.h:4189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-4189) · [LMX adapter: audio.lm2:2379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2379)

  Источник: [dr_mp3.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-473) · [LMX adapter: audio.lm2:2379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2379) · [dr_mp3.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-480) · [LMX adapter: audio.lm2:2379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2379)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_3c59bd94c51fe71e).

  <a id="reading-method-capi_3c59bd94c51fe71e"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.drmp3_init_file_with_metadata_w`](../../docs/core_catalog/bindings/audio.lm2#L2467)

  **Форма вызова [`drmp3_init_file_with_metadata_w`](../../docs/core_catalog/bindings/audio.lm2#L2467):**

  ```lm2
  audio.dr_mp3\drmp3_init_file_with_metadata_w(input_pMP3 input_pFilePath input_onMeta input_pUserDataMeta input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_mp3.h:4213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-4213) · [LMX adapter: audio.lm2:2453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2453)

  Источник: [dr_mp3.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-481) · [LMX adapter: audio.lm2:2453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2453)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_f2e026c539af0c54).

  <a id="reading-method-capi_f2e026c539af0c54"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.drmp3_init_memory`](../../docs/core_catalog/bindings/audio.lm2#L2448)

  **Форма вызова [`drmp3_init_memory`](../../docs/core_catalog/bindings/audio.lm2#L2448):**

  ```lm2
  audio.dr_mp3\drmp3_init_memory(input_pMP3 input_pData input_dataSize input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_mp3.h:3573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-3573) · [LMX adapter: audio.lm2:2436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2436)

  Источник: [dr_mp3.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-470) · [LMX adapter: audio.lm2:2436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2436)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_71510c3f6821670c).

  <a id="reading-method-capi_71510c3f6821670c"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.drmp3_init_memory_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L2431)

  Инициализирует декодер MP3 из блока memory.

  **Форма вызова [`drmp3_init_memory_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L2431):**

  ```lm2
  audio.dr_mp3\drmp3_init_memory_with_metadata(input_pMP3 input_pData input_dataSize input_onMeta input_pUserDataMeta input_pAllocationCallbacks)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это не создает копию данных. Приложение должно гарантировать, что buffer остается действительным в течение всего времени существования object drmp3.

  buffer должен содержать содержимое всего файла MP3.

  </details>

  **Реализация в заголовке:** [dr_mp3.h:3538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-3538) · [LMX adapter: audio.lm2:2414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2414)

  Источник: [dr_mp3.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-461) · [LMX adapter: audio.lm2:2414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2414) · [dr_mp3.h:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-469) · [LMX adapter: audio.lm2:2414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2414)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_dbbf5f7627f74072).

  <a id="reading-method-capi_dbbf5f7627f74072"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.drmp3_malloc`](../../docs/core_catalog/bindings/audio.lm2#L2634)

  Выделяет блок memory в heap.

  **Форма вызова [`drmp3_malloc`](../../docs/core_catalog/bindings/audio.lm2#L2634):**

  ```lm2
  audio.dr_mp3\drmp3_malloc(input_sz input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_mp3.h:5150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-5150) · [LMX adapter: audio.lm2:2625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2625)

  Источник: [dr_mp3.h:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-573) · [LMX adapter: audio.lm2:2625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2625) · [dr_mp3.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-576) · [LMX adapter: audio.lm2:2625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2625)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_72b8288581f542a9).

  <a id="reading-method-capi_72b8288581f542a9"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.drmp3_open_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2361)

  Открывает и декодирует весь stream MP3 как одну операцию.

  **Форма вызова [`drmp3_open_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2361):**

  ```lm2
  audio.dr_mp3\drmp3_open_and_read_pcm_frames_f32(input_onRead input_onSeek input_onTell input_pUserData input_pConfig input_pTotalFrameCount input_pAllocationCallbacks)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  На выходе pConfig будет получено количество каналов и частота дискретизации stream.

  Освободите возвращенный pointer с помощью drmp3_free().

  </details>

  **Реализация в заголовке:** [dr_mp3.h:5086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-5086) · [LMX adapter: audio.lm2:2342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2342)

  Источник: [dr_mp3.h:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-555) · [LMX adapter: audio.lm2:2342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2342) · [dr_mp3.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-562) · [LMX adapter: audio.lm2:2342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2342)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_a73287fd983ed9d4).

  <a id="reading-method-capi_a73287fd983ed9d4"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.drmp3_open_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2338)

  **Форма вызова [`drmp3_open_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2338):**

  ```lm2
  audio.dr_mp3\drmp3_open_and_read_pcm_frames_s16(input_onRead input_onSeek input_onTell input_pUserData input_pConfig input_pTotalFrameCount input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_mp3.h:5096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-5096) · [LMX adapter: audio.lm2:2320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2320)

  Источник: [dr_mp3.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-563) · [LMX adapter: audio.lm2:2320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2320)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_467d2b60e547912c).

  <a id="reading-method-capi_467d2b60e547912c"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.drmp3_open_file_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2264)

  **Форма вызова [`drmp3_open_file_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2264):**

  ```lm2
  audio.dr_mp3\drmp3_open_file_and_read_pcm_frames_f32(input_filePath input_pConfig input_pTotalFrameCount input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_mp3.h:5129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-5129) · [LMX adapter: audio.lm2:2252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2252)

  Источник: [dr_mp3.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-569) · [LMX adapter: audio.lm2:2252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2252)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_3b890ca4e6169b3e).

  <a id="reading-method-capi_3b890ca4e6169b3e"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.drmp3_open_file_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2248)

  **Форма вызова [`drmp3_open_file_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2248):**

  ```lm2
  audio.dr_mp3\drmp3_open_file_and_read_pcm_frames_s16(input_filePath input_pConfig input_pTotalFrameCount input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_mp3.h:5139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-5139) · [LMX adapter: audio.lm2:2236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2236)

  Источник: [dr_mp3.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-570) · [LMX adapter: audio.lm2:2236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2236)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_fb5ea65dcbaa74b6).

  <a id="reading-method-capi_fb5ea65dcbaa74b6"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.drmp3_open_memory_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2315)

  **Форма вызова [`drmp3_open_memory_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2315):**

  ```lm2
  audio.dr_mp3\drmp3_open_memory_and_read_pcm_frames_f32(input_pData input_dataSize input_pConfig input_pTotalFrameCount input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_mp3.h:5107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-5107) · [LMX adapter: audio.lm2:2301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2301)

  Источник: [dr_mp3.h:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-565) · [LMX adapter: audio.lm2:2301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2301)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_96123dd58c6e46f8).

  <a id="reading-method-capi_96123dd58c6e46f8"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.drmp3_open_memory_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2297)

  **Форма вызова [`drmp3_open_memory_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2297):**

  ```lm2
  audio.dr_mp3\drmp3_open_memory_and_read_pcm_frames_s16(input_pData input_dataSize input_pConfig input_pTotalFrameCount input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_mp3.h:5117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-5117) · [LMX adapter: audio.lm2:2283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2283)

  Источник: [dr_mp3.h:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-566) · [LMX adapter: audio.lm2:2283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2283)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_6f5de296d84f8864).

  <a id="reading-method-capi_6f5de296d84f8864"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.drmp3_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2568)

  Считывает frame PCM в виде чередующихся bit 32 IEEE с плавающей запятой PCM.

  **Форма вызова [`drmp3_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2568):**

  ```lm2
  audio.dr_mp3\drmp3_read_pcm_frames_f32(input_pMP3 input_framesToRead input_pBufferOut)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что framesToRead указывает количество frame PCM для чтения, _not_ — количество frame MP3.

  </details>

  **Реализация в заголовке:** [dr_mp3.h:4404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-4404) · [LMX adapter: audio.lm2:2557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2557)

  Источник: [dr_mp3.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-492) · [LMX adapter: audio.lm2:2557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2557) · [dr_mp3.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-497) · [LMX adapter: audio.lm2:2557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2557)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_fceecda4040169b4).

  <a id="reading-method-capi_fceecda4040169b4"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.drmp3_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2552)

  Считывает frame PCM как чередующиеся signed 16-битные integer PCM.

  **Форма вызова [`drmp3_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2552):**

  ```lm2
  audio.dr_mp3\drmp3_read_pcm_frames_s16(input_pMP3 input_framesToRead input_pBufferOut)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что framesToRead указывает количество frame PCM для чтения, _not_ — количество frame MP3.

  </details>

  **Реализация в заголовке:** [dr_mp3.h:4441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-4441) · [LMX adapter: audio.lm2:2541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2541)

  Источник: [dr_mp3.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-499) · [LMX adapter: audio.lm2:2541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2541) · [dr_mp3.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-504) · [LMX adapter: audio.lm2:2541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2541)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_3ebdcf0c906fed1a).

  <a id="reading-method-capi_3ebdcf0c906fed1a"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.drmp3_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L2536)

  Ищет определенный frame.

  **Форма вызова [`drmp3_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L2536):**

  ```lm2
  audio.dr_mp3\drmp3_seek_to_pcm_frame(input_pMP3 input_frameIndex)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что это _not_ frame MP3, а скорее frame PCM.

  </details>

  **Реализация в заголовке:** [dr_mp3.h:4672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-4672) · [LMX adapter: audio.lm2:2527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2527)

  Источник: [dr_mp3.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-506) · [LMX adapter: audio.lm2:2527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2527) · [dr_mp3.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-511) · [LMX adapter: audio.lm2:2527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2527)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_1b35f3dee35d54f1).

  <a id="reading-method-capi_1b35f3dee35d54f1"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.drmp3_uninit`](../../docs/core_catalog/bindings/audio.lm2#L2672)

  Деинициализирует декодер MP3.

  **Форма вызова [`drmp3_uninit`](../../docs/core_catalog/bindings/audio.lm2#L2672):**

  ```lm2
  audio.dr_mp3\drmp3_uninit(input_pMP3)
  ```

  **Реализация в заголовке:** [dr_mp3.h:4248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-4248) · [LMX adapter: audio.lm2:2667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2667)

  Источник: [dr_mp3.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-487) · [LMX adapter: audio.lm2:2667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2667) · [dr_mp3.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-490) · [LMX adapter: audio.lm2:2667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2667)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_a101fa4df106c49e).

  <a id="reading-method-capi_a101fa4df106c49e"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.drmp3_version`](../../docs/core_catalog/bindings/audio.lm2#L2684)

  Конец встроенного

  **Форма вызова [`drmp3_version`](../../docs/core_catalog/bindings/audio.lm2#L2684):**

  ```lm2
  audio.dr_mp3\drmp3_version(input_pMajor input_pMinor input_pRevision)
  ```

  **Реализация в заголовке:** [dr_mp3.h:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-604) · [LMX adapter: audio.lm2:2677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2677)

  Источник: [dr_mp3.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-238) · [LMX adapter: audio.lm2:2677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2677) · [dr_mp3.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-241) · [LMX adapter: audio.lm2:2677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2677)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_9d5683221e476793).

  <a id="reading-method-capi_9d5683221e476793"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.drmp3_version_string`](../../docs/core_catalog/bindings/audio.lm2#L2643)

  **Форма вызова [`drmp3_version_string`](../../docs/core_catalog/bindings/audio.lm2#L2643):**

  ```lm2
  audio.dr_mp3\drmp3_version_string()
  ```

  **Реализация в заголовке:** [dr_mp3.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-619) · [LMX adapter: audio.lm2:2638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2638)

  Источник: [dr_mp3.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-242) · [LMX adapter: audio.lm2:2638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2638)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_03e76879a2152b91).

  <a id="reading-method-capi_03e76879a2152b91"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.drmp3dec_decode_frame`](../../docs/core_catalog/bindings/audio.lm2#L2620)

  Считывает frame из декодера низкого уровня.

  **Форма вызова [`drmp3dec_decode_frame`](../../docs/core_catalog/bindings/audio.lm2#L2620):**

  ```lm2
  audio.dr_mp3\drmp3dec_decode_frame(input_dec input_mp3 input_mp3_bytes input_pcm input_info)
  ```

  **Реализация в заголовке:** [dr_mp3.h:2342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-2342) · [LMX adapter: audio.lm2:2605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2605)

  Источник: [dr_mp3.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-308) · [LMX adapter: audio.lm2:2605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2605) · [dr_mp3.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-309) · [LMX adapter: audio.lm2:2605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2605)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_decf731eafcbadf0).

  <a id="reading-method-capi_decf731eafcbadf0"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.drmp3dec_f32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L2278)

  Помощник для конвертации между f32 и s16.

  **Форма вызова [`drmp3dec_f32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L2278):**

  ```lm2
  audio.dr_mp3\drmp3dec_f32_to_s16(input_in input_out input_num_samples)
  ```

  **Реализация в заголовке:** [dr_mp3.h:2440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-2440) · [LMX adapter: audio.lm2:2269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2269)

  Источник: [dr_mp3.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-311) · [LMX adapter: audio.lm2:2269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2269) · [dr_mp3.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-312) · [LMX adapter: audio.lm2:2269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2269)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_bca8f284b0f812cd).

  <a id="reading-method-capi_bca8f284b0f812cd"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

  <a id="scenario-more_systems_mp3_pcm_quantize"></a>
  **Перевести звуковые отсчёты в 16-битный PCM**

  Преобразуем плавающие отсчёты от −1 до 1 в целые отсчёты PCM. PCM хранит амплитуду каждого момента времени без сжатия.

  ```lm3
  include: "../bindings/audio.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsMp3PcmQuantize:
      return: int
      run:
          samples :[]float [-1.0, -0.5, 0.0, 0.5, 1.0]
          pcm :[5]short
          audio.dr_mp3\drmp3dec_f32_to_s16(@samples[0] @pcm[0] 5)
          standard.assert(pcm[0] = -32768 && pcm[1] = -16384 && pcm[2] = 0)
          standard.assert(pcm[3] = 16384 && pcm[4] = 32767)
          standard.puts("PCM16 = -32768, -16384, 0, 16384, 32767")
          return: 0
  ```

  Ноль остаётся нулём, крайние значения становятся −32768 и 32767, а половинные амплитуды — −16384 и 16384.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mp3_pcm_quantize.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mp3_pcm_quantize.lm3&lang=ru&ref=main#line-1)

- [`audio.drmp3dec_init`](../../docs/core_catalog/bindings/audio.lm2#L2694)

  Инициализирует декодер низкого уровня.

  **Форма вызова [`drmp3dec_init`](../../docs/core_catalog/bindings/audio.lm2#L2694):**

  ```lm2
  audio.dr_mp3\drmp3dec_init(input_dec)
  ```

  **Реализация в заголовке:** [dr_mp3.h:2337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-2337) · [LMX adapter: audio.lm2:2689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2689)

  Источник: [dr_mp3.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-305) · [LMX adapter: audio.lm2:2689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2689) · [dr_mp3.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-306) · [LMX adapter: audio.lm2:2689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2689)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_bd4b77ae672c761d).

  <a id="reading-method-capi_bd4b77ae672c761d"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.mp3dec_decode_frame`](../../docs/core_catalog/bindings/audio.lm2#L55676)

  Декодирует один frame MPEG, сначала находя следующий frame и пропуская любой начальный мусор или тег ID3v2.

  **Результат:** количество выборок PCM на канал или 0 при ошибке/EOF

  **Форма вызова [`mp3dec_decode_frame`](../../docs/core_catalog/bindings/audio.lm2#L55676):**

  ```lm2
  audio.minimp3\mp3dec_decode_frame(input_dec input_mp3 input_mp3_bytes input_pcm input_info)
  ```

  **Реализация в заголовке:** [minimp3.h:1802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3.h&lang=ru#line-1802) · [LMX adapter: audio.lm2:55660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-55660)

  Источник: [minimp3.h:1791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3.h&lang=ru#line-1791) · [LMX adapter: audio.lm2:55660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-55660) · [minimp3.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3.h&lang=ru#line-36) · [LMX adapter: audio.lm2:55660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-55660)

  [Полная справка](../../docs/core_catalog/bindings/help/media_minimp3.ru.md#method-capi_78e4e0e0ed659329).

  <a id="reading-method-capi_78e4e0e0ed659329"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.mp3dec_detect`](../../docs/core_catalog/bindings/audio.lm2#L55401)

  stdio-версии обнаружения файлов, загрузки, итерации и потоковой передачи

  **Форма вызова [`mp3dec_detect`](../../docs/core_catalog/bindings/audio.lm2#L55401):**

  ```lm2
  audio.minimp3\mp3dec_detect(input_file_name)
  ```

  **Реализация в заголовке:** [minimp3_ex.h:1429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-1429) · [LMX adapter: audio.lm2:55395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-55395)

  Источник: [minimp3_ex.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-128) · [LMX adapter: audio.lm2:55395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-55395) · [minimp3_ex.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-129) · [LMX adapter: audio.lm2:55395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-55395)

  [Полная справка](../../docs/core_catalog/bindings/help/media_minimp3.ru.md#method-capi_b313b25441d4e1f5).

  <a id="reading-method-capi_b313b25441d4e1f5"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.mp3dec_detect_buf`](../../docs/core_catalog/bindings/audio.lm2#L55452)

  определить format mp3/mpa

  **Форма вызова [`mp3dec_detect_buf`](../../docs/core_catalog/bindings/audio.lm2#L55452):**

  ```lm2
  audio.minimp3\mp3dec_detect_buf(input_buf input_buf_size)
  ```

  **Реализация в заголовке:** [minimp3_ex.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-285) · [LMX adapter: audio.lm2:55444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-55444)

  Источник: [minimp3_ex.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-111) · [LMX adapter: audio.lm2:55444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-55444) · [minimp3_ex.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-112) · [LMX adapter: audio.lm2:55444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-55444)

  [Полная справка](../../docs/core_catalog/bindings/help/media_minimp3.ru.md#method-capi_7e39e65659d399ff).

  <a id="reading-method-capi_7e39e65659d399ff"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.mp3dec_detect_cb`](../../docs/core_catalog/bindings/audio.lm2#L55616)

  **Форма вызова [`mp3dec_detect_cb`](../../docs/core_catalog/bindings/audio.lm2#L55616):**

  ```lm2
  audio.minimp3\mp3dec_detect_cb(input_io input_buf input_buf_size)
  ```

  **Реализация в заголовке:** [minimp3_ex.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-290) · [LMX adapter: audio.lm2:55607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-55607)

  Источник: [minimp3_ex.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-113) · [LMX adapter: audio.lm2:55607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-55607)

  [Полная справка](../../docs/core_catalog/bindings/help/media_minimp3.ru.md#method-capi_b5821f136a1da6ac).

  <a id="reading-method-capi_b5821f136a1da6ac"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.mp3dec_detect_w`](../../docs/core_catalog/bindings/audio.lm2#L55411)

  **Форма вызова [`mp3dec_detect_w`](../../docs/core_catalog/bindings/audio.lm2#L55411):**

  ```lm2
  audio.minimp3\mp3dec_detect_w(input_file_name)
  ```

  **Реализация в заголовке:** [minimp3_ex.h:1483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-1483) · [LMX adapter: audio.lm2:55406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-55406)

  Источник: [minimp3_ex.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-134) · [LMX adapter: audio.lm2:55406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-55406)

  [Полная справка](../../docs/core_catalog/bindings/help/media_minimp3.ru.md#method-capi_4dc354e12a705be6).

  <a id="reading-method-capi_4dc354e12a705be6"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.mp3dec_ex_close`](../../docs/core_catalog/bindings/audio.lm2#L55753)

  **Форма вызова [`mp3dec_ex_close`](../../docs/core_catalog/bindings/audio.lm2#L55753):**

  ```lm2
  audio.minimp3\mp3dec_ex_close(input_dec)
  ```

  **Реализация в заголовке — варианты исходников:** [minimp3_ex.h:1466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-1466) · [LMX adapter: audio.lm2:55748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-55748) · [minimp3_ex.h:1519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-1519) · [LMX adapter: audio.lm2:55748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-55748)

  Источник: [minimp3_ex.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-123) · [LMX adapter: audio.lm2:55748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-55748)

  [Полная справка](../../docs/core_catalog/bindings/help/media_minimp3.ru.md#method-capi_e09c6536df236407).

  <a id="reading-method-capi_e09c6536df236407"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.mp3dec_ex_open`](../../docs/core_catalog/bindings/audio.lm2#L55501)

  **Форма вызова [`mp3dec_ex_open`](../../docs/core_catalog/bindings/audio.lm2#L55501):**

  ```lm2
  audio.minimp3\mp3dec_ex_open(input_dec input_file_name input_flags)
  ```

  **Реализация в заголовке:** [minimp3_ex.h:1456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-1456) · [LMX adapter: audio.lm2:55490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-55490)

  Источник: [minimp3_ex.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-132) · [LMX adapter: audio.lm2:55490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-55490)

  [Полная справка](../../docs/core_catalog/bindings/help/media_minimp3.ru.md#method-capi_52d2135103a491db).

  <a id="reading-method-capi_52d2135103a491db"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.mp3dec_ex_open_buf`](../../docs/core_catalog/bindings/audio.lm2#L55520)

  потоковый декодер с возможностью поиска

  **Форма вызова [`mp3dec_ex_open_buf`](../../docs/core_catalog/bindings/audio.lm2#L55520):**

  ```lm2
  audio.minimp3\mp3dec_ex_open_buf(input_dec input_buf input_buf_size input_flags)
  ```

  **Реализация в заголовке:** [minimp3_ex.h:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-737) · [LMX adapter: audio.lm2:55506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-55506)

  Источник: [minimp3_ex.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-120) · [LMX adapter: audio.lm2:55506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-55506) · [minimp3_ex.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-121) · [LMX adapter: audio.lm2:55506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-55506)

  [Полная справка](../../docs/core_catalog/bindings/help/media_minimp3.ru.md#method-capi_bbb82ed76de042e8).

  <a id="reading-method-capi_bbb82ed76de042e8"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.mp3dec_ex_open_cb`](../../docs/core_catalog/bindings/audio.lm2#L55568)

  **Форма вызова [`mp3dec_ex_open_cb`](../../docs/core_catalog/bindings/audio.lm2#L55568):**

  ```lm2
  audio.minimp3\mp3dec_ex_open_cb(input_dec input_io input_flags)
  ```

  **Реализация в заголовке:** [minimp3_ex.h:1064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-1064) · [LMX adapter: audio.lm2:55557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-55557)

  Источник: [minimp3_ex.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-122) · [LMX adapter: audio.lm2:55557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-55557)

  [Полная справка](../../docs/core_catalog/bindings/help/media_minimp3.ru.md#method-capi_56c1d346c362e5a7).

  <a id="reading-method-capi_56c1d346c362e5a7"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.mp3dec_ex_open_w`](../../docs/core_catalog/bindings/audio.lm2#L55536)

  **Форма вызова [`mp3dec_ex_open_w`](../../docs/core_catalog/bindings/audio.lm2#L55536):**

  ```lm2
  audio.minimp3\mp3dec_ex_open_w(input_dec input_file_name input_flags)
  ```

  **Реализация в заголовке:** [minimp3_ex.h:1510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-1510) · [LMX adapter: audio.lm2:55525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-55525)

  Источник: [minimp3_ex.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-137) · [LMX adapter: audio.lm2:55525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-55525)

  [Полная справка](../../docs/core_catalog/bindings/help/media_minimp3.ru.md#method-capi_9bc6cfce8e6365db).

  <a id="reading-method-capi_9bc6cfce8e6365db"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.mp3dec_ex_read`](../../docs/core_catalog/bindings/audio.lm2#L55552)

  **Форма вызова [`mp3dec_ex_read`](../../docs/core_catalog/bindings/audio.lm2#L55552):**

  ```lm2
  audio.minimp3\mp3dec_ex_read(input_dec input_buf input_samples)
  ```

  **Реализация в заголовке:** [minimp3_ex.h:1037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-1037) · [LMX adapter: audio.lm2:55541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-55541)

  Источник: [minimp3_ex.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-126) · [LMX adapter: audio.lm2:55541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-55541)

  [Полная справка](../../docs/core_catalog/bindings/help/media_minimp3.ru.md#method-capi_d90207d202d0351e).

  <a id="reading-method-capi_d90207d202d0351e"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.mp3dec_ex_read_frame`](../../docs/core_catalog/bindings/audio.lm2#L55588)

  **Форма вызова [`mp3dec_ex_read_frame`](../../docs/core_catalog/bindings/audio.lm2#L55588):**

  ```lm2
  audio.minimp3\mp3dec_ex_read_frame(input_dec input_buf input_frame_info input_max_samples)
  ```

  **Реализация в заголовке:** [minimp3_ex.h:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-937) · [LMX adapter: audio.lm2:55573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-55573)

  Источник: [minimp3_ex.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-125) · [LMX adapter: audio.lm2:55573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-55573)

  [Полная справка](../../docs/core_catalog/bindings/help/media_minimp3.ru.md#method-capi_b27b07194f0c01b3).

  <a id="reading-method-capi_b27b07194f0c01b3"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.mp3dec_ex_seek`](../../docs/core_catalog/bindings/audio.lm2#L55602)

  **Форма вызова [`mp3dec_ex_seek`](../../docs/core_catalog/bindings/audio.lm2#L55602):**

  ```lm2
  audio.minimp3\mp3dec_ex_seek(input_dec input_position)
  ```

  **Реализация в заголовке:** [minimp3_ex.h:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-781) · [LMX adapter: audio.lm2:55593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-55593)

  Источник: [minimp3_ex.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-124) · [LMX adapter: audio.lm2:55593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-55593)

  [Полная справка](../../docs/core_catalog/bindings/help/media_minimp3.ru.md#method-capi_006e1e36ac88decf).

  <a id="reading-method-capi_006e1e36ac88decf"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.mp3dec_f32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L55439)

  **Форма вызова [`mp3dec_f32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L55439):**

  ```lm2
  audio.minimp3\mp3dec_f32_to_s16(input_in input_out input_num_samples)
  ```

  **Реализация в заголовке:** [minimp3.h:1899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3.h&lang=ru#line-1899) · [LMX adapter: audio.lm2:55431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-55431)

  Источник: [minimp3.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3.h&lang=ru#line-34) · [LMX adapter: audio.lm2:55431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-55431)

  [Полная справка](../../docs/core_catalog/bindings/help/media_minimp3.ru.md#method-capi_688dd86b048a6b71).

  <a id="reading-method-capi_688dd86b048a6b71"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.mp3dec_init`](../../docs/core_catalog/bindings/audio.lm2#L55762)

  **Форма вызова [`mp3dec_init`](../../docs/core_catalog/bindings/audio.lm2#L55762):**

  ```lm2
  audio.minimp3\mp3dec_init(input_dec)
  ```

  **Реализация в заголовке:** [minimp3.h:1786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3.h&lang=ru#line-1786) · [LMX adapter: audio.lm2:55758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-55758)

  Источник: [minimp3.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3.h&lang=ru#line-29) · [LMX adapter: audio.lm2:55758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-55758)

  [Полная справка](../../docs/core_catalog/bindings/help/media_minimp3.ru.md#method-capi_826d8c880af3e96c).

  <a id="reading-method-capi_826d8c880af3e96c"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

  <a id="scenario-more_systems_mp3_silent_frame"></a>
  **Декодировать бесшумный кадр MP3**

  Составим кадр MPEG-1 Layer III с частотой 44,1 кГц и нулевыми аудиоданными. Декодер получает один целый кадр из 417 байтов.

  ```lm3
  include: "../bindings/audio.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsMp3SilentFrame:
      return: int
      run:
          frame :[417]uchar
          standard.memset(@frame[0] 0 417)
          frame[0] := 0xff
          frame[1] := 0xfb
          frame[2] := 0x90
          decoder :audio.minimp3\mp3dec_t
          info :audio.minimp3\mp3dec_frame_info_t
          pcm :[2304]short
          audio.minimp3\mp3dec_init(@decoder)
          samples :int audio.minimp3\mp3dec_decode_frame(@decoder @frame[0] 417 @pcm[0] @info)
          standard.assert(samples = 1152 && info\channels = 2 && info\hz = 44100)
          standard.assert(info\frame_bytes = 417)
          i :int 0
          while: i < samples * info\channels
              standard.assert(pcm[i] = 0)
              i += 1
          standard.puts("MP3: 1152 silent stereo samples at 44100 Hz")
          return: 0
  ```

  Результат — 1152 стереоотсчёта на канал, все значения PCM равны нулю. Метаданные показывают два канала и частоту 44100 Гц.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mp3_silent_frame.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mp3_silent_frame.lm3&lang=ru&ref=main#line-1)

- [`audio.mp3dec_iterate`](../../docs/core_catalog/bindings/audio.lm2#L55426)

  **Форма вызова [`mp3dec_iterate`](../../docs/core_catalog/bindings/audio.lm2#L55426):**

  ```lm2
  audio.minimp3\mp3dec_iterate(input_file_name input_callback input_user_data)
  ```

  **Реализация в заголовке:** [minimp3_ex.h:1447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-1447) · [LMX adapter: audio.lm2:55416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-55416)

  Источник: [minimp3_ex.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-131) · [LMX adapter: audio.lm2:55416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-55416)

  [Полная справка](../../docs/core_catalog/bindings/help/media_minimp3.ru.md#method-capi_48960870eab676e3).

  <a id="reading-method-capi_48960870eab676e3"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.mp3dec_iterate_buf`](../../docs/core_catalog/bindings/audio.lm2#L55470)

  перебирать frame

  **Форма вызова [`mp3dec_iterate_buf`](../../docs/core_catalog/bindings/audio.lm2#L55470):**

  ```lm2
  audio.minimp3\mp3dec_iterate_buf(input_buf input_buf_size input_callback input_user_data)
  ```

  **Реализация в заголовке:** [minimp3_ex.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-557) · [LMX adapter: audio.lm2:55457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-55457)

  Источник: [minimp3_ex.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-117) · [LMX adapter: audio.lm2:55457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-55457) · [minimp3_ex.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-118) · [LMX adapter: audio.lm2:55457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-55457)

  [Полная справка](../../docs/core_catalog/bindings/help/media_minimp3.ru.md#method-capi_5c23372f0261e08c).

  <a id="reading-method-capi_5c23372f0261e08c"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.mp3dec_iterate_cb`](../../docs/core_catalog/bindings/audio.lm2#L55635)

  **Форма вызова [`mp3dec_iterate_cb`](../../docs/core_catalog/bindings/audio.lm2#L55635):**

  ```lm2
  audio.minimp3\mp3dec_iterate_cb(input_io input_buf input_buf_size input_callback input_user_data)
  ```

  **Реализация в заголовке:** [minimp3_ex.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-597) · [LMX adapter: audio.lm2:55621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-55621)

  Источник: [minimp3_ex.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-119) · [LMX adapter: audio.lm2:55621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-55621)

  [Полная справка](../../docs/core_catalog/bindings/help/media_minimp3.ru.md#method-capi_e2a7abe504114a0c).

  <a id="reading-method-capi_e2a7abe504114a0c"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.mp3dec_iterate_w`](../../docs/core_catalog/bindings/audio.lm2#L55485)

  **Форма вызова [`mp3dec_iterate_w`](../../docs/core_catalog/bindings/audio.lm2#L55485):**

  ```lm2
  audio.minimp3\mp3dec_iterate_w(input_file_name input_callback input_user_data)
  ```

  **Реализация в заголовке:** [minimp3_ex.h:1501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-1501) · [LMX adapter: audio.lm2:55475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-55475)

  Источник: [minimp3_ex.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-136) · [LMX adapter: audio.lm2:55475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-55475)

  [Полная справка](../../docs/core_catalog/bindings/help/media_minimp3.ru.md#method-capi_49daa7512a1cc6a1).

  <a id="reading-method-capi_49daa7512a1cc6a1"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.mp3dec_load`](../../docs/core_catalog/bindings/audio.lm2#L55655)

  **Форма вызова [`mp3dec_load`](../../docs/core_catalog/bindings/audio.lm2#L55655):**

  ```lm2
  audio.minimp3\mp3dec_load(input_dec input_file_name input_info input_progress_cb input_user_data)
  ```

  **Реализация в заголовке:** [minimp3_ex.h:1438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-1438) · [LMX adapter: audio.lm2:55640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-55640)

  Источник: [minimp3_ex.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-130) · [LMX adapter: audio.lm2:55640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-55640)

  [Полная справка](../../docs/core_catalog/bindings/help/media_minimp3.ru.md#method-capi_412788c6a4131acd).

  <a id="reading-method-capi_412788c6a4131acd"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.mp3dec_load_buf`](../../docs/core_catalog/bindings/audio.lm2#L55699)

  декодировать весь буферный блок

  **Форма вызова [`mp3dec_load_buf`](../../docs/core_catalog/bindings/audio.lm2#L55699):**

  ```lm2
  audio.minimp3\mp3dec_load_buf(input_dec input_buf input_buf_size input_info input_progress_cb input_user_data)
  ```

  **Реализация в заголовке:** [minimp3_ex.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-329) · [LMX adapter: audio.lm2:55681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-55681)

  Источник: [minimp3_ex.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-114) · [LMX adapter: audio.lm2:55681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-55681) · [minimp3_ex.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-115) · [LMX adapter: audio.lm2:55681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-55681)

  [Полная справка](../../docs/core_catalog/bindings/help/media_minimp3.ru.md#method-capi_d1c3fc89c8031670).

  <a id="reading-method-capi_d1c3fc89c8031670"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.mp3dec_load_cb`](../../docs/core_catalog/bindings/audio.lm2#L55743)

  **Форма вызова [`mp3dec_load_cb`](../../docs/core_catalog/bindings/audio.lm2#L55743):**

  ```lm2
  audio.minimp3\mp3dec_load_cb(input_dec input_io input_buf input_buf_size input_info input_progress_cb input_user_data)
  ```

  **Реализация в заголовке:** [minimp3_ex.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-334) · [LMX adapter: audio.lm2:55724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-55724)

  Источник: [minimp3_ex.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-116) · [LMX adapter: audio.lm2:55724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-55724)

  [Полная справка](../../docs/core_catalog/bindings/help/media_minimp3.ru.md#method-capi_b387f78a758f511f).

  <a id="reading-method-capi_b387f78a758f511f"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.mp3dec_load_w`](../../docs/core_catalog/bindings/audio.lm2#L55719)

  **Форма вызова [`mp3dec_load_w`](../../docs/core_catalog/bindings/audio.lm2#L55719):**

  ```lm2
  audio.minimp3\mp3dec_load_w(input_dec input_file_name input_info input_progress_cb input_user_data)
  ```

  **Реализация в заголовке:** [minimp3_ex.h:1492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-1492) · [LMX adapter: audio.lm2:55704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-55704)

  Источник: [minimp3_ex.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-135) · [LMX adapter: audio.lm2:55704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-55704)

  [Полная справка](../../docs/core_catalog/bindings/help/media_minimp3.ru.md#method-capi_09ef368158620a73).

  <a id="reading-method-capi_09ef368158620a73"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

<a id="example-capi_decf731eafcbadf0"></a>
#### Пример на LMX · `drmp3dec_decode_frame`

После `drmp3dec_init` передадим декодеру 16 нулевых байтов. Подготовим описание кадра и буфер на `DRMP3_MAX_SAMPLES_PER_FRAME` отсчётов.

```lm2
ReadMp3Frame:
    decoder :@audio.dr_mp3\drmp3dec
    const: data :@audio.dr_mp3\drmp3_uint8
    samples :@
    information :@audio.dr_mp3\drmp3dec_frame_info
    return: int
    run:
        size :int 16
        return: audio.dr_mp3\drmp3dec_decode_frame(decoder data size samples information)
```

Полного звукового кадра в этих данных нет. Функция вернёт 0, поэтому читать отсчёты из буфера нельзя.

[`drmp3dec_decode_frame`](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_decf731eafcbadf0) · [Исходные данные](../../docs/core_catalog/bindings/media_dr_mp3.help.lm2#L68) · [Проверка вызова](../../docs/core_catalog/bindings/media_dr_mp3.help.lm2#L91)

**Практические примеры**

- [Перевести звуковые отсчёты в 16-битный PCM](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#scenario-more_systems_mp3_pcm_quantize)

<a id="example-capi_7e39e65659d399ff"></a>
#### Пример на LMX · `mp3dec_detect_buf`

Попробуем определить формат по буферу из 16 нулевых байтов.

```lm2
DetectMp3:
    const: bytes :@uint8_t
    return: int
    run:
        length :size_t 16
        return: audio.minimp3\mp3dec_detect_buf(bytes length)
```

Результат −4 сообщает, что не найдено ни метки ID3, ни звукового кадра MP3. Такой буфер нельзя принять за начало записи.

[`mp3dec_detect_buf`](../../docs/core_catalog/bindings/help/media_minimp3.ru.md#method-capi_7e39e65659d399ff) · [Исходные данные](../../docs/core_catalog/bindings/media_minimp3.help.lm2#L51) · [Проверка вызова](../../docs/core_catalog/bindings/media_minimp3.help.lm2#L65)

**Практические примеры**

- [Декодировать бесшумный кадр MP3](../../docs/core_catalog/bindings/help/media_minimp3.ru.md#scenario-more_systems_mp3_silent_frame)

<a id="family-audio-buffer"></a>
### Буферы PCM

| Аргументы | Назначение и использование |
| --- | --- |
| `pAudioBuffer`, `pAudioBufferRef` | Источник PCM и его текущая позиция чтения. |
| `pFramesOut`, `frameCount` | Выходной буфер, запрошенные PCM-кадры и фактически прочитанное число кадров. |
| `loop` | Разрешает продолжить чтение с начала буфера при достижении конца. |

- [`audio.ma_audio_buffer_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43902)

  **Форма вызова [`ma_audio_buffer_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43902):**

  ```lm2
  audio.miniaudio\ma_audio_buffer_read_pcm_frames(input_pAudioBuffer input_pFramesOut input_frameCount input_loop)
  ```

  <a id="worked-capi_521a9bfbad8a2922"></a>
  **Пример на LMX · `ma_audio_buffer_read_pcm_frames`**

  В конце записи осталось 80 кадров. Подготовим место для 256 кадров и отключим повторение.

  ```lm2
  ReadTail:
      clip :@audio.miniaudio\ma_audio_buffer
      output :@
      return: audio.miniaudio\ma_uint64
      run:
          requested :audio.miniaudio\ma_uint64 256
          loop :audio.miniaudio\ma_bool32 0
          return: audio.miniaudio\ma_audio_buffer_read_pcm_frames(clip output requested loop)
  ```

  Метод вернёт 80. Остаток выходного буфера нужно заполнить отдельно, например тишиной.

  **Реализация в заголовке:** [miniaudio.h:60629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60629) · [LMX adapter: audio.lm2:43888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43888)

  Источник: [miniaudio.h:5950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5950) · [LMX adapter: audio.lm2:43888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43888) · [miniaudio.h:60629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60629) · [LMX adapter: audio.lm2:43888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43888)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_521a9bfbad8a2922).

  <a id="reading-method-capi_521a9bfbad8a2922"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_audio_buffer_ref_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43962)

  **Форма вызова [`ma_audio_buffer_ref_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43962):**

  ```lm2
  audio.miniaudio\ma_audio_buffer_ref_read_pcm_frames(input_pAudioBufferRef input_pFramesOut input_frameCount input_loop)
  ```

  **Реализация в заголовке:** [miniaudio.h:60294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60294) · [LMX adapter: audio.lm2:43948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43948)

  Источник: [miniaudio.h:5914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5914) · [LMX adapter: audio.lm2:43948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43948) · [miniaudio.h:60294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60294) · [LMX adapter: audio.lm2:43948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43948)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_79fc9e7e632c09e1).

  <a id="reading-method-capi_79fc9e7e632c09e1"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

<a id="family-audio-source"></a>
### Общий интерфейс источника

| Аргументы | Назначение и использование |
| --- | --- |
| `pDataSource` | Источник PCM и его текущая позиция чтения. |
| `pFramesOut`, `frameCount`, `pFramesRead` | Выходной буфер, запрошенные PCM-кадры и фактически прочитанное число кадров. |

- [`audio.ma_data_source_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44505)

  Должен поддерживать pFramesOut = NULL , в этом случае следует выполнить прямой поиск.

  **Форма вызова [`ma_data_source_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44505):**

  ```lm2
  audio.miniaudio\ma_data_source_read_pcm_frames(input_pDataSource input_pFramesOut input_frameCount input_pFramesRead)
  ```

  <a id="worked-capi_a52772972a3599e4"></a>
  **Пример на LMX · `ma_data_source_read_pcm_frames`**

  Прочитаем 10 миллисекунд звука при 48 000 Гц. Выделим место для 480 кадров в формате источника и отдельное поле для счётчика.

  ```lm2
  ReadChunk:
      source :@audio.miniaudio\ma_data_source
      output :@
      framesRead :@audio.miniaudio\ma_uint64
      return: audio.miniaudio\ma_result
      run:
          requested :audio.miniaudio\ma_uint64 480
          return: audio.miniaudio\ma_data_source_read_pcm_frames(source output requested framesRead)
  ```

  При полном чтении счётчик равен 480. У конца записи проверяем и код возврата, и фактическое число кадров.

  **Реализация в заголовке:** [miniaudio.h:59536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59536) · [LMX adapter: audio.lm2:44490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44490)

  Источник: [miniaudio.h:5876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5876) · [LMX adapter: audio.lm2:44490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44490) · [miniaudio.h:59536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59536) · [LMX adapter: audio.lm2:44490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44490)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a52772972a3599e4).

  <a id="reading-method-capi_a52772972a3599e4"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

<a id="family-audio-resource"></a>
### Управление ресурсами

| Аргументы | Назначение и использование |
| --- | --- |
| `pDataBuffer`, `pDataSource`, `pDataStream` | Источник PCM и его текущая позиция чтения. |
| `pFramesOut`, `frameCount`, `pFramesRead` | Выходной буфер, запрошенные PCM-кадры и фактически прочитанное число кадров. |
| `pResourceManager`, `pName`, `pData`, `format`, `channels`, `sampleRate` | При регистрации PCM задаются менеджер, имя, данные, формат, каналы и частота в Hz. |

- [`audio.ma_resource_manager_data_buffer_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47613)

  **Форма вызова [`ma_resource_manager_data_buffer_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47613):**

  ```lm2
  audio.miniaudio\ma_resource_manager_data_buffer_read_pcm_frames(input_pDataBuffer input_pFramesOut input_frameCount input_pFramesRead)
  ```

  <a id="worked-capi_790295cf67e1abf5"></a>
  **Пример на LMX · `ma_resource_manager_data_buffer_read_pcm_frames`**

  Из загруженной записи прочитаем первые 128 кадров. Буфер вывода вмещает этот объём с учётом всех каналов.

  ```lm2
  ReadIntro:
      clip :@audio.miniaudio\ma_resource_manager_data_buffer
      output :@
      count :@audio.miniaudio\ma_uint64
      return: audio.miniaudio\ma_result
      run:
          request :audio.miniaudio\ma_uint64 128
          return: audio.miniaudio\ma_resource_manager_data_buffer_read_pcm_frames(clip output request count)
  ```

  При успехе в count записано число прочитанных кадров. Следующее чтение продолжится с новой позиции.

  **Реализация в заголовке:** [miniaudio.h:71635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71635) · [LMX adapter: audio.lm2:47599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47599)

  Источник: [miniaudio.h:10579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10579) · [LMX adapter: audio.lm2:47599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47599) · [miniaudio.h:71635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71635) · [LMX adapter: audio.lm2:47599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47599)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_790295cf67e1abf5).

  <a id="reading-method-capi_790295cf67e1abf5"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_resource_manager_data_source_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47715)

  **Форма вызова [`ma_resource_manager_data_source_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47715):**

  ```lm2
  audio.miniaudio\ma_resource_manager_data_source_read_pcm_frames(input_pDataSource input_pFramesOut input_frameCount input_pFramesRead)
  ```

  **Реализация в заголовке:** [miniaudio.h:72868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72868) · [LMX adapter: audio.lm2:47701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47701)

  Источник: [miniaudio.h:10610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10610) · [LMX adapter: audio.lm2:47701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47701) · [miniaudio.h:72868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72868) · [LMX adapter: audio.lm2:47701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47701)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_b68ccfc5a649d700).

  <a id="reading-method-capi_b68ccfc5a649d700"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_resource_manager_data_stream_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47817)

  **Форма вызова [`ma_resource_manager_data_stream_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47817):**

  ```lm2
  audio.miniaudio\ma_resource_manager_data_stream_read_pcm_frames(input_pDataStream input_pFramesOut input_frameCount input_pFramesRead)
  ```

  **Реализация в заголовке:** [miniaudio.h:72478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72478) · [LMX adapter: audio.lm2:47803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47803)

  Источник: [miniaudio.h:10594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10594) · [LMX adapter: audio.lm2:47803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47803) · [miniaudio.h:72478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72478) · [LMX adapter: audio.lm2:47803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47803)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_95f0b9656a4f556e).

  <a id="reading-method-capi_95f0b9656a4f556e"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_resource_manager_register_decoded_data`](../../docs/core_catalog/bindings/audio.lm2#L47307)

  Не копирует. Увеличивает reference count, если он уже существует, и возвращает MA_SUCCESS.

  **Форма вызова [`ma_resource_manager_register_decoded_data`](../../docs/core_catalog/bindings/audio.lm2#L47307):**

  ```lm2
  audio.miniaudio\ma_resource_manager_register_decoded_data(input_pResourceManager input_pName input_pData input_frameCount input_format input_channels input_sampleRate)
  ```

  **Реализация в заголовке:** [miniaudio.h:71974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71974) · [LMX adapter: audio.lm2:47287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47287)

  Источник: [miniaudio.h:10564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10564) · [LMX adapter: audio.lm2:47287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47287) · [miniaudio.h:71974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71974) · [LMX adapter: audio.lm2:47287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47287)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_ead7284cebdfbfae).

  <a id="reading-method-capi_ead7284cebdfbfae"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_resource_manager_register_decoded_data_w`](../../docs/core_catalog/bindings/audio.lm2#L47464)

  **Форма вызова [`ma_resource_manager_register_decoded_data_w`](../../docs/core_catalog/bindings/audio.lm2#L47464):**

  ```lm2
  audio.miniaudio\ma_resource_manager_register_decoded_data_w(input_pResourceManager input_pName input_pData input_frameCount input_format input_channels input_sampleRate)
  ```

  **Реализация в заголовке:** [miniaudio.h:71979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71979) · [LMX adapter: audio.lm2:47445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47445)

  Источник: [miniaudio.h:10565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10565) · [LMX adapter: audio.lm2:47445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47445) · [miniaudio.h:71979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71979) · [LMX adapter: audio.lm2:47445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47445)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_50c0cff205c65dc1).

  <a id="reading-method-capi_50c0cff205c65dc1"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
