# Форматы сэмплов и каналы

Форматы сэмплов и каналы — библиотеки miniaudio и SDL 3.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio`.

Преобразование формата меняет представление отсчёта; преобразование каналов меняет их число или порядок. Общий преобразователь данных объединяет эти шаги с изменением частоты дискретизации и сообщает, сколько входных и выходных кадров обработано.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L39573) | Создание аудиоустройств и обработка PCM с явным владением. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L57301) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`audio\ConvertAudioSamples`](../../docs/core_catalog/bindings/audio.lm2#L57961)

  Преобразовать аудиоданные из одного format в другой.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_ConvertAudioSamples`](../../docs/core_catalog/bindings/audio.lm2#L57961):**

  ```lm2
  audio\sdl\ConvertAudioSamples(input_src_spec input_src_data input_src_len input_dst_spec input_dst_data input_dst_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function предназначена для удобного преобразования всего объёма аудиоданных за один вызов. Не используйте её для изменения частоты дискретизации отдельных блоков: на границах блоков возникнут звуковые артефакты. Для преобразования аудио небольшими порциями используйте SDL_AudioStream, рассчитанный на такую работу.

  При каждом вызове function создаёт и уничтожает SDL_AudioStream. Поэтому при многократном преобразовании она менее эффективна, чем прямое использование одного SDL_AudioStream.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_audiocvt.c:1541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audiocvt.c&lang=ru#line-1541)

  Источник: [SDL_audio.h:2316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-2316) · [Адаптер LMX: audio.lm2:57943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57943) · [SDL_audio.h:2344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-2344) · [Адаптер LMX: audio.lm2:57943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57943)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_9cb12c8871cecc3c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Документация: SDL_ConvertAudioSamples](https://wiki.libsdl.org/SDL3/SDL_ConvertAudioSamples) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\GetAudioFormatName`](../../docs/core_catalog/bindings/audio.lm2#L57504)

  Получите удобочитаемое имя аудиоформата.

  **Результат:** удобочитаемое имя указанного аудиоформата или "SDL_AUDIO_UNKNOWN", если format не распознается.

  **Форма вызова [`SDL_GetAudioFormatName`](../../docs/core_catalog/bindings/audio.lm2#L57504):**

  ```lm2
  audio\sdl\GetAudioFormatName(input_format)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_audio.c:2373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=ru#line-2373)

  Источник: [SDL_audio.h:2346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-2346) · [Адаптер LMX: audio.lm2:57496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57496) · [SDL_audio.h:2357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-2357) · [Адаптер LMX: audio.lm2:57496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57496)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_86a51f523f2d286f).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Документация: SDL_GetAudioFormatName](https://wiki.libsdl.org/SDL3/SDL_GetAudioFormatName) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\GetSilenceValueForFormat`](../../docs/core_catalog/bindings/audio.lm2#L57515)

  Получите подходящее значение memset для отключения аудиоформата.

  **Результат:** байтовое значение, которое можно передать в memset.

  **Форма вызова [`SDL_GetSilenceValueForFormat`](../../docs/core_catalog/bindings/audio.lm2#L57515):**

  ```lm2
  audio\sdl\GetSilenceValueForFormat(input_format)
  ```

  <a id="worked-capi_5b7be9bd8d64f605"></a>
  **Пример на LMX · `SDL_GetSilenceValueForFormat`**

  Для беззнакового восьмибитного звука SDL_AUDIO_U8 нужна тишина между двумя фрагментами. Узнаем байт заполнения.

  ```lm2
  QuietByte:
      return: int
      run:
          format :audio\sdl\SDL_AudioFormat 0x0008
          return: audio\sdl\GetSilenceValueForFormat(format)
  ```

  Функция возвращает 128, середину диапазона от 0 до 255. Этот байт соответствует нулевой амплитуде.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Значение, возвращаемое этой function, можно использовать в качестве второго argument memset (or SDL_memset), чтобы установить тишину аудиобуфера в определенном format.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_audio.c:2392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=ru#line-2392)

  Источник: [SDL_audio.h:2359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-2359) · [Адаптер LMX: audio.lm2:57508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57508) · [SDL_audio.h:2373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=ru#line-2373) · [Адаптер LMX: audio.lm2:57508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-57508)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_5b7be9bd8d64f605).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_GetSilenceValueForFormat](https://wiki.libsdl.org/SDL3/SDL_GetSilenceValueForFormat) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\ma_convert_frames`](../../docs/core_catalog/bindings/audio.lm2#L41289)

  Высокоуровневый помощник для полноформатного преобразования за один раз. Возвращает количество выходных frame. Вызовите это с pOut, установленным в NULL, чтобы определить необходимый размер output buffer. frameCountOut должен быть установлен на емкость pOut. Если pOut равен NULL, frameCountOut , он игнорируется.

  **Форма вызова [`ma_convert_frames`](../../docs/core_catalog/bindings/audio.lm2#L41289):**

  ```lm2
  audio\miniaudio\ma_convert_frames(input_pOut input_frameCountOut input_formatOut input_channelsOut input_sampleRateOut input_pIn input_frameCountIn input_formatIn input_channelsIn input_sampleRateIn)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  return value 0 указывает на ошибку.

  Эта function полезна для одноразовых массовых преобразований, но если вы передаете данные в потоковом режиме, вместо этого вам следует использовать API-интерфейсы ma_data_converter.

  </details>

  **Реализация в заголовке:** [miniaudio.h:58238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58238) · [Адаптер LMX: audio.lm2:41265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41265)

  Источник: [miniaudio.h:5818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5818) · [Адаптер LMX: audio.lm2:41265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41265) · [miniaudio.h:5827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5827) · [Адаптер LMX: audio.lm2:41265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41265)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5e6f1206e72fb813).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_convert_frames_ex`](../../docs/core_catalog/bindings/audio.lm2#L41193)

  **Форма вызова [`ma_convert_frames_ex`](../../docs/core_catalog/bindings/audio.lm2#L41193):**

  ```lm2
  audio\miniaudio\ma_convert_frames_ex(input_pOut input_frameCountOut input_pIn input_frameCountIn input_pConfig)
  ```

  **Реализация в заголовке:** [miniaudio.h:58248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58248) · [Адаптер LMX: audio.lm2:41178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41178)

  Источник: [miniaudio.h:5828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5828) · [Адаптер LMX: audio.lm2:41178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41178) · [miniaudio.h:58248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58248) · [Адаптер LMX: audio.lm2:41178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41178)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_2461eaba8175d5db).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_convert_pcm_frames_format`](../../docs/core_catalog/bindings/audio.lm2#L41173)

  **Форма вызова [`ma_convert_pcm_frames_format`](../../docs/core_catalog/bindings/audio.lm2#L41173):**

  ```lm2
  audio\miniaudio\ma_convert_pcm_frames_format(input_pOut input_formatOut input_pIn input_formatIn input_frameCount input_channels input_ditherMode)
  ```

  **Реализация в заголовке:** [miniaudio.h:47236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-47236) · [Адаптер LMX: audio.lm2:41156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41156)

  Источник: [miniaudio.h:5693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5693) · [Адаптер LMX: audio.lm2:41156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41156) · [miniaudio.h:47236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-47236) · [Адаптер LMX: audio.lm2:41156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41156)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_66b2a2671c7008d3).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_converter_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40077)

  **Форма вызова [`ma_data_converter_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40077):**

  ```lm2
  audio\miniaudio\ma_data_converter_config_init(input_formatIn input_formatOut input_channelsIn input_channelsOut input_sampleRateIn input_sampleRateOut)
  ```

  **Реализация в заголовке:** [miniaudio.h:56119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-56119) · [Адаптер LMX: audio.lm2:40066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40066)

  Источник: [miniaudio.h:5615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5615) · [Адаптер LMX: audio.lm2:40066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40066) · [miniaudio.h:56119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-56119) · [Адаптер LMX: audio.lm2:40066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40066)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_126e7a85ec00ee8d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_converter_config_init_default`](../../docs/core_catalog/bindings/audio.lm2#L49649)

  **Форма вызова [`ma_data_converter_config_init_default`](../../docs/core_catalog/bindings/audio.lm2#L49649):**

  ```lm2
  audio\miniaudio\ma_data_converter_config_init_default()
  ```

  **Реализация в заголовке:** [miniaudio.h:56104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-56104) · [Адаптер LMX: audio.lm2:49644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49644)

  Источник: [miniaudio.h:5614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5614) · [Адаптер LMX: audio.lm2:49644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49644)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_22240a743103803e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_converter_get_expected_output_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L41897)

  **Форма вызова [`ma_data_converter_get_expected_output_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L41897):**

  ```lm2
  audio\miniaudio\ma_data_converter_get_expected_output_frame_count(input_pConverter input_inputFrameCount input_pOutputFrameCount)
  ```

  **Реализация в заголовке:** [miniaudio.h:57206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-57206) · [Адаптер LMX: audio.lm2:41886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41886)

  Источник: [miniaudio.h:5661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5661) · [Адаптер LMX: audio.lm2:41886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41886) · [miniaudio.h:57206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-57206) · [Адаптер LMX: audio.lm2:41886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41886)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_391cd3982ecf5b43).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_converter_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L41881)

  **Форма вызова [`ma_data_converter_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L41881):**

  ```lm2
  audio\miniaudio\ma_data_converter_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  **Реализация в заголовке:** [miniaudio.h:56260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-56260) · [Адаптер LMX: audio.lm2:41871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41871)

  Источник: [miniaudio.h:5651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5651) · [Адаптер LMX: audio.lm2:41871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41871) · [miniaudio.h:5612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5612) · [Адаптер LMX: audio.lm2:41871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41871)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_7e5e80db8fafa0ef).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_converter_get_input_channel_map`](../../docs/core_catalog/bindings/audio.lm2#L41928)

  **Форма вызова [`ma_data_converter_get_input_channel_map`](../../docs/core_catalog/bindings/audio.lm2#L41928):**

  ```lm2
  audio\miniaudio\ma_data_converter_get_input_channel_map(input_pConverter input_pChannelMap input_channelMapCap)
  ```

  **Реализация в заголовке:** [miniaudio.h:57226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-57226) · [Адаптер LMX: audio.lm2:41918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41918)

  Источник: [miniaudio.h:5662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5662) · [Адаптер LMX: audio.lm2:41918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41918) · [miniaudio.h:57226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-57226) · [Адаптер LMX: audio.lm2:41918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41918)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_7b229c35ba1a0e9a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_converter_get_input_latency`](../../docs/core_catalog/bindings/audio.lm2#L49817)

  **Форма вызова [`ma_data_converter_get_input_latency`](../../docs/core_catalog/bindings/audio.lm2#L49817):**

  ```lm2
  audio\miniaudio\ma_data_converter_get_input_latency(input_pConverter)
  ```

  **Реализация в заголовке:** [miniaudio.h:57160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-57160) · [Адаптер LMX: audio.lm2:49811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49811)

  Источник: [miniaudio.h:5658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5658) · [Адаптер LMX: audio.lm2:49811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49811) · [miniaudio.h:5649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5649) · [Адаптер LMX: audio.lm2:49811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49811)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_d5ff357022ae1027).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_converter_get_output_channel_map`](../../docs/core_catalog/bindings/audio.lm2#L41936)

  **Форма вызова [`ma_data_converter_get_output_channel_map`](../../docs/core_catalog/bindings/audio.lm2#L41936):**

  ```lm2
  audio\miniaudio\ma_data_converter_get_output_channel_map(input_pConverter input_pChannelMap input_channelMapCap)
  ```

  **Реализация в заголовке:** [miniaudio.h:57241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-57241) · [Адаптер LMX: audio.lm2:41918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41918)

  Источник: [miniaudio.h:5663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5663) · [Адаптер LMX: audio.lm2:41918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41918) · [miniaudio.h:57241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-57241) · [Адаптер LMX: audio.lm2:41918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41918)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f6e9b2d375109494).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_converter_get_output_latency`](../../docs/core_catalog/bindings/audio.lm2#L49823)

  **Форма вызова [`ma_data_converter_get_output_latency`](../../docs/core_catalog/bindings/audio.lm2#L49823):**

  ```lm2
  audio\miniaudio\ma_data_converter_get_output_latency(input_pConverter)
  ```

  **Реализация в заголовке:** [miniaudio.h:57173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-57173) · [Адаптер LMX: audio.lm2:49811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49811)

  Источник: [miniaudio.h:5659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5659) · [Адаптер LMX: audio.lm2:49811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49811) · [miniaudio.h:5649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5649) · [Адаптер LMX: audio.lm2:49811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49811)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_624b784615bcccef).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_converter_get_required_input_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L41913)

  **Форма вызова [`ma_data_converter_get_required_input_frame_count`](../../docs/core_catalog/bindings/audio.lm2#L41913):**

  ```lm2
  audio\miniaudio\ma_data_converter_get_required_input_frame_count(input_pConverter input_outputFrameCount input_pInputFrameCount)
  ```

  **Реализация в заголовке:** [miniaudio.h:57186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-57186) · [Адаптер LMX: audio.lm2:41901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41901)

  Источник: [miniaudio.h:5660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5660) · [Адаптер LMX: audio.lm2:41901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41901) · [miniaudio.h:57186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-57186) · [Адаптер LMX: audio.lm2:41901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41901)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_dbdfafca42c1705a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_converter_init`](../../docs/core_catalog/bindings/audio.lm2#L41866)

  **Форма вызова [`ma_data_converter_init`](../../docs/core_catalog/bindings/audio.lm2#L41866):**

  ```lm2
  audio\miniaudio\ma_data_converter_init(input_pConfig input_pAllocationCallbacks input_pConverter)
  ```

  **Реализация в заголовке:** [miniaudio.h:56414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-56414) · [Адаптер LMX: audio.lm2:41853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41853)

  Источник: [miniaudio.h:5653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5653) · [Адаптер LMX: audio.lm2:41853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41853) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [Адаптер LMX: audio.lm2:41853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41853)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_b2614997da3a33f3).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_converter_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L41848)

  **Форма вызова [`ma_data_converter_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L41848):**

  ```lm2
  audio\miniaudio\ma_data_converter_init_preallocated(input_pConfig input_pHeap input_pConverter)
  ```

  **Реализация в заголовке:** [miniaudio.h:56281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-56281) · [Адаптер LMX: audio.lm2:41835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41835)

  Источник: [miniaudio.h:5652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5652) · [Адаптер LMX: audio.lm2:41835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41835) · [miniaudio.h:5612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5612) · [Адаптер LMX: audio.lm2:41835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41835)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_616003e9f91f8d0a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_converter_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44305)

  **Форма вызова [`ma_data_converter_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44305):**

  ```lm2
  audio\miniaudio\ma_data_converter_process_pcm_frames(input_pConverter input_pFramesIn input_pFrameCountIn input_pFramesOut input_pFrameCountOut)
  ```

  **Реализация в заголовке:** [miniaudio.h:57116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-57116) · [Адаптер LMX: audio.lm2:44288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44288)

  Источник: [miniaudio.h:5655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5655) · [Адаптер LMX: audio.lm2:44288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44288) · [miniaudio.h:5649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5649) · [Адаптер LMX: audio.lm2:44288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44288)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_cade5e71f4e6d5dd).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_converter_reset`](../../docs/core_catalog/bindings/audio.lm2#L51000)

  **Форма вызова [`ma_data_converter_reset`](../../docs/core_catalog/bindings/audio.lm2#L51000):**

  ```lm2
  audio\miniaudio\ma_data_converter_reset(input_pConverter)
  ```

  **Реализация в заголовке:** [miniaudio.h:57256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-57256) · [Адаптер LMX: audio.lm2:50994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50994)

  Источник: [miniaudio.h:5664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5664) · [Адаптер LMX: audio.lm2:50994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50994) · [miniaudio.h:5649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5649) · [Адаптер LMX: audio.lm2:50994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50994)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_073638e002e969f5).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_converter_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L44332)

  **Форма вызова [`ma_data_converter_set_rate`](../../docs/core_catalog/bindings/audio.lm2#L44332):**

  ```lm2
  audio\miniaudio\ma_data_converter_set_rate(input_pConverter input_sampleRateIn input_sampleRateOut)
  ```

  **Реализация в заголовке:** [miniaudio.h:57134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-57134) · [Адаптер LMX: audio.lm2:44323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44323)

  Источник: [miniaudio.h:5656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5656) · [Адаптер LMX: audio.lm2:44323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44323) · [miniaudio.h:5649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5649) · [Адаптер LMX: audio.lm2:44323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44323)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_71e067d40fedecd5).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_converter_set_rate_ratio`](../../docs/core_catalog/bindings/audio.lm2#L44318)

  **Форма вызова [`ma_data_converter_set_rate_ratio`](../../docs/core_catalog/bindings/audio.lm2#L44318):**

  ```lm2
  audio\miniaudio\ma_data_converter_set_rate_ratio(input_pConverter input_ratioInOut)
  ```

  **Реализация в заголовке:** [miniaudio.h:57147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-57147) · [Адаптер LMX: audio.lm2:44310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44310)

  Источник: [miniaudio.h:5657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5657) · [Адаптер LMX: audio.lm2:44310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44310) · [miniaudio.h:5649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5649) · [Адаптер LMX: audio.lm2:44310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44310)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5b8f4b59d5195812).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_data_converter_uninit`](../../docs/core_catalog/bindings/audio.lm2#L44345)

  **Форма вызова [`ma_data_converter_uninit`](../../docs/core_catalog/bindings/audio.lm2#L44345):**

  ```lm2
  audio\miniaudio\ma_data_converter_uninit(input_pConverter input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [miniaudio.h:56444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-56444) · [Адаптер LMX: audio.lm2:44337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44337)

  Источник: [miniaudio.h:5654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5654) · [Адаптер LMX: audio.lm2:44337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44337) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [Адаптер LMX: audio.lm2:44337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44337)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_4cc6fb9c99f70f7a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_deinterleave_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L40575)

  Деинтерлевирует чередующийся buffer.

  **Форма вызова [`ma_deinterleave_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L40575):**

  ```lm2
  audio\miniaudio\ma_deinterleave_pcm_frames(input_format input_channels input_frameCount input_pInterleavedPCMFrames input_ppDeinterleavedPCMFrames)
  ```

  **Реализация в заголовке:** [miniaudio.h:47241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-47241) · [Адаптер LMX: audio.lm2:40561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40561)

  Источник: [miniaudio.h:5695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5695) · [Адаптер LMX: audio.lm2:40561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40561) · [miniaudio.h:5698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5698) · [Адаптер LMX: audio.lm2:40561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40561)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_394b040aa097b11b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_get_bytes_per_frame`](../../docs/core_catalog/bindings/audio.lm2#L40100)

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

  Понадобятся устройства записи и воспроизведения. Во избежание акустической обратной связи используйте наушники. Лицензия примера — Unlicense OR MIT-0.

  **Форма вызова [`ma_get_bytes_per_frame`](../../docs/core_catalog/bindings/audio.lm2#L40100):**

  ```lm2
  audio\miniaudio\ma_get_bytes_per_frame(input_format input_channels)
  ```

  **Реализация в заголовке:** [miniaudio.h:6171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6171) · [Адаптер LMX: audio.lm2:40093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40093)

  Источник: [miniaudio.h:6171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6171) · [Адаптер LMX: audio.lm2:40093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40093) · [simple_duplex.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fminiaudio%2Fexamples%2Fsimple_duplex.c&lang=ru#line-31)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_9bc853bf24f69354).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_get_bytes_per_sample`](../../docs/core_catalog/bindings/audio.lm2#L39664)

  Получает размер выборки в byte для данного format.

  **Форма вызова [`ma_get_bytes_per_sample`](../../docs/core_catalog/bindings/audio.lm2#L39664):**

  ```lm2
  audio\miniaudio\ma_get_bytes_per_sample(input_format)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Этот API эффективен и реализован с использованием таблицы поиска.

  Безопасность резьбы: SAFE. Этот API является чистым.

  </details>

  **Реализация в заголовке:** [miniaudio.h:59307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59307) · [Адаптер LMX: audio.lm2:39658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-39658)

  Источник: [miniaudio.h:6162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6162) · [Адаптер LMX: audio.lm2:39658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-39658) · [miniaudio.h:6170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6170) · [Адаптер LMX: audio.lm2:39658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-39658)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_29630daf3106a875).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_get_format_name`](../../docs/core_catalog/bindings/audio.lm2#L39654)

  Получает понятное имя для format.

  **Форма вызова [`ma_get_format_name`](../../docs/core_catalog/bindings/audio.lm2#L39654):**

  ```lm2
  audio\miniaudio\ma_get_format_name(input_format)
  ```

  **Реализация в заголовке:** [miniaudio.h:59284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59284) · [Адаптер LMX: audio.lm2:39648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-39648)

  Источник: [miniaudio.h:6152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6152) · [Адаптер LMX: audio.lm2:39648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-39648) · [miniaudio.h:6155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6155) · [Адаптер LMX: audio.lm2:39648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-39648)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_e95fcbaa4f92c409).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_interleave_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L40537)

  Перемежает группу buffer с обращенным чередованием.

  **Форма вызова [`ma_interleave_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L40537):**

  ```lm2
  audio\miniaudio\ma_interleave_pcm_frames(input_format input_channels input_frameCount input_ppDeinterleavedPCMFrames input_pInterleavedPCMFrames)
  ```

  **Реализация в заголовке:** [miniaudio.h:47291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-47291) · [Адаптер LMX: audio.lm2:40523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40523)

  Источник: [miniaudio.h:5700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5700) · [Адаптер LMX: audio.lm2:40523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40523) · [miniaudio.h:5703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5703) · [Адаптер LMX: audio.lm2:40523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40523)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_eb4349b5ce3dd0eb).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_offset_pcm_frames_const_ptr`](../../docs/core_catalog/bindings/audio.lm2#L39920)

  **Форма вызова [`ma_offset_pcm_frames_const_ptr`](../../docs/core_catalog/bindings/audio.lm2#L39920):**

  ```lm2
  audio\miniaudio\ma_offset_pcm_frames_const_ptr(input_p input_offsetInFrames input_format input_channels)
  ```

  **Реализация в заголовке:** [miniaudio.h:44810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-44810) · [Адаптер LMX: audio.lm2:39909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-39909)

  Источник: [miniaudio.h:9791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9791) · [Адаптер LMX: audio.lm2:39909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-39909) · [miniaudio.h:44810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-44810) · [Адаптер LMX: audio.lm2:39909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-39909)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_1d40ef3cec8eb76a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_offset_pcm_frames_const_ptr_f32`](../../docs/core_catalog/bindings/audio.lm2#L39864)

  **Форма вызова [`ma_offset_pcm_frames_const_ptr_f32`](../../docs/core_catalog/bindings/audio.lm2#L39864):**

  ```lm2
  audio\miniaudio\ma_offset_pcm_frames_const_ptr_f32(input_p input_offsetInFrames input_channels)
  ```

  **Реализация в заголовке:** [miniaudio.h:9793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9793) · [Адаптер LMX: audio.lm2:39855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-39855)

  Источник: [miniaudio.h:9793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9793) · [Адаптер LMX: audio.lm2:39855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-39855)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_b8ac8404dc2ec5fa).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_offset_pcm_frames_ptr`](../../docs/core_catalog/bindings/audio.lm2#L41241)

  Смещает pointer на указанное количество frame PCM.

  **Форма вызова [`ma_offset_pcm_frames_ptr`](../../docs/core_catalog/bindings/audio.lm2#L41241):**

  ```lm2
  audio\miniaudio\ma_offset_pcm_frames_ptr(input_p input_offsetInFrames input_format input_channels)
  ```

  **Реализация в заголовке:** [miniaudio.h:44805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-44805) · [Адаптер LMX: audio.lm2:41229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41229)

  Источник: [miniaudio.h:9787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9787) · [Адаптер LMX: audio.lm2:41229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41229) · [miniaudio.h:9790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9790) · [Адаптер LMX: audio.lm2:41229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41229)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_9638d8363d26d36a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_offset_pcm_frames_ptr_f32`](../../docs/core_catalog/bindings/audio.lm2#L43825)

  **Форма вызова [`ma_offset_pcm_frames_ptr_f32`](../../docs/core_catalog/bindings/audio.lm2#L43825):**

  ```lm2
  audio\miniaudio\ma_offset_pcm_frames_ptr_f32(input_p input_offsetInFrames input_channels)
  ```

  **Реализация в заголовке:** [miniaudio.h:9792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9792) · [Адаптер LMX: audio.lm2:43816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43816)

  Источник: [miniaudio.h:9792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9792) · [Адаптер LMX: audio.lm2:43816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43816)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_9f6fb63d7d848b17).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_convert`](../../docs/core_catalog/bindings/audio.lm2#L41151)

  **Форма вызова [`ma_pcm_convert`](../../docs/core_catalog/bindings/audio.lm2#L41151):**

  ```lm2
  audio\miniaudio\ma_pcm_convert(input_pOut input_formatOut input_pIn input_formatIn input_sampleCount input_ditherMode)
  ```

  **Реализация в заголовке:** [miniaudio.h:47163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-47163) · [Адаптер LMX: audio.lm2:41136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41136)

  Источник: [miniaudio.h:5692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5692) · [Адаптер LMX: audio.lm2:41136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41136) · [miniaudio.h:47163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-47163) · [Адаптер LMX: audio.lm2:41136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41136)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_cd2c6afe83b7a5f0).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_f32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L40858)

  **Форма вызова [`ma_pcm_f32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L40858):**

  ```lm2
  audio\miniaudio\ma_pcm_f32_to_s16(input_pOut input_pIn input_count input_ditherMode)
  ```

  **Реализация в заголовке:** [miniaudio.h:46942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-46942) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847)

  Источник: [miniaudio.h:5689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5689) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847) · [miniaudio.h:46942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-46942) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8e999a32ced34a2f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_f32_to_s24`](../../docs/core_catalog/bindings/audio.lm2#L40867)

  **Форма вызова [`ma_pcm_f32_to_s24`](../../docs/core_catalog/bindings/audio.lm2#L40867):**

  ```lm2
  audio\miniaudio\ma_pcm_f32_to_s24(input_pOut input_pIn input_count input_ditherMode)
  ```

  **Реализация в заголовке:** [miniaudio.h:47011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-47011) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847)

  Источник: [miniaudio.h:5690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5690) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847) · [miniaudio.h:47011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-47011) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_25c4a812a1db2cf5).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_f32_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L40876)

  **Форма вызова [`ma_pcm_f32_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L40876):**

  ```lm2
  audio\miniaudio\ma_pcm_f32_to_s32(input_pOut input_pIn input_count input_ditherMode)
  ```

  **Реализация в заголовке:** [miniaudio.h:47076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-47076) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847)

  Источник: [miniaudio.h:5691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5691) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847) · [miniaudio.h:47076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-47076) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_933872d5a7abe0a9).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_f32_to_u8`](../../docs/core_catalog/bindings/audio.lm2#L40885)

  **Форма вызова [`ma_pcm_f32_to_u8`](../../docs/core_catalog/bindings/audio.lm2#L40885):**

  ```lm2
  audio\miniaudio\ma_pcm_f32_to_u8(input_pOut input_pIn input_count input_ditherMode)
  ```

  **Реализация в заголовке:** [miniaudio.h:46620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-46620) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847)

  Источник: [miniaudio.h:5688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5688) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847) · [miniaudio.h:46620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-46620) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_6a886a39ffe12fc1).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_s16_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L40894)

  **Форма вызова [`ma_pcm_s16_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L40894):**

  ```lm2
  audio\miniaudio\ma_pcm_s16_to_f32(input_pOut input_pIn input_count input_ditherMode)
  ```

  **Реализация в заголовке:** [miniaudio.h:45844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45844) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847)

  Источник: [miniaudio.h:5679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5679) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847) · [miniaudio.h:45844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45844) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a3d66da510f6a014).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_s16_to_s24`](../../docs/core_catalog/bindings/audio.lm2#L40903)

  **Форма вызова [`ma_pcm_s16_to_s24`](../../docs/core_catalog/bindings/audio.lm2#L40903):**

  ```lm2
  audio\miniaudio\ma_pcm_s16_to_s24(input_pOut input_pIn input_count input_ditherMode)
  ```

  **Реализация в заголовке:** [miniaudio.h:45728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45728) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847)

  Источник: [miniaudio.h:5677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5677) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847) · [miniaudio.h:45728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45728) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_d35864aa3545c915).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_s16_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L40912)

  **Форма вызова [`ma_pcm_s16_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L40912):**

  ```lm2
  audio\miniaudio\ma_pcm_s16_to_s32(input_pOut input_pIn input_count input_ditherMode)
  ```

  **Реализация в заголовке:** [miniaudio.h:45780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45780) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847)

  Источник: [miniaudio.h:5678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5678) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847) · [miniaudio.h:45780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45780) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8549e05bd79c906a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_s16_to_u8`](../../docs/core_catalog/bindings/audio.lm2#L40921)

  **Форма вызова [`ma_pcm_s16_to_u8`](../../docs/core_catalog/bindings/audio.lm2#L40921):**

  ```lm2
  audio\miniaudio\ma_pcm_s16_to_u8(input_pOut input_pIn input_count input_ditherMode)
  ```

  **Реализация в заголовке:** [miniaudio.h:45667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45667) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847)

  Источник: [miniaudio.h:5676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5676) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847) · [miniaudio.h:45667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45667) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_e500b7b12b867423).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_s24_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L40930)

  **Форма вызова [`ma_pcm_s24_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L40930):**

  ```lm2
  audio\miniaudio\ma_pcm_s24_to_f32(input_pOut input_pIn input_count input_ditherMode)
  ```

  **Реализация в заголовке:** [miniaudio.h:46166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-46166) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847)

  Источник: [miniaudio.h:5683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5683) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847) · [miniaudio.h:46166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-46166) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8565d975f8d3b7b6).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_s24_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L40939)

  **Форма вызова [`ma_pcm_s24_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L40939):**

  ```lm2
  audio\miniaudio\ma_pcm_s24_to_s16(input_pOut input_pIn input_count input_ditherMode)
  ```

  **Реализация в заголовке:** [miniaudio.h:46042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-46042) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847)

  Источник: [miniaudio.h:5681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5681) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847) · [miniaudio.h:46042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-46042) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_0a20b2e857ed6301).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_s24_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L40948)

  **Форма вызова [`ma_pcm_s24_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L40948):**

  ```lm2
  audio\miniaudio\ma_pcm_s24_to_s32(input_pOut input_pIn input_count input_ditherMode)
  ```

  **Реализация в заголовке:** [miniaudio.h:46102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-46102) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847)

  Источник: [miniaudio.h:5682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5682) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847) · [miniaudio.h:46102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-46102) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5fc4dd45a62a4b8b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_s24_to_u8`](../../docs/core_catalog/bindings/audio.lm2#L40957)

  **Форма вызова [`ma_pcm_s24_to_u8`](../../docs/core_catalog/bindings/audio.lm2#L40957):**

  ```lm2
  audio\miniaudio\ma_pcm_s24_to_u8(input_pOut input_pIn input_count input_ditherMode)
  ```

  **Реализация в заголовке:** [miniaudio.h:45972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45972) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847)

  Источник: [miniaudio.h:5680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5680) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847) · [miniaudio.h:45972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45972) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_fb7dd4ef2ca19af7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_s32_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L40966)

  **Форма вызова [`ma_pcm_s32_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L40966):**

  ```lm2
  audio\miniaudio\ma_pcm_s32_to_f32(input_pOut input_pIn input_count input_ditherMode)
  ```

  **Реализация в заголовке:** [miniaudio.h:46497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-46497) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847)

  Источник: [miniaudio.h:5687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5687) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847) · [miniaudio.h:46497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-46497) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_00b4bd3b6f0f022d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_s32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L40975)

  **Форма вызова [`ma_pcm_s32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L40975):**

  ```lm2
  audio\miniaudio\ma_pcm_s32_to_s16(input_pOut input_pIn input_count input_ditherMode)
  ```

  **Реализация в заголовке:** [miniaudio.h:46372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-46372) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847)

  Источник: [miniaudio.h:5685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5685) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847) · [miniaudio.h:46372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-46372) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_161eace448134bb4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_s32_to_s24`](../../docs/core_catalog/bindings/audio.lm2#L40984)

  **Форма вызова [`ma_pcm_s32_to_s24`](../../docs/core_catalog/bindings/audio.lm2#L40984):**

  ```lm2
  audio\miniaudio\ma_pcm_s32_to_s24(input_pOut input_pIn input_count input_ditherMode)
  ```

  **Реализация в заголовке:** [miniaudio.h:46427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-46427) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847)

  Источник: [miniaudio.h:5686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5686) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847) · [miniaudio.h:46427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-46427) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_af2b7a23252abd33).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_s32_to_u8`](../../docs/core_catalog/bindings/audio.lm2#L40993)

  **Форма вызова [`ma_pcm_s32_to_u8`](../../docs/core_catalog/bindings/audio.lm2#L40993):**

  ```lm2
  audio\miniaudio\ma_pcm_s32_to_u8(input_pOut input_pIn input_count input_ditherMode)
  ```

  **Реализация в заголовке:** [miniaudio.h:46302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-46302) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847)

  Источник: [miniaudio.h:5684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5684) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847) · [miniaudio.h:46302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-46302) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_fa6b1ce3de3681c4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_u8_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L41002)

  **Форма вызова [`ma_pcm_u8_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L41002):**

  ```lm2
  audio\miniaudio\ma_pcm_u8_to_f32(input_pOut input_pIn input_count input_ditherMode)
  ```

  **Реализация в заголовке:** [miniaudio.h:45515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45515) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847)

  Источник: [miniaudio.h:5675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5675) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847) · [miniaudio.h:45515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45515) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_6d720cff7fab4914).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_u8_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L41013)

  *********************************************************************************************************************************************************

  **Форма вызова [`ma_pcm_u8_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L41013):**

  ```lm2
  audio\miniaudio\ma_pcm_u8_to_s16(input_pOut input_pIn input_count input_ditherMode)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Преобразование format

  ****************************************************************************************************************************************************

  </details>

  **Реализация в заголовке:** [miniaudio.h:45347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45347) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847)

  Источник: [miniaudio.h:5667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5667) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847) · [miniaudio.h:5672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5672) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5f42fafeb9fdcd56).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_u8_to_s24`](../../docs/core_catalog/bindings/audio.lm2#L41022)

  **Форма вызова [`ma_pcm_u8_to_s24`](../../docs/core_catalog/bindings/audio.lm2#L41022):**

  ```lm2
  audio\miniaudio\ma_pcm_u8_to_s24(input_pOut input_pIn input_count input_ditherMode)
  ```

  **Реализация в заголовке:** [miniaudio.h:45404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45404) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847)

  Источник: [miniaudio.h:5673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5673) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847) · [miniaudio.h:45404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45404) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_d0b21a1aa66f3516).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_u8_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L41031)

  **Форма вызова [`ma_pcm_u8_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L41031):**

  ```lm2
  audio\miniaudio\ma_pcm_u8_to_s32(input_pOut input_pIn input_count input_ditherMode)
  ```

  **Реализация в заголовке:** [miniaudio.h:45459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45459) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847)

  Источник: [miniaudio.h:5674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5674) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847) · [miniaudio.h:45459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-45459) · [Адаптер LMX: audio.lm2:40847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40847)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_9d4254086306c2b7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_silence_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L41225)

  Копирует тихие frame в заданный buffer.

  **Форма вызова [`ma_silence_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L41225):**

  ```lm2
  audio\miniaudio\ma_silence_pcm_frames(input_p input_frameCount input_format input_channels)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечания
  ------- Для всех format, кроме `ma_format_u8`, output buffer будет заполнен 0. Для `ma_format_u8` он будет заполнен 128. Причина этого в том, что для целей микширования имеет смысл инициализировать его центральной точкой.

  </details>

  **Реализация в заголовке:** [miniaudio.h:44792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-44792) · [Адаптер LMX: audio.lm2:41213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41213)

  Источник: [miniaudio.h:9776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9776) · [Адаптер LMX: audio.lm2:41213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41213) · [miniaudio.h:9784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9784) · [Адаптер LMX: audio.lm2:41213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41213)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_04dd5e75af3c3e93).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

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

- [`audio\ma_channel_converter_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40596)

  **Форма вызова [`ma_channel_converter_config_init`](../../docs/core_catalog/bindings/audio.lm2#L40596):**

  ```lm2
  audio\miniaudio\ma_channel_converter_config_init(input_format input_channelsIn input_pChannelMapIn input_channelsOut input_pChannelMapOut input_mixingMode)
  ```

  **Реализация в заголовке:** [miniaudio.h:54590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-54590) · [Адаптер LMX: audio.lm2:40580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40580)

  Источник: [miniaudio.h:5559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5559) · [Адаптер LMX: audio.lm2:40580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40580) · [miniaudio.h:54590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-54590) · [Адаптер LMX: audio.lm2:40580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40580)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_fc2812b670d6f0f6).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_channel_converter_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L41735)

  **Форма вызова [`ma_channel_converter_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L41735):**

  ```lm2
  audio\miniaudio\ma_channel_converter_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  <a id="worked-capi_326141c75acdce34"></a>
  **Пример на LMX · `ma_channel_converter_get_heap_size`**

  При сведении двух каналов в один нужно место для коэффициентов смешивания. Подготовим настройки преобразователя и отведём ему 256 байтов.

  ```lm2
  MixStereo:
      const: stereoToMono :@audio\miniaudio\ma_channel_converter_config
      return: int
      run:
          bytes :size_t 0
          status :audio\miniaudio\ma_result audio\miniaudio\ma_channel_converter_get_heap_size(stereoToMono, @bytes)
          if: status != 0
              return: 0
          return: bytes <= 256
  ```

  Метод разрешит преобразование, если расчёт прошёл успешно и запрошенная память укладывается в этот объём.

  **Реализация в заголовке:** [miniaudio.h:55445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-55445) · [Адаптер LMX: audio.lm2:41725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41725)

  Источник: [miniaudio.h:5582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5582) · [Адаптер LMX: audio.lm2:41725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41725) · [miniaudio.h:5557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5557) · [Адаптер LMX: audio.lm2:41725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41725)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_326141c75acdce34).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_channel_converter_get_input_channel_map`](../../docs/core_catalog/bindings/audio.lm2#L41750)

  **Форма вызова [`ma_channel_converter_get_input_channel_map`](../../docs/core_catalog/bindings/audio.lm2#L41750):**

  ```lm2
  audio\miniaudio\ma_channel_converter_get_input_channel_map(input_pConverter input_pChannelMap input_channelMapCap)
  ```

  **Реализация в заголовке:** [miniaudio.h:56076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-56076) · [Адаптер LMX: audio.lm2:41740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41740)

  Источник: [miniaudio.h:5587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5587) · [Адаптер LMX: audio.lm2:41740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41740) · [miniaudio.h:56076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-56076) · [Адаптер LMX: audio.lm2:41740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41740)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_34673c88dec3f746).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_channel_converter_get_output_channel_map`](../../docs/core_catalog/bindings/audio.lm2#L41758)

  **Форма вызова [`ma_channel_converter_get_output_channel_map`](../../docs/core_catalog/bindings/audio.lm2#L41758):**

  ```lm2
  audio\miniaudio\ma_channel_converter_get_output_channel_map(input_pConverter input_pChannelMap input_channelMapCap)
  ```

  **Реализация в заголовке:** [miniaudio.h:56087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-56087) · [Адаптер LMX: audio.lm2:41740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41740)

  Источник: [miniaudio.h:5588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5588) · [Адаптер LMX: audio.lm2:41740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41740) · [miniaudio.h:56087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-56087) · [Адаптер LMX: audio.lm2:41740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41740)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5f5e00030f802ab2).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_channel_converter_init`](../../docs/core_catalog/bindings/audio.lm2#L41720)

  **Форма вызова [`ma_channel_converter_init`](../../docs/core_catalog/bindings/audio.lm2#L41720):**

  ```lm2
  audio\miniaudio\ma_channel_converter_init(input_pConfig input_pAllocationCallbacks input_pConverter)
  ```

  **Реализация в заголовке:** [miniaudio.h:55687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-55687) · [Адаптер LMX: audio.lm2:41707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41707)

  Источник: [miniaudio.h:5584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5584) · [Адаптер LMX: audio.lm2:41707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41707) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [Адаптер LMX: audio.lm2:41707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41707)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_56abce5bb2587d6e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_channel_converter_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L41702)

  **Форма вызова [`ma_channel_converter_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L41702):**

  ```lm2
  audio\miniaudio\ma_channel_converter_init_preallocated(input_pConfig input_pHeap input_pConverter)
  ```

  **Реализация в заголовке:** [miniaudio.h:55466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-55466) · [Адаптер LMX: audio.lm2:41689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41689)

  Источник: [miniaudio.h:5583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5583) · [Адаптер LMX: audio.lm2:41689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41689) · [miniaudio.h:5557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5557) · [Адаптер LMX: audio.lm2:41689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41689)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_2887493a5bf4d5dc).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_channel_converter_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44151)

  **Форма вызова [`ma_channel_converter_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L44151):**

  ```lm2
  audio\miniaudio\ma_channel_converter_process_pcm_frames(input_pConverter input_pFramesOut input_pFramesIn input_frameCount)
  ```

  **Реализация в заголовке:** [miniaudio.h:56047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-56047) · [Адаптер LMX: audio.lm2:44137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44137)

  Источник: [miniaudio.h:5586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5586) · [Адаптер LMX: audio.lm2:44137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44137) · [miniaudio.h:56047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-56047) · [Адаптер LMX: audio.lm2:44137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44137)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f0190f294b278d58).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_channel_converter_uninit`](../../docs/core_catalog/bindings/audio.lm2#L44164)

  **Форма вызова [`ma_channel_converter_uninit`](../../docs/core_catalog/bindings/audio.lm2#L44164):**

  ```lm2
  audio\miniaudio\ma_channel_converter_uninit(input_pConverter input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [miniaudio.h:55717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-55717) · [Адаптер LMX: audio.lm2:44156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44156)

  Источник: [miniaudio.h:5585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5585) · [Адаптер LMX: audio.lm2:44156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44156) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [Адаптер LMX: audio.lm2:44156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44156)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_15552b2816fc2802).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_channel_map_copy`](../../docs/core_catalog/bindings/audio.lm2#L44190)

  Копирует карту каналов.

  **Форма вызова [`ma_channel_map_copy`](../../docs/core_catalog/bindings/audio.lm2#L44190):**

  ```lm2
  audio\miniaudio\ma_channel_map_copy(input_pOut input_pIn input_channels)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  buffer карты входных и выходных каналов должны иметь емкость не менее `channels`.

  </details>

  **Реализация в заголовке:** [miniaudio.h:58029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58029) · [Адаптер LMX: audio.lm2:44181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44181)

  Источник: [miniaudio.h:5737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5737) · [Адаптер LMX: audio.lm2:44181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44181) · [miniaudio.h:5742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5742) · [Адаптер LMX: audio.lm2:44181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44181)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_efa6d241bb2f6453).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_channel_map_copy_or_default`](../../docs/core_catalog/bindings/audio.lm2#L44206)

  Копирует карту каналов, если она указана, в противном случае копирует карту каналов по умолчанию.

  **Форма вызова [`ma_channel_map_copy_or_default`](../../docs/core_catalog/bindings/audio.lm2#L44206):**

  ```lm2
  audio\miniaudio\ma_channel_map_copy_or_default(input_pOut input_channelMapCapOut input_pIn input_channels)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  output buffer должен иметь емкость не менее `channels`. Если не NULL, карта входных каналов также должна иметь емкость не менее `channels`.

  </details>

  **Реализация в заголовке:** [miniaudio.h:58036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58036) · [Адаптер LMX: audio.lm2:44195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44195)

  Источник: [miniaudio.h:5744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5744) · [Адаптер LMX: audio.lm2:44195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44195) · [miniaudio.h:5749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5749) · [Адаптер LMX: audio.lm2:44195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44195)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_1bf02d754ff00fc6).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_channel_map_get_channel`](../../docs/core_catalog/bindings/audio.lm2#L41795)

  Получает позицию указанного канала в данной карте каналов.

  **Форма вызова [`ma_channel_map_get_channel`](../../docs/core_catalog/bindings/audio.lm2#L41795):**

  ```lm2
  audio\miniaudio\ma_channel_map_get_channel(input_pChannelMap input_channelCount input_channelIndex)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter pChannelMap может иметь значение null, и в этом случае будет использоваться карта каналов miniaudio по умолчанию.

  </details>

  **Реализация в заголовке:** [miniaudio.h:57279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-57279) · [Адаптер LMX: audio.lm2:41785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41785)

  Источник: [miniaudio.h:5716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5716) · [Адаптер LMX: audio.lm2:41785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41785) · [miniaudio.h:5721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5721) · [Адаптер LMX: audio.lm2:41785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41785)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_edd011c5e0a69b0a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_channel_map_init_blank`](../../docs/core_catalog/bindings/audio.lm2#L44176)

  Инициализирует пустую карту каналов.

  **Форма вызова [`ma_channel_map_init_blank`](../../docs/core_catalog/bindings/audio.lm2#L44176):**

  ```lm2
  audio\miniaudio\ma_channel_map_init_blank(input_pChannelMap input_channels)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если где-либо указана пустая карта каналов, это означает, что следует использовать собственную карту каналов.

  </details>

  **Реализация в заголовке:** [miniaudio.h:57292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-57292) · [Адаптер LMX: audio.lm2:44169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44169)

  Источник: [miniaudio.h:5723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5723) · [Адаптер LMX: audio.lm2:44169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44169) · [miniaudio.h:5728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5728) · [Адаптер LMX: audio.lm2:44169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44169)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_c5564ab36c4e0f70).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_channel_map_init_standard`](../../docs/core_catalog/bindings/audio.lm2#L40640)

  Помощник для получения стандартной карты каналов.

  **Форма вызова [`ma_channel_map_init_standard`](../../docs/core_catalog/bindings/audio.lm2#L40640):**

  ```lm2
  audio\miniaudio\ma_channel_map_init_standard(input_standardChannelMap input_pChannelMap input_channelMapCap input_channels)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  buffer карты выходного канала должен иметь емкость не менее `channelMapCap`.

  </details>

  **Реализация в заголовке:** [miniaudio.h:58010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58010) · [Адаптер LMX: audio.lm2:40628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40628)

  Источник: [miniaudio.h:5730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5730) · [Адаптер LMX: audio.lm2:40628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40628) · [miniaudio.h:5735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5735) · [Адаптер LMX: audio.lm2:40628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40628)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_dca82a74f9b4fc9c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_channel_map_is_blank`](../../docs/core_catalog/bindings/audio.lm2#L41772)

  Помощник для определения того, пуста ли карта каналов (все каналы установлены на MA_CHANNEL_NONE).

  **Форма вызова [`ma_channel_map_is_blank`](../../docs/core_catalog/bindings/audio.lm2#L41772):**

  ```lm2
  audio\miniaudio\ma_channel_map_is_blank(input_pChannelMap input_channels)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  buffer карты каналов должен иметь емкость не менее `channels`.

  </details>

  **Реализация в заголовке:** [miniaudio.h:58086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58086) · [Адаптер LMX: audio.lm2:41763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41763)

  Источник: [miniaudio.h:5775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5775) · [Адаптер LMX: audio.lm2:41763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41763) · [miniaudio.h:5780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5780) · [Адаптер LMX: audio.lm2:41763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41763)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_305929552a68ebdb).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_channel_map_is_equal`](../../docs/core_catalog/bindings/audio.lm2#L41830)

  Помощник для сравнения двух карт каналов на равенство.

  **Форма вызова [`ma_channel_map_is_equal`](../../docs/core_catalog/bindings/audio.lm2#L41830):**

  ```lm2
  audio\miniaudio\ma_channel_map_is_equal(input_pChannelMapA input_pChannelMapB input_channels)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это предполагает, что количество каналов у них одинаковое.

  Оба buffer карты каналов должны иметь емкость не менее `channels`.

  </details>

  **Реализация в заголовке:** [miniaudio.h:58069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58069) · [Адаптер LMX: audio.lm2:41819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41819)

  Источник: [miniaudio.h:5766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5766) · [Адаптер LMX: audio.lm2:41819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41819) · [miniaudio.h:5773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5773) · [Адаптер LMX: audio.lm2:41819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41819)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a5ffd0e9ea594999).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_channel_map_is_valid`](../../docs/core_catalog/bindings/audio.lm2#L41780)

  Определяет, действительна ли карта каналов.

  **Форма вызова [`ma_channel_map_is_valid`](../../docs/core_catalog/bindings/audio.lm2#L41780):**

  ```lm2
  audio\miniaudio\ma_channel_map_is_valid(input_pChannelMap input_channels)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Пустая карта каналов действительна (все каналы установлены на MA_CHANNEL_NONE). Способ обработки пустой карты каналов зависит от context, но обычно рассматривается как сквозная передача.

  Неверные карты каналов:
  - Карта каналов без каналов
  - Карта каналов с более чем одним каналом и моноканалом

  buffer карты каналов должен иметь емкость не менее `channels`.

  </details>

  **Реализация в заголовке:** [miniaudio.h:58049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58049) · [Адаптер LMX: audio.lm2:41763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41763)

  Источник: [miniaudio.h:5752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5752) · [Адаптер LMX: audio.lm2:41763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41763) · [miniaudio.h:5764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5764) · [Адаптер LMX: audio.lm2:41763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41763)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_ce852d3ca5f802ad).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_channel_map_to_string`](../../docs/core_catalog/bindings/audio.lm2#L41814)

  Генерирует string, представляющую данную карту каналов.

  **Форма вызова [`ma_channel_map_to_string`](../../docs/core_catalog/bindings/audio.lm2#L41814):**

  ```lm2
  audio\miniaudio\ma_channel_map_to_string(input_pChannelMap input_channels input_pBufferOut input_bufferCap)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это предназначено для печати и отладки, а не для сериализации/десериализации.

  Возвращает длину string, не включая нулевой знак завершения.

  </details>

  **Реализация в заголовке:** [miniaudio.h:58131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58131) · [Адаптер LMX: audio.lm2:41800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41800)

  Источник: [miniaudio.h:5797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5797) · [Адаптер LMX: audio.lm2:41800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41800) · [miniaudio.h:5804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5804) · [Адаптер LMX: audio.lm2:41800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-41800)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_114c27d6adf6aa75).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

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

- [`audio\ma_pcm_rb_acquire_read`](../../docs/core_catalog/bindings/audio.lm2#L46963)

  **Форма вызова [`ma_pcm_rb_acquire_read`](../../docs/core_catalog/bindings/audio.lm2#L46963):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_acquire_read(input_pRB input_pSizeInFrames input_ppBufferOut)
  ```

  **Реализация в заголовке:** [miniaudio.h:58914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58914) · [Адаптер LMX: audio.lm2:46952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46952)

  Источник: [miniaudio.h:6074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6074) · [Адаптер LMX: audio.lm2:46952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46952) · [miniaudio.h:6068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6068) · [Адаптер LMX: audio.lm2:46952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46952)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_098f61642b54c374).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_rb_acquire_write`](../../docs/core_catalog/bindings/audio.lm2#L46972)

  **Форма вызова [`ma_pcm_rb_acquire_write`](../../docs/core_catalog/bindings/audio.lm2#L46972):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_acquire_write(input_pRB input_pSizeInFrames input_ppBufferOut)
  ```

  **Реализация в заголовке:** [miniaudio.h:58943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58943) · [Адаптер LMX: audio.lm2:46952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46952)

  Источник: [miniaudio.h:6076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6076) · [Адаптер LMX: audio.lm2:46952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46952) · [miniaudio.h:6068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6068) · [Адаптер LMX: audio.lm2:46952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46952)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_7f1d4d8552f35585).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_rb_available_read`](../../docs/core_catalog/bindings/audio.lm2#L51497)

  **Форма вызова [`ma_pcm_rb_available_read`](../../docs/core_catalog/bindings/audio.lm2#L51497):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_available_read(input_pRB)
  ```

  **Реализация в заголовке:** [miniaudio.h:58999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58999) · [Адаптер LMX: audio.lm2:51491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51491)

  Источник: [miniaudio.h:6081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6081) · [Адаптер LMX: audio.lm2:51491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51491) · [miniaudio.h:6068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6068) · [Адаптер LMX: audio.lm2:51491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51491)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_ea16f71192d78354).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_rb_available_write`](../../docs/core_catalog/bindings/audio.lm2#L51503)

  **Форма вызова [`ma_pcm_rb_available_write`](../../docs/core_catalog/bindings/audio.lm2#L51503):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_available_write(input_pRB)
  ```

  **Реализация в заголовке:** [miniaudio.h:59008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59008) · [Адаптер LMX: audio.lm2:51491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51491)

  Источник: [miniaudio.h:6082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6082) · [Адаптер LMX: audio.lm2:51491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51491) · [miniaudio.h:6068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6068) · [Адаптер LMX: audio.lm2:51491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51491)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_63b50e0dd42fc101).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_rb_commit_read`](../../docs/core_catalog/bindings/audio.lm2#L46913)

  **Форма вызова [`ma_pcm_rb_commit_read`](../../docs/core_catalog/bindings/audio.lm2#L46913):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_commit_read(input_pRB input_sizeInFrames)
  ```

  **Реализация в заголовке:** [miniaudio.h:58934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58934) · [Адаптер LMX: audio.lm2:46905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46905)

  Источник: [miniaudio.h:6075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6075) · [Адаптер LMX: audio.lm2:46905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46905) · [miniaudio.h:6068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6068) · [Адаптер LMX: audio.lm2:46905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46905)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_86ac906066ee0dd4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_rb_commit_write`](../../docs/core_catalog/bindings/audio.lm2#L46920)

  **Форма вызова [`ma_pcm_rb_commit_write`](../../docs/core_catalog/bindings/audio.lm2#L46920):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_commit_write(input_pRB input_sizeInFrames)
  ```

  **Реализация в заголовке:** [miniaudio.h:58963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58963) · [Адаптер LMX: audio.lm2:46905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46905)

  Источник: [miniaudio.h:6077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6077) · [Адаптер LMX: audio.lm2:46905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46905) · [miniaudio.h:6068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6068) · [Адаптер LMX: audio.lm2:46905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46905)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8ad1a4940b240302).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_rb_get_channels`](../../docs/core_catalog/bindings/audio.lm2#L50229)

  **Форма вызова [`ma_pcm_rb_get_channels`](../../docs/core_catalog/bindings/audio.lm2#L50229):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_get_channels(input_pRB)
  ```

  **Реализация в заголовке:** [miniaudio.h:59062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59062) · [Адаптер LMX: audio.lm2:50223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50223)

  Источник: [miniaudio.h:6088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6088) · [Адаптер LMX: audio.lm2:50223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50223) · [miniaudio.h:6068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6068) · [Адаптер LMX: audio.lm2:50223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50223)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_6ad21ced9f9935d6).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_rb_get_format`](../../docs/core_catalog/bindings/audio.lm2#L50219)

  **Форма вызова [`ma_pcm_rb_get_format`](../../docs/core_catalog/bindings/audio.lm2#L50219):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_get_format(input_pRB)
  ```

  **Реализация в заголовке:** [miniaudio.h:59053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59053) · [Адаптер LMX: audio.lm2:50213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50213)

  Источник: [miniaudio.h:6087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6087) · [Адаптер LMX: audio.lm2:50213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50213) · [miniaudio.h:6068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6068) · [Адаптер LMX: audio.lm2:50213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50213)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_49a9a5de852f8553).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_rb_get_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L50235)

  **Форма вызова [`ma_pcm_rb_get_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L50235):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_get_sample_rate(input_pRB)
  ```

  <a id="worked-capi_a45ba938780a4e12"></a>
  **Пример на LMX · `ma_pcm_rb_get_sample_rate`**

  Перед чтением из кольцевого буфера проверим, совпадает ли его частота с частотой устройства 48 000 Гц.

  ```lm2
  SameRate:
      const: ring :@audio\miniaudio\ma_pcm_rb
      return: int
      run:
          rate :audio\miniaudio\ma_uint32 audio\miniaudio\ma_pcm_rb_get_sample_rate(ring)
          return: rate = 48000
  ```

  Для буфера на 44 100 Гц получим ложь. В этом случае понадобится пересчёт частоты.

  **Реализация в заголовке:** [miniaudio.h:59071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59071) · [Адаптер LMX: audio.lm2:50223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50223)

  Источник: [miniaudio.h:6089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6089) · [Адаптер LMX: audio.lm2:50223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50223) · [miniaudio.h:6068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6068) · [Адаптер LMX: audio.lm2:50223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50223)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a45ba938780a4e12).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_rb_get_subbuffer_offset`](../../docs/core_catalog/bindings/audio.lm2#L46932)

  **Форма вызова [`ma_pcm_rb_get_subbuffer_offset`](../../docs/core_catalog/bindings/audio.lm2#L46932):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_get_subbuffer_offset(input_pRB input_subbufferIndex)
  ```

  **Реализация в заголовке:** [miniaudio.h:59035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59035) · [Адаптер LMX: audio.lm2:46924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46924)

  Источник: [miniaudio.h:6085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6085) · [Адаптер LMX: audio.lm2:46924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46924) · [miniaudio.h:6068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6068) · [Адаптер LMX: audio.lm2:46924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46924)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_478970b80cb586fe).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_rb_get_subbuffer_ptr`](../../docs/core_catalog/bindings/audio.lm2#L46947)

  **Форма вызова [`ma_pcm_rb_get_subbuffer_ptr`](../../docs/core_catalog/bindings/audio.lm2#L46947):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_get_subbuffer_ptr(input_pRB input_subbufferIndex input_pBuffer)
  ```

  **Реализация в заголовке:** [miniaudio.h:59044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59044) · [Адаптер LMX: audio.lm2:46937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46937)

  Источник: [miniaudio.h:6086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6086) · [Адаптер LMX: audio.lm2:46937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46937) · [miniaudio.h:59044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59044) · [Адаптер LMX: audio.lm2:46937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46937)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_18e07f8b696dcae7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_rb_get_subbuffer_size`](../../docs/core_catalog/bindings/audio.lm2#L51509)

  **Форма вызова [`ma_pcm_rb_get_subbuffer_size`](../../docs/core_catalog/bindings/audio.lm2#L51509):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_get_subbuffer_size(input_pRB)
  ```

  **Реализация в заголовке:** [miniaudio.h:59017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59017) · [Адаптер LMX: audio.lm2:51491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51491)

  Источник: [miniaudio.h:6083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6083) · [Адаптер LMX: audio.lm2:51491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51491) · [miniaudio.h:6068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6068) · [Адаптер LMX: audio.lm2:51491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51491)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_9927186683cdf563).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_rb_get_subbuffer_stride`](../../docs/core_catalog/bindings/audio.lm2#L51515)

  **Форма вызова [`ma_pcm_rb_get_subbuffer_stride`](../../docs/core_catalog/bindings/audio.lm2#L51515):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_get_subbuffer_stride(input_pRB)
  ```

  **Реализация в заголовке:** [miniaudio.h:59026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59026) · [Адаптер LMX: audio.lm2:51491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51491)

  Источник: [miniaudio.h:6084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6084) · [Адаптер LMX: audio.lm2:51491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51491) · [miniaudio.h:6068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6068) · [Адаптер LMX: audio.lm2:51491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51491)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_3e09ce6812136d1f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_rb_init`](../../docs/core_catalog/bindings/audio.lm2#L40518)

  **Форма вызова [`ma_pcm_rb_init`](../../docs/core_catalog/bindings/audio.lm2#L40518):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_init(input_format input_channels input_bufferSizeInFrames input_pOptionalPreallocatedBuffer input_pAllocationCallbacks input_pRB)
  ```

  **Реализация в заголовке:** [miniaudio.h:58890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58890) · [Адаптер LMX: audio.lm2:40501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40501)

  Источник: [miniaudio.h:6071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6071) · [Адаптер LMX: audio.lm2:40501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40501) · [miniaudio.h:58890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58890) · [Адаптер LMX: audio.lm2:40501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40501)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_33a4e9ea92cc5e32).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_rb_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L40457)

  **Форма вызова [`ma_pcm_rb_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L40457):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_init_ex(input_format input_channels input_subbufferSizeInFrames input_subbufferCount input_subbufferStrideInFrames input_pOptionalPreallocatedBuffer input_pAllocationCallbacks input_pRB)
  ```

  **Реализация в заголовке:** [miniaudio.h:58850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58850) · [Адаптер LMX: audio.lm2:40438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40438)

  Источник: [miniaudio.h:6070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6070) · [Адаптер LMX: audio.lm2:40438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40438) · [miniaudio.h:58850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58850) · [Адаптер LMX: audio.lm2:40438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40438)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_26fe79bb2b8cdbe1).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_rb_pointer_distance`](../../docs/core_catalog/bindings/audio.lm2#L51487)

  return value находится в frame.

  **Форма вызова [`ma_pcm_rb_pointer_distance`](../../docs/core_catalog/bindings/audio.lm2#L51487):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_pointer_distance(input_pRB)
  ```

  **Реализация в заголовке:** [miniaudio.h:58990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58990) · [Адаптер LMX: audio.lm2:51480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51480)

  Источник: [miniaudio.h:6080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6080) · [Адаптер LMX: audio.lm2:51480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51480) · [miniaudio.h:6068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6068) · [Адаптер LMX: audio.lm2:51480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51480)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8209251af42d9d8c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_rb_reset`](../../docs/core_catalog/bindings/audio.lm2#L51524)

  **Форма вызова [`ma_pcm_rb_reset`](../../docs/core_catalog/bindings/audio.lm2#L51524):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_reset(input_pRB)
  ```

  **Реализация в заголовке:** [miniaudio.h:58905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58905) · [Адаптер LMX: audio.lm2:51519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51519)

  Источник: [miniaudio.h:6073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6073) · [Адаптер LMX: audio.lm2:51519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51519) · [miniaudio.h:6068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6068) · [Адаптер LMX: audio.lm2:51519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51519)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_76b0aedfae49951c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_rb_seek_read`](../../docs/core_catalog/bindings/audio.lm2#L46883)

  **Форма вызова [`ma_pcm_rb_seek_read`](../../docs/core_catalog/bindings/audio.lm2#L46883):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_seek_read(input_pRB input_offsetInFrames)
  ```

  **Реализация в заголовке:** [miniaudio.h:58972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58972) · [Адаптер LMX: audio.lm2:46875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46875)

  Источник: [miniaudio.h:6078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6078) · [Адаптер LMX: audio.lm2:46875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46875) · [miniaudio.h:58972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58972) · [Адаптер LMX: audio.lm2:46875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46875)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_0076d2076e6175bb).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_rb_seek_write`](../../docs/core_catalog/bindings/audio.lm2#L46890)

  **Форма вызова [`ma_pcm_rb_seek_write`](../../docs/core_catalog/bindings/audio.lm2#L46890):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_seek_write(input_pRB input_offsetInFrames)
  ```

  **Реализация в заголовке:** [miniaudio.h:58981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58981) · [Адаптер LMX: audio.lm2:46875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46875)

  Источник: [miniaudio.h:6079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6079) · [Адаптер LMX: audio.lm2:46875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46875) · [miniaudio.h:58981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58981) · [Адаптер LMX: audio.lm2:46875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46875)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_2da58dce52a4c178).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_rb_set_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L46901)

  **Форма вызова [`ma_pcm_rb_set_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L46901):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_set_sample_rate(input_pRB input_sampleRate)
  ```

  **Реализация в заголовке:** [miniaudio.h:59080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-59080) · [Адаптер LMX: audio.lm2:46894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46894)

  Источник: [miniaudio.h:6090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6090) · [Адаптер LMX: audio.lm2:46894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46894) · [miniaudio.h:6068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6068) · [Адаптер LMX: audio.lm2:46894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46894)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_cdf6d4eccb74b81d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_pcm_rb_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51530)

  **Форма вызова [`ma_pcm_rb_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51530):**

  ```lm2
  audio\miniaudio\ma_pcm_rb_uninit(input_pRB)
  ```

  **Реализация в заголовке:** [miniaudio.h:58895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58895) · [Адаптер LMX: audio.lm2:51519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51519)

  Источник: [miniaudio.h:6072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6072) · [Адаптер LMX: audio.lm2:51519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51519) · [miniaudio.h:6068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-6068) · [Адаптер LMX: audio.lm2:51519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51519)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_7f8b11772d67c583).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
