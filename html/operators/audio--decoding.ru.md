# Чтение и декодирование

Чтение и декодирование — библиотеки cute_sound, dr_flac, dr_mp3, dr_wav, miniaudio, minimp3 и SDL 3.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio`.

Декодер получает сжатые байты из памяти, файла или методов чтения и записывает PCM в выходной буфер. Число возвращённых кадров показывает фактически полученный объём; следующее чтение продолжает работу с состоянием того же декодера.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cute_sound | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L918) | Загрузка звуковых источников, воспроизведение и микширование через объекты движка. |
| dr_flac | [Справка](../../docs/core_catalog/bindings/media_dr_flac.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L1522) | Декодирование FLAC из явных потоков или памяти. |
| dr_mp3 | [Справка](../../docs/core_catalog/bindings/media_dr_mp3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L2314) | Декодирование MPEG-аудиокадров с явным состоянием декодера и PCM-буфером вызывающего. |
| dr_wav | [Справка](../../docs/core_catalog/bindings/media_dr_wav.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L3016) | Чтение и запись WAV и преобразование упакованных отсчётов независимо от порядка байтов платформы. |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L40562) | Создание аудиоустройств и обработка PCM с явным владением. |
| minimp3 | [Справка](../../docs/core_catalog/bindings/media_minimp3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/media_minimp3.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L56770) | Обнаружение и декодирование MPEG-аудио из явных буферов памяти или потоков. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L58765) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`audio\ma_decoding_backend_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43248)

  **Форма вызова [`ma_decoding_backend_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43248):**

  ```lm2
  audio\miniaudio\ma_decoding_backend_config_init(input_preferredFormat input_seekPointCount)
  ```

  **Реализация в заголовке:** [miniaudio.h:63087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-63087) · [Адаптер LMX: audio.lm2:43240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43240)

  Источник: [miniaudio.h:9967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9967) · [Адаптер LMX: audio.lm2:43240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43240) · [miniaudio.h:63087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-63087) · [Адаптер LMX: audio.lm2:43240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43240)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_96dc4eaa8fa25a04).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_decode_file`](../../docs/core_catalog/bindings/audio.lm2#L42986)

  **Форма вызова [`ma_decode_file`](../../docs/core_catalog/bindings/audio.lm2#L42986):**

  ```lm2
  audio\miniaudio\ma_decode_file(input_pFilePath input_pConfig input_pFrameCountOut input_ppPCMFramesOut)
  ```

  **Реализация в заголовке:** [miniaudio.h:68015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68015) · [Адаптер LMX: audio.lm2:42973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42973)

  Источник: [miniaudio.h:10120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10120) · [Адаптер LMX: audio.lm2:42973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42973) · [miniaudio.h:10011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10011) · [Адаптер LMX: audio.lm2:42973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42973)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_91b60f0ddd265fcb).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_decode_from_vfs`](../../docs/core_catalog/bindings/audio.lm2#L52423)

  Помощник для открытия и декодирования файла в выделенный в heap блок memory. Освободите возвращенный pointer с помощью ma_free(). При вводе pConfig должно быть установлено то, что вы хотите. На выходе будет установлено то, что вы получили.

  **Форма вызова [`ma_decode_from_vfs`](../../docs/core_catalog/bindings/audio.lm2#L52423):**

  ```lm2
  audio\miniaudio\ma_decode_from_vfs(input_pVFS input_pFilePath input_pConfig input_pFrameCountOut input_ppPCMFramesOut)
  ```

  **Реализация в заголовке:** [miniaudio.h:67990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-67990) · [Адаптер LMX: audio.lm2:52405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52405)

  Источник: [miniaudio.h:10115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10115) · [Адаптер LMX: audio.lm2:52405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52405) · [miniaudio.h:10119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10119) · [Адаптер LMX: audio.lm2:52405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52405)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a348ed08f04d9605).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_decode_memory`](../../docs/core_catalog/bindings/audio.lm2#L43095)

  **Форма вызова [`ma_decode_memory`](../../docs/core_catalog/bindings/audio.lm2#L43095):**

  ```lm2
  audio\miniaudio\ma_decode_memory(input_pData input_dataSize input_pConfig input_pFrameCountOut input_ppPCMFramesOut)
  ```

  **Реализация в заголовке:** [miniaudio.h:68020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68020) · [Адаптер LMX: audio.lm2:43080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43080)

  Источник: [miniaudio.h:10121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10121) · [Адаптер LMX: audio.lm2:43080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43080) · [miniaudio.h:68020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68020) · [Адаптер LMX: audio.lm2:43080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43080)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f5901d21eedef23b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_decoder_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43335)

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

  **Форма вызова [`ma_decoder_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43335):**

  ```lm2
  audio\miniaudio\ma_decoder_config_init(input_outputFormat input_outputChannels input_outputSampleRate)
  ```

  **Реализация в заголовке:** [miniaudio.h:63099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-63099) · [Адаптер LMX: audio.lm2:43327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43327)

  Источник: [miniaudio.h:10049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10049) · [Адаптер LMX: audio.lm2:43327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43327) · [simple_mixing.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fsimple_mixing.c&lang=ru#line-129)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_20b67e7955ddb3b7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_decoder_config_init_default`](../../docs/core_catalog/bindings/audio.lm2#L52801)

  **Форма вызова [`ma_decoder_config_init_default`](../../docs/core_catalog/bindings/audio.lm2#L52801):**

  ```lm2
  audio\miniaudio\ma_decoder_config_init_default()
  ```

  **Реализация в заголовке:** [miniaudio.h:63114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-63114) · [Адаптер LMX: audio.lm2:52796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52796)

  Источник: [miniaudio.h:10050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10050) · [Адаптер LMX: audio.lm2:52796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52796)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_46eb0b0aa08e46d6).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_decoder_get_available_frames`](../../docs/core_catalog/bindings/audio.lm2#L47784)

  Получает количество frame, которые можно прочитать до достижения конца.

  **Форма вызова [`ma_decoder_get_available_frames`](../../docs/core_catalog/bindings/audio.lm2#L47784):**

  ```lm2
  audio\miniaudio\ma_decoder_get_available_frames(input_pDecoder input_pAvailableFrames)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это вызывает `ma_decoder_get_length_in_pcm_frames()`, поэтому вам необходимо знать правила для этой function, в частности, следить за тем, чтобы вы не вызывали ее в stream неопределенной длины, таких как интернет-радио.

  Если общую длину декодера невозможно получить, например, в случае с декодерами Vorbis, будет возвращен `MA_NOT_IMPLEMENTED`.

  </details>

  **Реализация в заголовке:** [miniaudio.h:67881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-67881) · [Адаптер LMX: audio.lm2:47775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47775)

  Источник: [miniaudio.h:10104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10104) · [Адаптер LMX: audio.lm2:47775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47775) · [miniaudio.h:10113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10113) · [Адаптер LMX: audio.lm2:47775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47775)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8f2313698877c114).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_decoder_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47797)

  Получает текущую позицию курсора чтения в frame PCM.

  **Форма вызова [`ma_decoder_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47797):**

  ```lm2
  audio\miniaudio\ma_decoder_get_cursor_in_pcm_frames(input_pDecoder input_pCursor)
  ```

  **Реализация в заголовке:** [miniaudio.h:67825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-67825) · [Адаптер LMX: audio.lm2:47788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47788)

  Источник: [miniaudio.h:10083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10083) · [Адаптер LMX: audio.lm2:47788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47788) · [miniaudio.h:10086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10086) · [Адаптер LMX: audio.lm2:47788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47788)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f91692c53f2c7b62).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_decoder_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L47770)

  Получает format выходных данных декодера.

  **Форма вызова [`ma_decoder_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L47770):**

  ```lm2
  audio\miniaudio\ma_decoder_get_data_format(input_pDecoder input_pFormat input_pChannels input_pSampleRate input_pChannelMap input_channelMapCap)
  ```

  **Реализация в заголовке:** [miniaudio.h:67800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-67800) · [Адаптер LMX: audio.lm2:47754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47754)

  Источник: [miniaudio.h:10078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10078) · [Адаптер LMX: audio.lm2:47754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47754) · [miniaudio.h:10081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10081) · [Адаптер LMX: audio.lm2:47754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47754)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_05d1a92e63d6736c).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_decoder_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47810)

  Получает длину декодера в frame PCM.

  **Форма вызова [`ma_decoder_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47810):**

  ```lm2
  audio\miniaudio\ma_decoder_get_length_in_pcm_frames(input_pDecoder input_pLength)
  ```

  <a id="worked-capi_f6ef15ef3ff2a9e5"></a>
  **Пример на LMX · `ma_decoder_get_length_in_pcm_frames`**

  Декодер читает WAV с 16 000 кадрами в секунду. Запись длится три секунды. Передадим место для числа декодированных кадров.

  ```lm2
  DecodedLength:
      @audio\miniaudio\ma_decoder: decoder
      @audio\miniaudio\ma_uint64: frames
      return: audio\miniaudio\ma_result
      run:
          return: audio\miniaudio\ma_decoder_get_length_in_pcm_frames(decoder frames)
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

  **Реализация в заголовке:** [miniaudio.h:67842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-67842) · [Адаптер LMX: audio.lm2:47801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47801)

  Источник: [miniaudio.h:10088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10088) · [Адаптер LMX: audio.lm2:47801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47801) · [miniaudio.h:10102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10102) · [Адаптер LMX: audio.lm2:47801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47801)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f6ef15ef3ff2a9e5).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_decoder_init`](../../docs/core_catalog/bindings/audio.lm2#L43162)

  **Форма вызова [`ma_decoder_init`](../../docs/core_catalog/bindings/audio.lm2#L43162):**

  ```lm2
  audio\miniaudio\ma_decoder_init(input_onRead input_onSeek input_pUserData input_pConfig input_pDecoder)
  ```

  **Реализация в заголовке:** [miniaudio.h:66581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-66581) · [Адаптер LMX: audio.lm2:43146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43146)

  Источник: [miniaudio.h:10052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10052) · [Адаптер LMX: audio.lm2:43146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43146) · [miniaudio.h:66581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-66581) · [Адаптер LMX: audio.lm2:43146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43146)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_2ba8b20bfd0e7977).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_decoder_init_file`](../../docs/core_catalog/bindings/audio.lm2#L42939)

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

  **Форма вызова [`ma_decoder_init_file`](../../docs/core_catalog/bindings/audio.lm2#L42939):**

  ```lm2
  audio\miniaudio\ma_decoder_init_file(input_pFilePath input_pConfig input_pDecoder)
  ```

  **Реализация в заголовке:** [miniaudio.h:67295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-67295) · [Адаптер LMX: audio.lm2:42927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42927)

  Источник: [miniaudio.h:10056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10056) · [Адаптер LMX: audio.lm2:42927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42927) · [simple_playback.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fsimple_playback.c&lang=ru#line-41)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_1cecd47770daf344).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_decoder_init_file_w`](../../docs/core_catalog/bindings/audio.lm2#L43112)

  **Форма вызова [`ma_decoder_init_file_w`](../../docs/core_catalog/bindings/audio.lm2#L43112):**

  ```lm2
  audio\miniaudio\ma_decoder_init_file_w(input_pFilePath input_pConfig input_pDecoder)
  ```

  **Реализация в заголовке:** [miniaudio.h:67437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-67437) · [Адаптер LMX: audio.lm2:43100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43100)

  Источник: [miniaudio.h:10057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10057) · [Адаптер LMX: audio.lm2:43100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43100) · [miniaudio.h:10011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10011) · [Адаптер LMX: audio.lm2:43100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43100)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_ab434cf2dc14a3ff).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_decoder_init_memory`](../../docs/core_catalog/bindings/audio.lm2#L43075)

  **Форма вызова [`ma_decoder_init_memory`](../../docs/core_catalog/bindings/audio.lm2#L43075):**

  ```lm2
  audio\miniaudio\ma_decoder_init_memory(input_pData input_dataSize input_pConfig input_pDecoder)
  ```

  **Реализация в заголовке:** [miniaudio.h:66700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-66700) · [Адаптер LMX: audio.lm2:43061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43061)

  Источник: [miniaudio.h:10053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10053) · [Адаптер LMX: audio.lm2:43061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43061) · [miniaudio.h:66700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-66700) · [Адаптер LMX: audio.lm2:43061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43061)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_0581f1c5e110282b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_decoder_init_vfs`](../../docs/core_catalog/bindings/audio.lm2#L52381)

  **Форма вызова [`ma_decoder_init_vfs`](../../docs/core_catalog/bindings/audio.lm2#L52381):**

  ```lm2
  audio\miniaudio\ma_decoder_init_vfs(input_pVFS input_pFilePath input_pConfig input_pDecoder)
  ```

  **Реализация в заголовке:** [miniaudio.h:67045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-67045) · [Адаптер LMX: audio.lm2:52366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52366)

  Источник: [miniaudio.h:10054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10054) · [Адаптер LMX: audio.lm2:52366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52366) · [miniaudio.h:10011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10011) · [Адаптер LMX: audio.lm2:52366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52366)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_899020f987b6a9a6).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_decoder_init_vfs_w`](../../docs/core_catalog/bindings/audio.lm2#L52481)

  **Форма вызова [`ma_decoder_init_vfs_w`](../../docs/core_catalog/bindings/audio.lm2#L52481):**

  ```lm2
  audio\miniaudio\ma_decoder_init_vfs_w(input_pVFS input_pFilePath input_pConfig input_pDecoder)
  ```

  **Реализация в заголовке:** [miniaudio.h:67176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-67176) · [Адаптер LMX: audio.lm2:52466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52466)

  Источник: [miniaudio.h:10055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10055) · [Адаптер LMX: audio.lm2:52466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52466) · [miniaudio.h:10011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10011) · [Адаптер LMX: audio.lm2:52466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52466)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_002ba43ed9701840).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_decoder_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47749)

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

  **Форма вызова [`ma_decoder_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47749):**

  ```lm2
  audio\miniaudio\ma_decoder_read_pcm_frames(input_pDecoder input_pFramesOut input_frameCount input_pFramesRead)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это не является thread-safe без вашей собственной синхронизации.

  </details>

  **Реализация в заголовке:** [miniaudio.h:67590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-67590) · [Адаптер LMX: audio.lm2:47732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47732)

  Источник: [miniaudio.h:10064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10064) · [Адаптер LMX: audio.lm2:47732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47732) · [miniaudio.h:10069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10069) · [Адаптер LMX: audio.lm2:47732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47732)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_b17b92db3bb2d1d9).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_decoder_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L47727)

  Ищет frame PCM на основе его абсолютного index.

  **Форма вызова [`ma_decoder_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L47727):**

  ```lm2
  audio\miniaudio\ma_decoder_seek_to_pcm_frame(input_pDecoder input_frameIndex)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это не является thread-safe без вашей собственной синхронизации.

  </details>

  **Реализация в заголовке:** [miniaudio.h:67758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-67758) · [Адаптер LMX: audio.lm2:47718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47718)

  Источник: [miniaudio.h:10071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10071) · [Адаптер LMX: audio.lm2:47718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47718) · [miniaudio.h:10076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10076) · [Адаптер LMX: audio.lm2:47718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47718)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a10f3dcaf3f9b603).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_decoder_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54203)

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

  **Форма вызова [`ma_decoder_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54203):**

  ```lm2
  audio\miniaudio\ma_decoder_uninit(input_pDecoder)
  ```

  **Реализация в заголовке:** [miniaudio.h:67563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-67563) · [Адаптер LMX: audio.lm2:54196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54196)

  Источник: [miniaudio.h:10059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10059) · [Адаптер LMX: audio.lm2:54196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54196) · [miniaudio.h:10062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10062) · [Адаптер LMX: audio.lm2:54196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54196)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_b8ccdd0c02ce05d8).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

<a id="family-audio-wav"></a>
### Данные WAV

| Аргументы | Назначение и использование |
| --- | --- |
| `pWav`, `framesToRead`, `pBufferOut` | Открытый WAV, запрошенное число PCM-кадров и выходной буфер, достаточный для всех каналов. |
| `filename`, `path`, `data`, `dataSize`, `src` | Файл, закодированный WAV в памяти или поток SDL; `dataSize` — размер в байтах. |
| `channelsOut`, `sampleRateOut`, `totalFrameCountOut` | Выходные свойства: число каналов, частота в Hz и общее число PCM-кадров. |
| `spec`, `audio_buf`, `audio_len` | SDL возвращает формат, выделенный PCM-буфер и его размер в байтах. |
| `onRead`, `onSeek`, `onTell`, `pUserData`, `pAllocationCallbacks` | Callback ввода и управления памятью; пользовательские данные передаются callback. |

- [`audio\LoadWAV`](../../docs/core_catalog/bindings/audio.lm2#L59165)

  Загружает WAV из пути к файлу.

  **Результат:** правда об успехе. `audio_buf` будет заполнен pointer на выделенный buffer, содержащий аудиоданные, а `audio_len` будет заполнен длиной этого аудиобуфера в byte.

  Эта function возвращает значение false, если файл .WAV не может быть открыт, использует неизвестный format данных или поврежден; вызовите SDL_GetError() для получения дополнительной информации.

  Когда приложение закончит работу с данными, возвращенными в `audio_buf`, оно должно вызвать SDL_free(), чтобы избавиться от них.

  **Форма вызова [`SDL_LoadWAV`](../../docs/core_catalog/bindings/audio.lm2#L59165):**

  ```lm2
  audio\sdl\LoadWAV(input_path input_spec input_audio_buf input_audio_len)
  ```

  <a id="worked-capi_0c91dc97821361fb"></a>
  **Пример на LMX · `SDL_LoadWAV`**

  Откроем файл звонка WAV. Передадим имя строкой C, место для описания формата, пустого указателя на звук и длины в байтах.

  ```lm2
  LoadChime:
      const: @char: filename
      @audio\sdl\SDL_AudioSpec: format
      @@audio\sdl\Uint8: data
      @audio\sdl\Uint32: bytes
      return: native_bool
      run:
          return: audio\sdl\LoadWAV(filename format data bytes)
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

  Источник: [SDL_audio.h:2244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-2244) · [Адаптер LMX: audio.lm2:59147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59147) · [SDL_audio.h:2278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-2278) · [Адаптер LMX: audio.lm2:59147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59147)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_0c91dc97821361fb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Документация: SDL_LoadWAV](https://wiki.libsdl.org/SDL3/SDL_LoadWAV) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\LoadWAV_IO`](../../docs/core_catalog/bindings/audio.lm2#L59405)

  Загрузите аудиоданные файла WAVE в memory.

  **Результат:** правда об успехе. `audio_buf` будет заполнен pointer на выделенный buffer, содержащий аудиоданные, а `audio_len` будет заполнен длиной этого аудиобуфера в byte.

  Эта function возвращает значение false, если файл .WAV не может быть открыт, использует неизвестный format данных или поврежден; вызовите SDL_GetError() для получения дополнительной информации.

  Когда приложение закончит работу с данными, возвращенными в `audio_buf`, оно должно вызвать SDL_free(), чтобы избавиться от них.

  **Форма вызова [`SDL_LoadWAV_IO`](../../docs/core_catalog/bindings/audio.lm2#L59405):**

  ```lm2
  audio\sdl\LoadWAV_IO(input_src input_closeio input_spec input_audio_buf input_audio_len)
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

  Источник: [SDL_audio.h:2164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-2164) · [Адаптер LMX: audio.lm2:59385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59385) · [SDL_audio.h:2242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-2242) · [Адаптер LMX: audio.lm2:59385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-59385)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e1d97068500936de).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Документация: SDL_LoadWAV_IO](https://wiki.libsdl.org/SDL3/SDL_LoadWAV_IO) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\cs_load_wav`](../../docs/core_catalog/bindings/audio.lm2#L1156)

  Загрузите файл WAV с диска или memory.

  **Форма вызова [`cs_load_wav`](../../docs/core_catalog/bindings/audio.lm2#L1156):**

  ```lm2
  audio\cute_sound\cs_load_wav(input_path input_err)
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

  **Реализация в заголовке:** [cute_sound.h:1573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1573) · [Адаптер LMX: audio.lm2:1141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1141)

  Источник: [cute_sound.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-226) · [Адаптер LMX: audio.lm2:1141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1141) · [cute_sound.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-239) · [Адаптер LMX: audio.lm2:1141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1141)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#method-capi_0e9a258fd43788d6).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_load_wav_rw`](../../docs/core_catalog/bindings/audio.lm2#L1288)

  Предоставляет возможность использовать cs_load_wav с object SDL_RWops.

  **Форма вызова [`cs_load_wav_rw`](../../docs/core_catalog/bindings/audio.lm2#L1288):**

  ```lm2
  audio\cute_sound\cs_load_wav_rw(input_context input_err)
  ```

  **Реализация в заголовке:** [cute_sound.h:1783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1783) · [Адаптер LMX: audio.lm2:1280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1280)

  Источник: [cute_sound.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-255) · [Адаптер LMX: audio.lm2:1280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1280) · [cute_sound.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-256) · [Адаптер LMX: audio.lm2:1280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1280)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#method-capi_1bd191ee30ad090b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_read_mem_wav`](../../docs/core_catalog/bindings/audio.lm2#L1178)

  **Форма вызова [`cs_read_mem_wav`](../../docs/core_catalog/bindings/audio.lm2#L1178):**

  ```lm2
  audio\cute_sound\cs_read_mem_wav(input_memory input_size input_err)
  ```

  **Реализация в заголовке:** [cute_sound.h:1592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1592) · [Адаптер LMX: audio.lm2:1161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1161)

  Источник: [cute_sound.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-240) · [Адаптер LMX: audio.lm2:1161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1161)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#method-capi_f27bdb9f5215efae).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)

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
          audio\cute_sound\cs_error_t: error
          @audio\cute_sound\cs_audio_source_t: source := audio\cute_sound\cs_read_mem_wav(@SystemsFixtures\wav[0] length(SystemsFixtures\wav) @error)
          Standard\assert(source != 0 && error = CuteSoundNative\CUTE_SOUND_ERROR_NONE())
          Standard\assert(audio\cute_sound\cs_get_sample_rate(source) = 8000 && audio\cute_sound\cs_get_channel_count(source) = 1)
          Standard\assert(audio\cute_sound\cs_get_sample_count(source) = 4)
          audio\cute_sound\cs_free_audio_source(source)
          Standard\assert(audio\cute_sound\cs_read_mem_wav(@SystemsFixtures\wav[0] 8 @error) = 0)
          Standard\assert(error = CuteSoundNative\CUTE_SOUND_ERROR_THE_FILE_IS_NOT_A_WAV_FILE())
          Standard\puts("cute_sound source: 8000 Hz, mono, 4 samples")
          return: 0
  ```

  Источник сообщает частоту 8000 Гц, один канал и четыре отсчёта. Обрезанный заголовок отвергается; успешный источник освобождается без запуска устройства.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_cute_sound_wav.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_cute_sound_wav.lm3&lang=ru&ref=main#line-1)

- [`audio\drwav_open_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L3469)

  **Форма вызова [`drwav_open_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L3469):**

  ```lm2
  audio\dr_wav\drwav_open_and_read_pcm_frames_f32(input_onRead input_onSeek input_onTell input_pUserData input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_wav.h:8332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8332) · [Адаптер LMX: audio.lm2:3448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3448)

  Источник: [dr_wav.h:1302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1302) · [Адаптер LMX: audio.lm2:3448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3448)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_f5fcd4760cf15ddf).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1302 (dr_wav: drwav_open_and_read_pcm_frames_f32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1302) · [Адаптер LMX: audio.lm2:3448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3448)

- [`audio\drwav_open_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L3495)

  Открывает и читает весь WAV-файл за одну операцию.

  **Форма вызова [`drwav_open_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L3495):**

  ```lm2
  audio\dr_wav\drwav_open_and_read_pcm_frames_s16(input_onRead input_onSeek input_onTell input_pUserData input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  return value — это выделенный в heap buffer, содержащий аудиоданные. Используйте drwav_free(), чтобы освободить buffer.

  </details>

  **Реализация в заголовке:** [dr_wav.h:8311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8311) · [Адаптер LMX: audio.lm2:3473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3473)

  Источник: [dr_wav.h:1296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1296) · [Адаптер LMX: audio.lm2:3473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3473) · [dr_wav.h:1301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1301) · [Адаптер LMX: audio.lm2:3473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3473)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_77ff4621b798a080).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1301 (dr_wav: drwav_open_and_read_pcm_frames_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1301) · [Адаптер LMX: audio.lm2:3473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3473)

- [`audio\drwav_open_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L3444)

  **Форма вызова [`drwav_open_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L3444):**

  ```lm2
  audio\dr_wav\drwav_open_and_read_pcm_frames_s32(input_onRead input_onSeek input_onTell input_pUserData input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_wav.h:8353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8353) · [Адаптер LMX: audio.lm2:3423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3423)

  Источник: [dr_wav.h:1303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1303) · [Адаптер LMX: audio.lm2:3423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3423)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_167eb6d7fe93afa5).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1303 (dr_wav: drwav_open_and_read_pcm_frames_s32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1303) · [Адаптер LMX: audio.lm2:3423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3423)

- [`audio\drwav_open_file_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L3307)

  **Форма вызова [`drwav_open_file_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L3307):**

  ```lm2
  audio\dr_wav\drwav_open_file_and_read_pcm_frames_f32(input_filename input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_wav.h:8396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8396) · [Адаптер LMX: audio.lm2:3294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3294)

  Источник: [dr_wav.h:1311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1311) · [Адаптер LMX: audio.lm2:3294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3294)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_f35251402823d34b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1311 (dr_wav: drwav_open_file_and_read_pcm_frames_f32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1311) · [Адаптер LMX: audio.lm2:3294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3294)

- [`audio\drwav_open_file_and_read_pcm_frames_f32_w`](../../docs/core_catalog/bindings/audio.lm2#L3418)

  **Форма вызова [`drwav_open_file_and_read_pcm_frames_f32_w`](../../docs/core_catalog/bindings/audio.lm2#L3418):**

  ```lm2
  audio\dr_wav\drwav_open_file_and_read_pcm_frames_f32_w(input_filename input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_wav.h:8461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8461) · [Адаптер LMX: audio.lm2:3405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3405)

  Источник: [dr_wav.h:1314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1314) · [Адаптер LMX: audio.lm2:3405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3405)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_ca17a62c788ce4c2).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1314 (dr_wav: drwav_open_file_and_read_pcm_frames_f32_w)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1314) · [Адаптер LMX: audio.lm2:3405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3405)

- [`audio\drwav_open_file_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L3290)

  Открывает и декодирует весь WAV-файл за одну операцию.

  **Форма вызова [`drwav_open_file_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L3290):**

  ```lm2
  audio\dr_wav\drwav_open_file_and_read_pcm_frames_s16(input_filename input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  return value — это выделенный в heap buffer, содержащий аудиоданные. Используйте drwav_free(), чтобы освободить buffer.

  </details>

  **Реализация в заголовке:** [dr_wav.h:8375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8375) · [Адаптер LMX: audio.lm2:3276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3276)

  Источник: [dr_wav.h:1305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1305) · [Адаптер LMX: audio.lm2:3276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3276) · [dr_wav.h:1310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1310) · [Адаптер LMX: audio.lm2:3276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3276)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_74821280f041fba7).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1310 (dr_wav: drwav_open_file_and_read_pcm_frames_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1310) · [Адаптер LMX: audio.lm2:3276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3276)

- [`audio\drwav_open_file_and_read_pcm_frames_s16_w`](../../docs/core_catalog/bindings/audio.lm2#L3401)

  **Форма вызова [`drwav_open_file_and_read_pcm_frames_s16_w`](../../docs/core_catalog/bindings/audio.lm2#L3401):**

  ```lm2
  audio\dr_wav\drwav_open_file_and_read_pcm_frames_s16_w(input_filename input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_wav.h:8440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8440) · [Адаптер LMX: audio.lm2:3388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3388)

  Источник: [dr_wav.h:1313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1313) · [Адаптер LMX: audio.lm2:3388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3388)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_c1af2b5ae0c356ca).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1313 (dr_wav: drwav_open_file_and_read_pcm_frames_s16_w)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1313) · [Адаптер LMX: audio.lm2:3388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3388)

- [`audio\drwav_open_file_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L3272)

  **Форма вызова [`drwav_open_file_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L3272):**

  ```lm2
  audio\dr_wav\drwav_open_file_and_read_pcm_frames_s32(input_filename input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_wav.h:8417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8417) · [Адаптер LMX: audio.lm2:3259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3259)

  Источник: [dr_wav.h:1312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1312) · [Адаптер LMX: audio.lm2:3259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3259)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_6052c3db8740cc7b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1312 (dr_wav: drwav_open_file_and_read_pcm_frames_s32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1312) · [Адаптер LMX: audio.lm2:3259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3259)

- [`audio\drwav_open_file_and_read_pcm_frames_s32_w`](../../docs/core_catalog/bindings/audio.lm2#L3384)

  **Форма вызова [`drwav_open_file_and_read_pcm_frames_s32_w`](../../docs/core_catalog/bindings/audio.lm2#L3384):**

  ```lm2
  audio\dr_wav\drwav_open_file_and_read_pcm_frames_s32_w(input_filename input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_wav.h:8482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8482) · [Адаптер LMX: audio.lm2:3371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3371)

  Источник: [dr_wav.h:1315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1315) · [Адаптер LMX: audio.lm2:3371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3371)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_eed503c64fe737a3).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1315 (dr_wav: drwav_open_file_and_read_pcm_frames_s32_w)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1315) · [Адаптер LMX: audio.lm2:3371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3371)

- [`audio\drwav_open_memory_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L3347)

  **Форма вызова [`drwav_open_memory_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L3347):**

  ```lm2
  audio\dr_wav\drwav_open_memory_and_read_pcm_frames_f32(input_data input_dataSize input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_wav.h:8526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8526) · [Адаптер LMX: audio.lm2:3332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3332)

  Источник: [dr_wav.h:1323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1323) · [Адаптер LMX: audio.lm2:3332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3332)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_0c84cea94cae767c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1323 (dr_wav: drwav_open_memory_and_read_pcm_frames_f32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1323) · [Адаптер LMX: audio.lm2:3332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3332)

- [`audio\drwav_open_memory_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L3328)

  Открывает и декодирует весь WAV-файл из блока memory за одну операцию.

  **Форма вызова [`drwav_open_memory_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L3328):**

  ```lm2
  audio\dr_wav\drwav_open_memory_and_read_pcm_frames_s16(input_data input_dataSize input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  return value — это выделенный в heap buffer, содержащий аудиоданные. Используйте drwav_free(), чтобы освободить buffer.

  </details>

  **Реализация в заголовке:** [dr_wav.h:8505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8505) · [Адаптер LMX: audio.lm2:3312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3312)

  Источник: [dr_wav.h:1317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1317) · [Адаптер LMX: audio.lm2:3312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3312) · [dr_wav.h:1322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1322) · [Адаптер LMX: audio.lm2:3312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3312)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_117d7d0a27773e19).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1322 (dr_wav: drwav_open_memory_and_read_pcm_frames_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1322) · [Адаптер LMX: audio.lm2:3312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3312)

- [`audio\drwav_open_memory_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L3366)

  **Форма вызова [`drwav_open_memory_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L3366):**

  ```lm2
  audio\dr_wav\drwav_open_memory_and_read_pcm_frames_s32(input_data input_dataSize input_channelsOut input_sampleRateOut input_totalFrameCountOut input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_wav.h:8547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8547) · [Адаптер LMX: audio.lm2:3351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3351)

  Источник: [dr_wav.h:1324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1324) · [Адаптер LMX: audio.lm2:3351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3351)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_913fb1d9b85f4ca0).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1324 (dr_wav: drwav_open_memory_and_read_pcm_frames_s32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1324) · [Адаптер LMX: audio.lm2:3351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3351)

- [`audio\drwav_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L3983)

  Считывает указанное количество frame PCM из файла WAV.

  **Форма вызова [`drwav_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L3983):**

  ```lm2
  audio\dr_wav\drwav_read_pcm_frames(input_pWav input_framesToRead input_pBufferOut)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Выходные данные будут иметь внутренний format файла, преобразованный в собственный byte order. Используйте drwav_read_pcm_frames_s16/f32/s32() для чтения данных в определенном format.

  Если return value меньше <framesToRead>, это означает, что достигнут конец файла или вы запросили больше frame PCM, чем может поместиться в output buffer.

  Эта function будет работать только в том случае, если выборочные данные имеют фиксированный размер и несжаты. Если вы используете сжатый format, рассмотрите возможность использования drwav_read_raw() или drwav_read_pcm_frames_s16/s32/f32().

  pBufferOut может быть NULL, и в этом случае будет выполнен поиск.

  </details>

  **Реализация в заголовке:** [dr_wav.h:6067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-6067) · [Адаптер LMX: audio.lm2:3971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3971)

  Источник: [dr_wav.h:1072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1072) · [Адаптер LMX: audio.lm2:3971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3971) · [dr_wav.h:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1086) · [Адаптер LMX: audio.lm2:3971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3971)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_3a67d69966095e3f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1086 (dr_wav: drwav_read_pcm_frames)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1086) · [Адаптер LMX: audio.lm2:3971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3971)

- [`audio\drwav_read_pcm_frames_be`](../../docs/core_catalog/bindings/audio.lm2#L3992)

  **Форма вызова [`drwav_read_pcm_frames_be`](../../docs/core_catalog/bindings/audio.lm2#L3992):**

  ```lm2
  audio\dr_wav\drwav_read_pcm_frames_be(input_pWav input_framesToRead input_pBufferOut)
  ```

  **Реализация в заголовке:** [dr_wav.h:6051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-6051) · [Адаптер LMX: audio.lm2:3971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3971)

  Источник: [dr_wav.h:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1088) · [Адаптер LMX: audio.lm2:3971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3971)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_ddb265b12d242270).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1088 (dr_wav: drwav_read_pcm_frames_be)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1088) · [Адаптер LMX: audio.lm2:3971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3971)

- [`audio\drwav_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L4088)

  Считывает фрагмент аудиоданных и преобразует его в образцы с плавающей запятой IEEE 32-bit.

  **Форма вызова [`drwav_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L4088):**

  ```lm2
  audio\dr_wav\drwav_read_pcm_frames_f32(input_pWav input_framesToRead input_pBufferOut)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  pBufferOut может быть NULL, и в этом случае будет выполнен поиск.

  Возвращает количество фактически прочитанных frame PCM.

  Если return value меньше <framesToRead>, это означает, что достигнут конец файла.

  </details>

  **Реализация в заголовке:** [dr_wav.h:7566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7566) · [Адаптер LMX: audio.lm2:4076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4076)

  Источник: [dr_wav.h:1165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1165) · [Адаптер LMX: audio.lm2:4076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4076) · [dr_wav.h:1174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1174) · [Адаптер LMX: audio.lm2:4076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4076)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_22fbebefbef5e9eb).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1174 (dr_wav: drwav_read_pcm_frames_f32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1174) · [Адаптер LMX: audio.lm2:4076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4076)

- [`audio\drwav_read_pcm_frames_f32be`](../../docs/core_catalog/bindings/audio.lm2#L4097)

  **Форма вызова [`drwav_read_pcm_frames_f32be`](../../docs/core_catalog/bindings/audio.lm2#L4097):**

  ```lm2
  audio\dr_wav\drwav_read_pcm_frames_f32be(input_pWav input_framesToRead input_pBufferOut)
  ```

  **Реализация в заголовке:** [dr_wav.h:7614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7614) · [Адаптер LMX: audio.lm2:4076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4076)

  Источник: [dr_wav.h:1176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1176) · [Адаптер LMX: audio.lm2:4076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4076)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_12f5ed0e72f48cf0).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1176 (dr_wav: drwav_read_pcm_frames_f32be)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1176) · [Адаптер LMX: audio.lm2:4076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4076)

- [`audio\drwav_read_pcm_frames_f32le`](../../docs/core_catalog/bindings/audio.lm2#L4106)

  **Форма вызова [`drwav_read_pcm_frames_f32le`](../../docs/core_catalog/bindings/audio.lm2#L4106):**

  ```lm2
  audio\dr_wav\drwav_read_pcm_frames_f32le(input_pWav input_framesToRead input_pBufferOut)
  ```

  **Реализация в заголовке:** [dr_wav.h:7604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7604) · [Адаптер LMX: audio.lm2:4076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4076)

  Источник: [dr_wav.h:1175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1175) · [Адаптер LMX: audio.lm2:4076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4076)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_90046c70917c294d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1175 (dr_wav: drwav_read_pcm_frames_f32le)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1175) · [Адаптер LMX: audio.lm2:4076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4076)

- [`audio\drwav_read_pcm_frames_le`](../../docs/core_catalog/bindings/audio.lm2#L4001)

  **Форма вызова [`drwav_read_pcm_frames_le`](../../docs/core_catalog/bindings/audio.lm2#L4001):**

  ```lm2
  audio\dr_wav\drwav_read_pcm_frames_le(input_pWav input_framesToRead input_pBufferOut)
  ```

  **Реализация в заголовке:** [dr_wav.h:6009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-6009) · [Адаптер LMX: audio.lm2:3971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3971)

  Источник: [dr_wav.h:1087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1087) · [Адаптер LMX: audio.lm2:3971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3971)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_85c25c75e85248bb).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1087 (dr_wav: drwav_read_pcm_frames_le)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1087) · [Адаптер LMX: audio.lm2:3971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3971)

- [`audio\drwav_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L4018)

  Считывает фрагмент аудиоданных и преобразует его в подписанные 16-битные сэмплы PCM.

  **Форма вызова [`drwav_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L4018):**

  ```lm2
  audio\dr_wav\drwav_read_pcm_frames_s16(input_pWav input_framesToRead input_pBufferOut)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  pBufferOut может быть NULL, и в этом случае будет выполнен поиск.

  Возвращает количество фактически прочитанных frame PCM.

  Если return value меньше <framesToRead>, это означает, что достигнут конец файла.

  </details>

  **Реализация в заголовке:** [dr_wav.h:7121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7121) · [Адаптер LMX: audio.lm2:4006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4006)

  Источник: [dr_wav.h:1130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1130) · [Адаптер LMX: audio.lm2:4006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4006) · [dr_wav.h:1139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1139) · [Адаптер LMX: audio.lm2:4006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4006)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_320367d21209cd34).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1139 (dr_wav: drwav_read_pcm_frames_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1139) · [Адаптер LMX: audio.lm2:4006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4006)

- [`audio\drwav_read_pcm_frames_s16be`](../../docs/core_catalog/bindings/audio.lm2#L4027)

  **Форма вызова [`drwav_read_pcm_frames_s16be`](../../docs/core_catalog/bindings/audio.lm2#L4027):**

  ```lm2
  audio\dr_wav\drwav_read_pcm_frames_s16be(input_pWav input_framesToRead input_pBufferOut)
  ```

  **Реализация в заголовке:** [dr_wav.h:7173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7173) · [Адаптер LMX: audio.lm2:4006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4006)

  Источник: [dr_wav.h:1141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1141) · [Адаптер LMX: audio.lm2:4006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4006)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_eea3e89123a29b8f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1141 (dr_wav: drwav_read_pcm_frames_s16be)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1141) · [Адаптер LMX: audio.lm2:4006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4006)

- [`audio\drwav_read_pcm_frames_s16le`](../../docs/core_catalog/bindings/audio.lm2#L4036)

  **Форма вызова [`drwav_read_pcm_frames_s16le`](../../docs/core_catalog/bindings/audio.lm2#L4036):**

  ```lm2
  audio\dr_wav\drwav_read_pcm_frames_s16le(input_pWav input_framesToRead input_pBufferOut)
  ```

  **Реализация в заголовке:** [dr_wav.h:7163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7163) · [Адаптер LMX: audio.lm2:4006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4006)

  Источник: [dr_wav.h:1140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1140) · [Адаптер LMX: audio.lm2:4006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4006)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_6fd5eea3255302be).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1140 (dr_wav: drwav_read_pcm_frames_s16le)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1140) · [Адаптер LMX: audio.lm2:4006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4006)

- [`audio\drwav_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L4053)

  Считывает фрагмент аудиоданных и преобразует его в подписанные 32-битные семплы PCM.

  **Форма вызова [`drwav_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L4053):**

  ```lm2
  audio\dr_wav\drwav_read_pcm_frames_s32(input_pWav input_framesToRead input_pBufferOut)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  pBufferOut может быть NULL, и в этом случае будет выполнен поиск.

  Возвращает количество фактически прочитанных frame PCM.

  Если return value меньше <framesToRead>, это означает, что достигнут конец файла.

  </details>

  **Реализация в заголовке:** [dr_wav.h:8005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8005) · [Адаптер LMX: audio.lm2:4041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4041)

  Источник: [dr_wav.h:1200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1200) · [Адаптер LMX: audio.lm2:4041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4041) · [dr_wav.h:1209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1209) · [Адаптер LMX: audio.lm2:4041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4041)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_9752ad971985c899).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1209 (dr_wav: drwav_read_pcm_frames_s32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1209) · [Адаптер LMX: audio.lm2:4041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4041)

- [`audio\drwav_read_pcm_frames_s32be`](../../docs/core_catalog/bindings/audio.lm2#L4062)

  **Форма вызова [`drwav_read_pcm_frames_s32be`](../../docs/core_catalog/bindings/audio.lm2#L4062):**

  ```lm2
  audio\dr_wav\drwav_read_pcm_frames_s32be(input_pWav input_framesToRead input_pBufferOut)
  ```

  **Реализация в заголовке:** [dr_wav.h:8053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8053) · [Адаптер LMX: audio.lm2:4041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4041)

  Источник: [dr_wav.h:1211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1211) · [Адаптер LMX: audio.lm2:4041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4041)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_db39b5f2ce2827fb).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1211 (dr_wav: drwav_read_pcm_frames_s32be)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1211) · [Адаптер LMX: audio.lm2:4041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4041)

- [`audio\drwav_read_pcm_frames_s32le`](../../docs/core_catalog/bindings/audio.lm2#L4071)

  **Форма вызова [`drwav_read_pcm_frames_s32le`](../../docs/core_catalog/bindings/audio.lm2#L4071):**

  ```lm2
  audio\dr_wav\drwav_read_pcm_frames_s32le(input_pWav input_framesToRead input_pBufferOut)
  ```

  **Реализация в заголовке:** [dr_wav.h:8043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8043) · [Адаптер LMX: audio.lm2:4041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4041)

  Источник: [dr_wav.h:1210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1210) · [Адаптер LMX: audio.lm2:4041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4041)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_6fe3860e12a2027f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1210 (dr_wav: drwav_read_pcm_frames_s32le)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1210) · [Адаптер LMX: audio.lm2:4041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4041)

- [`audio\drwav_read_raw`](../../docs/core_catalog/bindings/audio.lm2#L4495)

  Считывает необработанные аудиоданные.

  **Форма вызова [`drwav_read_raw`](../../docs/core_catalog/bindings/audio.lm2#L4495):**

  ```lm2
  audio\dr_wav\drwav_read_raw(input_pWav input_bytesToRead input_pBufferOut)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это function самого низкого уровня для чтения аудиоданных. Он просто считывает заданное количество byte необработанных данных внутренней выборки.

  Рассмотрите возможность использования drwav_read_pcm_frames_s16(), drwav_read_pcm_frames_s32() или drwav_read_pcm_frames_f32() для чтения выборочных данных в согласованном format.

  pBufferOut может быть NULL, и в этом случае будет выполнен поиск.

  Возвращает количество фактически прочитанных byte.

  </details>

  **Реализация в заголовке:** [dr_wav.h:5943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5943) · [Адаптер LMX: audio.lm2:4484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4484)

  Источник: [dr_wav.h:1057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1057) · [Адаптер LMX: audio.lm2:4484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4484) · [dr_wav.h:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1070) · [Адаптер LMX: audio.lm2:4484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4484)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_9fc407beecafe0c6).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1070 (dr_wav: drwav_read_raw)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1070) · [Адаптер LMX: audio.lm2:4484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4484)

<a id="family-audio-ogg"></a>
### Данные Ogg

| Аргументы | Назначение и использование |
| --- | --- |
| `path`, `rw`, `memory`, `size` | Источник Ogg: файл, поток SDL либо буфер `memory` размером `size` байтов. |
| `err` | Место для сообщения об ошибке; успешный вызов возвращает загруженные аудиоданные. |

- [`audio\cs_load_ogg`](../../docs/core_catalog/bindings/audio.lm2#L1149)

  Если stb_vorbis был включен *до* cute_sound, создайте несколько function для работы с файлами OGG.

  **Форма вызова [`cs_load_ogg`](../../docs/core_catalog/bindings/audio.lm2#L1149):**

  ```lm2
  audio\cute_sound\cs_load_ogg(input_path input_err)
  ```

  <a id="worked-capi_4ad2585d388c7fbc"></a>
  **Пример на LMX · `cs_load_ogg`**

  Сохраним адрес, возвращённый `cs_load_ogg`, и проверим его перед обращением к данным.

  ```lm2
  @audio\cute_sound\cs_audio_source_t: address := audio\cute_sound\cs_load_ogg(path err)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация в заголовке:** [cute_sound.h:1872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1872) · [Адаптер LMX: audio.lm2:1141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1141)

  Источник: [cute_sound.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-243) · [Адаптер LMX: audio.lm2:1141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1141) · [cute_sound.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-247) · [Адаптер LMX: audio.lm2:1141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1141)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#method-capi_4ad2585d388c7fbc).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_load_ogg_rw`](../../docs/core_catalog/bindings/audio.lm2#L1300)

  Предоставляет возможность использовать cs_load_ogg с object SDL_RWops.

  **Форма вызова [`cs_load_ogg_rw`](../../docs/core_catalog/bindings/audio.lm2#L1300):**

  ```lm2
  audio\cute_sound\cs_load_ogg_rw(input_rw input_err)
  ```

  **Реализация в заголовке:** [cute_sound.h:1884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1884) · [Адаптер LMX: audio.lm2:1292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1292)

  Источник: [cute_sound.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-260) · [Адаптер LMX: audio.lm2:1292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1292) · [cute_sound.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-261) · [Адаптер LMX: audio.lm2:1292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1292)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#method-capi_9b6f2eef056c4204).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_read_mem_ogg`](../../docs/core_catalog/bindings/audio.lm2#L1171)

  Если stb_vorbis был включен *до* cute_sound, создайте несколько function для работы с файлами OGG.

  **Форма вызова [`cs_read_mem_ogg`](../../docs/core_catalog/bindings/audio.lm2#L1171):**

  ```lm2
  audio\cute_sound\cs_read_mem_ogg(input_memory input_size input_err)
  ```

  **Реализация в заголовке:** [cute_sound.h:1799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1799) · [Адаптер LMX: audio.lm2:1161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1161)

  Источник: [cute_sound.h:1795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1795) · [Адаптер LMX: audio.lm2:1161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1161) · [cute_sound.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-248) · [Адаптер LMX: audio.lm2:1161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1161)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#method-capi_8168050afbc0dc42).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)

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

- [`audio\drflac_close`](../../docs/core_catalog/bindings/audio.lm2#L2238)

  Закрывает данный декодер FLAC.

  **Форма вызова [`drflac_close`](../../docs/core_catalog/bindings/audio.lm2#L2238):**

  ```lm2
  audio\dr_flac\drflac_close(input_pFlac)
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

  **Реализация в заголовке:** [dr_flac.h:9587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-9587) · [Адаптер LMX: audio.lm2:2233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2233)

  Источник: [dr_flac.h:877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-877) · [Адаптер LMX: audio.lm2:2233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2233) · [dr_flac.h:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-903) · [Адаптер LMX: audio.lm2:2233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2233)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_fd74c21c47a41fe2).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:903 (dr_flac: drflac_close)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-903) · [Адаптер LMX: audio.lm2:2233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2233)

- [`audio\drflac_free`](../../docs/core_catalog/bindings/audio.lm2#L2097)

  Освобождает memory, выделенную внутри dr_flac.

  **Форма вызова [`drflac_free`](../../docs/core_catalog/bindings/audio.lm2#L2097):**

  ```lm2
  audio\dr_flac\drflac_free(input_p input_pAllocationCallbacks)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите для pAllocationCallbacks тот же object, который был передан в drflac_open_*_and_read_pcm_frames_*(). . Если вы изначально передали NULL, передайте для этого NULL.

  </details>

  **Реализация в заголовке:** [dr_flac.h:12946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12946) · [Адаптер LMX: audio.lm2:2089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2089)

  Источник: [dr_flac.h:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1201) · [Адаптер LMX: audio.lm2:2089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2089) · [dr_flac.h:1206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1206) · [Адаптер LMX: audio.lm2:2089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2089)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_b8ac4e94f7c1f22e).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:1206 (dr_flac: drflac_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1206) · [Адаптер LMX: audio.lm2:2089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2089)

- [`audio\drflac_init_cuesheet_track_iterator`](../../docs/core_catalog/bindings/audio.lm2#L2113)

  Инициализирует iterator дорожки таблицы меток. Это можно использовать для перебора дорожек таблицы меток в блоке метаданных CUESHEET.

  **Форма вызова [`drflac_init_cuesheet_track_iterator`](../../docs/core_catalog/bindings/audio.lm2#L2113):**

  ```lm2
  audio\dr_flac\drflac_init_cuesheet_track_iterator(input_pIter input_trackCount input_pTrackData)
  ```

  **Реализация в заголовке:** [dr_flac.h:12999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12999) · [Адаптер LMX: audio.lm2:2102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2102)

  Источник: [dr_flac.h:1255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1255) · [Адаптер LMX: audio.lm2:2102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2102) · [dr_flac.h:1259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1259) · [Адаптер LMX: audio.lm2:2102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2102)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_9a30ab5a82f773fb).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:1259 (dr_flac: drflac_init_cuesheet_track_iterator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1259) · [Адаптер LMX: audio.lm2:2102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2102)

- [`audio\drflac_init_vorbis_comment_iterator`](../../docs/core_catalog/bindings/audio.lm2#L2203)

  Инициализирует iterator комментариев vorbis. Это можно использовать для перебора комментариев vorbis в блоке метаданных VORBIS_COMMENT.

  **Форма вызова [`drflac_init_vorbis_comment_iterator`](../../docs/core_catalog/bindings/audio.lm2#L2203):**

  ```lm2
  audio\dr_flac\drflac_init_vorbis_comment_iterator(input_pIter input_commentCount input_pComments)
  ```

  **Реализация в заголовке:** [dr_flac.h:12958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12958) · [Адаптер LMX: audio.lm2:2192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2192)

  Источник: [dr_flac.h:1216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1216) · [Адаптер LMX: audio.lm2:2192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2192) · [dr_flac.h:1220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1220) · [Адаптер LMX: audio.lm2:2192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2192)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_af1c823c0d985232).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:1220 (dr_flac: drflac_init_vorbis_comment_iterator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1220) · [Адаптер LMX: audio.lm2:2192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2192)

- [`audio\drflac_next_cuesheet_track`](../../docs/core_catalog/bindings/audio.lm2#L2129)

  Переходит к следующей дорожке таблицы Cue в данном iterator. Если возвращается DRFLAC_FALSE, это означает, что комментариев больше нет.

  **Форма вызова [`drflac_next_cuesheet_track`](../../docs/core_catalog/bindings/audio.lm2#L2129):**

  ```lm2
  audio\dr_flac\drflac_next_cuesheet_track(input_pIter input_pCuesheetTrack)
  ```

  **Реализация в заголовке:** [dr_flac.h:13009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-13009) · [Адаптер LMX: audio.lm2:2118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2118)

  Источник: [dr_flac.h:1261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1261) · [Адаптер LMX: audio.lm2:2118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2118) · [dr_flac.h:1262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1262) · [Адаптер LMX: audio.lm2:2118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2118)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_a992fafae4402adf).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:1262 (dr_flac: drflac_next_cuesheet_track)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1262) · [Адаптер LMX: audio.lm2:2118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2118)

- [`audio\drflac_next_vorbis_comment`](../../docs/core_catalog/bindings/audio.lm2#L2219)

  Переходит к следующему комментарию vorbis в данном iterator. Если возвращается ноль, это означает, что комментариев больше нет. Возвращенная string не завершается нулем.

  **Форма вызова [`drflac_next_vorbis_comment`](../../docs/core_catalog/bindings/audio.lm2#L2219):**

  ```lm2
  audio\dr_flac\drflac_next_vorbis_comment(input_pIter input_pCommentLengthOut)
  ```

  **Реализация в заголовке:** [dr_flac.h:12968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12968) · [Адаптер LMX: audio.lm2:2208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2208)

  Источник: [dr_flac.h:1222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1222) · [Адаптер LMX: audio.lm2:2208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2208) · [dr_flac.h:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1226) · [Адаптер LMX: audio.lm2:2208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2208)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_f8b08c531ffee621).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:1226 (dr_flac: drflac_next_vorbis_comment)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1226) · [Адаптер LMX: audio.lm2:2208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2208)

- [`audio\drflac_open`](../../docs/core_catalog/bindings/audio.lm2#L2010)

  Открывает декодер FLAC.

  **Форма вызова [`drflac_open`](../../docs/core_catalog/bindings/audio.lm2#L2010):**

  ```lm2
  audio\dr_flac\drflac_open(input_onRead input_onSeek input_onTell input_pUserData input_pAllocationCallbacks)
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

  **Реализация в заголовке:** [dr_flac.h:9569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-9569) · [Адаптер LMX: audio.lm2:1995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1995)

  Источник: [dr_flac.h:710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-710) · [Адаптер LMX: audio.lm2:1995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1995) · [dr_flac.h:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-761) · [Адаптер LMX: audio.lm2:1995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1995)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_e55c01161d8af916).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:761 (dr_flac: drflac_open)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-761) · [Адаптер LMX: audio.lm2:1995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1995)

- [`audio\drflac_open_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2084)

  То же, что и drflac_open_and_read_pcm_frames_s32(), за исключением того, что возвращает 32-битные выборки с плавающей запятой.

  **Форма вызова [`drflac_open_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2084):**

  ```lm2
  audio\dr_flac\drflac_open_and_read_pcm_frames_f32(input_onRead input_onSeek input_onTell input_pUserData input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_flac.h:12789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12789) · [Адаптер LMX: audio.lm2:2064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2064)

  Источник: [dr_flac.h:1178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1178) · [Адаптер LMX: audio.lm2:2064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2064) · [dr_flac.h:1179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1179) · [Адаптер LMX: audio.lm2:2064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2064)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_89b4dc8f781f88b4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:1179 (dr_flac: drflac_open_and_read_pcm_frames_f32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1179) · [Адаптер LMX: audio.lm2:2064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2064)

- [`audio\drflac_open_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2035)

  То же, что и drflac_open_and_read_pcm_frames_s32(), за исключением того, что возвращает integer со знаком 16-bit.

  **Форма вызова [`drflac_open_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2035):**

  ```lm2
  audio\dr_flac\drflac_open_and_read_pcm_frames_s16(input_onRead input_onSeek input_onTell input_pUserData input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_flac.h:12767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12767) · [Адаптер LMX: audio.lm2:2015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2015)

  Источник: [dr_flac.h:1175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1175) · [Адаптер LMX: audio.lm2:2015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2015) · [dr_flac.h:1176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1176) · [Адаптер LMX: audio.lm2:2015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2015)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_1100b14cd28755b1).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:1176 (dr_flac: drflac_open_and_read_pcm_frames_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1176) · [Адаптер LMX: audio.lm2:2015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2015)

- [`audio\drflac_open_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L2060)

  Открывает stream FLAC из заданных callback и полностью декодирует его за одну операцию. return value представляет собой pointer на выборку данных в виде чередующихся signed 32-bit PCM. Возвращенные данные необходимо освободить с помощью drflac_free().

  **Форма вызова [`drflac_open_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L2060):**

  ```lm2
  audio\dr_flac\drflac_open_and_read_pcm_frames_s32(input_onRead input_onSeek input_onTell input_pUserData input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вы можете передать собственные callback memory allocation через parameter pAllocationCallbacks. Это может быть NULL, и в этом случае будут использоваться DRFLAC_MALLOC, DRFLAC_REALLOC  и DRFLAC_FREE.

  Иногда файл FLAC не отслеживает общее количество образцов. В этой ситуации function будет непрерывно считывать выборки в buffer динамического размера в heap до тех пор, пока не останется образцов.

  Не вызывайте эту function для stream широковещательного type (например, stream интернет-радио и т. д.).

  </details>

  **Реализация в заголовке:** [dr_flac.h:12745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12745) · [Адаптер LMX: audio.lm2:2039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2039)

  Источник: [dr_flac.h:1161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1161) · [Адаптер LMX: audio.lm2:2039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2039) · [dr_flac.h:1173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1173) · [Адаптер LMX: audio.lm2:2039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2039)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_d0eded0a34f584ee).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:1173 (dr_flac: drflac_open_and_read_pcm_frames_s32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1173) · [Адаптер LMX: audio.lm2:2039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2039)

- [`audio\drflac_open_file`](../../docs/core_catalog/bindings/audio.lm2#L1735)

  Открывает декодер FLAC из файла по указанному пути.

  **Форма вызова [`drflac_open_file`](../../docs/core_catalog/bindings/audio.lm2#L1735):**

  ```lm2
  audio\dr_flac\drflac_open_file(input_pFileName input_pAllocationCallbacks)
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

  **Реализация в заголовке:** [dr_flac.h:9364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-9364) · [Адаптер LMX: audio.lm2:1725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1725)

  Источник: [dr_flac.h:1014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1014) · [Адаптер LMX: audio.lm2:1725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1725) · [dr_flac.h:1049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1049) · [Адаптер LMX: audio.lm2:1725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1725)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_541b7bb70ab5f213).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:1049 (dr_flac: drflac_open_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1049) · [Адаптер LMX: audio.lm2:1725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1725)

- [`audio\drflac_open_file_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L1790)

  То же, что и drflac_open_file_and_read_pcm_frames_s32(), за исключением того, что возвращает 32-битные выборки с плавающей запятой.

  **Форма вызова [`drflac_open_file_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L1790):**

  ```lm2
  audio\dr_flac\drflac_open_file_and_read_pcm_frames_f32(input_filename input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_flac.h:12856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12856) · [Адаптер LMX: audio.lm2:1776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1776)

  Источник: [dr_flac.h:1188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1188) · [Адаптер LMX: audio.lm2:1776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1776) · [dr_flac.h:1189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1189) · [Адаптер LMX: audio.lm2:1776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1776)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_7aaf991770aa51a3).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:1189 (dr_flac: drflac_open_file_and_read_pcm_frames_f32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1189) · [Адаптер LMX: audio.lm2:1776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1776)

- [`audio\drflac_open_file_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L1754)

  То же, что и drflac_open_file_and_read_pcm_frames_s32(), за исключением того, что возвращает integer со знаком 16-bit.

  **Форма вызова [`drflac_open_file_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L1754):**

  ```lm2
  audio\dr_flac\drflac_open_file_and_read_pcm_frames_s16(input_filename input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_flac.h:12834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12834) · [Адаптер LMX: audio.lm2:1740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1740)

  Источник: [dr_flac.h:1185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1185) · [Адаптер LMX: audio.lm2:1740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1740) · [dr_flac.h:1186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1186) · [Адаптер LMX: audio.lm2:1740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1740)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_154eaa19d93be1fa).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:1186 (dr_flac: drflac_open_file_and_read_pcm_frames_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1186) · [Адаптер LMX: audio.lm2:1740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1740)

- [`audio\drflac_open_file_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L1772)

  То же, что drflac_open_and_read_pcm_frames_s32(), но открывает декодер из файла.

  **Форма вызова [`drflac_open_file_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L1772):**

  ```lm2
  audio\dr_flac\drflac_open_file_and_read_pcm_frames_s32(input_filename input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_flac.h:12812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12812) · [Адаптер LMX: audio.lm2:1758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1758)

  Источник: [dr_flac.h:1182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1182) · [Адаптер LMX: audio.lm2:1758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1758) · [dr_flac.h:1183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1183) · [Адаптер LMX: audio.lm2:1758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1758)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_494f31faa603ddb6).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:1183 (dr_flac: drflac_open_file_and_read_pcm_frames_s32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1183) · [Адаптер LMX: audio.lm2:1758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1758)

- [`audio\drflac_open_file_w`](../../docs/core_catalog/bindings/audio.lm2#L1918)

  **Форма вызова [`drflac_open_file_w`](../../docs/core_catalog/bindings/audio.lm2#L1918):**

  ```lm2
  audio\dr_flac\drflac_open_file_w(input_pFileName input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_flac.h:9383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-9383) · [Адаптер LMX: audio.lm2:1910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1910)

  Источник: [dr_flac.h:1050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1050) · [Адаптер LMX: audio.lm2:1910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1910)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_346e0280b5c335c6).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:1050 (dr_flac: drflac_open_file_w)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1050) · [Адаптер LMX: audio.lm2:1910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1910)

- [`audio\drflac_open_file_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L1720)

  Открывает декодер FLAC из файла по заданному пути и уведомляет вызывающую сторону о фрагментах метаданных (обложка альбома и т. д.).

  **Форма вызова [`drflac_open_file_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L1720):**

  ```lm2
  audio\dr_flac\drflac_open_file_with_metadata(input_pFileName input_onMeta input_pUserData input_pAllocationCallbacks)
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

  **Реализация в заголовке:** [dr_flac.h:9402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-9402) · [Адаптер LMX: audio.lm2:1705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1705)

  Источник: [dr_flac.h:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1052) · [Адаптер LMX: audio.lm2:1705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1705) · [dr_flac.h:1085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1085) · [Адаптер LMX: audio.lm2:1705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1705)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_c8ef8cb4e9b58217).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:1085 (dr_flac: drflac_open_file_with_metadata)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1085) · [Адаптер LMX: audio.lm2:1705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1705)

- [`audio\drflac_open_file_with_metadata_w`](../../docs/core_catalog/bindings/audio.lm2#L1905)

  **Форма вызова [`drflac_open_file_with_metadata_w`](../../docs/core_catalog/bindings/audio.lm2#L1905):**

  ```lm2
  audio\dr_flac\drflac_open_file_with_metadata_w(input_pFileName input_onMeta input_pUserData input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_flac.h:9421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-9421) · [Адаптер LMX: audio.lm2:1893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1893)

  Источник: [dr_flac.h:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1086) · [Адаптер LMX: audio.lm2:1893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1893)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_a1f14027539b1d43).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:1086 (dr_flac: drflac_open_file_with_metadata_w)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1086) · [Адаптер LMX: audio.lm2:1893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1893)

- [`audio\drflac_open_memory`](../../docs/core_catalog/bindings/audio.lm2#L1827)

  Открывает декодер FLAC из заранее выделенного блока memory.

  **Форма вызова [`drflac_open_memory`](../../docs/core_catalog/bindings/audio.lm2#L1827):**

  ```lm2
  audio\dr_flac\drflac_open_memory(input_pData input_dataSize input_pAllocationCallbacks)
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

  **Реализация в заголовке:** [dr_flac.h:9505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-9505) · [Адаптер LMX: audio.lm2:1816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1816)

  Источник: [dr_flac.h:1089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1089) · [Адаптер LMX: audio.lm2:1816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1816) · [dr_flac.h:1120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1120) · [Адаптер LMX: audio.lm2:1816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1816)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_69054cdaa7adc713).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:1120 (dr_flac: drflac_open_memory)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1120) · [Адаптер LMX: audio.lm2:1816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1816)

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
          @audio\dr_flac\drflac: decoder := audio\dr_flac\drflac_open_memory(@SystemsFixtures\flac[0] length(SystemsFixtures\flac) 0)
          Standard\assert(decoder != 0 && decoder\channels = 1 && decoder\sampleRate = 8000)
          [4]short: pcm
          Standard\assert(audio\dr_flac\drflac_read_pcm_frames_s16(decoder 4 @pcm[0]) = 4)
          Standard\assert(pcm[0] = -1000 && pcm[1] = 0 && pcm[2] = 1000 && pcm[3] = 2000)
          Standard\assert(audio\dr_flac\drflac_read_pcm_frames_s16(decoder 1 @pcm[0]) = 0)
          audio\dr_flac\drflac_close(decoder)
          Standard\puts("FLAC samples = -1000, 0, 1000, 2000")
          return: 0
  ```

  Чтение выдаёт −1000, 0, 1000 и 2000; следующее чтение возвращает ноль кадров. Закроем декодер после проверки конца потока.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_flac_samples.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_flac_samples.lm3&lang=ru&ref=main#line-1)

- [`audio\drflac_open_memory_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L1888)

  То же, что и drflac_open_memory_and_read_pcm_frames_s32(), за исключением того, что возвращает 32-битные выборки с плавающей запятой.

  **Форма вызова [`drflac_open_memory_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L1888):**

  ```lm2
  audio\dr_flac\drflac_open_memory_and_read_pcm_frames_f32(input_data input_dataSize input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_flac.h:12923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12923) · [Адаптер LMX: audio.lm2:1872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1872)

  Источник: [dr_flac.h:1198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1198) · [Адаптер LMX: audio.lm2:1872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1872) · [dr_flac.h:1199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1199) · [Адаптер LMX: audio.lm2:1872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1872)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_0aaa806ba95cd1a4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:1199 (dr_flac: drflac_open_memory_and_read_pcm_frames_f32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1199) · [Адаптер LMX: audio.lm2:1872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1872)

- [`audio\drflac_open_memory_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L1848)

  То же, что и drflac_open_memory_and_read_pcm_frames_s32(), за исключением того, что возвращает integer со знаком 16-bit.

  **Форма вызова [`drflac_open_memory_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L1848):**

  ```lm2
  audio\dr_flac\drflac_open_memory_and_read_pcm_frames_s16(input_data input_dataSize input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_flac.h:12901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12901) · [Адаптер LMX: audio.lm2:1832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1832)

  Источник: [dr_flac.h:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1195) · [Адаптер LMX: audio.lm2:1832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1832) · [dr_flac.h:1196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1196) · [Адаптер LMX: audio.lm2:1832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1832)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_379b9e7fbd87a999).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:1196 (dr_flac: drflac_open_memory_and_read_pcm_frames_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1196) · [Адаптер LMX: audio.lm2:1832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1832)

- [`audio\drflac_open_memory_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L1868)

  То же, что drflac_open_and_read_pcm_frames_s32(), но открывает декодер из блока memory.

  **Форма вызова [`drflac_open_memory_and_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L1868):**

  ```lm2
  audio\dr_flac\drflac_open_memory_and_read_pcm_frames_s32(input_data input_dataSize input_channels input_sampleRate input_totalPCMFrameCount input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_flac.h:12879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12879) · [Адаптер LMX: audio.lm2:1852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1852)

  Источник: [dr_flac.h:1192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1192) · [Адаптер LMX: audio.lm2:1852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1852) · [dr_flac.h:1193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1193) · [Адаптер LMX: audio.lm2:1852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1852)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_4675971f7bda25b4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:1193 (dr_flac: drflac_open_memory_and_read_pcm_frames_s32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1193) · [Адаптер LMX: audio.lm2:1852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1852)

- [`audio\drflac_open_memory_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L1811)

  Открывает декодер FLAC из заранее выделенного блока memory и уведомляет вызывающую сторону о фрагментах метаданных (обложки альбомов и т. д.).

  **Форма вызова [`drflac_open_memory_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L1811):**

  ```lm2
  audio\dr_flac\drflac_open_memory_with_metadata(input_pData input_dataSize input_onMeta input_pUserData input_pAllocationCallbacks)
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

  **Реализация в заголовке:** [dr_flac.h:9536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-9536) · [Адаптер LMX: audio.lm2:1795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1795)

  Источник: [dr_flac.h:1122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1122) · [Адаптер LMX: audio.lm2:1795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1795) · [dr_flac.h:1155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1155) · [Адаптер LMX: audio.lm2:1795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1795)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_5d7ff0d83c29226a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:1155 (dr_flac: drflac_open_memory_with_metadata)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1155) · [Адаптер LMX: audio.lm2:1795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1795)

- [`audio\drflac_open_relaxed`](../../docs/core_catalog/bindings/audio.lm2#L1941)

  Открывает stream FLAC с упрощенной проверкой блока заголовка.

  **Форма вызова [`drflac_open_relaxed`](../../docs/core_catalog/bindings/audio.lm2#L1941):**

  ```lm2
  audio\dr_flac\drflac_open_relaxed(input_onRead input_onSeek input_onTell input_container input_pUserData input_pAllocationCallbacks)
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

  **Реализация в заголовке:** [dr_flac.h:9573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-9573) · [Адаптер LMX: audio.lm2:1923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1923)

  Источник: [dr_flac.h:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-763) · [Адаптер LMX: audio.lm2:1923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1923) · [dr_flac.h:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-805) · [Адаптер LMX: audio.lm2:1923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1923)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_c6d3b855e5f36436).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:805 (dr_flac: drflac_open_relaxed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-805) · [Адаптер LMX: audio.lm2:1923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1923)

- [`audio\drflac_open_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L1964)

  Открывает декодер FLAC и уведомляет вызывающую сторону о фрагментах метаданных (обложке альбома и т. д.).

  **Форма вызова [`drflac_open_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L1964):**

  ```lm2
  audio\dr_flac\drflac_open_with_metadata(input_onRead input_onSeek input_onTell input_onMeta input_pUserData input_pAllocationCallbacks)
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

  **Реализация в заголовке:** [dr_flac.h:9578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-9578) · [Адаптер LMX: audio.lm2:1946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1946)

  Источник: [dr_flac.h:807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-807) · [Адаптер LMX: audio.lm2:1946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1946) · [dr_flac.h:865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-865) · [Адаптер LMX: audio.lm2:1946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1946)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_9705b14678078375).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:865 (dr_flac: drflac_open_with_metadata)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-865) · [Адаптер LMX: audio.lm2:1946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1946)

- [`audio\drflac_open_with_metadata_relaxed`](../../docs/core_catalog/bindings/audio.lm2#L1990)

  То же, что drflac_open_with_metadata(), за исключением попыток открыть stream, даже если блок заголовка отсутствует.

  **Форма вызова [`drflac_open_with_metadata_relaxed`](../../docs/core_catalog/bindings/audio.lm2#L1990):**

  ```lm2
  audio\dr_flac\drflac_open_with_metadata_relaxed(input_onRead input_onSeek input_onTell input_onMeta input_container input_pUserData input_pAllocationCallbacks)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  См. также
  -------- drflac_open_with_metadata()
  drflac_open_relaxed()

  </details>

  **Реализация в заголовке:** [dr_flac.h:9582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-9582) · [Адаптер LMX: audio.lm2:1969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1969)

  Источник: [dr_flac.h:867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-867) · [Адаптер LMX: audio.lm2:1969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1969) · [dr_flac.h:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-875) · [Адаптер LMX: audio.lm2:1969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1969)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_5c14b0e462217f26).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:875 (dr_flac: drflac_open_with_metadata_relaxed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-875) · [Адаптер LMX: audio.lm2:1969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1969)

- [`audio\drflac_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2187)

  Считывает выборочные данные из заданного декодера FLAC, выводит их в виде чередующихся bit 32 с плавающей запятой PCM.

  **Форма вызова [`drflac_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2187):**

  ```lm2
  audio\dr_flac\drflac_read_pcm_frames_f32(input_pFlac input_framesToRead input_pBufferOut)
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

  **Реализация в заголовке:** [dr_flac.h:12530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12530) · [Адаптер LMX: audio.lm2:2177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2177)

  Источник: [dr_flac.h:963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-963) · [Адаптер LMX: audio.lm2:2177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2177) · [dr_flac.h:990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-990) · [Адаптер LMX: audio.lm2:2177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2177)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_3be7058dbe806c2e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:990 (dr_flac: drflac_read_pcm_frames_f32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-990) · [Адаптер LMX: audio.lm2:2177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2177)

- [`audio\drflac_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2157)

  Считывает выборочные данные из данного декодера FLAC, выводит их в виде чередующихся signed bit 16 PCM.

  **Форма вызова [`drflac_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2157):**

  ```lm2
  audio\dr_flac\drflac_read_pcm_frames_s16(input_pFlac input_framesToRead input_pBufferOut)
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

  **Реализация в заголовке:** [dr_flac.h:11584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-11584) · [Адаптер LMX: audio.lm2:2147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2147)

  Источник: [dr_flac.h:934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-934) · [Адаптер LMX: audio.lm2:2147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2147) · [dr_flac.h:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-961) · [Адаптер LMX: audio.lm2:2147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2147)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_155ab251e562252f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:961 (dr_flac: drflac_read_pcm_frames_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-961) · [Адаптер LMX: audio.lm2:2147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2147)

- [`audio\drflac_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L2172)

  Считывает выборочные данные из данного декодера FLAC, выводит их в виде чередующихся signed bit 32 PCM.

  **Форма вызова [`drflac_read_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L2172):**

  ```lm2
  audio\dr_flac\drflac_read_pcm_frames_s32(input_pFlac input_framesToRead input_pBufferOut)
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

  **Реализация в заголовке:** [dr_flac.h:10610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-10610) · [Адаптер LMX: audio.lm2:2162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2162)

  Источник: [dr_flac.h:906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-906) · [Адаптер LMX: audio.lm2:2162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2162) · [dr_flac.h:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-931) · [Адаптер LMX: audio.lm2:2162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2162)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_693467a90ba19824).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:931 (dr_flac: drflac_read_pcm_frames_s32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-931) · [Адаптер LMX: audio.lm2:2162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2162)

- [`audio\drflac_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L2142)

  Ищет frame PCM по заданному index.

  **Форма вызова [`drflac_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L2142):**

  ```lm2
  audio\dr_flac\drflac_seek_to_pcm_frame(input_pFlac input_pcmFrameIndex)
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

  **Реализация в заголовке:** [dr_flac.h:12578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-12578) · [Адаптер LMX: audio.lm2:2134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2134)

  Источник: [dr_flac.h:992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-992) · [Адаптер LMX: audio.lm2:2134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2134) · [dr_flac.h:1009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1009) · [Адаптер LMX: audio.lm2:2134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2134)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_f08afdc52770e901).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:1009 (dr_flac: drflac_seek_to_pcm_frame)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1009) · [Адаптер LMX: audio.lm2:2134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2134)

- [`audio\drflac_version`](../../docs/core_catalog/bindings/audio.lm2#L2249)

  **Форма вызова [`drflac_version`](../../docs/core_catalog/bindings/audio.lm2#L2249):**

  ```lm2
  audio\dr_flac\drflac_version(input_pMajor input_pMinor input_pRevision)
  ```

  **Реализация в заголовке:** [dr_flac.h:1656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1656) · [Адаптер LMX: audio.lm2:2243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2243)

  Источник: [dr_flac.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-215) · [Адаптер LMX: audio.lm2:2243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2243)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_6c7fa1baa53efea3).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:215 (dr_flac: drflac_version)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-215) · [Адаптер LMX: audio.lm2:2243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2243)

- [`audio\drflac_version_string`](../../docs/core_catalog/bindings/audio.lm2#L2228)

  **Форма вызова [`drflac_version_string`](../../docs/core_catalog/bindings/audio.lm2#L2228):**

  ```lm2
  audio\dr_flac\drflac_version_string()
  ```

  <a id="worked-capi_c0e6c38a3e9ff2aa"></a>
  **Пример на LMX · `drflac_version_string`**

  Сохраним адрес, возвращённый `drflac_version_string`, и проверим его перед обращением к данным.

  ```lm2
  const: @char: address := audio\dr_flac\drflac_version_string()
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация в заголовке:** [dr_flac.h:1671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-1671) · [Адаптер LMX: audio.lm2:2223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2223)

  Источник: [dr_flac.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-216) · [Адаптер LMX: audio.lm2:2223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2223)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_c0e6c38a3e9ff2aa).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: FLAC](https://ru.wikipedia.org/wiki/FLAC) · [Исходник C: dr_flac.h:216 (dr_flac: drflac_version_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_flac.h&lang=ru#line-216) · [Адаптер LMX: audio.lm2:2223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2223)

<a id="example-capi_f08afdc52770e901"></a>
#### Пример на LMX · `drflac_seek_to_pcm_frame`

Откроем FLAC из доступного для перемотки буфера и прочитаем один звуковой кадр. Вернёмся к началу записи.

```lm2
RestartFlac:
    @audio\dr_flac\drflac: decoder
    return: audio\dr_flac\drflac_bool32
    run:
        audio\dr_flac\drflac_uint64: firstFrame := 0
        return: audio\dr_flac\drflac_seek_to_pcm_frame(decoder firstFrame)
```

Успешный переход даёт 1. Следующее чтение начнётся с кадра 0. Храните буфер до закрытия декодера.

[`drflac_seek_to_pcm_frame`](../../docs/core_catalog/bindings/help/media_dr_flac.ru.md#method-capi_f08afdc52770e901) · [Исходные данные](../../docs/core_catalog/bindings/media_dr_flac.help.lm2#L64) · [Проверка вызова](../../docs/core_catalog/bindings/media_dr_flac.help.lm2#L86)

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

- [`audio\drmp3_bind_seek_table`](../../docs/core_catalog/bindings/audio.lm2#L2783)

  Привязывает таблицу поиска к декодеру.

  **Форма вызова [`drmp3_bind_seek_table`](../../docs/core_catalog/bindings/audio.lm2#L2783):**

  ```lm2
  audio\dr_mp3\drmp3_bind_seek_table(input_pMP3 input_seekPointCount input_pSeekPoints)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это делает _not_ копией pSeekPoints - он только ссылается на него. Приложение должно гарантировать, что это остается действительным, пока оно привязано к декодеру.

  Используйте drmp3_calculate_seek_points() для расчета точек поиска.

  </details>

  **Реализация в заголовке:** [dr_mp3.h:4927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-4927) · [Адаптер LMX: audio.lm2:2772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2772)

  Источник: [dr_mp3.h:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-544) · [Адаптер LMX: audio.lm2:2772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2772) · [dr_mp3.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-552) · [Адаптер LMX: audio.lm2:2772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2772)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_ffb82c47e638cc0a).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: dr_mp3.h:552 (dr_mp3: drmp3_bind_seek_table)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-552) · [Адаптер LMX: audio.lm2:2772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2772)

- [`audio\drmp3_calculate_seek_points`](../../docs/core_catalog/bindings/audio.lm2#L2846)

  Вычисляет точки поиска на основе frame PCM. Это медленно.

  **Форма вызова [`drmp3_calculate_seek_points`](../../docs/core_catalog/bindings/audio.lm2#L2846):**

  ```lm2
  audio\dr_mp3\drmp3_calculate_seek_points(input_pMP3 input_pSeekPointCount input_pSeekPoints)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  pSeekpoint count — это pointer на uint32, содержащий количество точек поиска. На входе он содержит желаемое количество.
  На выходе он содержит фактическое количество. Причина такой конструкции заключается в том, что клиент может запросить слишком много точек поиска, и в этом случае dr_mp3 вернет исправленное количество.

  Обратите внимание, что поиск по таблице поиска не совсем точен, когда stream MP3 содержит противоречивые частоты дискретизации.

  </details>

  **Реализация в заголовке:** [dr_mp3.h:4817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-4817) · [Адаптер LMX: audio.lm2:2834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2834)

  Источник: [dr_mp3.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-533) · [Адаптер LMX: audio.lm2:2834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2834) · [dr_mp3.h:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-542) · [Адаптер LMX: audio.lm2:2834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2834)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_02b6cd57bf5d28c2).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: dr_mp3.h:542 (dr_mp3: drmp3_calculate_seek_points)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-542) · [Адаптер LMX: audio.lm2:2834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2834)

- [`audio\drmp3_free`](../../docs/core_catalog/bindings/audio.lm2#L2635)

  Освобождает всю memory, выделенную общедоступным drmp3 API.

  **Форма вызова [`drmp3_free`](../../docs/core_catalog/bindings/audio.lm2#L2635):**

  ```lm2
  audio\dr_mp3\drmp3_free(input_p input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_mp3.h:5159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-5159) · [Адаптер LMX: audio.lm2:2627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2627)

  Источник: [dr_mp3.h:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-578) · [Адаптер LMX: audio.lm2:2627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2627) · [dr_mp3.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-581) · [Адаптер LMX: audio.lm2:2627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2627)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_dca02f86a9ac18f9).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: dr_mp3.h:581 (dr_mp3: drmp3_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-581) · [Адаптер LMX: audio.lm2:2627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2627)

- [`audio\drmp3_get_mp3_and_pcm_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L2861)

  Вычисляет общее количество frame MP3 и PCM в stream MP3. Невозможно использовать для бесконечных stream, таких как интернет-радио. Работает в линейном времени. Возвращает 0 в случае ошибки.

  **Форма вызова [`drmp3_get_mp3_and_pcm_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L2861):**

  ```lm2
  audio\dr_mp3\drmp3_get_mp3_and_pcm_frame_count(input_pMP3 input_pMP3FrameCount input_pPCMFrameCount)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это эквивалентно вызову drmp3_get_mp3_frame_count() и drmp3_get_pcm_frame_count(), но более эффективно.

  </details>

  **Реализация в заголовке:** [dr_mp3.h:4690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-4690) · [Адаптер LMX: audio.lm2:2851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2851)

  Источник: [dr_mp3.h:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-525) · [Адаптер LMX: audio.lm2:2851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2851) · [dr_mp3.h:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-531) · [Адаптер LMX: audio.lm2:2851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2851)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_5b23779478a1ccfb).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: dr_mp3.h:531 (dr_mp3: drmp3_get_mp3_and_pcm_frame_count)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-531) · [Адаптер LMX: audio.lm2:2851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2851)

- [`audio\drmp3_get_mp3_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L2916)

  Вычисляет общее количество frame MP3 в stream MP3. Невозможно использовать для бесконечных stream, таких как интернет-радио. Работает в линейном времени. В случае ошибки возвращает 0.

  **Форма вызова [`drmp3_get_mp3_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L2916):**

  ```lm2
  audio\dr_mp3\drmp3_get_mp3_frame_count(input_pMP3)
  ```

  <a id="worked-capi_3af2fcdadc405762"></a>
  **Пример на LMX · `drmp3_get_mp3_frame_count`**

  Соберём входные данные для `drmp3_get_mp3_frame_count` в одном описании метода.

  ```lm2
  ReadDrmp3GetMp3FrameCount:
      @audio\dr_mp3\drmp3: pMP3
      return: audio\dr_mp3\drmp3_uint64
      run:
          return: audio\dr_mp3\drmp3_get_mp3_frame_count(pMP3)
  ```

  При вызове `run` получим значение типа `drmp3_uint64`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [dr_mp3.h:4785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-4785) · [Адаптер LMX: audio.lm2:2909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2909)

  Источник: [dr_mp3.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-519) · [Адаптер LMX: audio.lm2:2909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2909) · [dr_mp3.h:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-523) · [Адаптер LMX: audio.lm2:2909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2909)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_3af2fcdadc405762).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: dr_mp3.h:523 (dr_mp3: drmp3_get_mp3_frame_count)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-523) · [Адаптер LMX: audio.lm2:2909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2909)

- [`audio\drmp3_get_pcm_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L2924)

  Вычисляет общее количество frame PCM в stream MP3. Невозможно использовать для бесконечных stream, таких как интернет-радио. Следует считать подсказкой. Ненадежно для некорректных stream. Работает в линейном времени. В случае ошибки возвращает 0.

  **Форма вызова [`drmp3_get_pcm_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L2924):**

  ```lm2
  audio\dr_mp3\drmp3_get_pcm_frame_count(input_pMP3)
  ```

  **Реализация в заголовке:** [dr_mp3.h:4751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-4751) · [Адаптер LMX: audio.lm2:2909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2909)

  Источник: [dr_mp3.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-513) · [Адаптер LMX: audio.lm2:2909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2909) · [dr_mp3.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-517) · [Адаптер LMX: audio.lm2:2909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2909)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_d184673810071299).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: dr_mp3.h:517 (dr_mp3: drmp3_get_pcm_frame_count)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-517) · [Адаптер LMX: audio.lm2:2909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2909)

- [`audio\drmp3_init`](../../docs/core_catalog/bindings/audio.lm2#L2767)

  Инициализирует декодер MP3.

  **Форма вызова [`drmp3_init`](../../docs/core_catalog/bindings/audio.lm2#L2767):**

  ```lm2
  audio\dr_mp3\drmp3_init(input_pMP3 input_onRead input_onSeek input_onTell input_onMeta input_pUserData input_pAllocationCallbacks)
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

  **Реализация в заголовке:** [dr_mp3.h:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-3463) · [Адаптер LMX: audio.lm2:2748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2748)

  Источник: [dr_mp3.h:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-445) · [Адаптер LMX: audio.lm2:2748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2748) · [dr_mp3.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-459) · [Адаптер LMX: audio.lm2:2748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2748)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_e085bfdfad662f72).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: dr_mp3.h:459 (dr_mp3: drmp3_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-459) · [Адаптер LMX: audio.lm2:2748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2748)

- [`audio\drmp3_init_file`](../../docs/core_catalog/bindings/audio.lm2#L2670)

  **Форма вызова [`drmp3_init_file`](../../docs/core_catalog/bindings/audio.lm2#L2670):**

  ```lm2
  audio\dr_mp3\drmp3_init_file(input_pMP3 input_pFilePath input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_mp3.h:4237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-4237) · [Адаптер LMX: audio.lm2:2660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2660)

  Источник: [dr_mp3.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-483) · [Адаптер LMX: audio.lm2:2660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2660)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_4e5b4cd0e49f2b71).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: dr_mp3.h:483 (dr_mp3: drmp3_init_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-483) · [Адаптер LMX: audio.lm2:2660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2660)

- [`audio\drmp3_init_file_w`](../../docs/core_catalog/bindings/audio.lm2#L2743)

  **Форма вызова [`drmp3_init_file_w`](../../docs/core_catalog/bindings/audio.lm2#L2743):**

  ```lm2
  audio\dr_mp3\drmp3_init_file_w(input_pMP3 input_pFilePath input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_mp3.h:4242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-4242) · [Адаптер LMX: audio.lm2:2733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2733)

  Источник: [dr_mp3.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-484) · [Адаптер LMX: audio.lm2:2733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2733)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_e2badf4fd026a58a).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: dr_mp3.h:484 (dr_mp3: drmp3_init_file_w)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-484) · [Адаптер LMX: audio.lm2:2733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2733)

- [`audio\drmp3_init_file_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L2655)

  Инициализирует декодер MP3 из файла.

  **Форма вызова [`drmp3_init_file_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L2655):**

  ```lm2
  audio\dr_mp3\drmp3_init_file_with_metadata(input_pMP3 input_pFilePath input_onMeta input_pUserDataMeta input_pAllocationCallbacks)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Он удерживает внутренний object FILE до вызова drmp3_uninit(). Имейте это в виду, если вы кэшируете object drmp3, поскольку операционная система может ограничить количество file handle, которые приложение может открыть в любой момент времени.

  </details>

  **Реализация в заголовке:** [dr_mp3.h:4189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-4189) · [Адаптер LMX: audio.lm2:2640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2640)

  Источник: [dr_mp3.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-473) · [Адаптер LMX: audio.lm2:2640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2640) · [dr_mp3.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-480) · [Адаптер LMX: audio.lm2:2640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2640)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_3c59bd94c51fe71e).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: dr_mp3.h:480 (dr_mp3: drmp3_init_file_with_metadata)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-480) · [Адаптер LMX: audio.lm2:2640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2640)

- [`audio\drmp3_init_file_with_metadata_w`](../../docs/core_catalog/bindings/audio.lm2#L2728)

  **Форма вызова [`drmp3_init_file_with_metadata_w`](../../docs/core_catalog/bindings/audio.lm2#L2728):**

  ```lm2
  audio\dr_mp3\drmp3_init_file_with_metadata_w(input_pMP3 input_pFilePath input_onMeta input_pUserDataMeta input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_mp3.h:4213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-4213) · [Адаптер LMX: audio.lm2:2714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2714)

  Источник: [dr_mp3.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-481) · [Адаптер LMX: audio.lm2:2714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2714)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_f2e026c539af0c54).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: dr_mp3.h:481 (dr_mp3: drmp3_init_file_with_metadata_w)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-481) · [Адаптер LMX: audio.lm2:2714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2714)

- [`audio\drmp3_init_memory`](../../docs/core_catalog/bindings/audio.lm2#L2709)

  **Форма вызова [`drmp3_init_memory`](../../docs/core_catalog/bindings/audio.lm2#L2709):**

  ```lm2
  audio\dr_mp3\drmp3_init_memory(input_pMP3 input_pData input_dataSize input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_mp3.h:3573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-3573) · [Адаптер LMX: audio.lm2:2697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2697)

  Источник: [dr_mp3.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-470) · [Адаптер LMX: audio.lm2:2697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2697)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_71510c3f6821670c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: dr_mp3.h:470 (dr_mp3: drmp3_init_memory)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-470) · [Адаптер LMX: audio.lm2:2697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2697)

- [`audio\drmp3_init_memory_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L2692)

  Инициализирует декодер MP3 из блока memory.

  **Форма вызова [`drmp3_init_memory_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L2692):**

  ```lm2
  audio\dr_mp3\drmp3_init_memory_with_metadata(input_pMP3 input_pData input_dataSize input_onMeta input_pUserDataMeta input_pAllocationCallbacks)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это не создает копию данных. Приложение должно гарантировать, что buffer остается действительным в течение всего времени существования object drmp3.

  buffer должен содержать содержимое всего файла MP3.

  </details>

  **Реализация в заголовке:** [dr_mp3.h:3538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-3538) · [Адаптер LMX: audio.lm2:2675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2675)

  Источник: [dr_mp3.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-461) · [Адаптер LMX: audio.lm2:2675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2675) · [dr_mp3.h:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-469) · [Адаптер LMX: audio.lm2:2675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2675)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_dbbf5f7627f74072).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: dr_mp3.h:469 (dr_mp3: drmp3_init_memory_with_metadata)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-469) · [Адаптер LMX: audio.lm2:2675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2675)

- [`audio\drmp3_malloc`](../../docs/core_catalog/bindings/audio.lm2#L2895)

  Выделяет блок memory в heap.

  **Форма вызова [`drmp3_malloc`](../../docs/core_catalog/bindings/audio.lm2#L2895):**

  ```lm2
  audio\dr_mp3\drmp3_malloc(input_sz input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_mp3.h:5150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-5150) · [Адаптер LMX: audio.lm2:2886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2886)

  Источник: [dr_mp3.h:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-573) · [Адаптер LMX: audio.lm2:2886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2886) · [dr_mp3.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-576) · [Адаптер LMX: audio.lm2:2886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2886)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_72b8288581f542a9).

  **По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: dr_mp3.h:576 (dr_mp3: drmp3_malloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-576) · [Адаптер LMX: audio.lm2:2886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2886)

- [`audio\drmp3_open_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2622)

  Открывает и декодирует весь stream MP3 как одну операцию.

  **Форма вызова [`drmp3_open_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2622):**

  ```lm2
  audio\dr_mp3\drmp3_open_and_read_pcm_frames_f32(input_onRead input_onSeek input_onTell input_pUserData input_pConfig input_pTotalFrameCount input_pAllocationCallbacks)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  На выходе pConfig будет получено количество каналов и частота дискретизации stream.

  Освободите возвращенный pointer с помощью drmp3_free().

  </details>

  **Реализация в заголовке:** [dr_mp3.h:5086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-5086) · [Адаптер LMX: audio.lm2:2603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2603)

  Источник: [dr_mp3.h:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-555) · [Адаптер LMX: audio.lm2:2603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2603) · [dr_mp3.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-562) · [Адаптер LMX: audio.lm2:2603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2603)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_a73287fd983ed9d4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: dr_mp3.h:562 (dr_mp3: drmp3_open_and_read_pcm_frames_f32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-562) · [Адаптер LMX: audio.lm2:2603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2603)

- [`audio\drmp3_open_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2599)

  **Форма вызова [`drmp3_open_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2599):**

  ```lm2
  audio\dr_mp3\drmp3_open_and_read_pcm_frames_s16(input_onRead input_onSeek input_onTell input_pUserData input_pConfig input_pTotalFrameCount input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_mp3.h:5096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-5096) · [Адаптер LMX: audio.lm2:2581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2581)

  Источник: [dr_mp3.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-563) · [Адаптер LMX: audio.lm2:2581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2581)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_467d2b60e547912c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: dr_mp3.h:563 (dr_mp3: drmp3_open_and_read_pcm_frames_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-563) · [Адаптер LMX: audio.lm2:2581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2581)

- [`audio\drmp3_open_file_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2525)

  **Форма вызова [`drmp3_open_file_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2525):**

  ```lm2
  audio\dr_mp3\drmp3_open_file_and_read_pcm_frames_f32(input_filePath input_pConfig input_pTotalFrameCount input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_mp3.h:5129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-5129) · [Адаптер LMX: audio.lm2:2513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2513)

  Источник: [dr_mp3.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-569) · [Адаптер LMX: audio.lm2:2513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2513)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_3b890ca4e6169b3e).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: dr_mp3.h:569 (dr_mp3: drmp3_open_file_and_read_pcm_frames_f32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-569) · [Адаптер LMX: audio.lm2:2513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2513)

- [`audio\drmp3_open_file_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2509)

  **Форма вызова [`drmp3_open_file_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2509):**

  ```lm2
  audio\dr_mp3\drmp3_open_file_and_read_pcm_frames_s16(input_filePath input_pConfig input_pTotalFrameCount input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_mp3.h:5139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-5139) · [Адаптер LMX: audio.lm2:2497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2497)

  Источник: [dr_mp3.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-570) · [Адаптер LMX: audio.lm2:2497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2497)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_fb5ea65dcbaa74b6).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: dr_mp3.h:570 (dr_mp3: drmp3_open_file_and_read_pcm_frames_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-570) · [Адаптер LMX: audio.lm2:2497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2497)

- [`audio\drmp3_open_memory_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2576)

  **Форма вызова [`drmp3_open_memory_and_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2576):**

  ```lm2
  audio\dr_mp3\drmp3_open_memory_and_read_pcm_frames_f32(input_pData input_dataSize input_pConfig input_pTotalFrameCount input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_mp3.h:5107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-5107) · [Адаптер LMX: audio.lm2:2562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2562)

  Источник: [dr_mp3.h:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-565) · [Адаптер LMX: audio.lm2:2562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2562)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_96123dd58c6e46f8).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: dr_mp3.h:565 (dr_mp3: drmp3_open_memory_and_read_pcm_frames_f32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-565) · [Адаптер LMX: audio.lm2:2562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2562)

- [`audio\drmp3_open_memory_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2558)

  **Форма вызова [`drmp3_open_memory_and_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2558):**

  ```lm2
  audio\dr_mp3\drmp3_open_memory_and_read_pcm_frames_s16(input_pData input_dataSize input_pConfig input_pTotalFrameCount input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_mp3.h:5117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-5117) · [Адаптер LMX: audio.lm2:2544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2544)

  Источник: [dr_mp3.h:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-566) · [Адаптер LMX: audio.lm2:2544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2544)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_6f5de296d84f8864).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: dr_mp3.h:566 (dr_mp3: drmp3_open_memory_and_read_pcm_frames_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-566) · [Адаптер LMX: audio.lm2:2544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2544)

- [`audio\drmp3_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2829)

  Считывает frame PCM в виде чередующихся bit 32 IEEE с плавающей запятой PCM.

  **Форма вызова [`drmp3_read_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L2829):**

  ```lm2
  audio\dr_mp3\drmp3_read_pcm_frames_f32(input_pMP3 input_framesToRead input_pBufferOut)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что framesToRead указывает количество frame PCM для чтения, _not_ — количество frame MP3.

  </details>

  **Реализация в заголовке:** [dr_mp3.h:4404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-4404) · [Адаптер LMX: audio.lm2:2818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2818)

  Источник: [dr_mp3.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-492) · [Адаптер LMX: audio.lm2:2818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2818) · [dr_mp3.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-497) · [Адаптер LMX: audio.lm2:2818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2818)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_fceecda4040169b4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: dr_mp3.h:497 (dr_mp3: drmp3_read_pcm_frames_f32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-497) · [Адаптер LMX: audio.lm2:2818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2818)

- [`audio\drmp3_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2813)

  Считывает frame PCM как чередующиеся signed 16-битные integer PCM.

  **Форма вызова [`drmp3_read_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L2813):**

  ```lm2
  audio\dr_mp3\drmp3_read_pcm_frames_s16(input_pMP3 input_framesToRead input_pBufferOut)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что framesToRead указывает количество frame PCM для чтения, _not_ — количество frame MP3.

  </details>

  **Реализация в заголовке:** [dr_mp3.h:4441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-4441) · [Адаптер LMX: audio.lm2:2802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2802)

  Источник: [dr_mp3.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-499) · [Адаптер LMX: audio.lm2:2802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2802) · [dr_mp3.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-504) · [Адаптер LMX: audio.lm2:2802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2802)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_3ebdcf0c906fed1a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: dr_mp3.h:504 (dr_mp3: drmp3_read_pcm_frames_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-504) · [Адаптер LMX: audio.lm2:2802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2802)

- [`audio\drmp3_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L2797)

  Ищет определенный frame.

  **Форма вызова [`drmp3_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L2797):**

  ```lm2
  audio\dr_mp3\drmp3_seek_to_pcm_frame(input_pMP3 input_frameIndex)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что это _not_ frame MP3, а скорее frame PCM.

  </details>

  **Реализация в заголовке:** [dr_mp3.h:4672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-4672) · [Адаптер LMX: audio.lm2:2788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2788)

  Источник: [dr_mp3.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-506) · [Адаптер LMX: audio.lm2:2788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2788) · [dr_mp3.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-511) · [Адаптер LMX: audio.lm2:2788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2788)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_1b35f3dee35d54f1).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: dr_mp3.h:511 (dr_mp3: drmp3_seek_to_pcm_frame)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-511) · [Адаптер LMX: audio.lm2:2788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2788)

- [`audio\drmp3_uninit`](../../docs/core_catalog/bindings/audio.lm2#L2933)

  Деинициализирует декодер MP3.

  **Форма вызова [`drmp3_uninit`](../../docs/core_catalog/bindings/audio.lm2#L2933):**

  ```lm2
  audio\dr_mp3\drmp3_uninit(input_pMP3)
  ```

  **Реализация в заголовке:** [dr_mp3.h:4248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-4248) · [Адаптер LMX: audio.lm2:2928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2928)

  Источник: [dr_mp3.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-487) · [Адаптер LMX: audio.lm2:2928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2928) · [dr_mp3.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-490) · [Адаптер LMX: audio.lm2:2928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2928)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_a101fa4df106c49e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: dr_mp3.h:490 (dr_mp3: drmp3_uninit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-490) · [Адаптер LMX: audio.lm2:2928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2928)

- [`audio\drmp3_version`](../../docs/core_catalog/bindings/audio.lm2#L2945)

  Конец встроенного

  **Форма вызова [`drmp3_version`](../../docs/core_catalog/bindings/audio.lm2#L2945):**

  ```lm2
  audio\dr_mp3\drmp3_version(input_pMajor input_pMinor input_pRevision)
  ```

  **Реализация в заголовке:** [dr_mp3.h:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-604) · [Адаптер LMX: audio.lm2:2938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2938)

  Источник: [dr_mp3.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-238) · [Адаптер LMX: audio.lm2:2938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2938) · [dr_mp3.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-241) · [Адаптер LMX: audio.lm2:2938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2938)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_9d5683221e476793).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: dr_mp3.h:241 (dr_mp3: drmp3_version)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-241) · [Адаптер LMX: audio.lm2:2938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2938)

- [`audio\drmp3_version_string`](../../docs/core_catalog/bindings/audio.lm2#L2904)

  **Форма вызова [`drmp3_version_string`](../../docs/core_catalog/bindings/audio.lm2#L2904):**

  ```lm2
  audio\dr_mp3\drmp3_version_string()
  ```

  **Реализация в заголовке:** [dr_mp3.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-619) · [Адаптер LMX: audio.lm2:2899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2899)

  Источник: [dr_mp3.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-242) · [Адаптер LMX: audio.lm2:2899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2899)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_03e76879a2152b91).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: dr_mp3.h:242 (dr_mp3: drmp3_version_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-242) · [Адаптер LMX: audio.lm2:2899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2899)

- [`audio\drmp3dec_decode_frame`](../../docs/core_catalog/bindings/audio.lm2#L2881)

  Считывает frame из декодера низкого уровня.

  **Форма вызова [`drmp3dec_decode_frame`](../../docs/core_catalog/bindings/audio.lm2#L2881):**

  ```lm2
  audio\dr_mp3\drmp3dec_decode_frame(input_dec input_mp3 input_mp3_bytes input_pcm input_info)
  ```

  **Реализация в заголовке:** [dr_mp3.h:2342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-2342) · [Адаптер LMX: audio.lm2:2866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2866)

  Источник: [dr_mp3.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-308) · [Адаптер LMX: audio.lm2:2866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2866) · [dr_mp3.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-309) · [Адаптер LMX: audio.lm2:2866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2866)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_decf731eafcbadf0).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: dr_mp3.h:309 (dr_mp3: drmp3dec_decode_frame)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-309) · [Адаптер LMX: audio.lm2:2866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2866)

- [`audio\drmp3dec_f32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L2539)

  Помощник для конвертации между f32 и s16.

  **Форма вызова [`drmp3dec_f32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L2539):**

  ```lm2
  audio\dr_mp3\drmp3dec_f32_to_s16(input_in input_out input_num_samples)
  ```

  **Реализация в заголовке:** [dr_mp3.h:2440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-2440) · [Адаптер LMX: audio.lm2:2530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2530)

  Источник: [dr_mp3.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-311) · [Адаптер LMX: audio.lm2:2530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2530) · [dr_mp3.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-312) · [Адаптер LMX: audio.lm2:2530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2530)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_bca8f284b0f812cd).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: dr_mp3.h:312 (dr_mp3: drmp3dec_f32_to_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-312) · [Адаптер LMX: audio.lm2:2530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2530)

  <a id="scenario-more_systems_mp3_pcm_quantize"></a>
  **Перевести звуковые отсчёты в 16-битный PCM**

  Преобразуем плавающие отсчёты от −1 до 1 в целые отсчёты PCM. PCM хранит амплитуду каждого момента времени без сжатия.

  ```lm3
  include: "../bindings/audio.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsMp3PcmQuantize:
      return: int
      run:
          []float: samples := [-1.0, -0.5, 0.0, 0.5, 1.0]
          [5]short: pcm
          audio\dr_mp3\drmp3dec_f32_to_s16(@samples[0] @pcm[0] 5)
          Standard\assert(pcm[0] = -32768 && pcm[1] = -16384 && pcm[2] = 0)
          Standard\assert(pcm[3] = 16384 && pcm[4] = 32767)
          Standard\puts("PCM16 = -32768, -16384, 0, 16384, 32767")
          return: 0
  ```

  Ноль остаётся нулём, крайние значения становятся −32768 и 32767, а половинные амплитуды — −16384 и 16384.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mp3_pcm_quantize.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mp3_pcm_quantize.lm3&lang=ru&ref=main#line-1)

- [`audio\drmp3dec_init`](../../docs/core_catalog/bindings/audio.lm2#L2955)

  Инициализирует декодер низкого уровня.

  **Форма вызова [`drmp3dec_init`](../../docs/core_catalog/bindings/audio.lm2#L2955):**

  ```lm2
  audio\dr_mp3\drmp3dec_init(input_dec)
  ```

  **Реализация в заголовке:** [dr_mp3.h:2337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-2337) · [Адаптер LMX: audio.lm2:2950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2950)

  Источник: [dr_mp3.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-305) · [Адаптер LMX: audio.lm2:2950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2950) · [dr_mp3.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-306) · [Адаптер LMX: audio.lm2:2950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2950)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_bd4b77ae672c761d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: dr_mp3.h:306 (dr_mp3: drmp3dec_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_mp3.h&lang=ru#line-306) · [Адаптер LMX: audio.lm2:2950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2950)

- [`audio\mp3dec_decode_frame`](../../docs/core_catalog/bindings/audio.lm2#L57078)

  Декодирует один frame MPEG, сначала находя следующий frame и пропуская любой начальный мусор или тег ID3v2.

  **Результат:** количество выборок PCM на канал или 0 при ошибке/EOF

  **Форма вызова [`mp3dec_decode_frame`](../../docs/core_catalog/bindings/audio.lm2#L57078):**

  ```lm2
  audio\minimp3\mp3dec_decode_frame(input_dec input_mp3 input_mp3_bytes input_pcm input_info)
  ```

  **Реализация в заголовке:** [minimp3.h:1802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3.h&lang=ru#line-1802) · [Адаптер LMX: audio.lm2:57062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57062)

  Источник: [minimp3.h:1791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3.h&lang=ru#line-1791) · [Адаптер LMX: audio.lm2:57062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57062) · [minimp3.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3.h&lang=ru#line-36) · [Адаптер LMX: audio.lm2:57062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57062)

  [Полная справка](../../docs/core_catalog/bindings/help/media_minimp3.ru.md#method-capi_78e4e0e0ed659329).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: minimp3.h:36 (minimp3: mp3dec_decode_frame)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3.h&lang=ru#line-36) · [Адаптер LMX: audio.lm2:57062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57062)

- [`audio\mp3dec_detect`](../../docs/core_catalog/bindings/audio.lm2#L56803)

  stdio-версии обнаружения файлов, загрузки, итерации и потоковой передачи

  **Форма вызова [`mp3dec_detect`](../../docs/core_catalog/bindings/audio.lm2#L56803):**

  ```lm2
  audio\minimp3\mp3dec_detect(input_file_name)
  ```

  **Реализация в заголовке:** [minimp3_ex.h:1429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-1429) · [Адаптер LMX: audio.lm2:56797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-56797)

  Источник: [minimp3_ex.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-128) · [Адаптер LMX: audio.lm2:56797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-56797) · [minimp3_ex.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-129) · [Адаптер LMX: audio.lm2:56797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-56797)

  [Полная справка](../../docs/core_catalog/bindings/help/media_minimp3.ru.md#method-capi_b313b25441d4e1f5).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: minimp3_ex.h:129 (minimp3: mp3dec_detect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-129) · [Адаптер LMX: audio.lm2:56797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-56797)

- [`audio\mp3dec_detect_buf`](../../docs/core_catalog/bindings/audio.lm2#L56854)

  определить format mp3/mpa

  **Форма вызова [`mp3dec_detect_buf`](../../docs/core_catalog/bindings/audio.lm2#L56854):**

  ```lm2
  audio\minimp3\mp3dec_detect_buf(input_buf input_buf_size)
  ```

  **Реализация в заголовке:** [minimp3_ex.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-285) · [Адаптер LMX: audio.lm2:56846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-56846)

  Источник: [minimp3_ex.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-111) · [Адаптер LMX: audio.lm2:56846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-56846) · [minimp3_ex.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-112) · [Адаптер LMX: audio.lm2:56846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-56846)

  [Полная справка](../../docs/core_catalog/bindings/help/media_minimp3.ru.md#method-capi_7e39e65659d399ff).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: minimp3_ex.h:112 (minimp3: mp3dec_detect_buf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-112) · [Адаптер LMX: audio.lm2:56846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-56846)

- [`audio\mp3dec_detect_cb`](../../docs/core_catalog/bindings/audio.lm2#L57018)

  **Форма вызова [`mp3dec_detect_cb`](../../docs/core_catalog/bindings/audio.lm2#L57018):**

  ```lm2
  audio\minimp3\mp3dec_detect_cb(input_io input_buf input_buf_size)
  ```

  **Реализация в заголовке:** [minimp3_ex.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-290) · [Адаптер LMX: audio.lm2:57009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57009)

  Источник: [minimp3_ex.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-113) · [Адаптер LMX: audio.lm2:57009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57009)

  [Полная справка](../../docs/core_catalog/bindings/help/media_minimp3.ru.md#method-capi_b5821f136a1da6ac).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: minimp3_ex.h:113 (minimp3: mp3dec_detect_cb)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-113) · [Адаптер LMX: audio.lm2:57009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57009)

- [`audio\mp3dec_detect_w`](../../docs/core_catalog/bindings/audio.lm2#L56813)

  **Форма вызова [`mp3dec_detect_w`](../../docs/core_catalog/bindings/audio.lm2#L56813):**

  ```lm2
  audio\minimp3\mp3dec_detect_w(input_file_name)
  ```

  **Реализация в заголовке:** [minimp3_ex.h:1483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-1483) · [Адаптер LMX: audio.lm2:56808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-56808)

  Источник: [minimp3_ex.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-134) · [Адаптер LMX: audio.lm2:56808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-56808)

  [Полная справка](../../docs/core_catalog/bindings/help/media_minimp3.ru.md#method-capi_4dc354e12a705be6).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: minimp3_ex.h:134 (minimp3: mp3dec_detect_w)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-134) · [Адаптер LMX: audio.lm2:56808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-56808)

- [`audio\mp3dec_ex_close`](../../docs/core_catalog/bindings/audio.lm2#L57227)

  **Форма вызова [`mp3dec_ex_close`](../../docs/core_catalog/bindings/audio.lm2#L57227):**

  ```lm2
  audio\minimp3\mp3dec_ex_close(input_dec)
  ```

  **Реализация в заголовке — варианты исходников:** [minimp3_ex.h:1466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-1466) · [Адаптер LMX: audio.lm2:57222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57222) · [minimp3_ex.h:1519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-1519) · [Адаптер LMX: audio.lm2:57222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57222)

  Источник: [minimp3_ex.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-123) · [Адаптер LMX: audio.lm2:57222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57222)

  [Полная справка](../../docs/core_catalog/bindings/help/media_minimp3.ru.md#method-capi_e09c6536df236407).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: minimp3_ex.h:123 (minimp3: mp3dec_ex_close)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-123) · [Адаптер LMX: audio.lm2:57222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57222)

- [`audio\mp3dec_ex_open`](../../docs/core_catalog/bindings/audio.lm2#L56903)

  **Форма вызова [`mp3dec_ex_open`](../../docs/core_catalog/bindings/audio.lm2#L56903):**

  ```lm2
  audio\minimp3\mp3dec_ex_open(input_dec input_file_name input_flags)
  ```

  **Реализация в заголовке:** [minimp3_ex.h:1456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-1456) · [Адаптер LMX: audio.lm2:56892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-56892)

  Источник: [minimp3_ex.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-132) · [Адаптер LMX: audio.lm2:56892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-56892)

  [Полная справка](../../docs/core_catalog/bindings/help/media_minimp3.ru.md#method-capi_52d2135103a491db).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: minimp3_ex.h:132 (minimp3: mp3dec_ex_open)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-132) · [Адаптер LMX: audio.lm2:56892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-56892)

- [`audio\mp3dec_ex_open_buf`](../../docs/core_catalog/bindings/audio.lm2#L56922)

  потоковый декодер с возможностью поиска

  **Форма вызова [`mp3dec_ex_open_buf`](../../docs/core_catalog/bindings/audio.lm2#L56922):**

  ```lm2
  audio\minimp3\mp3dec_ex_open_buf(input_dec input_buf input_buf_size input_flags)
  ```

  **Реализация в заголовке:** [minimp3_ex.h:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-737) · [Адаптер LMX: audio.lm2:56908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-56908)

  Источник: [minimp3_ex.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-120) · [Адаптер LMX: audio.lm2:56908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-56908) · [minimp3_ex.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-121) · [Адаптер LMX: audio.lm2:56908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-56908)

  [Полная справка](../../docs/core_catalog/bindings/help/media_minimp3.ru.md#method-capi_bbb82ed76de042e8).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: minimp3_ex.h:121 (minimp3: mp3dec_ex_open_buf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-121) · [Адаптер LMX: audio.lm2:56908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-56908)

- [`audio\mp3dec_ex_open_cb`](../../docs/core_catalog/bindings/audio.lm2#L56970)

  **Форма вызова [`mp3dec_ex_open_cb`](../../docs/core_catalog/bindings/audio.lm2#L56970):**

  ```lm2
  audio\minimp3\mp3dec_ex_open_cb(input_dec input_io input_flags)
  ```

  **Реализация в заголовке:** [minimp3_ex.h:1064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-1064) · [Адаптер LMX: audio.lm2:56959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-56959)

  Источник: [minimp3_ex.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-122) · [Адаптер LMX: audio.lm2:56959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-56959)

  [Полная справка](../../docs/core_catalog/bindings/help/media_minimp3.ru.md#method-capi_56c1d346c362e5a7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: minimp3_ex.h:122 (minimp3: mp3dec_ex_open_cb)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-122) · [Адаптер LMX: audio.lm2:56959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-56959)

- [`audio\mp3dec_ex_open_w`](../../docs/core_catalog/bindings/audio.lm2#L56938)

  **Форма вызова [`mp3dec_ex_open_w`](../../docs/core_catalog/bindings/audio.lm2#L56938):**

  ```lm2
  audio\minimp3\mp3dec_ex_open_w(input_dec input_file_name input_flags)
  ```

  **Реализация в заголовке:** [minimp3_ex.h:1510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-1510) · [Адаптер LMX: audio.lm2:56927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-56927)

  Источник: [minimp3_ex.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-137) · [Адаптер LMX: audio.lm2:56927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-56927)

  [Полная справка](../../docs/core_catalog/bindings/help/media_minimp3.ru.md#method-capi_9bc6cfce8e6365db).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: minimp3_ex.h:137 (minimp3: mp3dec_ex_open_w)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-137) · [Адаптер LMX: audio.lm2:56927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-56927)

- [`audio\mp3dec_ex_read`](../../docs/core_catalog/bindings/audio.lm2#L56954)

  **Форма вызова [`mp3dec_ex_read`](../../docs/core_catalog/bindings/audio.lm2#L56954):**

  ```lm2
  audio\minimp3\mp3dec_ex_read(input_dec input_buf input_samples)
  ```

  **Реализация в заголовке:** [minimp3_ex.h:1037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-1037) · [Адаптер LMX: audio.lm2:56943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-56943)

  Источник: [minimp3_ex.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-126) · [Адаптер LMX: audio.lm2:56943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-56943)

  [Полная справка](../../docs/core_catalog/bindings/help/media_minimp3.ru.md#method-capi_d90207d202d0351e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: minimp3_ex.h:126 (minimp3: mp3dec_ex_read)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-126) · [Адаптер LMX: audio.lm2:56943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-56943)

- [`audio\mp3dec_ex_read_frame`](../../docs/core_catalog/bindings/audio.lm2#L56990)

  **Форма вызова [`mp3dec_ex_read_frame`](../../docs/core_catalog/bindings/audio.lm2#L56990):**

  ```lm2
  audio\minimp3\mp3dec_ex_read_frame(input_dec input_buf input_frame_info input_max_samples)
  ```

  **Реализация в заголовке:** [minimp3_ex.h:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-937) · [Адаптер LMX: audio.lm2:56975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-56975)

  Источник: [minimp3_ex.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-125) · [Адаптер LMX: audio.lm2:56975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-56975)

  [Полная справка](../../docs/core_catalog/bindings/help/media_minimp3.ru.md#method-capi_b27b07194f0c01b3).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: minimp3_ex.h:125 (minimp3: mp3dec_ex_read_frame)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-125) · [Адаптер LMX: audio.lm2:56975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-56975)

- [`audio\mp3dec_ex_seek`](../../docs/core_catalog/bindings/audio.lm2#L57004)

  **Форма вызова [`mp3dec_ex_seek`](../../docs/core_catalog/bindings/audio.lm2#L57004):**

  ```lm2
  audio\minimp3\mp3dec_ex_seek(input_dec input_position)
  ```

  **Реализация в заголовке:** [minimp3_ex.h:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-781) · [Адаптер LMX: audio.lm2:56995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-56995)

  Источник: [minimp3_ex.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-124) · [Адаптер LMX: audio.lm2:56995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-56995)

  [Полная справка](../../docs/core_catalog/bindings/help/media_minimp3.ru.md#method-capi_006e1e36ac88decf).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: minimp3_ex.h:124 (minimp3: mp3dec_ex_seek)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-124) · [Адаптер LMX: audio.lm2:56995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-56995)

- [`audio\mp3dec_f32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L56841)

  **Форма вызова [`mp3dec_f32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L56841):**

  ```lm2
  audio\minimp3\mp3dec_f32_to_s16(input_in input_out input_num_samples)
  ```

  **Реализация в заголовке:** [minimp3.h:1899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3.h&lang=ru#line-1899) · [Адаптер LMX: audio.lm2:56833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-56833)

  Источник: [minimp3.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3.h&lang=ru#line-34) · [Адаптер LMX: audio.lm2:56833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-56833)

  [Полная справка](../../docs/core_catalog/bindings/help/media_minimp3.ru.md#method-capi_688dd86b048a6b71).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: minimp3.h:34 (minimp3: mp3dec_f32_to_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3.h&lang=ru#line-34) · [Адаптер LMX: audio.lm2:56833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-56833)

- [`audio\mp3dec_init`](../../docs/core_catalog/bindings/audio.lm2#L57236)

  **Форма вызова [`mp3dec_init`](../../docs/core_catalog/bindings/audio.lm2#L57236):**

  ```lm2
  audio\minimp3\mp3dec_init(input_dec)
  ```

  **Реализация в заголовке:** [minimp3.h:1786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3.h&lang=ru#line-1786) · [Адаптер LMX: audio.lm2:57232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57232)

  Источник: [minimp3.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3.h&lang=ru#line-29) · [Адаптер LMX: audio.lm2:57232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57232)

  [Полная справка](../../docs/core_catalog/bindings/help/media_minimp3.ru.md#method-capi_826d8c880af3e96c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: minimp3.h:29 (minimp3: mp3dec_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3.h&lang=ru#line-29) · [Адаптер LMX: audio.lm2:57232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57232)

  <a id="scenario-more_systems_mp3_silent_frame"></a>
  **Декодировать бесшумный кадр MP3**

  Составим кадр MPEG-1 Layer III с частотой 44,1 кГц и нулевыми аудиоданными. Декодер получает один целый кадр из 417 байтов.

  ```lm3
  include: "../bindings/audio.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsMp3SilentFrame:
      return: int
      run:
          [417]uchar: frame
          Standard\memset(@frame[0] 0 417)
          frame[0] := 0xff
          frame[1] := 0xfb
          frame[2] := 0x90
          audio\minimp3\mp3dec_t: decoder
          audio\minimp3\mp3dec_frame_info_t: info
          [2304]short: pcm
          audio\minimp3\mp3dec_init(@decoder)
          int: samples := audio\minimp3\mp3dec_decode_frame(@decoder @frame[0] 417 @pcm[0] @info)
          Standard\assert(samples = 1152 && info\channels = 2 && info\hz = 44100)
          Standard\assert(info\frame_bytes = 417)
          int: i := 0
          while: i < samples * info\channels
              Standard\assert(pcm[i] = 0)
              i += 1
          Standard\puts("MP3: 1152 silent stereo samples at 44100 Hz")
          return: 0
  ```

  Результат — 1152 стереоотсчёта на канал, все значения PCM равны нулю. Метаданные показывают два канала и частоту 44100 Гц.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mp3_silent_frame.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mp3_silent_frame.lm3&lang=ru&ref=main#line-1)

- [`audio\mp3dec_iterate`](../../docs/core_catalog/bindings/audio.lm2#L56828)

  **Форма вызова [`mp3dec_iterate`](../../docs/core_catalog/bindings/audio.lm2#L56828):**

  ```lm2
  audio\minimp3\mp3dec_iterate(input_file_name input_callback input_user_data)
  ```

  **Реализация в заголовке:** [minimp3_ex.h:1447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-1447) · [Адаптер LMX: audio.lm2:56818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-56818)

  Источник: [minimp3_ex.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-131) · [Адаптер LMX: audio.lm2:56818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-56818)

  [Полная справка](../../docs/core_catalog/bindings/help/media_minimp3.ru.md#method-capi_48960870eab676e3).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: minimp3_ex.h:131 (minimp3: mp3dec_iterate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-131) · [Адаптер LMX: audio.lm2:56818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-56818)

- [`audio\mp3dec_iterate_buf`](../../docs/core_catalog/bindings/audio.lm2#L56872)

  перебирать frame

  **Форма вызова [`mp3dec_iterate_buf`](../../docs/core_catalog/bindings/audio.lm2#L56872):**

  ```lm2
  audio\minimp3\mp3dec_iterate_buf(input_buf input_buf_size input_callback input_user_data)
  ```

  **Реализация в заголовке:** [minimp3_ex.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-557) · [Адаптер LMX: audio.lm2:56859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-56859)

  Источник: [minimp3_ex.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-117) · [Адаптер LMX: audio.lm2:56859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-56859) · [minimp3_ex.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-118) · [Адаптер LMX: audio.lm2:56859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-56859)

  [Полная справка](../../docs/core_catalog/bindings/help/media_minimp3.ru.md#method-capi_5c23372f0261e08c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: minimp3_ex.h:118 (minimp3: mp3dec_iterate_buf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-118) · [Адаптер LMX: audio.lm2:56859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-56859)

- [`audio\mp3dec_iterate_cb`](../../docs/core_catalog/bindings/audio.lm2#L57037)

  **Форма вызова [`mp3dec_iterate_cb`](../../docs/core_catalog/bindings/audio.lm2#L57037):**

  ```lm2
  audio\minimp3\mp3dec_iterate_cb(input_io input_buf input_buf_size input_callback input_user_data)
  ```

  **Реализация в заголовке:** [minimp3_ex.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-597) · [Адаптер LMX: audio.lm2:57023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57023)

  Источник: [minimp3_ex.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-119) · [Адаптер LMX: audio.lm2:57023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57023)

  [Полная справка](../../docs/core_catalog/bindings/help/media_minimp3.ru.md#method-capi_e2a7abe504114a0c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: minimp3_ex.h:119 (minimp3: mp3dec_iterate_cb)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-119) · [Адаптер LMX: audio.lm2:57023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57023)

- [`audio\mp3dec_iterate_w`](../../docs/core_catalog/bindings/audio.lm2#L56887)

  **Форма вызова [`mp3dec_iterate_w`](../../docs/core_catalog/bindings/audio.lm2#L56887):**

  ```lm2
  audio\minimp3\mp3dec_iterate_w(input_file_name input_callback input_user_data)
  ```

  **Реализация в заголовке:** [minimp3_ex.h:1501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-1501) · [Адаптер LMX: audio.lm2:56877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-56877)

  Источник: [minimp3_ex.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-136) · [Адаптер LMX: audio.lm2:56877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-56877)

  [Полная справка](../../docs/core_catalog/bindings/help/media_minimp3.ru.md#method-capi_49daa7512a1cc6a1).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: minimp3_ex.h:136 (minimp3: mp3dec_iterate_w)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-136) · [Адаптер LMX: audio.lm2:56877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-56877)

- [`audio\mp3dec_load`](../../docs/core_catalog/bindings/audio.lm2#L57057)

  **Форма вызова [`mp3dec_load`](../../docs/core_catalog/bindings/audio.lm2#L57057):**

  ```lm2
  audio\minimp3\mp3dec_load(input_dec input_file_name input_info input_progress_cb input_user_data)
  ```

  **Реализация в заголовке:** [minimp3_ex.h:1438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-1438) · [Адаптер LMX: audio.lm2:57042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57042)

  Источник: [minimp3_ex.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-130) · [Адаптер LMX: audio.lm2:57042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57042)

  [Полная справка](../../docs/core_catalog/bindings/help/media_minimp3.ru.md#method-capi_412788c6a4131acd).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: minimp3_ex.h:130 (minimp3: mp3dec_load)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-130) · [Адаптер LMX: audio.lm2:57042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57042)

- [`audio\mp3dec_load_buf`](../../docs/core_catalog/bindings/audio.lm2#L57101)

  декодировать весь буферный блок

  **Форма вызова [`mp3dec_load_buf`](../../docs/core_catalog/bindings/audio.lm2#L57101):**

  ```lm2
  audio\minimp3\mp3dec_load_buf(input_dec input_buf input_buf_size input_info input_progress_cb input_user_data)
  ```

  **Реализация в заголовке:** [minimp3_ex.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-329) · [Адаптер LMX: audio.lm2:57083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57083)

  Источник: [minimp3_ex.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-114) · [Адаптер LMX: audio.lm2:57083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57083) · [minimp3_ex.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-115) · [Адаптер LMX: audio.lm2:57083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57083)

  [Полная справка](../../docs/core_catalog/bindings/help/media_minimp3.ru.md#method-capi_d1c3fc89c8031670).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: minimp3_ex.h:115 (minimp3: mp3dec_load_buf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-115) · [Адаптер LMX: audio.lm2:57083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57083)

- [`audio\mp3dec_load_cb`](../../docs/core_catalog/bindings/audio.lm2#L57145)

  **Форма вызова [`mp3dec_load_cb`](../../docs/core_catalog/bindings/audio.lm2#L57145):**

  ```lm2
  audio\minimp3\mp3dec_load_cb(input_dec input_io input_buf input_buf_size input_info input_progress_cb input_user_data)
  ```

  **Реализация в заголовке:** [minimp3_ex.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-334) · [Адаптер LMX: audio.lm2:57126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57126)

  Источник: [minimp3_ex.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-116) · [Адаптер LMX: audio.lm2:57126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57126)

  [Полная справка](../../docs/core_catalog/bindings/help/media_minimp3.ru.md#method-capi_b387f78a758f511f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: minimp3_ex.h:116 (minimp3: mp3dec_load_cb)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-116) · [Адаптер LMX: audio.lm2:57126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57126)

- [`audio\mp3dec_load_w`](../../docs/core_catalog/bindings/audio.lm2#L57121)

  **Форма вызова [`mp3dec_load_w`](../../docs/core_catalog/bindings/audio.lm2#L57121):**

  ```lm2
  audio\minimp3\mp3dec_load_w(input_dec input_file_name input_info input_progress_cb input_user_data)
  ```

  **Реализация в заголовке:** [minimp3_ex.h:1492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-1492) · [Адаптер LMX: audio.lm2:57106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57106)

  Источник: [minimp3_ex.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-135) · [Адаптер LMX: audio.lm2:57106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57106)

  [Полная справка](../../docs/core_catalog/bindings/help/media_minimp3.ru.md#method-capi_09ef368158620a73).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: MP3](https://ru.wikipedia.org/wiki/MP3) · [Исходник C: minimp3_ex.h:135 (minimp3: mp3dec_load_w)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminimp3%2Fminimp3_ex.h&lang=ru#line-135) · [Адаптер LMX: audio.lm2:57106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57106)

<a id="example-capi_decf731eafcbadf0"></a>
#### Пример на LMX · `drmp3dec_decode_frame`

После `drmp3dec_init` передадим декодеру 16 нулевых байтов. Подготовим описание кадра и буфер на `DRMP3_MAX_SAMPLES_PER_FRAME` отсчётов.

```lm2
ReadMp3Frame:
    @audio\dr_mp3\drmp3dec: decoder
    const: @audio\dr_mp3\drmp3_uint8: data
    @: samples
    @audio\dr_mp3\drmp3dec_frame_info: information
    return: int
    run:
        int: size := 16
        return: audio\dr_mp3\drmp3dec_decode_frame(decoder data size samples information)
```

Полного звукового кадра в этих данных нет. Функция вернёт 0, поэтому читать отсчёты из буфера нельзя.

[`drmp3dec_decode_frame`](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#method-capi_decf731eafcbadf0) · [Исходные данные](../../docs/core_catalog/bindings/media_dr_mp3.help.lm2#L78) · [Проверка вызова](../../docs/core_catalog/bindings/media_dr_mp3.help.lm2#L103)

**Практические примеры**

- [Перевести звуковые отсчёты в 16-битный PCM](../../docs/core_catalog/bindings/help/media_dr_mp3.ru.md#scenario-more_systems_mp3_pcm_quantize)

<a id="example-capi_7e39e65659d399ff"></a>
#### Пример на LMX · `mp3dec_detect_buf`

Попробуем определить формат по буферу из 16 нулевых байтов.

```lm2
DetectMp3:
    const: @uint8_t: bytes
    return: int
    run:
        size_t: length := 16
        return: audio\minimp3\mp3dec_detect_buf(bytes length)
```

Результат −4 сообщает, что не найдено ни метки ID3, ни звукового кадра MP3. Такой буфер нельзя принять за начало записи.

[`mp3dec_detect_buf`](../../docs/core_catalog/bindings/help/media_minimp3.ru.md#method-capi_7e39e65659d399ff) · [Исходные данные](../../docs/core_catalog/bindings/media_minimp3.help.lm2#L58) · [Проверка вызова](../../docs/core_catalog/bindings/media_minimp3.help.lm2#L73)

**Практические примеры**

- [Декодировать бесшумный кадр MP3](../../docs/core_catalog/bindings/help/media_minimp3.ru.md#scenario-more_systems_mp3_silent_frame)

<a id="family-audio-buffer"></a>
### Буферы PCM

| Аргументы | Назначение и использование |
| --- | --- |
| `pAudioBuffer`, `pAudioBufferRef` | Источник PCM и его текущая позиция чтения. |
| `pFramesOut`, `frameCount` | Выходной буфер, запрошенные PCM-кадры и фактически прочитанное число кадров. |
| `loop` | Разрешает продолжить чтение с начала буфера при достижении конца. |

- [`audio\ma_audio_buffer_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47039)

  **Форма вызова [`ma_audio_buffer_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47039):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_read_pcm_frames(input_pAudioBuffer input_pFramesOut input_frameCount input_loop)
  ```

  <a id="worked-capi_521a9bfbad8a2922"></a>
  **Пример на LMX · `ma_audio_buffer_read_pcm_frames`**

  В конце записи осталось 80 кадров. Подготовим место для 256 кадров и отключим повторение.

  ```lm2
  ReadTail:
      @audio\miniaudio\ma_audio_buffer: clip
      @: output
      return: audio\miniaudio\ma_uint64
      run:
          audio\miniaudio\ma_uint64: requested := 256
          audio\miniaudio\ma_bool32: loop := 0
          return: audio\miniaudio\ma_audio_buffer_read_pcm_frames(clip output requested loop)
  ```

  Метод вернёт 80. Остаток выходного буфера нужно заполнить отдельно, например тишиной.

  **Реализация в заголовке:** [miniaudio.h:60629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60629) · [Адаптер LMX: audio.lm2:47025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47025)

  Источник: [miniaudio.h:5950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5950) · [Адаптер LMX: audio.lm2:47025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47025) · [miniaudio.h:60629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60629) · [Адаптер LMX: audio.lm2:47025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47025)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_521a9bfbad8a2922).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_audio_buffer_ref_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47099)

  **Форма вызова [`ma_audio_buffer_ref_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47099):**

  ```lm2
  audio\miniaudio\ma_audio_buffer_ref_read_pcm_frames(input_pAudioBufferRef input_pFramesOut input_frameCount input_loop)
  ```

  **Реализация в заголовке:** [miniaudio.h:60294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60294) · [Адаптер LMX: audio.lm2:47085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47085)

  Источник: [miniaudio.h:5914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5914) · [Адаптер LMX: audio.lm2:47085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47085) · [miniaudio.h:60294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-60294) · [Адаптер LMX: audio.lm2:47085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47085)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_79fc9e7e632c09e1).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

<a id="family-audio-source"></a>
### Общий интерфейс источника

| Аргументы | Назначение и использование |
| --- | --- |
| `pDataSource` | Источник PCM и его текущая позиция чтения. |
| `pFramesOut`, `frameCount`, `pFramesRead` | Выходной буфер, запрошенные PCM-кадры и фактически прочитанное число кадров. |

- [`audio\ma_data_source_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47642)

  Должен поддерживать pFramesOut = NULL , в этом случае следует выполнить прямой поиск.

  **Форма вызова [`ma_data_source_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47642):**

  ```lm2
  audio\miniaudio\ma_data_source_read_pcm_frames(input_pDataSource input_pFramesOut input_frameCount input_pFramesRead)
  ```

  <a id="worked-capi_a52772972a3599e4"></a>
  **Пример на LMX · `ma_data_source_read_pcm_frames`**

  Прочитаем 10 миллисекунд звука при 48 000 Гц. Выделим место для 480 кадров в формате источника и отдельное поле для счётчика.

  ```lm2
  ReadChunk:
      @audio\miniaudio\ma_data_source: source
      @: output
      @audio\miniaudio\ma_uint64: framesRead
      return: audio\miniaudio\ma_result
      run:
          audio\miniaudio\ma_uint64: requested := 480
          return: audio\miniaudio\ma_data_source_read_pcm_frames(source output requested framesRead)
  ```

  При полном чтении счётчик равен 480. У конца записи проверяем и код возврата, и фактическое число кадров.

  **Реализация в заголовке:** [miniaudio.h:59536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59536) · [Адаптер LMX: audio.lm2:47627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47627)

  Источник: [miniaudio.h:5876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5876) · [Адаптер LMX: audio.lm2:47627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47627) · [miniaudio.h:59536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59536) · [Адаптер LMX: audio.lm2:47627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47627)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a52772972a3599e4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

<a id="family-audio-resource"></a>
### Управление ресурсами

| Аргументы | Назначение и использование |
| --- | --- |
| `pDataBuffer`, `pDataSource`, `pDataStream` | Источник PCM и его текущая позиция чтения. |
| `pFramesOut`, `frameCount`, `pFramesRead` | Выходной буфер, запрошенные PCM-кадры и фактически прочитанное число кадров. |
| `pResourceManager`, `pName`, `pData`, `format`, `channels`, `sampleRate` | При регистрации PCM задаются менеджер, имя, данные, формат, каналы и частота в Hz. |

- [`audio\ma_resource_manager_data_buffer_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50750)

  **Форма вызова [`ma_resource_manager_data_buffer_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50750):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_buffer_read_pcm_frames(input_pDataBuffer input_pFramesOut input_frameCount input_pFramesRead)
  ```

  <a id="worked-capi_790295cf67e1abf5"></a>
  **Пример на LMX · `ma_resource_manager_data_buffer_read_pcm_frames`**

  Из загруженной записи прочитаем первые 128 кадров. Буфер вывода вмещает этот объём с учётом всех каналов.

  ```lm2
  ReadIntro:
      @audio\miniaudio\ma_resource_manager_data_buffer: clip
      @: output
      @audio\miniaudio\ma_uint64: count
      return: audio\miniaudio\ma_result
      run:
          audio\miniaudio\ma_uint64: request := 128
          return: audio\miniaudio\ma_resource_manager_data_buffer_read_pcm_frames(clip output request count)
  ```

  При успехе в count записано число прочитанных кадров. Следующее чтение продолжится с новой позиции.

  **Реализация в заголовке:** [miniaudio.h:71635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71635) · [Адаптер LMX: audio.lm2:50736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50736)

  Источник: [miniaudio.h:10579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10579) · [Адаптер LMX: audio.lm2:50736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50736) · [miniaudio.h:71635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71635) · [Адаптер LMX: audio.lm2:50736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50736)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_790295cf67e1abf5).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_source_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50852)

  **Форма вызова [`ma_resource_manager_data_source_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50852):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_source_read_pcm_frames(input_pDataSource input_pFramesOut input_frameCount input_pFramesRead)
  ```

  **Реализация в заголовке:** [miniaudio.h:72868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72868) · [Адаптер LMX: audio.lm2:50838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50838)

  Источник: [miniaudio.h:10610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10610) · [Адаптер LMX: audio.lm2:50838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50838) · [miniaudio.h:72868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72868) · [Адаптер LMX: audio.lm2:50838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50838)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_b68ccfc5a649d700).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_data_stream_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50954)

  **Форма вызова [`ma_resource_manager_data_stream_read_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50954):**

  ```lm2
  audio\miniaudio\ma_resource_manager_data_stream_read_pcm_frames(input_pDataStream input_pFramesOut input_frameCount input_pFramesRead)
  ```

  **Реализация в заголовке:** [miniaudio.h:72478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72478) · [Адаптер LMX: audio.lm2:50940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50940)

  Источник: [miniaudio.h:10594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10594) · [Адаптер LMX: audio.lm2:50940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50940) · [miniaudio.h:72478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72478) · [Адаптер LMX: audio.lm2:50940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50940)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_95f0b9656a4f556e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_register_decoded_data`](../../docs/core_catalog/bindings/audio.lm2#L50444)

  Не копирует. Увеличивает reference count, если он уже существует, и возвращает MA_SUCCESS.

  **Форма вызова [`ma_resource_manager_register_decoded_data`](../../docs/core_catalog/bindings/audio.lm2#L50444):**

  ```lm2
  audio\miniaudio\ma_resource_manager_register_decoded_data(input_pResourceManager input_pName input_pData input_frameCount input_format input_channels input_sampleRate)
  ```

  **Реализация в заголовке:** [miniaudio.h:71974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71974) · [Адаптер LMX: audio.lm2:50424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50424)

  Источник: [miniaudio.h:10564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10564) · [Адаптер LMX: audio.lm2:50424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50424) · [miniaudio.h:71974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71974) · [Адаптер LMX: audio.lm2:50424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50424)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_ead7284cebdfbfae).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_resource_manager_register_decoded_data_w`](../../docs/core_catalog/bindings/audio.lm2#L50601)

  **Форма вызова [`ma_resource_manager_register_decoded_data_w`](../../docs/core_catalog/bindings/audio.lm2#L50601):**

  ```lm2
  audio\miniaudio\ma_resource_manager_register_decoded_data_w(input_pResourceManager input_pName input_pData input_frameCount input_format input_channels input_sampleRate)
  ```

  **Реализация в заголовке:** [miniaudio.h:71979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71979) · [Адаптер LMX: audio.lm2:50582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50582)

  Источник: [miniaudio.h:10565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10565) · [Адаптер LMX: audio.lm2:50582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50582) · [miniaudio.h:71979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71979) · [Адаптер LMX: audio.lm2:50582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50582)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_50c0cff205c65dc1).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
