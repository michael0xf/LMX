# Звук

Звук — библиотеки cute_sound, dr_flac, dr_mp3, dr_wav, jo_mp1, miniaudio, minimp3, SDL 3 и TinySoundFont.

[Все группы операторов](../operators.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `audio`.

PCM-кадр содержит по одному отсчёту каждого канала. Формат отсчёта, число каналов и частота дискретизации задают представление звука; преобразование формата, resampling и смешивание выполняют разные задачи.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| dr_wav | [Справка](../../docs/core_catalog/bindings/media_dr_wav.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L2904) | Чтение и запись WAV и преобразование упакованных отсчётов независимо от порядка байтов платформы. |
| jo_mp1 | [Справка](../../docs/core_catalog/bindings/media_jo_mp1.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/media_jo_mp1.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L39549) | Декодирование звука MPEG Layer I. |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L39572) | Создание аудиоустройств и обработка PCM с явным владением. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L57300) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

## Связанные группы

- [Обработка сигналов](audio-dsp.ru.md) — `audio.dsp`.
- [Передача данных через звук](audio-modem.ru.md) — `audio.modem`.

## Операции по назначению

| Раздел | Операций |
| --- | ---: |
| [Устройства и потоки](audio--devices.ru.md) | 89 |
| [Звуковой движок и граф обработки](audio--engine.ru.md) | 83 |
| [Файлы, контейнеры и позиционирование](audio--files.ru.md) | 61 |
| [Чтение и декодирование](audio--decoding.ru.md) | 143 |
| [Буферы и источники данных](audio--buffers.ru.md) | 146 |
| [Форматы сэмплов и каналы](audio--conversion.ru.md) | 91 |
| [Фильтры и эффекты](audio--filters.ru.md) | 159 |
| [Синтез и музыкальные инструменты](audio--synthesis.ru.md) | 78 |
| [Пространственный звук](audio--spatial.ru.md) | 136 |
| [Воспроизведение и управление звуком](audio--sound.ru.md) | 126 |
| [Память, синхронизация и диагностика](audio--utilities.ru.md) | 66 |

## Содержание

- [Запись и кодирование](#purpose-encoding)
- [Изменение частоты дискретизации](#purpose-resampling)
- [Смешивание и обработка сэмплов](#purpose-mixing)

<a id="purpose-encoding"></a>
## Запись и кодирование

Кодировщик получает PCM в согласованном формате и записывает поток или контейнер. При завершении записи закрытие объекта позволяет дописать служебные данные контейнера.

| Аргументы | Назначение и использование |
| --- | --- |
| `pWav`, `pEncoder` | Состояние открытого кодировщика или WAV-файла; оно сохраняется между записями. |
| `pFormat`, `pConfig` | Формат записываемого потока: кодирование, каналы, частота и разрядность. |
| `filename`, `pFilePath`, `pVFS`, `onWrite`, `onSeek`, `pUserData` | Файл, виртуальный ввод-вывод либо callback записи/позиционирования с пользовательскими данными. |
| `pData`, `framesToWrite`, `totalSampleCount`, `totalPCMFrameCount` | `pData` — записываемые данные; `framesToWrite` и `totalPCMFrameCount` считают кадры, `totalSampleCount` — отдельные отсчёты всех каналов. |
| `ppData`, `pDataSize` | При записи в память получают адрес и размер сформированного буфера. |
| `pMetadata`, `metadataCount` | Массив метаданных WAV и число его элементов. |

- [`audio.drwav_init_file_write`](../../docs/core_catalog/bindings/audio.lm2#L3320)

  Помощник для инициализации волнового файла для записи с помощью stdio.

  **Форма вызова [`drwav_init_file_write`](../../docs/core_catalog/bindings/audio.lm2#L3320):**

  ```lm2
  audio.dr_wav\drwav_init_file_write(input_pWav input_filename input_pFormat input_pAllocationCallbacks)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Он удерживает внутренний object FILE до вызова drwav_uninit(). Имейте это в виду, если вы кэшируете object drwav, поскольку операционная система может ограничить количество file handle, которые приложение может открыть в любой момент времени.

  </details>

  **Реализация в заголовке:** [dr_wav.h:5581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5581) · [LMX adapter: audio.lm2:3306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3306)

  Источник: [dr_wav.h:1255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1255) · [LMX adapter: audio.lm2:3306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3306) · [dr_wav.h:1262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1262) · [LMX adapter: audio.lm2:3306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3306)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_db60c6ab041f16ff).

  <a id="reading-method-capi_db60c6ab041f16ff"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.drwav_init_file_write_sequential`](../../docs/core_catalog/bindings/audio.lm2#L3301)

  **Форма вызова [`drwav_init_file_write_sequential`](../../docs/core_catalog/bindings/audio.lm2#L3301):**

  ```lm2
  audio.dr_wav\drwav_init_file_write_sequential(input_pWav input_filename input_pFormat input_totalSampleCount input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_wav.h:5586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5586) · [LMX adapter: audio.lm2:3285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3285)

  Источник: [dr_wav.h:1263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1263) · [LMX adapter: audio.lm2:3285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3285)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_ac9ae8dcf2e64baf).

  <a id="reading-method-capi_ac9ae8dcf2e64baf"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.drwav_init_file_write_sequential_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L3281)

  **Форма вызова [`drwav_init_file_write_sequential_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L3281):**

  ```lm2
  audio.dr_wav\drwav_init_file_write_sequential_pcm_frames(input_pWav input_filename input_pFormat input_totalPCMFrameCount input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_wav.h:5591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5591) · [LMX adapter: audio.lm2:3265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3265)

  Источник: [dr_wav.h:1264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1264) · [LMX adapter: audio.lm2:3265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3265)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_12e57dc248a5d080).

  <a id="reading-method-capi_12e57dc248a5d080"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.drwav_init_file_write_sequential_pcm_frames_w`](../../docs/core_catalog/bindings/audio.lm2#L3460)

  **Форма вызова [`drwav_init_file_write_sequential_pcm_frames_w`](../../docs/core_catalog/bindings/audio.lm2#L3460):**

  ```lm2
  audio.dr_wav\drwav_init_file_write_sequential_pcm_frames_w(input_pWav input_filename input_pFormat input_totalPCMFrameCount input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_wav.h:5611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5611) · [LMX adapter: audio.lm2:3444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3444)

  Источник: [dr_wav.h:1267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1267) · [LMX adapter: audio.lm2:3444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3444)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_1d82ea451ad3ce6c).

  <a id="reading-method-capi_1d82ea451ad3ce6c"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.drwav_init_file_write_sequential_w`](../../docs/core_catalog/bindings/audio.lm2#L3480)

  **Форма вызова [`drwav_init_file_write_sequential_w`](../../docs/core_catalog/bindings/audio.lm2#L3480):**

  ```lm2
  audio.dr_wav\drwav_init_file_write_sequential_w(input_pWav input_filename input_pFormat input_totalSampleCount input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_wav.h:5606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5606) · [LMX adapter: audio.lm2:3464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3464)

  Источник: [dr_wav.h:1266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1266) · [LMX adapter: audio.lm2:3464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3464)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_25c77a1b7346429d).

  <a id="reading-method-capi_25c77a1b7346429d"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.drwav_init_file_write_w`](../../docs/core_catalog/bindings/audio.lm2#L3498)

  **Форма вызова [`drwav_init_file_write_w`](../../docs/core_catalog/bindings/audio.lm2#L3498):**

  ```lm2
  audio.dr_wav\drwav_init_file_write_w(input_pWav input_filename input_pFormat input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_wav.h:5601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5601) · [LMX adapter: audio.lm2:3485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3485)

  Источник: [dr_wav.h:1265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1265) · [LMX adapter: audio.lm2:3485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3485)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_0b03cdc1bd25015b).

  <a id="reading-method-capi_0b03cdc1bd25015b"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.drwav_init_memory_write`](../../docs/core_catalog/bindings/audio.lm2#L4125)

  Помощник для инициализации модуля записи, который выводит данные в buffer memory.

  **Форма вызова [`drwav_init_memory_write`](../../docs/core_catalog/bindings/audio.lm2#L4125):**

  ```lm2
  audio.dr_wav\drwav_init_memory_write(input_pWav input_ppData input_pDataSize input_pFormat input_pAllocationCallbacks)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  dr_wav будет управлять выделением memory, однако освобождать данные с помощью drwav_free() должен вызывающий абонент.

  buffer останется выделенным даже после вызова drwav_uninit(). buffer не следует считать действительным до тех пор, пока не будет вызван drwav_uninit().

  </details>

  **Реализация в заголовке:** [dr_wav.h:5821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5821) · [LMX adapter: audio.lm2:4108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4108)

  Источник: [dr_wav.h:1282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1282) · [LMX adapter: audio.lm2:4108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4108) · [dr_wav.h:1290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1290) · [LMX adapter: audio.lm2:4108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4108)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_f98514bfe0f9373f).

  <a id="reading-method-capi_f98514bfe0f9373f"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

  <a id="scenario-more_systems_wav_memory"></a>
  **Записать и прочитать четыре отсчёта WAV**

  Создадим монофонический WAV в памяти: 8000 отсчётов в секунду, по 16 бит на отсчёт. Закрытие записи завершает заголовок контейнера.

  ```lm3
  include: "../bindings/audio.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/media_dr_wav.lm2"

  MoreSystemsWavMemory:
      return: int
      run:
          audio.dr_wav\drwav: writer reader
          media_dr_wav.Format: format
          format\container := media_dr_wav.drwav_container_riff()
          format\format := media_dr_wav.DR_WAVE_FORMAT_PCM()
          format\channels := 1
          format\sampleRate := 8000
          format\bitsPerSample := 16
          samples :[]short [-1000 0 1000 2000]
          restored :[4]short
          bytes :@ 0
          size :size_t 0
          standard.assert(audio.dr_wav\drwav_init_memory_write(@writer @bytes @size @format 0))
          standard.assert(audio.dr_wav\drwav_write_pcm_frames(@writer 4 @samples[0]) = 4)
          standard.assert(audio.dr_wav\drwav_uninit(@writer) = media_dr_wav.DRWAV_SUCCESS())
          standard.assert(audio.dr_wav\drwav_init_memory(@reader bytes size 0))
          standard.assert(reader\channels = 1 && reader\sampleRate = 8000 && reader\totalPCMFrameCount = 4)
          standard.assert(audio.dr_wav\drwav_read_pcm_frames_s16(@reader 4 @restored[0]) = 4)
          standard.assert(standard.memcmp(@samples[0] @restored[0] 8) = 0)
          standard.assert(audio.dr_wav\drwav_uninit(@reader) = media_dr_wav.DRWAV_SUCCESS())
          audio.dr_wav\drwav_free(bytes 0)
          standard.puts("WAV: 8000 Hz mono, 4 samples preserved")
          return: 0
  ```

  Читатель видит один канал и четыре отсчёта; значения −1000, 0, 1000 и 2000 сохраняются точно. Контекст и буфер освобождаются отдельно.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_wav_memory.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_wav_memory.lm3&lang=ru&ref=main#line-1)

- [`audio.drwav_init_memory_write_sequential`](../../docs/core_catalog/bindings/audio.lm2#L4103)

  **Форма вызова [`drwav_init_memory_write_sequential`](../../docs/core_catalog/bindings/audio.lm2#L4103):**

  ```lm2
  audio.dr_wav\drwav_init_memory_write_sequential(input_pWav input_ppData input_pDataSize input_pFormat input_totalSampleCount input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_wav.h:5826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5826) · [LMX adapter: audio.lm2:4084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4084)

  Источник: [dr_wav.h:1291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1291) · [LMX adapter: audio.lm2:4084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4084) · [dr_wav.h:1287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1287) · [LMX adapter: audio.lm2:4084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4084)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_73d71d2acb2d9525).

  <a id="reading-method-capi_73d71d2acb2d9525"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.drwav_init_memory_write_sequential_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L4080)

  **Форма вызова [`drwav_init_memory_write_sequential_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L4080):**

  ```lm2
  audio.dr_wav\drwav_init_memory_write_sequential_pcm_frames(input_pWav input_ppData input_pDataSize input_pFormat input_totalPCMFrameCount input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_wav.h:5831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5831) · [LMX adapter: audio.lm2:4061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4061)

  Источник: [dr_wav.h:1292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1292) · [LMX adapter: audio.lm2:4061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4061) · [dr_wav.h:1287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1287) · [LMX adapter: audio.lm2:4061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4061)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_7ab3db6729362b0e).

  <a id="reading-method-capi_7ab3db6729362b0e"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.drwav_init_write`](../../docs/core_catalog/bindings/audio.lm2#L4030)

  Инициализирует предварительно выделенный object drwav для записи.

  **Форма вызова [`drwav_init_write`](../../docs/core_catalog/bindings/audio.lm2#L4030):**

  ```lm2
  audio.dr_wav\drwav_init_write(input_pWav input_pFormat input_onWrite input_onSeek input_pUserData input_pAllocationCallbacks)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  onWrite               [in]           function, вызываемая при необходимости записи данных.
  onSeek                [in]           function, вызываемая при необходимости перемещения позиции записи.
  pUserData [in, необязательно] pointer на данные, определенные приложением, которые будут переданы в onWrite и onSeek.
  метаданные, numMetadata [in, необязательно] array object метаданных, которые следует записать в файл. array не редактируется. Вы несете ответственность за эту memory метаданных, и она должна оставаться актуальной до тех пор, пока не будет вызван drwav_uninit().

  Возвращает true в случае успеха; ложь в противном случае.

  Закройте средство записи с помощью drwav_uninit().

  Это function самого низкого уровня для инициализации файла WAV. Вы также можете использовать drwav_init_file_write() и drwav_init_memory_write(), чтобы открыть stream из файла или из блока memory соответственно.

  Если общее количество выборок известно, вы можете использовать drwav_init_write_sequential(). Это позволяет избежать необходимости для dr_wav выполнять этап постобработки для сохранения общего количества выборок и размера фрагмента данных, который требует обратного поиска.

  См. также: drwav_init_file_write(), drwav_init_memory_write(), drwav_uninit()

  </details>

  **Реализация в заголовке:** [dr_wav.h:4778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-4778) · [LMX adapter: audio.lm2:4010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4010)

  Источник: [dr_wav.h:1000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1000) · [LMX adapter: audio.lm2:4010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4010) · [dr_wav.h:1020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1020) · [LMX adapter: audio.lm2:4010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4010)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_1f882198d69d8dd6).

  <a id="reading-method-capi_1f882198d69d8dd6"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.drwav_init_write_sequential`](../../docs/core_catalog/bindings/audio.lm2#L3976)

  **Форма вызова [`drwav_init_write_sequential`](../../docs/core_catalog/bindings/audio.lm2#L3976):**

  ```lm2
  audio.dr_wav\drwav_init_write_sequential(input_pWav input_pFormat input_totalSampleCount input_onWrite input_pUserData input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_wav.h:4787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-4787) · [LMX adapter: audio.lm2:3957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3957)

  Источник: [dr_wav.h:1021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1021) · [LMX adapter: audio.lm2:3957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3957)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_4a9606290c578405).

  <a id="reading-method-capi_4a9606290c578405"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.drwav_init_write_sequential_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L3953)

  **Форма вызова [`drwav_init_write_sequential_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L3953):**

  ```lm2
  audio.dr_wav\drwav_init_write_sequential_pcm_frames(input_pWav input_pFormat input_totalPCMFrameCount input_onWrite input_pUserData input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_wav.h:4796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-4796) · [LMX adapter: audio.lm2:3934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3934)

  Источник: [dr_wav.h:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1022) · [LMX adapter: audio.lm2:3934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3934)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_5d348bbd54e12a2c).

  <a id="reading-method-capi_5d348bbd54e12a2c"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.drwav_init_write_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L4005)

  **Форма вызова [`drwav_init_write_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L4005):**

  ```lm2
  audio.dr_wav\drwav_init_write_with_metadata(input_pWav input_pFormat input_onWrite input_onSeek input_pUserData input_pAllocationCallbacks input_pMetadata input_metadataCount)
  ```

  **Реализация в заголовке:** [dr_wav.h:4805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-4805) · [LMX adapter: audio.lm2:3981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3981)

  Источник: [dr_wav.h:1023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1023) · [LMX adapter: audio.lm2:3981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3981)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_645be2f8bc53cf30).

  <a id="reading-method-capi_645be2f8bc53cf30"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.drwav_target_write_size_bytes`](../../docs/core_catalog/bindings/audio.lm2#L3190)

  Служебная function для определения целевого размера всех записываемых данных (включая все заголовки и фрагменты).

  **Форма вызова [`drwav_target_write_size_bytes`](../../docs/core_catalog/bindings/audio.lm2#L3190):**

  ```lm2
  audio.dr_wav\drwav_target_write_size_bytes(input_pFormat input_totalFrameCount input_pMetadata input_metadataCount)
  ```

  <a id="worked-capi_e05e581e04562fc8"></a>
  **Пример на LMX · `drwav_target_write_size_bytes`**

  Соберём входные данные для `drwav_target_write_size_bytes` в одном описании метода.

  ```lm2
  ReadDrwavTargetWriteSizeBytes:
      const: pFormat :@audio.dr_wav\drwav_data_format
      totalFrameCount :audio.dr_wav\drwav_uint64
      pMetadata :@audio.dr_wav\drwav_metadata
      metadataCount :audio.dr_wav\drwav_uint32
      return: audio.dr_wav\drwav_uint64
      run:
          return: audio.dr_wav\drwav_target_write_size_bytes(pFormat totalFrameCount pMetadata metadataCount)
  ```

  При вызове `run` получим значение типа `drwav_uint64`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает целевой размер в byte.

  argument метаданных может быть NULL, что означает отсутствие метаданных.

  Полезно, если приложению необходимо знать размер для выделения.

  В настоящее время поддерживается запись только в фрагмент RIFF и один фрагмент данных.

  См. также: drwav_init_write(), drwav_init_file_write(), drwav_init_memory_write()

  </details>

  **Реализация в заголовке:** [dr_wav.h:4818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-4818) · [LMX adapter: audio.lm2:3174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3174)

  Источник: [dr_wav.h:1025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1025) · [LMX adapter: audio.lm2:3174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3174) · [dr_wav.h:1038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1038) · [LMX adapter: audio.lm2:3174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3174)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_e05e581e04562fc8).

  <a id="reading-method-capi_e05e581e04562fc8"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.drwav_write_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L3609)

  Записывает frame PCM.

  **Форма вызова [`drwav_write_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L3609):**

  ```lm2
  audio.dr_wav\drwav_write_pcm_frames(input_pWav input_framesToWrite input_pData)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает количество записанных frame PCM.

  Входные образцы должны быть в byte order с прямым byte order. В архитектурах с прямым byte order входные данные будут преобразованы в формат с прямым byte order. Используйте drwav_write_raw() для записи необработанных аудиоданных без выполнения какого-либо преобразования.

  </details>

  **Реализация в заголовке:** [dr_wav.h:6413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-6413) · [LMX adapter: audio.lm2:3597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3597)

  Источник: [dr_wav.h:1115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1115) · [LMX adapter: audio.lm2:3597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3597) · [dr_wav.h:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1123) · [LMX adapter: audio.lm2:3597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3597)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_0e5eff81e939f0e6).

  <a id="reading-method-capi_0e5eff81e939f0e6"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.drwav_write_pcm_frames_be`](../../docs/core_catalog/bindings/audio.lm2#L3618)

  **Форма вызова [`drwav_write_pcm_frames_be`](../../docs/core_catalog/bindings/audio.lm2#L3618):**

  ```lm2
  audio.dr_wav\drwav_write_pcm_frames_be(input_pWav input_framesToWrite input_pData)
  ```

  **Реализация в заголовке:** [dr_wav.h:6354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-6354) · [LMX adapter: audio.lm2:3597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3597)

  Источник: [dr_wav.h:1125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1125) · [LMX adapter: audio.lm2:3597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3597)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_938b48c63c9d3c39).

  <a id="reading-method-capi_938b48c63c9d3c39"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.drwav_write_pcm_frames_le`](../../docs/core_catalog/bindings/audio.lm2#L3627)

  **Форма вызова [`drwav_write_pcm_frames_le`](../../docs/core_catalog/bindings/audio.lm2#L3627):**

  ```lm2
  audio.dr_wav\drwav_write_pcm_frames_le(input_pWav input_framesToWrite input_pData)
  ```

  **Реализация в заголовке:** [dr_wav.h:6316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-6316) · [LMX adapter: audio.lm2:3597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3597)

  Источник: [dr_wav.h:1124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1124) · [LMX adapter: audio.lm2:3597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3597)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_1ca2b78155888432).

  <a id="reading-method-capi_1ca2b78155888432"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.drwav_write_raw`](../../docs/core_catalog/bindings/audio.lm2#L4140)

  Записывает необработанные аудиоданные.

  **Форма вызова [`drwav_write_raw`](../../docs/core_catalog/bindings/audio.lm2#L4140):**

  ```lm2
  audio.dr_wav\drwav_write_raw(input_pWav input_bytesToWrite input_pData)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает количество фактически записанных byte. Если оно отличается от bytesToWrite, это указывает на ошибку.

  </details>

  **Реализация в заголовке:** [dr_wav.h:6287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-6287) · [LMX adapter: audio.lm2:4130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4130)

  Источник: [dr_wav.h:1108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1108) · [LMX adapter: audio.lm2:4130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4130) · [dr_wav.h:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1113) · [LMX adapter: audio.lm2:4130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4130)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_235f8ad2d7519af8).

  <a id="reading-method-capi_235f8ad2d7519af8"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

- [`audio.jo_read_mp1`](../../docs/core_catalog/bindings/audio.lm2#L39567)

  общественное достояние Простой, минималистичный декодер MPEG Layer 1 - http://jonolick.com

  **Форма вызова [`jo_read_mp1`](../../docs/core_catalog/bindings/audio.lm2#L39567):**

  ```lm2
  audio.jo_mp1\jo_read_mp1(input_input input_inputSize input_output input_outputSize input_hz input_channels)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  История изменений:
  1.00 (2014-26-1) Первоначальный выпуск.

  Основное использование:
  int hz, channels, outputSize;
  short *output;
  jo_read_mp1(input, inputSize, output, outputSize, hz, channels);
  // Do something with the data here
  free(output);

  </details>

  Источник: [jo_mp1.cpp:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjo_mp1%2Fjo_mp1.cpp&lang=ru#line-1) · [jo_mp1.cpp:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjo_mp1%2Fjo_mp1.cpp&lang=ru#line-18)

  [Полная справка](../../docs/core_catalog/bindings/help/media_jo_mp1.ru.md#method-capi_dd7db9a5c2d6654c).

  <a id="reading-method-capi_dd7db9a5c2d6654c"></a>

  [По теме: Как audio codecs и containers сохраняют и восстанавливают звук](../read.html?doc=html/reading/audio-formats.ru.md&lang=ru)

  <a id="scenario-more_systems_mp1_silent_frame"></a>
  **Декодировать бесшумный кадр MPEG Layer I**

  Подадим короткий кадр MPEG-1 Layer I с нулевым распределением битов по частотным полосам. Его декодирование даёт тишину в двух каналах.

  ```lm3
  include: "../bindings/audio.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsMp1SilentFrame:
      return: int
      run:
          frame :[136]uchar
          standard.memset(@frame[0] 0 136)
          frame[0] := 0xff
          frame[1] := 0xff
          frame[2] := 0x40
          pcm :@short 0
          int:
              count := 0
              rate := 0
              channels := 0
          standard.assert(audio.jo_mp1\jo_read_mp1(@frame[0] 136 @pcm @count @rate @channels))
          standard.assert(pcm != 0 && count = 768 && rate = 44100 && channels = 2)
          i :int 0
          while: i < count
              standard.assert(pcm[i] = 0)
              i += 1
          standard.free(pcm)
          standard.puts("MPEG Layer I: 384 silent stereo samples at 44100 Hz")
          return: 0
  ```

  Возвращаются 768 целых значений PCM: по 384 на канал при 44100 Гц. Все значения равны нулю; полученный буфер освобождается приложением.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mp1_silent_frame.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mp1_silent_frame.lm3&lang=ru&ref=main#line-1)

- [`audio.ma_encoder_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40060)

  **Фрагмент исходного примера:**

  ```c
  if (argc < 2) {
      printf("No output file.\n");
      return -1;
  }

  encoderConfig = ma_encoder_config_init(ma_encoding_format_wav, ma_format_f32, 2, 44100);

  if (ma_encoder_init_file(argv[1], &encoderConfig, &encoder) != MA_SUCCESS) {
      printf("Failed to initialize output file.\n");
      return -1;
  }

  deviceConfig = ma_device_config_init(ma_device_type_capture);
  ```

  Выберите устройство записи и имя для выходного файла WAV. Лицензия примера — Unlicense OR MIT-0.

  **Форма вызова [`ma_encoder_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40060):**

  ```lm2
  audio.miniaudio\ma_encoder_config_init(input_encodingFormat input_format input_channels input_sampleRate)
  ```

  **Реализация в заголовке:** [miniaudio.h:68156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68156) · [LMX adapter: audio.lm2:40050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40050)

  Источник: [miniaudio.h:10152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10152) · [LMX adapter: audio.lm2:40050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40050) · [simple_capture.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fsimple_capture.c&lang=ru#line-36)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_c462d4b4d607406a).

  <a id="reading-method-capi_c462d4b4d607406a"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_encoder_init`](../../docs/core_catalog/bindings/audio.lm2#L40045)

  **Форма вызова [`ma_encoder_init`](../../docs/core_catalog/bindings/audio.lm2#L40045):**

  ```lm2
  audio.miniaudio\ma_encoder_init(input_onWrite input_onSeek input_pUserData input_pConfig input_pEncoder)
  ```

  **Реализация в заголовке:** [miniaudio.h:68315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68315) · [LMX adapter: audio.lm2:40030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40030)

  Источник: [miniaudio.h:10174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10174) · [LMX adapter: audio.lm2:40030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40030) · [miniaudio.h:68315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68315) · [LMX adapter: audio.lm2:40030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40030)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_524ec0ed4037943c).

  <a id="reading-method-capi_524ec0ed4037943c"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_encoder_init_file`](../../docs/core_catalog/bindings/audio.lm2#L39818)

  **Фрагмент исходного примера:**

  ```c
      return -1;
  }

  encoderConfig = ma_encoder_config_init(ma_encoding_format_wav, ma_format_f32, 2, 44100);

  if (ma_encoder_init_file(argv[1], &encoderConfig, &encoder) != MA_SUCCESS) {
      printf("Failed to initialize output file.\n");
      return -1;
  }

  deviceConfig = ma_device_config_init(ma_device_type_capture);
  deviceConfig.capture.format   = encoder.config.format;
  deviceConfig.capture.channels = encoder.config.channels;
  ```

  Выберите устройство записи и имя для выходного файла WAV. Лицензия примера — Unlicense OR MIT-0.

  **Форма вызова [`ma_encoder_init_file`](../../docs/core_catalog/bindings/audio.lm2#L39818):**

  ```lm2
  audio.miniaudio\ma_encoder_init_file(input_pFilePath input_pConfig input_pEncoder)
  ```

  **Реализация в заголовке:** [miniaudio.h:68305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68305) · [LMX adapter: audio.lm2:39807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-39807)

  Источник: [miniaudio.h:10177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10177) · [LMX adapter: audio.lm2:39807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-39807) · [simple_capture.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fsimple_capture.c&lang=ru#line-38)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_4660b8065af5f0f4).

  <a id="reading-method-capi_4660b8065af5f0f4"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_encoder_init_file_w`](../../docs/core_catalog/bindings/audio.lm2#L39991)

  **Форма вызова [`ma_encoder_init_file_w`](../../docs/core_catalog/bindings/audio.lm2#L39991):**

  ```lm2
  audio.miniaudio\ma_encoder_init_file_w(input_pFilePath input_pConfig input_pEncoder)
  ```

  **Реализация в заголовке:** [miniaudio.h:68310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68310) · [LMX adapter: audio.lm2:39980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-39980)

  Источник: [miniaudio.h:10178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10178) · [LMX adapter: audio.lm2:39980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-39980) · [miniaudio.h:10150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10150) · [LMX adapter: audio.lm2:39980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-39980)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f0ee9436be6e1bd6).

  <a id="reading-method-capi_f0ee9436be6e1bd6"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_encoder_init_vfs`](../../docs/core_catalog/bindings/audio.lm2#L49263)

  **Форма вызова [`ma_encoder_init_vfs`](../../docs/core_catalog/bindings/audio.lm2#L49263):**

  ```lm2
  audio.miniaudio\ma_encoder_init_vfs(input_pVFS input_pFilePath input_pConfig input_pEncoder)
  ```

  **Реализация в заголовке:** [miniaudio.h:68249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68249) · [LMX adapter: audio.lm2:49249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49249)

  Источник: [miniaudio.h:10175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10175) · [LMX adapter: audio.lm2:49249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49249) · [miniaudio.h:10150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10150) · [LMX adapter: audio.lm2:49249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49249)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_10b00baaa6cc6101).

  <a id="reading-method-capi_10b00baaa6cc6101"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_encoder_init_vfs_w`](../../docs/core_catalog/bindings/audio.lm2#L49363)

  **Форма вызова [`ma_encoder_init_vfs_w`](../../docs/core_catalog/bindings/audio.lm2#L49363):**

  ```lm2
  audio.miniaudio\ma_encoder_init_vfs_w(input_pVFS input_pFilePath input_pConfig input_pEncoder)
  ```

  **Реализация в заголовке:** [miniaudio.h:68277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68277) · [LMX adapter: audio.lm2:49349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49349)

  Источник: [miniaudio.h:10176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10176) · [LMX adapter: audio.lm2:49349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49349) · [miniaudio.h:10150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10150) · [LMX adapter: audio.lm2:49349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49349)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_59bdb2bdf02bd592).

  <a id="reading-method-capi_59bdb2bdf02bd592"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_encoder_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51134)

  **Фрагмент исходного примера:**

  ```c

      printf("Press Enter to stop recording...\n");
      getchar();

      ma_device_uninit(&device);
      ma_encoder_uninit(&encoder);

      return 0;
  }
  ```

  Выберите устройство записи и имя для выходного файла WAV. Лицензия примера — Unlicense OR MIT-0.

  **Форма вызова [`ma_encoder_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51134):**

  ```lm2
  audio.miniaudio\ma_encoder_uninit(input_pEncoder)
  ```

  **Реализация в заголовке:** [miniaudio.h:68328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68328) · [LMX adapter: audio.lm2:51129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51129)

  Источник: [miniaudio.h:10179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10179) · [LMX adapter: audio.lm2:51129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51129) · [simple_capture.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fsimple_capture.c&lang=ru#line-67)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_35d82a9322ae4866).

  <a id="reading-method-capi_35d82a9322ae4866"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_encoder_write_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44972)

  **Фрагмент исходного примера:**

  ```c
  #include <stdlib.h>
  #include <stdio.h>

  void data_callback(ma_device* pDevice, void* pOutput, const void* pInput, ma_uint32 frameCount)
  {
      ma_encoder_write_pcm_frames((ma_encoder*)pDevice->pUserData, pInput, frameCount, NULL);

      (void)pOutput;
  }

  int main(int argc, char** argv)
  {
      ma_result result;
  ```

  Выберите устройство записи и имя для выходного файла WAV. Лицензия примера — Unlicense OR MIT-0.

  **Форма вызова [`ma_encoder_write_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44972):**

  ```lm2
  audio.miniaudio\ma_encoder_write_pcm_frames(input_pEncoder input_pFramesIn input_frameCount input_pFramesWritten)
  ```

  **Реализация в заголовке:** [miniaudio.h:68346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-68346) · [LMX adapter: audio.lm2:44960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44960)

  Источник: [miniaudio.h:10180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10180) · [LMX adapter: audio.lm2:44960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44960) · [simple_capture.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fsimple_capture.c&lang=ru#line-18)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_dcd35321e2d25b42).

  <a id="reading-method-capi_dcd35321e2d25b42"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_resource_manager_register_encoded_data`](../../docs/core_catalog/bindings/audio.lm2#L47326)

  Не копирует. Увеличивает reference count, если он уже существует, и возвращает MA_SUCCESS.

  **Форма вызова [`ma_resource_manager_register_encoded_data`](../../docs/core_catalog/bindings/audio.lm2#L47326):**

  ```lm2
  audio.miniaudio\ma_resource_manager_register_encoded_data(input_pResourceManager input_pName input_pData input_sizeInBytes)
  ```

  **Реализация в заголовке:** [miniaudio.h:71995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71995) · [LMX adapter: audio.lm2:47312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47312)

  Источник: [miniaudio.h:10566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10566) · [LMX adapter: audio.lm2:47312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47312) · [miniaudio.h:71995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-71995) · [LMX adapter: audio.lm2:47312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47312)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_2c544d5b2586ba60).

  <a id="reading-method-capi_2c544d5b2586ba60"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_resource_manager_register_encoded_data_w`](../../docs/core_catalog/bindings/audio.lm2#L47482)

  **Форма вызова [`ma_resource_manager_register_encoded_data_w`](../../docs/core_catalog/bindings/audio.lm2#L47482):**

  ```lm2
  audio.miniaudio\ma_resource_manager_register_encoded_data_w(input_pResourceManager input_pName input_pData input_sizeInBytes)
  ```

  **Реализация в заголовке:** [miniaudio.h:72000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72000) · [LMX adapter: audio.lm2:47469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47469)

  Источник: [miniaudio.h:10567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-10567) · [LMX adapter: audio.lm2:47469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47469) · [miniaudio.h:72000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-72000) · [LMX adapter: audio.lm2:47469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47469)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_653d9258995cd470).

  <a id="reading-method-capi_653d9258995cd470"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

<a id="example-capi_dd7db9a5c2d6654c"></a>
### Пример на LMX · `jo_read_mp1`

Первые байты `FF F0` похожи на начало звукового кадра. Добавим шесть нулевых байтов. Подготовим пустой указатель для отсчётов и поля для количества, частоты и числа каналов.

```lm2
CheckAudioHeader:
    const: data :@
    samples :@@short
    @int: sampleCount rate channels
    return: native_bool
    run:
        length :int 8
        return: audio.jo_mp1\jo_read_mp1(data length samples sampleCount rate channels)
```

Декодер отвергает заголовок Layer I и обнуляет число отсчётов. Двух начальных байтов недостаточно для распознавания кадра.

[`jo_read_mp1`](../../docs/core_catalog/bindings/help/media_jo_mp1.ru.md#method-capi_dd7db9a5c2d6654c) · [Исходные данные](../../docs/core_catalog/bindings/media_jo_mp1.help.lm2#L70) · [Проверка вызова](../../docs/core_catalog/bindings/media_jo_mp1.help.lm2#L92)

**Практические примеры**

- [Декодировать бесшумный кадр MPEG Layer I](../../docs/core_catalog/bindings/help/media_jo_mp1.ru.md#scenario-more_systems_mp1_silent_frame)

<a id="purpose-resampling"></a>
## Изменение частоты дискретизации

Число выходных кадров зависит от отношения частот и состояния преобразователя. Передавайте следующий блок тому же объекту и учитывайте сообщённые им объёмы входа и выхода.

| Аргументы | Назначение и использование |
| --- | --- |
| `pResampler` | Состояние преобразователя; содержит историю обработки между блоками. |
| `format`, `channels`, `sampleRateIn`, `sampleRateOut` | Формат одного отсчёта, число каналов и частота дискретизации в Hz; варианты In/Out задают стороны преобразования. |
| `pFramesIn`, `pFramesOut` | Входной и выходной буферы PCM. |
| `pFrameCountIn`, `pFrameCountOut` | На входе — доступные/запрошенные кадры; на выходе — сколько входных кадров использовано и выходных записано. |
| `sampleRateIn`, `sampleRateOut`, `ratioInOut`, `ratio` | Отношение частот задаётся в направлении input/output; частоты измеряются в Hz. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` задаёт настройки. `pAllocationCallbacks` управляет выделением памяти; в вариантах с готовым heap размер сначала получают через `pHeapSizeInBytes`. |

- [`audio.ma_linear_resampler_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40416)

  **Форма вызова [`ma_linear_resampler_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40416):**

  ```lm2
  audio.miniaudio\ma_linear_resampler_config_init(input_format input_channels input_sampleRateIn input_sampleRateOut)
  ```

  **Реализация в заголовке:** [miniaudio.h:53231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-53231) · [LMX adapter: audio.lm2:40407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40407)

  Источник: [miniaudio.h:5344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5344) · [LMX adapter: audio.lm2:40407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40407) · [miniaudio.h:53231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-53231) · [LMX adapter: audio.lm2:40407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40407)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_1be87b142de3cba9).

  <a id="reading-method-capi_1be87b142de3cba9"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_linear_resampler_get_expected_output_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L42644)

  **Форма вызова [`ma_linear_resampler_get_expected_output_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L42644):**

  ```lm2
  audio.miniaudio\ma_linear_resampler_get_expected_output_frame_count(input_pResampler input_inputFrameCount input_pOutputFrameCount)
  ```

  **Реализация в заголовке:** [miniaudio.h:53974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-53974) · [LMX adapter: audio.lm2:42633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42633)

  Источник: [miniaudio.h:5380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5380) · [LMX adapter: audio.lm2:42633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42633) · [miniaudio.h:53974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-53974) · [LMX adapter: audio.lm2:42633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42633)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_6659fefcdc2154da).

  <a id="reading-method-capi_6659fefcdc2154da"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_linear_resampler_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L42628)

  **Форма вызова [`ma_linear_resampler_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L42628):**

  ```lm2
  audio.miniaudio\ma_linear_resampler_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  **Реализация в заголовке:** [miniaudio.h:53391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-53391) · [LMX adapter: audio.lm2:42619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42619)

  Источник: [miniaudio.h:5370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5370) · [LMX adapter: audio.lm2:42619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42619) · [miniaudio.h:5342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5342) · [LMX adapter: audio.lm2:42619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42619)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_6c62b3dbed2afdd3).

  <a id="reading-method-capi_6c62b3dbed2afdd3"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_linear_resampler_get_input_latency`](../../docs/core_catalog/bindings/audio.lm2#L50051)

  **Форма вызова [`ma_linear_resampler_get_input_latency`](../../docs/core_catalog/bindings/audio.lm2#L50051):**

  ```lm2
  audio.miniaudio\ma_linear_resampler_get_input_latency(input_pResampler)
  ```

  **Реализация в заголовке:** [miniaudio.h:53925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-53925) · [LMX adapter: audio.lm2:50045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50045)

  Источник: [miniaudio.h:5377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5377) · [LMX adapter: audio.lm2:50045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50045) · [miniaudio.h:5368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5368) · [LMX adapter: audio.lm2:50045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50045)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_2bfe75c6915dcdd1).

  <a id="reading-method-capi_2bfe75c6915dcdd1"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_linear_resampler_get_output_latency`](../../docs/core_catalog/bindings/audio.lm2#L50057)

  **Форма вызова [`ma_linear_resampler_get_output_latency`](../../docs/core_catalog/bindings/audio.lm2#L50057):**

  ```lm2
  audio.miniaudio\ma_linear_resampler_get_output_latency(input_pResampler)
  ```

  **Реализация в заголовке:** [miniaudio.h:53934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-53934) · [LMX adapter: audio.lm2:50045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50045)

  Источник: [miniaudio.h:5378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5378) · [LMX adapter: audio.lm2:50045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50045) · [miniaudio.h:5368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5368) · [LMX adapter: audio.lm2:50045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50045)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_adca8339abdfb5a2).

  <a id="reading-method-capi_adca8339abdfb5a2"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_linear_resampler_get_required_input_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L42660)

  **Форма вызова [`ma_linear_resampler_get_required_input_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L42660):**

  ```lm2
  audio.miniaudio\ma_linear_resampler_get_required_input_frame_count(input_pResampler input_outputFrameCount input_pInputFrameCount)
  ```

  **Реализация в заголовке:** [miniaudio.h:53943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-53943) · [LMX adapter: audio.lm2:42648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42648)

  Источник: [miniaudio.h:5379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5379) · [LMX adapter: audio.lm2:42648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42648) · [miniaudio.h:53943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-53943) · [LMX adapter: audio.lm2:42648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42648)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_4f97a37658c0588b).

  <a id="reading-method-capi_4f97a37658c0588b"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_linear_resampler_init`](../../docs/core_catalog/bindings/audio.lm2#L42614)

  **Форма вызова [`ma_linear_resampler_init`](../../docs/core_catalog/bindings/audio.lm2#L42614):**

  ```lm2
  audio.miniaudio\ma_linear_resampler_init(input_pConfig input_pAllocationCallbacks input_pResampler)
  ```

  **Реализация в заголовке:** [miniaudio.h:53453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-53453) · [LMX adapter: audio.lm2:42602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42602)

  Источник: [miniaudio.h:5372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5372) · [LMX adapter: audio.lm2:42602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42602) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [LMX adapter: audio.lm2:42602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42602)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f022f827b984079c).

  <a id="reading-method-capi_f022f827b984079c"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_linear_resampler_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L42597)

  **Форма вызова [`ma_linear_resampler_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L42597):**

  ```lm2
  audio.miniaudio\ma_linear_resampler_init_preallocated(input_pConfig input_pHeap input_pResampler)
  ```

  **Реализация в заголовке:** [miniaudio.h:53412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-53412) · [LMX adapter: audio.lm2:42585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42585)

  Источник: [miniaudio.h:5371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5371) · [LMX adapter: audio.lm2:42585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42585) · [miniaudio.h:5342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5342) · [LMX adapter: audio.lm2:42585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42585)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5e91aed1b48bb58c).

  <a id="reading-method-capi_5e91aed1b48bb58c"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_linear_resampler_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45882)

  **Форма вызова [`ma_linear_resampler_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L45882):**

  ```lm2
  audio.miniaudio\ma_linear_resampler_process_pcm_frames(input_pResampler input_pFramesIn input_pFrameCountIn input_pFramesOut input_pFrameCountOut)
  ```

  **Реализация в заголовке:** [miniaudio.h:53877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-53877) · [LMX adapter: audio.lm2:45865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45865)

  Источник: [miniaudio.h:5374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5374) · [LMX adapter: audio.lm2:45865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45865) · [miniaudio.h:53877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-53877) · [LMX adapter: audio.lm2:45865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45865)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_ea312ef205935c8a).

  <a id="reading-method-capi_ea312ef205935c8a"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_linear_resampler_reset`](../../docs/core_catalog/bindings/audio.lm2#L51340)

  **Форма вызова [`ma_linear_resampler_reset`](../../docs/core_catalog/bindings/audio.lm2#L51340):**

  ```lm2
  audio.miniaudio\ma_linear_resampler_reset(input_pResampler)
  ```

  **Реализация в заголовке:** [miniaudio.h:54019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-54019) · [LMX adapter: audio.lm2:51334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51334)

  Источник: [miniaudio.h:5381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5381) · [LMX adapter: audio.lm2:51334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51334) · [miniaudio.h:5368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5368) · [LMX adapter: audio.lm2:51334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51334)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_b94fe320c51618e3).

  <a id="reading-method-capi_b94fe320c51618e3"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_linear_resampler_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L45909)

  **Форма вызова [`ma_linear_resampler_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L45909):**

  ```lm2
  audio.miniaudio\ma_linear_resampler_set_rate(input_pResampler input_sampleRateIn input_sampleRateOut)
  ```

  **Реализация в заголовке:** [miniaudio.h:53895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-53895) · [LMX adapter: audio.lm2:45900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45900)

  Источник: [miniaudio.h:5375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5375) · [LMX adapter: audio.lm2:45900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45900) · [miniaudio.h:5368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5368) · [LMX adapter: audio.lm2:45900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45900)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_03c6b49554340640).

  <a id="reading-method-capi_03c6b49554340640"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_linear_resampler_set_rate_ratio`](../../docs/core_catalog/bindings/audio.lm2#L45895)

  **Форма вызова [`ma_linear_resampler_set_rate_ratio`](../../docs/core_catalog/bindings/audio.lm2#L45895):**

  ```lm2
  audio.miniaudio\ma_linear_resampler_set_rate_ratio(input_pResampler input_ratioInOut)
  ```

  **Реализация в заголовке:** [miniaudio.h:53900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-53900) · [LMX adapter: audio.lm2:45887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45887)

  Источник: [miniaudio.h:5376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5376) · [LMX adapter: audio.lm2:45887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45887) · [miniaudio.h:5368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5368) · [LMX adapter: audio.lm2:45887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45887)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_1ad8b2ffdb94285a).

  <a id="reading-method-capi_1ad8b2ffdb94285a"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_linear_resampler_uninit`](../../docs/core_catalog/bindings/audio.lm2#L45922)

  **Форма вызова [`ma_linear_resampler_uninit`](../../docs/core_catalog/bindings/audio.lm2#L45922):**

  ```lm2
  audio.miniaudio\ma_linear_resampler_uninit(input_pResampler input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [miniaudio.h:53483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-53483) · [LMX adapter: audio.lm2:45914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45914)

  Источник: [miniaudio.h:5373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5373) · [LMX adapter: audio.lm2:45914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45914) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [LMX adapter: audio.lm2:45914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45914)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f86fafe8f5adde4f).

  <a id="reading-method-capi_f86fafe8f5adde4f"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_resampler_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40432)

  **Форма вызова [`ma_resampler_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40432):**

  ```lm2
  audio.miniaudio\ma_resampler_config_init(input_format input_channels input_sampleRateIn input_sampleRateOut input_algorithm)
  ```

  **Реализация в заголовке:** [miniaudio.h:54166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-54166) · [LMX adapter: audio.lm2:40421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40421)

  Источник: [miniaudio.h:5422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5422) · [LMX adapter: audio.lm2:40421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40421) · [miniaudio.h:54166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-54166) · [LMX adapter: audio.lm2:40421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40421)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_dcea6d6f3f96f5c1).

  <a id="reading-method-capi_dcea6d6f3f96f5c1"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_resampler_get_expected_output_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L43337)

  Вычисляет количество целых выходных frame, которые будут выведены после полного чтения и использования указанного количества входных frame.

  **Форма вызова [`ma_resampler_get_expected_output_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L43337):**

  ```lm2
  audio.miniaudio\ma_resampler_get_expected_output_frame_count(input_pResampler input_inputFrameCount input_pOutputFrameCount)
  ```

  **Реализация в заголовке:** [miniaudio.h:54444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-54444) · [LMX adapter: audio.lm2:43324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43324)

  Источник: [miniaudio.h:5512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5512) · [LMX adapter: audio.lm2:43324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43324) · [miniaudio.h:5516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5516) · [LMX adapter: audio.lm2:43324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43324)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_67658b1c30acad7f).

  <a id="reading-method-capi_67658b1c30acad7f"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_resampler_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L43319)

  **Форма вызова [`ma_resampler_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L43319):**

  ```lm2
  audio.miniaudio\ma_resampler_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  **Реализация в заголовке:** [miniaudio.h:54213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-54213) · [LMX adapter: audio.lm2:43310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43310)

  Источник: [miniaudio.h:5443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5443) · [LMX adapter: audio.lm2:43310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43310) · [miniaudio.h:5407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5407) · [LMX adapter: audio.lm2:43310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43310)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_43b92ca383424341).

  <a id="reading-method-capi_43b92ca383424341"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_resampler_get_input_latency`](../../docs/core_catalog/bindings/audio.lm2#L50257)

  Извлекает задержку, внесенную преобразователем частоты во входных frame.

  **Форма вызова [`ma_resampler_get_input_latency`](../../docs/core_catalog/bindings/audio.lm2#L50257):**

  ```lm2
  audio.miniaudio\ma_resampler_get_input_latency(input_pResampler)
  ```

  **Реализация в заголовке:** [miniaudio.h:54399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-54399) · [LMX adapter: audio.lm2:50250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50250)

  Источник: [miniaudio.h:5493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5493) · [LMX adapter: audio.lm2:50250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50250) · [miniaudio.h:5496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5496) · [LMX adapter: audio.lm2:50250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50250)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_ed4d83d5acaf8664).

  <a id="reading-method-capi_ed4d83d5acaf8664"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_resampler_get_output_latency`](../../docs/core_catalog/bindings/audio.lm2#L50264)

  Получает задержку, внесенную преобразователем частоты в выходные frame.

  **Форма вызова [`ma_resampler_get_output_latency`](../../docs/core_catalog/bindings/audio.lm2#L50264):**

  ```lm2
  audio.miniaudio\ma_resampler_get_output_latency(input_pResampler)
  ```

  **Реализация в заголовке:** [miniaudio.h:54412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-54412) · [LMX adapter: audio.lm2:50250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50250)

  Источник: [miniaudio.h:5498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5498) · [LMX adapter: audio.lm2:50250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50250) · [miniaudio.h:5501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5501) · [LMX adapter: audio.lm2:50250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50250)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_c78ea22a24b5b883).

  <a id="reading-method-capi_c78ea22a24b5b883"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_resampler_get_required_input_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L43355)

  Вычисляет количество целых входных frame, которые необходимо прочитать от клиента, чтобы вывести указанное количество выходных frame.

  **Форма вызова [`ma_resampler_get_required_input_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L43355):**

  ```lm2
  audio.miniaudio\ma_resampler_get_required_input_frame_count(input_pResampler input_outputFrameCount input_pInputFrameCount)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращаемое значение не включает кэшированные входные frame. Он возвращает только количество дополнительных frame, которые необходимо прочитать из input buffer, чтобы вывести указанное количество выходных frame.

  </details>

  **Реализация в заголовке:** [miniaudio.h:54425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-54425) · [LMX adapter: audio.lm2:43341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43341)

  Источник: [miniaudio.h:5503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5503) · [LMX adapter: audio.lm2:43341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43341) · [miniaudio.h:5510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5510) · [LMX adapter: audio.lm2:43341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43341)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_6f94ee09d2d4a951).

  <a id="reading-method-capi_6f94ee09d2d4a951"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_resampler_init`](../../docs/core_catalog/bindings/audio.lm2#L43305)

  Инициализирует новый object ресэмплера из конфигурации.

  **Форма вызова [`ma_resampler_init`](../../docs/core_catalog/bindings/audio.lm2#L43305):**

  ```lm2
  audio.miniaudio\ma_resampler_init(input_pConfig input_pAllocationCallbacks input_pResampler)
  ```

  **Реализация в заголовке:** [miniaudio.h:54283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-54283) · [LMX adapter: audio.lm2:43292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43292)

  Источник: [miniaudio.h:5446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5446) · [LMX adapter: audio.lm2:43292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43292) · [miniaudio.h:5449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5449) · [LMX adapter: audio.lm2:43292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43292)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_3d4fa413603dc733).

  <a id="reading-method-capi_3d4fa413603dc733"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_resampler_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L43287)

  **Форма вызова [`ma_resampler_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L43287):**

  ```lm2
  audio.miniaudio\ma_resampler_init_preallocated(input_pConfig input_pHeap input_pResampler)
  ```

  **Реализация в заголовке:** [miniaudio.h:54246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-54246) · [LMX adapter: audio.lm2:43275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43275)

  Источник: [miniaudio.h:5444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5444) · [LMX adapter: audio.lm2:43275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43275) · [miniaudio.h:5407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5407) · [LMX adapter: audio.lm2:43275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43275)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_9f70c34483cd0408).

  <a id="reading-method-capi_9f70c34483cd0408"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_resampler_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47212)

  Преобразует заданные входные данные.

  **Форма вызова [`ma_resampler_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L47212):**

  ```lm2
  audio.miniaudio\ma_resampler_process_pcm_frames(input_pResampler input_pFramesIn input_pFrameCountIn input_pFramesOut input_pFrameCountOut)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  И входные, и выходные frame должны быть в format, указанном в конфигурации при инициализации ресэмплера.

  На входе [pFrameCountOut] содержит количество выходных frame для обработки. На выходе он содержит количество фактически обработанных выходных frame, которое может быть меньше запрошенного количества, что произойдет, если входных данных недостаточно. Вы можете использовать ma_resampler_get_expected_output_frame_count(), чтобы узнать, сколько выходных frame будет обработано для заданного количества входных frame.

  При вводе [pFrameCountIn] содержит количество входных frame, содержащихся в [pFramesIn]. На выходе он содержит количество целых входных frame, которые были фактически обработаны. Вы можете использовать ma_resampler_get_required_input_frame_count(), чтобы узнать, сколько входных frame вы должны предоставить для заданного количества выходных frame. [pFramesIn] может быть NULL, и в этом случае вместо него будут использоваться нули.

  Если [pFramesOut] равно NULL, выполняется поиск. В этом случае, если [pFrameCountOut] не NULL, поиск будет осуществляться по указанному количеству выходных frame. В противном случае, если [pFramesCountOut] — это NULL, а [pFrameCountIn] — не NULL, поиск будет осуществляться по указанному количеству входных frame. При поиске [pFramesIn] разрешено NULL, и в этом случае внутреннее состояние синхронизации будет обновлено, но ввод не будет обработан. В этом случае любое состояние внутреннего фильтра будет обновлено, как если бы были переданы нули.

  Это ошибка, если [pFramesOut] не является NULL, а [pFrameCountOut] — NULL.

  Это ошибка, если [pFrameCountOut] и [pFrameCountIn] равны NULL.

  </details>

  **Реализация в заголовке:** [miniaudio.h:54330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-54330) · [LMX adapter: audio.lm2:47194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47194)

  Источник: [miniaudio.h:5456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5456) · [LMX adapter: audio.lm2:47194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47194) · [miniaudio.h:5478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5478) · [LMX adapter: audio.lm2:47194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47194)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_e79ef21c7cf97927).

  <a id="reading-method-capi_e79ef21c7cf97927"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_resampler_reset`](../../docs/core_catalog/bindings/audio.lm2#L51611)

  Сбрасывает таймер ресэмплера и очищает его внутренний cache.

  **Форма вызова [`ma_resampler_reset`](../../docs/core_catalog/bindings/audio.lm2#L51611):**

  ```lm2
  audio.miniaudio\ma_resampler_reset(input_pResampler)
  ```

  **Реализация в заголовке:** [miniaudio.h:54463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-54463) · [LMX adapter: audio.lm2:51604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51604)

  Источник: [miniaudio.h:5518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5518) · [LMX adapter: audio.lm2:51604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51604) · [miniaudio.h:5521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5521) · [LMX adapter: audio.lm2:51604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51604)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_0ba31fea64839502).

  <a id="reading-method-capi_0ba31fea64839502"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_resampler_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L47241)

  Устанавливает входную и выходную частоту дискретизации.

  **Форма вызова [`ma_resampler_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L47241):**

  ```lm2
  audio.miniaudio\ma_resampler_set_rate(input_pResampler input_sampleRateIn input_sampleRateOut)
  ```

  **Реализация в заголовке:** [miniaudio.h:54347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-54347) · [LMX adapter: audio.lm2:47231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47231)

  Источник: [miniaudio.h:5481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5481) · [LMX adapter: audio.lm2:47231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47231) · [miniaudio.h:5484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5484) · [LMX adapter: audio.lm2:47231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47231)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_b63a02a194b39bff).

  <a id="reading-method-capi_b63a02a194b39bff"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_resampler_set_rate_ratio`](../../docs/core_catalog/bindings/audio.lm2#L47226)

  Устанавливает частоту дискретизации ввода и вывода как соотношение.

  **Форма вызова [`ma_resampler_set_rate_ratio`](../../docs/core_catalog/bindings/audio.lm2#L47226):**

  ```lm2
  audio.miniaudio\ma_resampler_set_rate_ratio(input_pResampler input_ratio)
  ```

  <a id="worked-capi_7bac9f5c9d6251d3"></a>
  **Пример на LMX · `ma_resampler_set_rate_ratio`**

  Увеличим частоту с 24 до 48 кГц. В преобразователь с изменяемой частотой передаётся отношение входной частоты к выходной.

  ```lm2
  DoubleRate:
      resampler :@audio.miniaudio\ma_resampler
      return: audio.miniaudio\ma_result
      run:
          ratio :float 0.5
          return: audio.miniaudio\ma_resampler_set_rate_ratio(resampler ratio)
  ```

  Отношение равно 0,5. При коде 0 преобразователь применит новую настройку.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Рацион входной/выходной.

  </details>

  **Реализация в заголовке:** [miniaudio.h:54374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-54374) · [LMX adapter: audio.lm2:47217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47217)

  Источник: [miniaudio.h:5486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5486) · [LMX adapter: audio.lm2:47217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47217) · [miniaudio.h:5491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5491) · [LMX adapter: audio.lm2:47217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47217)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_7bac9f5c9d6251d3).

  <a id="reading-method-capi_7bac9f5c9d6251d3"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

- [`audio.ma_resampler_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47255)

  Деинициализирует ресэмплер.

  **Форма вызова [`ma_resampler_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47255):**

  ```lm2
  audio.miniaudio\ma_resampler_uninit(input_pResampler input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [miniaudio.h:54313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-54313) · [LMX adapter: audio.lm2:47246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47246)

  Источник: [miniaudio.h:5451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5451) · [LMX adapter: audio.lm2:47246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47246) · [miniaudio.h:5454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5454) · [LMX adapter: audio.lm2:47246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47246)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_ec0d827a52d55ead).

  <a id="reading-method-capi_ec0d827a52d55ead"></a>

  [По теме: Как digital filters и resampling изменяют сигнал](../read.html?doc=html/reading/filters.ru.md&lang=ru)

<a id="purpose-mixing"></a>
## Смешивание и обработка сэмплов

| Аргументы | Назначение и использование |
| --- | --- |
| `pDst`, `pSrc`, `dst`, `src`, `pFramesIn`, `pFramesOut`, `pSamplesIn`, `pSamplesOut` | Исходные и результирующие буферы; операции смешивания добавляют вклад к уже имеющимся данным назначения. |
| `pFrames`, `pSamples` | Данные, которые операции масштабирования меняют на месте. |
| `frameCount`, `channels`, `sampleCount`, `count` | `frameCount × channels` даёт число отсчётов; `sampleCount`/`count` в операциях над отсчётами уже считают отдельные значения. |
| `factor`, `volume` | Множитель амплитуды; `volume` задаёт линейное усиление. |
| `format`, `len` | Формат отсчёта; в `SDL_MixAudio` длина `len` задаётся в байтах. |

- [`audio.MixAudio`](../../docs/core_catalog/bindings/audio.lm2#L57937)

  Микшируйте аудиоданные в указанном format.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_MixAudio`](../../docs/core_catalog/bindings/audio.lm2#L57937):**

  ```lm2
  audio.sdl\MixAudio(input_dst input_src input_format input_len input_volume)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При этом берется аудиобуфер `src` из `len` byte данных `format` и смешивается с `dst`, выполняя сложение, регулировку громкости и отсечение переполнения. buffer, на который указывает `dst`, также должен содержать byte `len` данных `format`.

  Это сделано для удобства — вы можете микшировать свои собственные аудиоданные.

  Не используйте эту function для смешивания более двух stream выборочных данных. Выходные данные повторного применения этой function могут быть искажены из-за ограничения, поскольку не существует аккумулятора с большим диапазоном, чем входной (не говоря уже о том, что это неэффективный способ сделать это).

  Распространенным заблуждением является то, что эта function необходима для записи аудиоданных в output stream в callback аудио. Хотя вы можете это сделать, SDL_MixAudio() на самом деле необходим только тогда, когда вы микшируете один audio stream с регулировкой громкости.

  !!! FIXME: Для этого нужна магия SIMD.
  !!! FIXME: Добавить быстрый путь для тома = 1 !!! FIXME: используйте более крупные масштабы для целых чисел 16-bit/32-bit.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_mixer.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_mixer.c&lang=ru#line-89)

  Источник: [SDL_mixer.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_mixer.c&lang=ru#line-85) · [SDL_audio.h:2280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-2280) · [LMX adapter: audio.lm2:57922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57922)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_78eeb92716a1c752).

  <a id="reading-method-capi_78eeb92716a1c752"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.SetAudioPostmixCallback`](../../docs/core_catalog/bindings/audio.lm2#L57542)

  Установите callback, который срабатывает, когда данные собираются передать на аудиоустройство.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SetAudioPostmixCallback`](../../docs/core_catalog/bindings/audio.lm2#L57542):**

  ```lm2
  audio.sdl\SetAudioPostmixCallback(input_devid input_callback input_userdata)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это полезно для доступа к окончательному миксу, например, для написания визуализатора или применения окончательного эффекта к аудиоданным перед воспроизведением.

  buffer представляет собой окончательную смесь всех связанных audio stream на открытом устройстве; этот callback будет регулярно срабатывать для любого устройства, которое открыто и не находится на паузе. Если нет новых данных для смешивания, либо потому, что к устройству не привязаны потоки, либо все потоки пусты, этот callback все равно будет срабатывать со всем buffer, установленным в молчание.

  Этот callback позволяет вносить изменения в данные; содержимое buffer после этого вызова в конечном итоге передается оборудованию.

  callback всегда предоставляет данные в format float (значения от -1.0f до 1.0f), но количество каналов или частота дискретизации могут отличаться от format, запрошенного приложением при открытии устройства; SDL, возможно, пришлось управлять преобразованием за кулисами, или воспроизведение могло перейти на новое физическое оборудование при изменении системных настроек по умолчанию и т. д. Эти детали могут меняться между вызовами. Соответственно, размер buffer также может меняться между вызовами.

  Этот callback может выполняться в любое время и из любого потока; Если вам необходимо сериализовать доступ к данным вашего приложения, вам следует предоставить и использовать mutex или другое устройство синхронизации.

  Все это говорит о том, что этот callback может удовлетворить определенные потребности, но это не самый простой интерфейс. Приложения обычно должны предоставлять звук в предпочтительном для них format через SDL_AudioStream, а SDL обрабатывает разницу.

  Эта function чрезвычайно чувствительна ко времени; callback должен выполнять как можно меньше работы и возвращаться как можно быстрее. Чем дольше выполняется callback, тем выше риск пропадания звука или других проблем.

  Эта function будет блокироваться до тех пор, пока аудиоустройство не окажется в промежутке между итерациями.
  поэтому любой существующий callback, который может выполняться, завершится до того, как эта function установит новый callback и вернет результат.

  Установка callback NULL отключает любой ранее установленный callback.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_audio.c:2025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=ru#line-2025)

  Источник: [SDL_audio.h:2109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-2109) · [LMX adapter: audio.lm2:57531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57531) · [SDL_audio.h:2161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-2161) · [LMX adapter: audio.lm2:57531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57531)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_cc01db9371e6d00e).

  <a id="reading-method-capi_cc01db9371e6d00e"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_apply_volume_factor_f32`](../../docs/core_catalog/bindings/audio.lm2#L43810)

  **Форма вызова [`ma_apply_volume_factor_f32`](../../docs/core_catalog/bindings/audio.lm2#L43810):**

  ```lm2
  audio.miniaudio\ma_apply_volume_factor_f32(input_pSamples input_sampleCount input_factor)
  ```

  **Реализация в заголовке:** [miniaudio.h:45011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45011) · [LMX adapter: audio.lm2:43800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43800)

  Источник: [miniaudio.h:9821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9821) · [LMX adapter: audio.lm2:43800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43800) · [miniaudio.h:45011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45011) · [LMX adapter: audio.lm2:43800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43800)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_d43348afe84bdb4e).

  <a id="reading-method-capi_d43348afe84bdb4e"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_apply_volume_factor_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L41259)

  **Форма вызова [`ma_apply_volume_factor_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L41259):**

  ```lm2
  audio.miniaudio\ma_apply_volume_factor_pcm_frames(input_pFrames input_frameCount input_format input_channels input_factor)
  ```

  **Реализация в заголовке:** [miniaudio.h:45079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45079) · [LMX adapter: audio.lm2:41245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41245)

  Источник: [miniaudio.h:9835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9835) · [LMX adapter: audio.lm2:41245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41245) · [miniaudio.h:45079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45079) · [LMX adapter: audio.lm2:41245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41245)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_14cc1f8f5c86940a).

  <a id="reading-method-capi_14cc1f8f5c86940a"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_apply_volume_factor_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L43841)

  **Форма вызова [`ma_apply_volume_factor_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L43841):**

  ```lm2
  audio.miniaudio\ma_apply_volume_factor_pcm_frames_f32(input_pFrames input_frameCount input_channels input_factor)
  ```

  **Реализация в заголовке:** [miniaudio.h:45074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45074) · [LMX adapter: audio.lm2:43829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43829)

  Источник: [miniaudio.h:9834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9834) · [LMX adapter: audio.lm2:43829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43829) · [miniaudio.h:45074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45074) · [LMX adapter: audio.lm2:43829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43829)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_3753f7bef0cfa19e).

  <a id="reading-method-capi_3753f7bef0cfa19e"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_apply_volume_factor_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L45644)

  **Форма вызова [`ma_apply_volume_factor_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L45644):**

  ```lm2
  audio.miniaudio\ma_apply_volume_factor_pcm_frames_s16(input_pFrames input_frameCount input_channels input_factor)
  ```

  **Реализация в заголовке:** [miniaudio.h:45059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45059) · [LMX adapter: audio.lm2:45632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45632)

  Источник: [miniaudio.h:9831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9831) · [LMX adapter: audio.lm2:45632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45632) · [miniaudio.h:45059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45059) · [LMX adapter: audio.lm2:45632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45632)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_603ba38b863f8013).

  <a id="reading-method-capi_603ba38b863f8013"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_apply_volume_factor_pcm_frames_s24`](../../docs/core_catalog/bindings/audio.lm2#L41305)

  **Форма вызова [`ma_apply_volume_factor_pcm_frames_s24`](../../docs/core_catalog/bindings/audio.lm2#L41305):**

  ```lm2
  audio.miniaudio\ma_apply_volume_factor_pcm_frames_s24(input_pFrames input_frameCount input_channels input_factor)
  ```

  **Реализация в заголовке:** [miniaudio.h:45064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45064) · [LMX adapter: audio.lm2:41293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41293)

  Источник: [miniaudio.h:9832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9832) · [LMX adapter: audio.lm2:41293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41293) · [miniaudio.h:45064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45064) · [LMX adapter: audio.lm2:41293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41293)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_b150a33a179acd2b).

  <a id="reading-method-capi_b150a33a179acd2b"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_apply_volume_factor_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L45747)

  **Форма вызова [`ma_apply_volume_factor_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L45747):**

  ```lm2
  audio.miniaudio\ma_apply_volume_factor_pcm_frames_s32(input_pFrames input_frameCount input_channels input_factor)
  ```

  **Реализация в заголовке:** [miniaudio.h:45069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45069) · [LMX adapter: audio.lm2:45735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45735)

  Источник: [miniaudio.h:9833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9833) · [LMX adapter: audio.lm2:45735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45735) · [miniaudio.h:45069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45069) · [LMX adapter: audio.lm2:45735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45735)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_c79cdb2483b5fb2a).

  <a id="reading-method-capi_c79cdb2483b5fb2a"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_apply_volume_factor_pcm_frames_u8`](../../docs/core_catalog/bindings/audio.lm2#L49100)

  **Форма вызова [`ma_apply_volume_factor_pcm_frames_u8`](../../docs/core_catalog/bindings/audio.lm2#L49100):**

  ```lm2
  audio.miniaudio\ma_apply_volume_factor_pcm_frames_u8(input_pFrames input_frameCount input_channels input_factor)
  ```

  **Реализация в заголовке:** [miniaudio.h:45054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45054) · [LMX adapter: audio.lm2:49088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49088)

  Источник: [miniaudio.h:9830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9830) · [LMX adapter: audio.lm2:49088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49088) · [miniaudio.h:45054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45054) · [LMX adapter: audio.lm2:49088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49088)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_ddf144c556b157da).

  <a id="reading-method-capi_ddf144c556b157da"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_apply_volume_factor_s16`](../../docs/core_catalog/bindings/audio.lm2#L45627)

  **Форма вызова [`ma_apply_volume_factor_s16`](../../docs/core_catalog/bindings/audio.lm2#L45627):**

  ```lm2
  audio.miniaudio\ma_apply_volume_factor_s16(input_pSamples input_sampleCount input_factor)
  ```

  **Реализация в заголовке:** [miniaudio.h:44996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-44996) · [LMX adapter: audio.lm2:45617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45617)

  Источник: [miniaudio.h:9818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9818) · [LMX adapter: audio.lm2:45617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45617) · [miniaudio.h:44996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-44996) · [LMX adapter: audio.lm2:45617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45617)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_727d7114a7d74f59).

  <a id="reading-method-capi_727d7114a7d74f59"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_apply_volume_factor_s24`](../../docs/core_catalog/bindings/audio.lm2#L41207)

  **Форма вызова [`ma_apply_volume_factor_s24`](../../docs/core_catalog/bindings/audio.lm2#L41207):**

  ```lm2
  audio.miniaudio\ma_apply_volume_factor_s24(input_pSamples input_sampleCount input_factor)
  ```

  **Реализация в заголовке:** [miniaudio.h:45001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45001) · [LMX adapter: audio.lm2:41197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41197)

  Источник: [miniaudio.h:9819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9819) · [LMX adapter: audio.lm2:41197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41197) · [miniaudio.h:45001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45001) · [LMX adapter: audio.lm2:41197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41197)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_ab32c62af35b320b).

  <a id="reading-method-capi_ab32c62af35b320b"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_apply_volume_factor_s32`](../../docs/core_catalog/bindings/audio.lm2#L45730)

  **Форма вызова [`ma_apply_volume_factor_s32`](../../docs/core_catalog/bindings/audio.lm2#L45730):**

  ```lm2
  audio.miniaudio\ma_apply_volume_factor_s32(input_pSamples input_sampleCount input_factor)
  ```

  **Реализация в заголовке:** [miniaudio.h:45006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45006) · [LMX adapter: audio.lm2:45720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45720)

  Источник: [miniaudio.h:9820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9820) · [LMX adapter: audio.lm2:45720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45720) · [miniaudio.h:45006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45006) · [LMX adapter: audio.lm2:45720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45720)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_902a526673bc909a).

  <a id="reading-method-capi_902a526673bc909a"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_apply_volume_factor_u8`](../../docs/core_catalog/bindings/audio.lm2#L49083)

  **Форма вызова [`ma_apply_volume_factor_u8`](../../docs/core_catalog/bindings/audio.lm2#L49083):**

  ```lm2
  audio.miniaudio\ma_apply_volume_factor_u8(input_pSamples input_sampleCount input_factor)
  ```

  **Реализация в заголовке:** [miniaudio.h:44991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-44991) · [LMX adapter: audio.lm2:49073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49073)

  Источник: [miniaudio.h:9817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9817) · [LMX adapter: audio.lm2:49073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49073) · [miniaudio.h:44991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-44991) · [LMX adapter: audio.lm2:49073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49073)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_31d31c7548cc3972).

  <a id="reading-method-capi_31d31c7548cc3972"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_blend_f32`](../../docs/core_catalog/bindings/audio.lm2#L43857)

  Смешивает два frame в format с плавающей запятой.

  **Форма вызова [`ma_blend_f32`](../../docs/core_catalog/bindings/audio.lm2#L43857):**

  ```lm2
  audio.miniaudio\ma_blend_f32(input_pOut input_pInA input_pInB input_factor input_channels)
  ```

  **Реализация в заголовке:** [miniaudio.h:59298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59298) · [LMX adapter: audio.lm2:43846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43846)

  Источник: [miniaudio.h:6157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6157) · [LMX adapter: audio.lm2:43846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43846) · [miniaudio.h:6160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6160) · [LMX adapter: audio.lm2:43846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43846)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_586cf5ba156efaab).

  <a id="reading-method-capi_586cf5ba156efaab"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_clip_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L41067)

  **Форма вызова [`ma_clip_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L41067):**

  ```lm2
  audio.miniaudio\ma_clip_pcm_frames(input_pDst input_pSrc input_frameCount input_format input_channels)
  ```

  **Реализация в заголовке:** [miniaudio.h:44879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-44879) · [LMX adapter: audio.lm2:41053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41053)

  Источник: [miniaudio.h:9804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9804) · [LMX adapter: audio.lm2:41053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41053) · [miniaudio.h:44879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-44879) · [LMX adapter: audio.lm2:41053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41053)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_9107af57f57c7c8c).

  <a id="reading-method-capi_9107af57f57c7c8c"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_clip_samples_f32`](../../docs/core_catalog/bindings/audio.lm2#L43700)

  **Форма вызова [`ma_clip_samples_f32`](../../docs/core_catalog/bindings/audio.lm2#L43700):**

  ```lm2
  audio.miniaudio\ma_clip_samples_f32(input_pDst input_pSrc input_count)
  ```

  **Реализация в заголовке:** [miniaudio.h:44867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-44867) · [LMX adapter: audio.lm2:43690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43690)

  Источник: [miniaudio.h:9803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9803) · [LMX adapter: audio.lm2:43690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43690) · [miniaudio.h:44867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-44867) · [LMX adapter: audio.lm2:43690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43690)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_4c4a206edcb7e00d).

  <a id="reading-method-capi_4c4a206edcb7e00d"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_clip_samples_s16`](../../docs/core_catalog/bindings/audio.lm2#L45697)

  **Форма вызова [`ma_clip_samples_s16`](../../docs/core_catalog/bindings/audio.lm2#L45697):**

  ```lm2
  audio.miniaudio\ma_clip_samples_s16(input_pDst input_pSrc input_count)
  ```

  **Реализация в заголовке:** [miniaudio.h:44828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-44828) · [LMX adapter: audio.lm2:45687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45687)

  Источник: [miniaudio.h:9800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9800) · [LMX adapter: audio.lm2:45687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45687) · [miniaudio.h:44828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-44828) · [LMX adapter: audio.lm2:45687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45687)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_94c816095de7c9b4).

  <a id="reading-method-capi_94c816095de7c9b4"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_clip_samples_s24`](../../docs/core_catalog/bindings/audio.lm2#L49149)

  **Форма вызова [`ma_clip_samples_s24`](../../docs/core_catalog/bindings/audio.lm2#L49149):**

  ```lm2
  audio.miniaudio\ma_clip_samples_s24(input_pDst input_pSrc input_count)
  ```

  **Реализация в заголовке:** [miniaudio.h:44840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-44840) · [LMX adapter: audio.lm2:49139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49139)

  Источник: [miniaudio.h:9801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9801) · [LMX adapter: audio.lm2:49139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49139) · [miniaudio.h:44840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-44840) · [LMX adapter: audio.lm2:49139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49139)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_e3bd1fae92bed93a).

  <a id="reading-method-capi_e3bd1fae92bed93a"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_clip_samples_s32`](../../docs/core_catalog/bindings/audio.lm2#L45800)

  **Форма вызова [`ma_clip_samples_s32`](../../docs/core_catalog/bindings/audio.lm2#L45800):**

  ```lm2
  audio.miniaudio\ma_clip_samples_s32(input_pDst input_pSrc input_count)
  ```

  **Реализация в заголовке:** [miniaudio.h:44855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-44855) · [LMX adapter: audio.lm2:45790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45790)

  Источник: [miniaudio.h:9802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9802) · [LMX adapter: audio.lm2:45790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45790) · [miniaudio.h:44855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-44855) · [LMX adapter: audio.lm2:45790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45790)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_09cb3c8ac1562c69).

  <a id="reading-method-capi_09cb3c8ac1562c69"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_clip_samples_u8`](../../docs/core_catalog/bindings/audio.lm2#L49116)

  Образцы клипов.

  **Форма вызова [`ma_clip_samples_u8`](../../docs/core_catalog/bindings/audio.lm2#L49116):**

  ```lm2
  audio.miniaudio\ma_clip_samples_u8(input_pDst input_pSrc input_count)
  ```

  **Реализация в заголовке:** [miniaudio.h:44816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-44816) · [LMX adapter: audio.lm2:49105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49105)

  Источник: [miniaudio.h:9796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9796) · [LMX adapter: audio.lm2:49105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49105) · [miniaudio.h:9799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9799) · [LMX adapter: audio.lm2:49105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49105)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_93e3862c9610d938).

  <a id="reading-method-capi_93e3862c9610d938"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_copy_and_apply_volume_and_clip_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L41089)

  **Форма вызова [`ma_copy_and_apply_volume_and_clip_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L41089):**

  ```lm2
  audio.miniaudio\ma_copy_and_apply_volume_and_clip_pcm_frames(input_pDst input_pSrc input_frameCount input_format input_channels input_volume)
  ```

  **Реализация в заголовке:** [miniaudio.h:45206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45206) · [LMX adapter: audio.lm2:41072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41072)

  Источник: [miniaudio.h:9845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9845) · [LMX adapter: audio.lm2:41072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41072) · [miniaudio.h:45206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45206) · [LMX adapter: audio.lm2:41072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41072)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f4e883192ff7eaef).

  <a id="reading-method-capi_f4e883192ff7eaef"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_copy_and_apply_volume_and_clip_samples_f32`](../../docs/core_catalog/bindings/audio.lm2#L43718)

  **Форма вызова [`ma_copy_and_apply_volume_and_clip_samples_f32`](../../docs/core_catalog/bindings/audio.lm2#L43718):**

  ```lm2
  audio.miniaudio\ma_copy_and_apply_volume_and_clip_samples_f32(input_pDst input_pSrc input_count input_volume)
  ```

  **Реализация в заголовке:** [miniaudio.h:45192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45192) · [LMX adapter: audio.lm2:43705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43705)

  Источник: [miniaudio.h:9844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9844) · [LMX adapter: audio.lm2:43705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43705) · [miniaudio.h:45192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45192) · [LMX adapter: audio.lm2:43705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43705)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_dd209c95ccc54634).

  <a id="reading-method-capi_dd209c95ccc54634"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_copy_and_apply_volume_and_clip_samples_s16`](../../docs/core_catalog/bindings/audio.lm2#L45715)

  **Форма вызова [`ma_copy_and_apply_volume_and_clip_samples_s16`](../../docs/core_catalog/bindings/audio.lm2#L45715):**

  ```lm2
  audio.miniaudio\ma_copy_and_apply_volume_and_clip_samples_s16(input_pDst input_pSrc input_count input_volume)
  ```

  **Реализация в заголовке:** [miniaudio.h:45144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45144) · [LMX adapter: audio.lm2:45702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45702)

  Источник: [miniaudio.h:9841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9841) · [LMX adapter: audio.lm2:45702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45702) · [miniaudio.h:45144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45144) · [LMX adapter: audio.lm2:45702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45702)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_fa285b57a26604bf).

  <a id="reading-method-capi_fa285b57a26604bf"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_copy_and_apply_volume_and_clip_samples_s24`](../../docs/core_catalog/bindings/audio.lm2#L49167)

  **Форма вызова [`ma_copy_and_apply_volume_and_clip_samples_s24`](../../docs/core_catalog/bindings/audio.lm2#L49167):**

  ```lm2
  audio.miniaudio\ma_copy_and_apply_volume_and_clip_samples_s24(input_pDst input_pSrc input_count input_volume)
  ```

  **Реализация в заголовке:** [miniaudio.h:45159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45159) · [LMX adapter: audio.lm2:49154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49154)

  Источник: [miniaudio.h:9842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9842) · [LMX adapter: audio.lm2:49154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49154) · [miniaudio.h:45159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45159) · [LMX adapter: audio.lm2:49154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49154)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_837397fd49653331).

  <a id="reading-method-capi_837397fd49653331"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_copy_and_apply_volume_and_clip_samples_s32`](../../docs/core_catalog/bindings/audio.lm2#L45818)

  **Форма вызова [`ma_copy_and_apply_volume_and_clip_samples_s32`](../../docs/core_catalog/bindings/audio.lm2#L45818):**

  ```lm2
  audio.miniaudio\ma_copy_and_apply_volume_and_clip_samples_s32(input_pDst input_pSrc input_count input_volume)
  ```

  **Реализация в заголовке:** [miniaudio.h:45177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45177) · [LMX adapter: audio.lm2:45805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45805)

  Источник: [miniaudio.h:9843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9843) · [LMX adapter: audio.lm2:45805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45805) · [miniaudio.h:45177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45177) · [LMX adapter: audio.lm2:45805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45805)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_094da7026c3d49b3).

  <a id="reading-method-capi_094da7026c3d49b3"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_copy_and_apply_volume_and_clip_samples_u8`](../../docs/core_catalog/bindings/audio.lm2#L49134)

  **Форма вызова [`ma_copy_and_apply_volume_and_clip_samples_u8`](../../docs/core_catalog/bindings/audio.lm2#L49134):**

  ```lm2
  audio.miniaudio\ma_copy_and_apply_volume_and_clip_samples_u8(input_pDst input_pSrc input_count input_volume)
  ```

  **Реализация в заголовке:** [miniaudio.h:45129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45129) · [LMX adapter: audio.lm2:49121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49121)

  Источник: [miniaudio.h:9840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9840) · [LMX adapter: audio.lm2:49121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49121) · [miniaudio.h:45129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45129) · [LMX adapter: audio.lm2:49121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49121)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_753e34169361abb8).

  <a id="reading-method-capi_753e34169361abb8"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_copy_and_apply_volume_factor_f32`](../../docs/core_catalog/bindings/audio.lm2#L43734)

  **Форма вызова [`ma_copy_and_apply_volume_factor_f32`](../../docs/core_catalog/bindings/audio.lm2#L43734):**

  ```lm2
  audio.miniaudio\ma_copy_and_apply_volume_factor_f32(input_pSamplesOut input_pSamplesIn input_sampleCount input_factor)
  ```

  **Реализация в заголовке:** [miniaudio.h:44967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-44967) · [LMX adapter: audio.lm2:43722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43722)

  Источник: [miniaudio.h:9815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9815) · [LMX adapter: audio.lm2:43722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43722) · [miniaudio.h:44967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-44967) · [LMX adapter: audio.lm2:43722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43722)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_eb8e7c7639776047).

  <a id="reading-method-capi_eb8e7c7639776047"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_copy_and_apply_volume_factor_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L41110)

  **Форма вызова [`ma_copy_and_apply_volume_factor_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L41110):**

  ```lm2
  audio.miniaudio\ma_copy_and_apply_volume_factor_pcm_frames(input_pFramesOut input_pFramesIn input_frameCount input_format input_channels input_factor)
  ```

  **Реализация в заголовке:** [miniaudio.h:45041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45041) · [LMX adapter: audio.lm2:41093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41093)

  Источник: [miniaudio.h:9828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9828) · [LMX adapter: audio.lm2:41093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41093) · [miniaudio.h:45041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45041) · [LMX adapter: audio.lm2:41093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41093)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_dbe1122eced36b96).

  <a id="reading-method-capi_dbe1122eced36b96"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_copy_and_apply_volume_factor_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L43775)

  **Форма вызова [`ma_copy_and_apply_volume_factor_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L43775):**

  ```lm2
  audio.miniaudio\ma_copy_and_apply_volume_factor_pcm_frames_f32(input_pFramesOut input_pFramesIn input_frameCount input_channels input_factor)
  ```

  **Реализация в заголовке:** [miniaudio.h:45036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45036) · [LMX adapter: audio.lm2:43759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43759)

  Источник: [miniaudio.h:9827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9827) · [LMX adapter: audio.lm2:43759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43759) · [miniaudio.h:45036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45036) · [LMX adapter: audio.lm2:43759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43759)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_70eae880bfc2ce5f).

  <a id="reading-method-capi_70eae880bfc2ce5f"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_copy_and_apply_volume_factor_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L45682)

  **Форма вызова [`ma_copy_and_apply_volume_factor_pcm_frames_s16`](../../docs/core_catalog/bindings/audio.lm2#L45682):**

  ```lm2
  audio.miniaudio\ma_copy_and_apply_volume_factor_pcm_frames_s16(input_pFramesOut input_pFramesIn input_frameCount input_channels input_factor)
  ```

  **Реализация в заголовке:** [miniaudio.h:45021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45021) · [LMX adapter: audio.lm2:45666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45666)

  Источник: [miniaudio.h:9824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9824) · [LMX adapter: audio.lm2:45666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45666) · [miniaudio.h:45021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45021) · [LMX adapter: audio.lm2:45666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45666)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_9311eb08f9a711d5).

  <a id="reading-method-capi_9311eb08f9a711d5"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_copy_and_apply_volume_factor_pcm_frames_s24`](../../docs/core_catalog/bindings/audio.lm2#L41130)

  **Форма вызова [`ma_copy_and_apply_volume_factor_pcm_frames_s24`](../../docs/core_catalog/bindings/audio.lm2#L41130):**

  ```lm2
  audio.miniaudio\ma_copy_and_apply_volume_factor_pcm_frames_s24(input_pFramesOut input_pFramesIn input_frameCount input_channels input_factor)
  ```

  **Реализация в заголовке:** [miniaudio.h:45026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45026) · [LMX adapter: audio.lm2:41115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41115)

  Источник: [miniaudio.h:9825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9825) · [LMX adapter: audio.lm2:41115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41115) · [miniaudio.h:45026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45026) · [LMX adapter: audio.lm2:41115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41115)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_eae510c4a937770c).

  <a id="reading-method-capi_eae510c4a937770c"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_copy_and_apply_volume_factor_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L45785)

  **Форма вызова [`ma_copy_and_apply_volume_factor_pcm_frames_s32`](../../docs/core_catalog/bindings/audio.lm2#L45785):**

  ```lm2
  audio.miniaudio\ma_copy_and_apply_volume_factor_pcm_frames_s32(input_pFramesOut input_pFramesIn input_frameCount input_channels input_factor)
  ```

  **Реализация в заголовке:** [miniaudio.h:45031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45031) · [LMX adapter: audio.lm2:45769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45769)

  Источник: [miniaudio.h:9826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9826) · [LMX adapter: audio.lm2:45769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45769) · [miniaudio.h:45031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45031) · [LMX adapter: audio.lm2:45769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45769)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_90320e5f61aa2404).

  <a id="reading-method-capi_90320e5f61aa2404"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_copy_and_apply_volume_factor_pcm_frames_u8`](../../docs/core_catalog/bindings/audio.lm2#L49206)

  **Форма вызова [`ma_copy_and_apply_volume_factor_pcm_frames_u8`](../../docs/core_catalog/bindings/audio.lm2#L49206):**

  ```lm2
  audio.miniaudio\ma_copy_and_apply_volume_factor_pcm_frames_u8(input_pFramesOut input_pFramesIn input_frameCount input_channels input_factor)
  ```

  **Реализация в заголовке:** [miniaudio.h:45016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45016) · [LMX adapter: audio.lm2:49190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49190)

  Источник: [miniaudio.h:9823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9823) · [LMX adapter: audio.lm2:49190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49190) · [miniaudio.h:45016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45016) · [LMX adapter: audio.lm2:49190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49190)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_b771e7100d770c2d).

  <a id="reading-method-capi_b771e7100d770c2d"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_copy_and_apply_volume_factor_per_channel_f32`](../../docs/core_catalog/bindings/audio.lm2#L43795)

  **Форма вызова [`ma_copy_and_apply_volume_factor_per_channel_f32`](../../docs/core_catalog/bindings/audio.lm2#L43795):**

  ```lm2
  audio.miniaudio\ma_copy_and_apply_volume_factor_per_channel_f32(input_pFramesOut input_pFramesIn input_frameCount input_channels input_pChannelGains)
  ```

  **Реализация в заголовке:** [miniaudio.h:45085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45085) · [LMX adapter: audio.lm2:43780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43780)

  Источник: [miniaudio.h:9837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9837) · [LMX adapter: audio.lm2:43780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43780) · [miniaudio.h:45085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45085) · [LMX adapter: audio.lm2:43780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43780)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f177fab305a0ece5).

  <a id="reading-method-capi_f177fab305a0ece5"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_copy_and_apply_volume_factor_s16`](../../docs/core_catalog/bindings/audio.lm2#L45661)

  **Форма вызова [`ma_copy_and_apply_volume_factor_s16`](../../docs/core_catalog/bindings/audio.lm2#L45661):**

  ```lm2
  audio.miniaudio\ma_copy_and_apply_volume_factor_s16(input_pSamplesOut input_pSamplesIn input_sampleCount input_factor)
  ```

  **Реализация в заголовке:** [miniaudio.h:44916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-44916) · [LMX adapter: audio.lm2:45649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45649)

  Источник: [miniaudio.h:9812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9812) · [LMX adapter: audio.lm2:45649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45649) · [miniaudio.h:44916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-44916) · [LMX adapter: audio.lm2:45649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45649)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8e1221a49b9513ed).

  <a id="reading-method-capi_8e1221a49b9513ed"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_copy_and_apply_volume_factor_s24`](../../docs/core_catalog/bindings/audio.lm2#L40841)

  **Форма вызова [`ma_copy_and_apply_volume_factor_s24`](../../docs/core_catalog/bindings/audio.lm2#L40841):**

  ```lm2
  audio.miniaudio\ma_copy_and_apply_volume_factor_s24(input_pSamplesOut input_pSamplesIn input_sampleCount input_factor)
  ```

  **Реализация в заголовке:** [miniaudio.h:44929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-44929) · [LMX adapter: audio.lm2:40829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40829)

  Источник: [miniaudio.h:9813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9813) · [LMX adapter: audio.lm2:40829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40829) · [miniaudio.h:44929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-44929) · [LMX adapter: audio.lm2:40829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40829)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_4cd1ebe088c75e6d).

  <a id="reading-method-capi_4cd1ebe088c75e6d"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_copy_and_apply_volume_factor_s32`](../../docs/core_catalog/bindings/audio.lm2#L45764)

  **Форма вызова [`ma_copy_and_apply_volume_factor_s32`](../../docs/core_catalog/bindings/audio.lm2#L45764):**

  ```lm2
  audio.miniaudio\ma_copy_and_apply_volume_factor_s32(input_pSamplesOut input_pSamplesIn input_sampleCount input_factor)
  ```

  **Реализация в заголовке:** [miniaudio.h:44954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-44954) · [LMX adapter: audio.lm2:45752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45752)

  Источник: [miniaudio.h:9814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9814) · [LMX adapter: audio.lm2:45752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45752) · [miniaudio.h:44954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-44954) · [LMX adapter: audio.lm2:45752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45752)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_d78417b00194e725).

  <a id="reading-method-capi_d78417b00194e725"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_copy_and_apply_volume_factor_u8`](../../docs/core_catalog/bindings/audio.lm2#L49185)

  Помощник для применения коэффициента объема к образцам.

  **Форма вызова [`ma_copy_and_apply_volume_factor_u8`](../../docs/core_catalog/bindings/audio.lm2#L49185):**

  ```lm2
  audio.miniaudio\ma_copy_and_apply_volume_factor_u8(input_pSamplesOut input_pSamplesIn input_sampleCount input_factor)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что исходный и целевой buffer могут быть одинаковыми, и в этом случае операция будет выполняться на месте.

  </details>

  **Реализация в заголовке:** [miniaudio.h:44903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-44903) · [LMX adapter: audio.lm2:49172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49172)

  Источник: [miniaudio.h:9806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9806) · [LMX adapter: audio.lm2:49172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49172) · [miniaudio.h:9811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9811) · [LMX adapter: audio.lm2:49172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49172)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8d4b1406e10d8546).

  <a id="reading-method-capi_8d4b1406e10d8546"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_copy_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L41049)

  Копирует frame PCM из одного buffer в другой.

  **Форма вызова [`ma_copy_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L41049):**

  ```lm2
  audio.miniaudio\ma_copy_pcm_frames(input_dst input_src input_frameCount input_format input_channels)
  ```

  **Реализация в заголовке:** [miniaudio.h:44783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-44783) · [LMX adapter: audio.lm2:41035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41035)

  Источник: [miniaudio.h:9771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9771) · [LMX adapter: audio.lm2:41035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41035) · [miniaudio.h:9774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9774) · [LMX adapter: audio.lm2:41035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41035)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_fe4f16c03a247fa1).

  <a id="reading-method-capi_fe4f16c03a247fa1"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_mix_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L43755)

  Смешивает указанное количество frame в format с плавающей запятой с коэффициентом объема.

  **Форма вызова [`ma_mix_pcm_frames_f32`](../../docs/core_catalog/bindings/audio.lm2#L43755):**

  ```lm2
  audio.miniaudio\ma_mix_pcm_frames_f32(input_pDst input_pSrc input_frameCount input_channels input_volume)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это будет работать по оптимизированному пути, когда том равен 1.

  </details>

  **Реализация в заголовке:** [miniaudio.h:45246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45246) · [LMX adapter: audio.lm2:43739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43739)

  Источник: [miniaudio.h:9859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9859) · [LMX adapter: audio.lm2:43739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43739) · [miniaudio.h:9864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9864) · [LMX adapter: audio.lm2:43739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43739)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_1bafa3db98fc3d6e).

  <a id="reading-method-capi_1bafa3db98fc3d6e"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_volume_db_to_linear`](../../docs/core_catalog/bindings/audio.lm2#L39592)

  Помощник для преобразования усиления в децибелах в линейный коэффициент.

  **Форма вызова [`ma_volume_db_to_linear`](../../docs/core_catalog/bindings/audio.lm2#L39592):**

  ```lm2
  audio.miniaudio\ma_volume_db_to_linear(input_gain)
  ```

  **Реализация в заголовке:** [miniaudio.h:45240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45240) · [LMX adapter: audio.lm2:39586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-39586)

  Источник: [miniaudio.h:9853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9853) · [LMX adapter: audio.lm2:39586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-39586) · [miniaudio.h:9856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9856) · [LMX adapter: audio.lm2:39586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-39586)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_9a2f8cee60c4d8f0).

  <a id="reading-method-capi_9a2f8cee60c4d8f0"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

- [`audio.ma_volume_linear_to_db`](../../docs/core_catalog/bindings/audio.lm2#L39582)

  Помощник для преобразования линейного коэффициента в децибелы.

  **Форма вызова [`ma_volume_linear_to_db`](../../docs/core_catalog/bindings/audio.lm2#L39582):**

  ```lm2
  audio.miniaudio\ma_volume_linear_to_db(input_factor)
  ```

  <a id="worked-capi_3582f6a73d85fb13"></a>
  **Пример на LMX · `ma_volume_linear_to_db`**

  Амплитуда сигнала уменьшилась вдвое. Выразим изменение в децибелах.

  ```lm2
  HalfAmplitude:
      return: float
      run:
          factor :float 0.5
          return: audio.miniaudio\ma_volume_linear_to_db(factor)
  ```

  Получим примерно −6,02 дБ. Единичному множителю соответствовало бы 0 дБ.

  **Реализация в заголовке:** [miniaudio.h:45235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45235) · [LMX adapter: audio.lm2:39576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-39576)

  Источник: [miniaudio.h:9848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9848) · [LMX adapter: audio.lm2:39576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-39576) · [miniaudio.h:9851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9851) · [LMX adapter: audio.lm2:39576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-39576)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_3582f6a73d85fb13).

  <a id="reading-method-capi_3582f6a73d85fb13"></a>

  [По теме: Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru)

<a id="example-capi_9a2f8cee60c4d8f0"></a>
### Пример на LMX · `ma_volume_db_to_linear`

В регуляторе громкости 0 децибел означает исходный уровень. Переведём его в множитель амплитуды и применим к отсчёту 0,25.

```lm2
UnchangedSample:
    return: float
    run:
        float:
            decibels := 0.0, gain := audio.miniaudio\ma_volume_db_to_linear(decibels)
        return: gain * 0.25
```

Множитель равен 1. На выходе останется 0,25, то есть звук сохранит громкость.

[`ma_volume_db_to_linear`](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_9a2f8cee60c4d8f0) · [Исходные данные](../../docs/core_catalog/bindings/media_miniaudio.help.lm2#L51) · [Проверка вызова](../../docs/core_catalog/bindings/media_miniaudio.help.lm2#L64)

**Практические примеры**

- [Прочитать аудиобуфер с повтором](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#scenario-more_systems_audio_buffer_loop)
