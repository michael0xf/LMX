# Файлы, контейнеры и позиционирование

Файлы, контейнеры и позиционирование — библиотеки dr_wav и miniaudio.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio`.

Файловый интерфейс управляет контейнером и положением чтения. Для звуковых данных длина и позиция часто выражаются в PCM-кадрах; байтовые операции работают с самим контейнером. Открытый файл закрывается после завершения чтения или записи.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| dr_wav | [Справка](../../docs/core_catalog/bindings/media_dr_wav.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L2938) | Чтение и запись WAV и преобразование упакованных отсчётов независимо от порядка байтов платформы. |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L40270) | Создание аудиоустройств и обработка PCM с явным владением. |

<a id="purpose-files"></a>
## Файлы, контейнеры и позиционирование


<a id="family-audio-wav"></a>
### Данные WAV

| Аргументы | Назначение и использование |
| --- | --- |
| `pWav` | Состояние WAV-файла с текущей позицией чтения. |
| `pIn`, `pOut`, `sampleCount` | Буферы преобразования формата и число отдельных отсчётов, включая все каналы. |
| `data`, `dataSize`, `filename` | Байты WAV в памяти и их размер либо имя файла. |
| `onRead`, `onSeek`, `onTell`, `pUserData`, `onChunk`, `pChunkUserData` | Callback чтения/позиционирования и обработки chunk с соответствующими пользовательскими данными. |
| `flags`, `pAllocationCallbacks` | Режим открытия и функции управления выделяемой памятью. |

- [`audio\drwav_alaw_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4449)

  function низкого уровня для преобразования выборок по закону A в выборки с плавающей запятой IEEE 32-bit.

  **Форма вызова [`drwav_alaw_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4449):**

  ```lm2
  audio\dr_wav\drwav_alaw_to_f32(input_pOut input_pIn input_sampleCount)
  ```

  **Реализация в заголовке:** [dr_wav.h:7689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7689) · [Адаптер LMX: audio.lm2:4440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4440)

  Источник: [dr_wav.h:1193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1193) · [Адаптер LMX: audio.lm2:4440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4440) · [dr_wav.h:1194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1194) · [Адаптер LMX: audio.lm2:4440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4440)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_50ba181697b2e286).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1194 (dr_wav: drwav_alaw_to_f32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1194) · [Адаптер LMX: audio.lm2:4440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4440)

- [`audio\drwav_alaw_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L4060)

  function низкого уровня для преобразования выборок A-law в подписанные 16-битные выборки PCM.

  **Форма вызова [`drwav_alaw_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L4060):**

  ```lm2
  audio\dr_wav\drwav_alaw_to_s16(input_pOut input_pIn input_sampleCount)
  ```

  **Реализация в заголовке:** [dr_wav.h:7258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7258) · [Адаптер LMX: audio.lm2:4051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4051)

  Источник: [dr_wav.h:1158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1158) · [Адаптер LMX: audio.lm2:4051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4051) · [dr_wav.h:1159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1159) · [Адаптер LMX: audio.lm2:4051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4051)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_ab16f5d45c205097).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1159 (dr_wav: drwav_alaw_to_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1159) · [Адаптер LMX: audio.lm2:4051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4051)

- [`audio\drwav_alaw_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4141)

  function низкого уровня для преобразования выборок A-law в подписанные 32-битные выборки PCM.

  **Форма вызова [`drwav_alaw_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4141):**

  ```lm2
  audio\dr_wav\drwav_alaw_to_s32(input_pOut input_pIn input_sampleCount)
  ```

  **Реализация в заголовке:** [dr_wav.h:8137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8137) · [Адаптер LMX: audio.lm2:4132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4132)

  Источник: [dr_wav.h:1228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1228) · [Адаптер LMX: audio.lm2:4132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4132) · [dr_wav.h:1229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1229) · [Адаптер LMX: audio.lm2:4132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4132)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_f88f3b8907790d75).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1229 (dr_wav: drwav_alaw_to_s32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1229) · [Адаптер LMX: audio.lm2:4132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4132)

- [`audio\drwav_bytes_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4559)

  **Форма вызова [`drwav_bytes_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4559):**

  ```lm2
  audio\dr_wav\drwav_bytes_to_f32(input_data)
  ```

  **Реализация в заголовке:** [dr_wav.h:8594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8594) · [Адаптер LMX: audio.lm2:4554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4554)

  Источник: [dr_wav.h:1337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1337) · [Адаптер LMX: audio.lm2:4554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4554) · [dr_wav.h:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1330) · [Адаптер LMX: audio.lm2:4554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4554)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_a879fc2356f232b2).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1337 (dr_wav: drwav_bytes_to_f32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1337) · [Адаптер LMX: audio.lm2:4554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4554)

- [`audio\drwav_bytes_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L4504)

  **Форма вызова [`drwav_bytes_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L4504):**

  ```lm2
  audio\dr_wav\drwav_bytes_to_s16(input_data)
  ```

  **Реализация в заголовке:** [dr_wav.h:8584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8584) · [Адаптер LMX: audio.lm2:4499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4499)

  Источник: [dr_wav.h:1332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1332) · [Адаптер LMX: audio.lm2:4499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4499) · [dr_wav.h:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1330) · [Адаптер LMX: audio.lm2:4499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4499)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_019ad58396e9b129).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1332 (dr_wav: drwav_bytes_to_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1332) · [Адаптер LMX: audio.lm2:4499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4499)

- [`audio\drwav_bytes_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4513)

  **Форма вызова [`drwav_bytes_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4513):**

  ```lm2
  audio\dr_wav\drwav_bytes_to_s32(input_data)
  ```

  **Реализация в заголовке:** [dr_wav.h:8605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8605) · [Адаптер LMX: audio.lm2:4508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4508)

  Источник: [dr_wav.h:1334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1334) · [Адаптер LMX: audio.lm2:4508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4508) · [dr_wav.h:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1330) · [Адаптер LMX: audio.lm2:4508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4508)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_d3ac8e0380cf3b81).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1334 (dr_wav: drwav_bytes_to_s32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1334) · [Адаптер LMX: audio.lm2:4508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4508)

- [`audio\drwav_bytes_to_s64`](../../docs/core_catalog/bindings/audio.lm2#L4522)

  **Форма вызова [`drwav_bytes_to_s64`](../../docs/core_catalog/bindings/audio.lm2#L4522):**

  ```lm2
  audio\dr_wav\drwav_bytes_to_s64(input_data)
  ```

  **Реализация в заголовке:** [dr_wav.h:8617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8617) · [Адаптер LMX: audio.lm2:4517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4517)

  Источник: [dr_wav.h:1336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1336) · [Адаптер LMX: audio.lm2:4517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4517) · [dr_wav.h:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1330) · [Адаптер LMX: audio.lm2:4517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4517)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_282be5d5b487e620).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1336 (dr_wav: drwav_bytes_to_s64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1336) · [Адаптер LMX: audio.lm2:4517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4517)

- [`audio\drwav_bytes_to_u16`](../../docs/core_catalog/bindings/audio.lm2#L4532)

  Преобразует byte из stream WAV в размерный type с собственным порядком byte.

  **Форма вызова [`drwav_bytes_to_u16`](../../docs/core_catalog/bindings/audio.lm2#L4532):**

  ```lm2
  audio\dr_wav\drwav_bytes_to_u16(input_data)
  ```

  <a id="worked-capi_2a94760335a88863"></a>
  **Пример на LMX · `drwav_bytes_to_u16`**

  Соберём входные данные для `drwav_bytes_to_u16` в одном описании метода.

  ```lm2
  ReadDrwavBytesToU16:
      const: @audio\dr_wav\drwav_uint8: data
      return: audio\dr_wav\drwav_uint16
      run:
          return: audio\dr_wav\drwav_bytes_to_u16(data)
  ```

  При вызове `run` получим значение типа `drwav_uint16`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [dr_wav.h:8579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8579) · [Адаптер LMX: audio.lm2:4526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4526)

  Источник: [dr_wav.h:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1330) · [Адаптер LMX: audio.lm2:4526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4526) · [dr_wav.h:1331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1331) · [Адаптер LMX: audio.lm2:4526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4526)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_2a94760335a88863).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1331 (dr_wav: drwav_bytes_to_u16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1331) · [Адаптер LMX: audio.lm2:4526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4526)

- [`audio\drwav_bytes_to_u32`](../../docs/core_catalog/bindings/audio.lm2#L4541)

  **Форма вызова [`drwav_bytes_to_u32`](../../docs/core_catalog/bindings/audio.lm2#L4541):**

  ```lm2
  audio\dr_wav\drwav_bytes_to_u32(input_data)
  ```

  **Реализация в заголовке:** [dr_wav.h:8589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8589) · [Адаптер LMX: audio.lm2:4536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4536)

  Источник: [dr_wav.h:1333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1333) · [Адаптер LMX: audio.lm2:4536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4536) · [dr_wav.h:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1330) · [Адаптер LMX: audio.lm2:4536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4536)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_b21078314434359a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1333 (dr_wav: drwav_bytes_to_u32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1333) · [Адаптер LMX: audio.lm2:4536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4536)

- [`audio\drwav_bytes_to_u64`](../../docs/core_catalog/bindings/audio.lm2#L4550)

  **Форма вызова [`drwav_bytes_to_u64`](../../docs/core_catalog/bindings/audio.lm2#L4550):**

  ```lm2
  audio\dr_wav\drwav_bytes_to_u64(input_data)
  ```

  **Реализация в заголовке:** [dr_wav.h:8610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8610) · [Адаптер LMX: audio.lm2:4545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4545)

  Источник: [dr_wav.h:1335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1335) · [Адаптер LMX: audio.lm2:4545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4545) · [dr_wav.h:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1330) · [Адаптер LMX: audio.lm2:4545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4545)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_a30e011ce2be5874).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1335 (dr_wav: drwav_bytes_to_u64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1335) · [Адаптер LMX: audio.lm2:4545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4545)

- [`audio\drwav_f32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L4032)

  function низкого уровня для преобразования выборок с плавающей запятой IEEE 32-bit в выборки 16-bit PCM со знаком.

  **Форма вызова [`drwav_f32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L4032):**

  ```lm2
  audio\dr_wav\drwav_f32_to_s16(input_pOut input_pIn input_sampleCount)
  ```

  **Реализация в заголовке:** [dr_wav.h:7224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7224) · [Адаптер LMX: audio.lm2:4023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4023)

  Источник: [dr_wav.h:1152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1152) · [Адаптер LMX: audio.lm2:4023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4023) · [dr_wav.h:1153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1153) · [Адаптер LMX: audio.lm2:4023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4023)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_5cb3d4533bf79bda).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1153 (dr_wav: drwav_f32_to_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1153) · [Адаптер LMX: audio.lm2:4023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4023)

- [`audio\drwav_f32_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4113)

  function низкого уровня для преобразования выборок с плавающей запятой IEEE 32-bit в выборки 32-bit PCM со знаком.

  **Форма вызова [`drwav_f32_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4113):**

  ```lm2
  audio\dr_wav\drwav_f32_to_s32(input_pOut input_pIn input_sampleCount)
  ```

  **Реализация в заголовке:** [dr_wav.h:8103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8103) · [Адаптер LMX: audio.lm2:4104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4104)

  Источник: [dr_wav.h:1222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1222) · [Адаптер LMX: audio.lm2:4104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4104) · [dr_wav.h:1223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1223) · [Адаптер LMX: audio.lm2:4104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4104)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_57774f7e9170ec67).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1223 (dr_wav: drwav_f32_to_s32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1223) · [Адаптер LMX: audio.lm2:4104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4104)

- [`audio\drwav_f64_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4407)

  function низкого уровня для преобразования выборок с плавающей запятой IEEE 64-bit в выборки с плавающей запятой IEEE 32-bit.

  **Форма вызова [`drwav_f64_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4407):**

  ```lm2
  audio\dr_wav\drwav_f64_to_f32(input_pOut input_pIn input_sampleCount)
  ```

  **Реализация в заголовке:** [dr_wav.h:7676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7676) · [Адаптер LMX: audio.lm2:4398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4398)

  Источник: [dr_wav.h:1190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1190) · [Адаптер LMX: audio.lm2:4398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4398) · [dr_wav.h:1191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1191) · [Адаптер LMX: audio.lm2:4398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4398)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_489b6061adc0fe7f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1191 (dr_wav: drwav_f64_to_f32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1191) · [Адаптер LMX: audio.lm2:4398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4398)

- [`audio\drwav_f64_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L4018)

  function низкого уровня для преобразования выборок с плавающей запятой IEEE 64-bit в выборки 16-bit PCM со знаком.

  **Форма вызова [`drwav_f64_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L4018):**

  ```lm2
  audio\dr_wav\drwav_f64_to_s16(input_pOut input_pIn input_sampleCount)
  ```

  **Реализация в заголовке:** [dr_wav.h:7241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7241) · [Адаптер LMX: audio.lm2:4009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4009)

  Источник: [dr_wav.h:1155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1155) · [Адаптер LMX: audio.lm2:4009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4009) · [dr_wav.h:1156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1156) · [Адаптер LMX: audio.lm2:4009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4009)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_68c40252bc7395a7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1156 (dr_wav: drwav_f64_to_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1156) · [Адаптер LMX: audio.lm2:4009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4009)

- [`audio\drwav_f64_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4099)

  function низкого уровня для преобразования выборок с плавающей запятой IEEE 64-bit в выборки 32-bit PCM со знаком.

  **Форма вызова [`drwav_f64_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4099):**

  ```lm2
  audio\dr_wav\drwav_f64_to_s32(input_pOut input_pIn input_sampleCount)
  ```

  **Реализация в заголовке:** [dr_wav.h:8120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8120) · [Адаптер LMX: audio.lm2:4090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4090)

  Источник: [dr_wav.h:1225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1225) · [Адаптер LMX: audio.lm2:4090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4090) · [dr_wav.h:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1226) · [Адаптер LMX: audio.lm2:4090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4090)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_d1769036ef2fabe2).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1226 (dr_wav: drwav_f64_to_s32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1226) · [Адаптер LMX: audio.lm2:4090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4090)

- [`audio\drwav_fmt_get_format`](../../docs/core_catalog/bindings/audio.lm2#L4494)

  **Форма вызова [`drwav_fmt_get_format`](../../docs/core_catalog/bindings/audio.lm2#L4494):**

  ```lm2
  audio\dr_wav\drwav_fmt_get_format(input_pFMT)
  ```

  **Реализация в заголовке:** [dr_wav.h:3157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-3157) · [Адаптер LMX: audio.lm2:4488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4488)

  Источник: [dr_wav.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-381) · [Адаптер LMX: audio.lm2:4488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4488) · [dr_wav.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-381) · [Адаптер LMX: audio.lm2:4488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4488)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_889c7ea4839bccac).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:381 (dr_wav: drwav_fmt_get_format)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-381) · [Адаптер LMX: audio.lm2:4488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4488)

- [`audio\drwav_fourcc_equal`](../../docs/core_catalog/bindings/audio.lm2#L3439)

  Сравнивает четырехсимвольный код с целью проверки type фрагмента RIFF.

  **Форма вызова [`drwav_fourcc_equal`](../../docs/core_catalog/bindings/audio.lm2#L3439):**

  ```lm2
  audio\dr_wav\drwav_fourcc_equal(input_a input_b)
  ```

  **Реализация в заголовке:** [dr_wav.h:8635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8635) · [Адаптер LMX: audio.lm2:3431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3431)

  Источник: [dr_wav.h:1342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1342) · [Адаптер LMX: audio.lm2:3431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3431) · [dr_wav.h:1343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1343) · [Адаптер LMX: audio.lm2:3431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3431)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_001fdb51ec9c13d9).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1343 (dr_wav: drwav_fourcc_equal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1343) · [Адаптер LMX: audio.lm2:3431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3431)

- [`audio\drwav_free`](../../docs/core_catalog/bindings/audio.lm2#L3405)

  Освобождает данные, которые были выделены внутри dr_wav.

  **Форма вызова [`drwav_free`](../../docs/core_catalog/bindings/audio.lm2#L3405):**

  ```lm2
  audio\dr_wav\drwav_free(input_p input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_wav.h:8570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8570) · [Адаптер LMX: audio.lm2:3397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3397)

  Источник: [dr_wav.h:1327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1327) · [Адаптер LMX: audio.lm2:3397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3397) · [dr_wav.h:1328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1328) · [Адаптер LMX: audio.lm2:3397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3397)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_4a4b1f85831acf7e).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1328 (dr_wav: drwav_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1328) · [Адаптер LMX: audio.lm2:3397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3397)

- [`audio\drwav_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L4281)

  Получает текущую позицию чтения в frame PCM.

  **Форма вызова [`drwav_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L4281):**

  ```lm2
  audio\dr_wav\drwav_get_cursor_in_pcm_frames(input_pWav input_pCursor)
  ```

  **Реализация в заголовке:** [dr_wav.h:6252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-6252) · [Адаптер LMX: audio.lm2:4272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4272)

  Источник: [dr_wav.h:1097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1097) · [Адаптер LMX: audio.lm2:4272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4272) · [dr_wav.h:1100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1100) · [Адаптер LMX: audio.lm2:4272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4272)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_68d4c98938a7aa04).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1100 (dr_wav: drwav_get_cursor_in_pcm_frames)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1100) · [Адаптер LMX: audio.lm2:4272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4272)

- [`audio\drwav_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L4293)

  Получает длину файла.

  **Форма вызова [`drwav_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L4293):**

  ```lm2
  audio\dr_wav\drwav_get_length_in_pcm_frames(input_pWav input_pLength)
  ```

  **Реализация в заголовке:** [dr_wav.h:6269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-6269) · [Адаптер LMX: audio.lm2:4285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4285)

  Источник: [dr_wav.h:1102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1102) · [Адаптер LMX: audio.lm2:4285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4285) · [dr_wav.h:1105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1105) · [Адаптер LMX: audio.lm2:4285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4285)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_f215a85078f5a346).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1105 (dr_wav: drwav_get_length_in_pcm_frames)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1105) · [Адаптер LMX: audio.lm2:4285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4285)

- [`audio\drwav_guid_equal`](../../docs/core_catalog/bindings/audio.lm2#L2949)

  Сравнивает GUID с целью проверки type чанка Wave64.

  **Форма вызова [`drwav_guid_equal`](../../docs/core_catalog/bindings/audio.lm2#L2949):**

  ```lm2
  audio\dr_wav\drwav_guid_equal(input_a input_b)
  ```

  **Реализация в заголовке:** [dr_wav.h:8623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8623) · [Адаптер LMX: audio.lm2:2941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2941)

  Источник: [dr_wav.h:1339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1339) · [Адаптер LMX: audio.lm2:2941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2941) · [dr_wav.h:1340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1340) · [Адаптер LMX: audio.lm2:2941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2941)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_38e735d69d31ee59).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1340 (dr_wav: drwav_guid_equal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1340) · [Адаптер LMX: audio.lm2:2941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2941)

- [`audio\drwav_init`](../../docs/core_catalog/bindings/audio.lm2#L3815)

  Инициализирует предварительно выделенный object drwav для чтения.

  **Форма вызова [`drwav_init`](../../docs/core_catalog/bindings/audio.lm2#L3815):**

  ```lm2
  audio\dr_wav\drwav_init(input_pWav input_onRead input_onSeek input_onTell input_pUserData input_pAllocationCallbacks)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  pWav                         [out]          A pointer на инициализируемый object drwav.
  onRead                       [in]           function, вызываемая, когда данные необходимо прочитать с клиента.
  onSeek                       [in]           function, вызываемая при необходимости перемещения позиции чтения клиентских данных.
  onChunk [in, необязательно] function, вызываемая при перечислении фрагмента в момент инициализации.
  pUserData, pReadSeekUserData [in, необязательно] pointer на данные, определенные приложением, которые будут переданы в onRead и onSeek.
  pChunkUserData               [in, необязательно] pointer на данные, определенные приложением, которые будут переданы в onChunk.
  flags [in, необязательный] Набор flag для управления загрузкой.

  Возвращает true в случае успеха; ложь в противном случае.

  Закройте loader с помощью drwav_uninit().

  Это function самого низкого уровня для инициализации файла WAV. Вы также можете использовать drwav_init_file() и drwav_init_memory(), чтобы открыть stream из файла или из блока memory соответственно.

  Возможные значения flag:
  DRWAV_SEQUENTIAL: Никогда не выполняйте поиск назад во время загрузки. Это отключает callback фрагмента и приведет к тому, что эта function вернется, как только фрагмент данных будет найден. Любые фрагменты после фрагмента данных будут игнорироваться.

  drwav_init() эквивалентен "drwav_init_ex(pWav, onRead, onSeek, NULL, pUserData, NULL, 0);".

  callback onChunk не вызывается для фрагментов WAVE или FMT. Содержимое чанка FMT можно прочитать из pWav->fmt после завершения function.

  См. также: drwav_init_file(), drwav_init_memory(), drwav_uninit()

  </details>

  **Реализация в заголовке:** [dr_wav.h:4019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-4019) · [Адаптер LMX: audio.lm2:3796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3796)

  Источник: [dr_wav.h:967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-967) · [Адаптер LMX: audio.lm2:3796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3796) · [dr_wav.h:996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-996) · [Адаптер LMX: audio.lm2:3796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3796)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_bf92eed806b5b001).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:996 (dr_wav: drwav_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-996) · [Адаптер LMX: audio.lm2:3796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3796)

- [`audio\drwav_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L3765)

  **Форма вызова [`drwav_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L3765):**

  ```lm2
  audio\dr_wav\drwav_init_ex(input_pWav input_onRead input_onSeek input_onTell input_onChunk input_pReadSeekTellUserData input_pChunkUserData input_flags input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_wav.h:4024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-4024) · [Адаптер LMX: audio.lm2:3739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3739)

  Источник: [dr_wav.h:997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-997) · [Адаптер LMX: audio.lm2:3739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3739) · [dr_wav.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-290) · [Адаптер LMX: audio.lm2:3739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3739)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_664a01799b441110).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:997 (dr_wav: drwav_init_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-997) · [Адаптер LMX: audio.lm2:3739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3739)

- [`audio\drwav_init_file`](../../docs/core_catalog/bindings/audio.lm2#L3496)

  Помощник для инициализации волнового файла для чтения с помощью stdio.

  **Форма вызова [`drwav_init_file`](../../docs/core_catalog/bindings/audio.lm2#L3496):**

  ```lm2
  audio\dr_wav\drwav_init_file(input_pWav input_filename input_pAllocationCallbacks)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Он удерживает внутренний object FILE до вызова drwav_uninit(). Имейте это в виду, если вы кэшируете object drwav, поскольку операционная система может ограничить количество file handle, которые приложение может открыть в любой момент времени.

  </details>

  **Реализация в заголовке:** [dr_wav.h:5459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5459) · [Адаптер LMX: audio.lm2:3485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3485)

  Источник: [dr_wav.h:1240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1240) · [Адаптер LMX: audio.lm2:3485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3485) · [dr_wav.h:1247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1247) · [Адаптер LMX: audio.lm2:3485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3485)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_1d78958808f43284).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1247 (dr_wav: drwav_init_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1247) · [Адаптер LMX: audio.lm2:3485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3485)

- [`audio\drwav_init_file_ex`](../../docs/core_catalog/bindings/audio.lm2#L3462)

  **Форма вызова [`drwav_init_file_ex`](../../docs/core_catalog/bindings/audio.lm2#L3462):**

  ```lm2
  audio\dr_wav\drwav_init_file_ex(input_pWav input_filename input_onChunk input_pChunkUserData input_flags input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_wav.h:5484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5484) · [Адаптер LMX: audio.lm2:3444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3444)

  Источник: [dr_wav.h:1248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1248) · [Адаптер LMX: audio.lm2:3444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3444) · [dr_wav.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-290) · [Адаптер LMX: audio.lm2:3444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3444)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_bdb4ba251bae1f39).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1248 (dr_wav: drwav_init_file_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1248) · [Адаптер LMX: audio.lm2:3444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3444)

- [`audio\drwav_init_file_ex_w`](../../docs/core_catalog/bindings/audio.lm2#L3642)

  **Форма вызова [`drwav_init_file_ex_w`](../../docs/core_catalog/bindings/audio.lm2#L3642):**

  ```lm2
  audio\dr_wav\drwav_init_file_ex_w(input_pWav input_filename input_onChunk input_pChunkUserData input_flags input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_wav.h:5501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5501) · [Адаптер LMX: audio.lm2:3624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3624)

  Источник: [dr_wav.h:1250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1250) · [Адаптер LMX: audio.lm2:3624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3624) · [dr_wav.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-290) · [Адаптер LMX: audio.lm2:3624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3624)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_0dbcb2b914e434eb).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1250 (dr_wav: drwav_init_file_ex_w)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1250) · [Адаптер LMX: audio.lm2:3624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3624)

- [`audio\drwav_init_file_w`](../../docs/core_catalog/bindings/audio.lm2#L3675)

  **Форма вызова [`drwav_init_file_w`](../../docs/core_catalog/bindings/audio.lm2#L3675):**

  ```lm2
  audio\dr_wav\drwav_init_file_w(input_pWav input_filename input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_wav.h:5496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5496) · [Адаптер LMX: audio.lm2:3665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3665)

  Источник: [dr_wav.h:1249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1249) · [Адаптер LMX: audio.lm2:3665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3665)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_ae6952e90e5b4c19).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1249 (dr_wav: drwav_init_file_w)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1249) · [Адаптер LMX: audio.lm2:3665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3665)

- [`audio\drwav_init_file_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L3480)

  **Форма вызова [`drwav_init_file_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L3480):**

  ```lm2
  audio\dr_wav\drwav_init_file_with_metadata(input_pWav input_filename input_flags input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_wav.h:5513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5513) · [Адаптер LMX: audio.lm2:3467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3467)

  Источник: [dr_wav.h:1251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1251) · [Адаптер LMX: audio.lm2:3467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3467) · [dr_wav.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-290) · [Адаптер LMX: audio.lm2:3467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3467)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_2f4312725931e61f).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1251 (dr_wav: drwav_init_file_with_metadata)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1251) · [Адаптер LMX: audio.lm2:3467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3467)

- [`audio\drwav_init_file_with_metadata_w`](../../docs/core_catalog/bindings/audio.lm2#L3660)

  **Форма вызова [`drwav_init_file_with_metadata_w`](../../docs/core_catalog/bindings/audio.lm2#L3660):**

  ```lm2
  audio\dr_wav\drwav_init_file_with_metadata_w(input_pWav input_filename input_flags input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_wav.h:5525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5525) · [Адаптер LMX: audio.lm2:3647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3647)

  Источник: [dr_wav.h:1252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1252) · [Адаптер LMX: audio.lm2:3647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3647) · [dr_wav.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-290) · [Адаптер LMX: audio.lm2:3647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3647)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_bc9efb2203fd2538).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1252 (dr_wav: drwav_init_file_with_metadata_w)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1252) · [Адаптер LMX: audio.lm2:3647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3647)

- [`audio\drwav_init_memory`](../../docs/core_catalog/bindings/audio.lm2#L3619)

  Помощник для инициализации loader из заранее выделенного buffer memory.

  **Форма вызова [`drwav_init_memory`](../../docs/core_catalog/bindings/audio.lm2#L3619):**

  ```lm2
  audio\dr_wav\drwav_init_memory(input_pWav input_data input_dataSize input_pAllocationCallbacks)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это не создает копию данных. Приложение должно гарантировать, что buffer остается действительным в течение всего времени существования object drwav.

  buffer должен содержать содержимое всего волнового файла, а не только данные выборки.

  </details>

  **Реализация в заголовке:** [dr_wav.h:5759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5759) · [Адаптер LMX: audio.lm2:3606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3606)

  Источник: [dr_wav.h:1270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1270) · [Адаптер LMX: audio.lm2:3606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3606) · [dr_wav.h:1278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1278) · [Адаптер LMX: audio.lm2:3606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3606)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_6ed06742887fccb8).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1278 (dr_wav: drwav_init_memory)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1278) · [Адаптер LMX: audio.lm2:3606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3606)

- [`audio\drwav_init_memory_ex`](../../docs/core_catalog/bindings/audio.lm2#L3581)

  **Форма вызова [`drwav_init_memory_ex`](../../docs/core_catalog/bindings/audio.lm2#L3581):**

  ```lm2
  audio\dr_wav\drwav_init_memory_ex(input_pWav input_data input_dataSize input_onChunk input_pChunkUserData input_flags input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_wav.h:5764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5764) · [Адаптер LMX: audio.lm2:3561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3561)

  Источник: [dr_wav.h:1279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1279) · [Адаптер LMX: audio.lm2:3561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3561) · [dr_wav.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-290) · [Адаптер LMX: audio.lm2:3561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3561)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_9bb5d557a237e455).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1279 (dr_wav: drwav_init_memory_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1279) · [Адаптер LMX: audio.lm2:3561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3561)

- [`audio\drwav_init_memory_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L3601)

  **Форма вызова [`drwav_init_memory_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L3601):**

  ```lm2
  audio\dr_wav\drwav_init_memory_with_metadata(input_pWav input_data input_dataSize input_flags input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_wav.h:5781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5781) · [Адаптер LMX: audio.lm2:3586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3586)

  Источник: [dr_wav.h:1280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1280) · [Адаптер LMX: audio.lm2:3586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3586) · [dr_wav.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-290) · [Адаптер LMX: audio.lm2:3586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3586)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_f3e6635e89d45395).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1280 (dr_wav: drwav_init_memory_with_metadata)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1280) · [Адаптер LMX: audio.lm2:3586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3586)

- [`audio\drwav_init_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L3791)

  **Форма вызова [`drwav_init_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L3791):**

  ```lm2
  audio\dr_wav\drwav_init_with_metadata(input_pWav input_onRead input_onSeek input_onTell input_pUserData input_flags input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_wav.h:4033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-4033) · [Адаптер LMX: audio.lm2:3770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3770)

  Источник: [dr_wav.h:998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-998) · [Адаптер LMX: audio.lm2:3770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3770) · [dr_wav.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-290) · [Адаптер LMX: audio.lm2:3770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3770)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_a4d5473131f1a8f2).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:998 (dr_wav: drwav_init_with_metadata)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-998) · [Адаптер LMX: audio.lm2:3770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3770)

- [`audio\drwav_mulaw_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4457)

  function низкого уровня для преобразования выборок U-law в выборки IEEE 32-bit с плавающей запятой.

  **Форма вызова [`drwav_mulaw_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4457):**

  ```lm2
  audio\dr_wav\drwav_mulaw_to_f32(input_pOut input_pIn input_sampleCount)
  ```

  **Реализация в заголовке:** [dr_wav.h:7702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7702) · [Адаптер LMX: audio.lm2:4440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4440)

  Источник: [dr_wav.h:1196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1196) · [Адаптер LMX: audio.lm2:4440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4440) · [dr_wav.h:1197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1197) · [Адаптер LMX: audio.lm2:4440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4440)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_d109876f7a7ed32f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1197 (dr_wav: drwav_mulaw_to_f32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1197) · [Адаптер LMX: audio.lm2:4440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4440)

- [`audio\drwav_mulaw_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L4068)

  function низкого уровня для преобразования выборок U-law в подписанные 16-битные выборки PCM.

  **Форма вызова [`drwav_mulaw_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L4068):**

  ```lm2
  audio\dr_wav\drwav_mulaw_to_s16(input_pOut input_pIn input_sampleCount)
  ```

  **Реализация в заголовке:** [dr_wav.h:7266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7266) · [Адаптер LMX: audio.lm2:4051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4051)

  Источник: [dr_wav.h:1161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1161) · [Адаптер LMX: audio.lm2:4051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4051) · [dr_wav.h:1162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1162) · [Адаптер LMX: audio.lm2:4051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4051)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_76893a747d24d299).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1162 (dr_wav: drwav_mulaw_to_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1162) · [Адаптер LMX: audio.lm2:4051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4051)

- [`audio\drwav_mulaw_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4149)

  function низкого уровня для преобразования выборок U-law в подписанные 32-битные выборки PCM.

  **Форма вызова [`drwav_mulaw_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4149):**

  ```lm2
  audio\dr_wav\drwav_mulaw_to_s32(input_pOut input_pIn input_sampleCount)
  ```

  **Реализация в заголовке:** [dr_wav.h:8150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8150) · [Адаптер LMX: audio.lm2:4132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4132)

  Источник: [dr_wav.h:1231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1231) · [Адаптер LMX: audio.lm2:4132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4132) · [dr_wav.h:1232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1232) · [Адаптер LMX: audio.lm2:4132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4132)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_aa01665184b3d8e7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1232 (dr_wav: drwav_mulaw_to_s32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1232) · [Адаптер LMX: audio.lm2:4132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4132)

- [`audio\drwav_s16_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4421)

  function низкого уровня для преобразования signed 16-битных выборок PCM в IEEE 32-bit выборки с плавающей запятой.

  **Форма вызова [`drwav_s16_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4421):**

  ```lm2
  audio\dr_wav\drwav_s16_to_f32(input_pOut input_pIn input_sampleCount)
  ```

  **Реализация в заголовке:** [dr_wav.h:7638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7638) · [Адаптер LMX: audio.lm2:4412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4412)

  Источник: [dr_wav.h:1181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1181) · [Адаптер LMX: audio.lm2:4412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4412) · [dr_wav.h:1182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1182) · [Адаптер LMX: audio.lm2:4412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4412)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_ce6ed1c6f5da1a71).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1182 (dr_wav: drwav_s16_to_f32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1182) · [Адаптер LMX: audio.lm2:4412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4412)

- [`audio\drwav_s16_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4127)

  function низкого уровня для преобразования signed 16-битных выборок PCM в подписанные 32-битовые выборки PCM.

  **Форма вызова [`drwav_s16_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4127):**

  ```lm2
  audio\dr_wav\drwav_s16_to_s32(input_pOut input_pIn input_sampleCount)
  ```

  **Реализация в заголовке:** [dr_wav.h:8077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8077) · [Адаптер LMX: audio.lm2:4118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4118)

  Источник: [dr_wav.h:1216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1216) · [Адаптер LMX: audio.lm2:4118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4118) · [dr_wav.h:1217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1217) · [Адаптер LMX: audio.lm2:4118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4118)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_ff26cbd7a1b69c77).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1217 (dr_wav: drwav_s16_to_s32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1217) · [Адаптер LMX: audio.lm2:4118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4118)

- [`audio\drwav_s24_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4466)

  function низкого уровня для преобразования упакованных образцов 24-bit PCM в собственном byte order в образцы IEEE 32-bit с плавающей запятой.

  **Форма вызова [`drwav_s24_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4466):**

  ```lm2
  audio\dr_wav\drwav_s24_to_f32(input_pOut input_pIn input_sampleCount)
  ```

  **Реализация в заголовке:** [dr_wav.h:7651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7651) · [Адаптер LMX: audio.lm2:4440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4440)

  Источник: [dr_wav.h:1184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1184) · [Адаптер LMX: audio.lm2:4440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4440) · [dr_wav.h:1185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1185) · [Адаптер LMX: audio.lm2:4440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4440)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_d58252c9ef3ae40e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1185 (dr_wav: drwav_s24_to_f32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1185) · [Адаптер LMX: audio.lm2:4440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4440)

- [`audio\drwav_s24_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L4077)

  function низкого уровня для преобразования упакованных образцов 24-bit PCM в собственном byte order в образцы 16-bit PCM со знаком.

  **Форма вызова [`drwav_s24_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L4077):**

  ```lm2
  audio\dr_wav\drwav_s24_to_s16(input_pOut input_pIn input_sampleCount)
  ```

  **Реализация в заголовке:** [dr_wav.h:7205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7205) · [Адаптер LMX: audio.lm2:4051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4051)

  Источник: [dr_wav.h:1146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1146) · [Адаптер LMX: audio.lm2:4051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4051) · [dr_wav.h:1147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1147) · [Адаптер LMX: audio.lm2:4051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4051)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_9ad4e033e44ef42a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1147 (dr_wav: drwav_s24_to_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1147) · [Адаптер LMX: audio.lm2:4051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4051)

- [`audio\drwav_s24_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4158)

  function низкого уровня для преобразования упакованных образцов 24-bit PCM в собственном byte order в образцы 32-bit PCM со знаком.

  **Форма вызова [`drwav_s24_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4158):**

  ```lm2
  audio\dr_wav\drwav_s24_to_s32(input_pOut input_pIn input_sampleCount)
  ```

  **Реализация в заголовке:** [dr_wav.h:8090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8090) · [Адаптер LMX: audio.lm2:4132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4132)

  Источник: [dr_wav.h:1219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1219) · [Адаптер LMX: audio.lm2:4132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4132) · [dr_wav.h:1220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1220) · [Адаптер LMX: audio.lm2:4132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4132)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_bd1512e94bf85461).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1220 (dr_wav: drwav_s24_to_s32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1220) · [Адаптер LMX: audio.lm2:4132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4132)

- [`audio\drwav_s32_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4435)

  function низкого уровня для преобразования signed 32-битных выборок PCM в IEEE 32-bit выборки с плавающей запятой.

  **Форма вызова [`drwav_s32_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4435):**

  ```lm2
  audio\dr_wav\drwav_s32_to_f32(input_pOut input_pIn input_sampleCount)
  ```

  **Реализация в заголовке:** [dr_wav.h:7664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7664) · [Адаптер LMX: audio.lm2:4426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4426)

  Источник: [dr_wav.h:1187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1187) · [Адаптер LMX: audio.lm2:4426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4426) · [dr_wav.h:1188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1188) · [Адаптер LMX: audio.lm2:4426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4426)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_5455c8aeab8280ee).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1188 (dr_wav: drwav_s32_to_f32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1188) · [Адаптер LMX: audio.lm2:4426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4426)

- [`audio\drwav_s32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L4046)

  function низкого уровня для преобразования signed 32-битных выборок PCM в подписанные 16-битовые выборки PCM.

  **Форма вызова [`drwav_s32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L4046):**

  ```lm2
  audio\dr_wav\drwav_s32_to_s16(input_pOut input_pIn input_sampleCount)
  ```

  **Реализация в заголовке:** [dr_wav.h:7213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7213) · [Адаптер LMX: audio.lm2:4037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4037)

  Источник: [dr_wav.h:1149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1149) · [Адаптер LMX: audio.lm2:4037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4037) · [dr_wav.h:1150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1150) · [Адаптер LMX: audio.lm2:4037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4037)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_10f3c5c600bbb7b1).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1150 (dr_wav: drwav_s32_to_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1150) · [Адаптер LMX: audio.lm2:4037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4037)

- [`audio\drwav_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L3829)

  Ищет заданный frame PCM.

  **Форма вызова [`drwav_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L3829):**

  ```lm2
  audio\dr_wav\drwav_seek_to_pcm_frame(input_pWav input_targetFrameIndex)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает true в случае успеха; ложь в противном случае.

  </details>

  **Реализация в заголовке:** [dr_wav.h:6144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-6144) · [Адаптер LMX: audio.lm2:3820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3820)

  Источник: [dr_wav.h:1090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1090) · [Адаптер LMX: audio.lm2:3820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3820) · [dr_wav.h:1095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1095) · [Адаптер LMX: audio.lm2:3820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3820)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_820ca0f0465b43c5).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1095 (dr_wav: drwav_seek_to_pcm_frame)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1095) · [Адаптер LMX: audio.lm2:3820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3820)

- [`audio\drwav_take_ownership_of_metadata`](../../docs/core_catalog/bindings/audio.lm2#L4581)

  Возьмите на себя ответственность за object метаданных, которые были выделены с помощью одного из вызовов function init_with_metadata(). function init_with_metdata выполняют выделение одной heap для этих метаданных.

  **Форма вызова [`drwav_take_ownership_of_metadata`](../../docs/core_catalog/bindings/audio.lm2#L4581):**

  ```lm2
  audio\dr_wav\drwav_take_ownership_of_metadata(input_pWav)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Полезно, если вы хотите, чтобы данные сохранялись после срока существования object drwav.

  Вы должны освободить данные, возвращаемые этой function, с помощью drwav_free().

  </details>

  **Реализация в заголовке:** [dr_wav.h:4042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-4042) · [Адаптер LMX: audio.lm2:4574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4574)

  Источник: [dr_wav.h:1040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1040) · [Адаптер LMX: audio.lm2:4574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4574) · [dr_wav.h:1047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1047) · [Адаптер LMX: audio.lm2:4574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4574)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_4871cdaee08a9380).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1047 (dr_wav: drwav_take_ownership_of_metadata)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1047) · [Адаптер LMX: audio.lm2:4574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4574)

- [`audio\drwav_u8_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4474)

  function низкого уровня для преобразования unsigned выборок 8-bit PCM в выборки с плавающей запятой IEEE 32-bit.

  **Форма вызова [`drwav_u8_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4474):**

  ```lm2
  audio\dr_wav\drwav_u8_to_f32(input_pOut input_pIn input_sampleCount)
  ```

  **Реализация в заголовке:** [dr_wav.h:7625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7625) · [Адаптер LMX: audio.lm2:4440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4440)

  Источник: [dr_wav.h:1178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1178) · [Адаптер LMX: audio.lm2:4440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4440) · [dr_wav.h:1179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1179) · [Адаптер LMX: audio.lm2:4440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4440)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_f698380d4dca2a05).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1179 (dr_wav: drwav_u8_to_f32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1179) · [Адаптер LMX: audio.lm2:4440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4440)

- [`audio\drwav_u8_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L4085)

  function низкого уровня для преобразования unsigned 8-битных выборок PCM в signed 16-битовые выборки PCM.

  **Форма вызова [`drwav_u8_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L4085):**

  ```lm2
  audio\dr_wav\drwav_u8_to_s16(input_pOut input_pIn input_sampleCount)
  ```

  **Реализация в заголовке:** [dr_wav.h:7184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7184) · [Адаптер LMX: audio.lm2:4051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4051)

  Источник: [dr_wav.h:1143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1143) · [Адаптер LMX: audio.lm2:4051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4051) · [dr_wav.h:1144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1144) · [Адаптер LMX: audio.lm2:4051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4051)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_409274b761970e24).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1144 (dr_wav: drwav_u8_to_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1144) · [Адаптер LMX: audio.lm2:4051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4051)

- [`audio\drwav_u8_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4166)

  function низкого уровня для преобразования unsigned 8-битных выборок PCM в signed 32-битовые выборки PCM.

  **Форма вызова [`drwav_u8_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4166):**

  ```lm2
  audio\dr_wav\drwav_u8_to_s32(input_pOut input_pIn input_sampleCount)
  ```

  **Реализация в заголовке:** [dr_wav.h:8064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8064) · [Адаптер LMX: audio.lm2:4132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4132)

  Источник: [dr_wav.h:1213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1213) · [Адаптер LMX: audio.lm2:4132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4132) · [dr_wav.h:1214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1214) · [Адаптер LMX: audio.lm2:4132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4132)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_678a7efe1fc214b3).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1214 (dr_wav: drwav_u8_to_s32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1214) · [Адаптер LMX: audio.lm2:4132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4132)

- [`audio\drwav_uninit`](../../docs/core_catalog/bindings/audio.lm2#L4570)

  Деинициализирует данный object drwav.

  **Форма вызова [`drwav_uninit`](../../docs/core_catalog/bindings/audio.lm2#L4570):**

  ```lm2
  audio\dr_wav\drwav_uninit(input_pWav)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Используйте это только для object, инициализированных с помощью function drwav_init*() (drwav_init(), drwav_init_ex(), drwav_init_write(), drwav_init_write_sequential()).

  </details>

  **Реализация в заголовке:** [dr_wav.h:5903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5903) · [Адаптер LMX: audio.lm2:4564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4564)

  Источник: [dr_wav.h:1049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1049) · [Адаптер LMX: audio.lm2:4564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4564) · [dr_wav.h:1054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1054) · [Адаптер LMX: audio.lm2:4564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4564)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_ca3865903a08d756).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1054 (dr_wav: drwav_uninit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1054) · [Адаптер LMX: audio.lm2:4564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4564)

- [`audio\drwav_version`](../../docs/core_catalog/bindings/audio.lm2#L4595)

  flag для передачи в drwav_init_ex() и т. д.

  **Форма вызова [`drwav_version`](../../docs/core_catalog/bindings/audio.lm2#L4595):**

  ```lm2
  audio\dr_wav\drwav_version(input_pMajor input_pMinor input_pRevision)
  ```

  **Реализация в заголовке:** [dr_wav.h:1492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1492) · [Адаптер LMX: audio.lm2:4586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4586)

  Источник: [dr_wav.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-290) · [Адаптер LMX: audio.lm2:4586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4586) · [dr_wav.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-294) · [Адаптер LMX: audio.lm2:4586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4586)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_4fc665aa28ce59d9).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:294 (dr_wav: drwav_version)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-294) · [Адаптер LMX: audio.lm2:4586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4586)

- [`audio\drwav_version_string`](../../docs/core_catalog/bindings/audio.lm2#L4483)

  **Форма вызова [`drwav_version_string`](../../docs/core_catalog/bindings/audio.lm2#L4483):**

  ```lm2
  audio\dr_wav\drwav_version_string()
  ```

  **Реализация в заголовке:** [dr_wav.h:1507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1507) · [Адаптер LMX: audio.lm2:4478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4478)

  Источник: [dr_wav.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-295) · [Адаптер LMX: audio.lm2:4478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4478)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_79e3a0ca719132df).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:295 (dr_wav: drwav_version_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-295) · [Адаптер LMX: audio.lm2:4478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4478)

<a id="example-capi_019ad58396e9b129"></a>
#### Пример на LMX · `drwav_bytes_to_s16`

В записи WAV два байта отсчёта идут от младшего к старшему. Прочитаем байты `34 12` в шестнадцатеричной записи.

```lm2
WaveSample:
    const: @audio\dr_wav\drwav_uint8: bytes
    return: audio\dr_wav\drwav_int16
    run:
        return: audio\dr_wav\drwav_bytes_to_s16(bytes)
```

Получаем `0x1234`, то есть 4660. Тип результата сохраняет знак 16-разрядного отсчёта.

[`drwav_bytes_to_s16`](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_019ad58396e9b129) · [Исходные данные](../../docs/core_catalog/bindings/media_dr_wav.help.lm2#L46) · [Проверка вызова](../../docs/core_catalog/bindings/media_dr_wav.help.lm2#L59)

**Практические примеры**

- [Записать и прочитать четыре отсчёта WAV](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#scenario-more_systems_wav_memory)

<a id="family-audio-file"></a>
### Чтение файлов и виртуальный ввод-вывод

| Аргументы | Назначение и использование |
| --- | --- |
| `pVFS`, `file`, `pFile`, `pFilePath`, `openMode` | Интерфейс виртуального ввода-вывода, открытый файл либо место для его handle, путь и режим открытия. |
| `pDst`, `pSrc`, `sizeInBytes`, `pBytesRead`, `pBytesWritten` | Буфер чтения/записи, запрошенный размер в байтах и фактически переданное число байтов. |
| `offset`, `origin`, `pCursor` | Смещение в байтах, точка отсчёта для seek и место для текущей позиции. |
| `ppData`, `pSize`, `pInfo` | Результат чтения всего файла, его размер либо сведения о файле. |

- [`audio\ma_default_vfs_init`](../../docs/core_catalog/bindings/audio.lm2#L47281)

  **Форма вызова [`ma_default_vfs_init`](../../docs/core_catalog/bindings/audio.lm2#L47281):**

  ```lm2
  audio\miniaudio\ma_default_vfs_init(input_pVFS input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [miniaudio.h:61959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-61959) · [Адаптер LMX: audio.lm2:47272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47272)

  Источник: [miniaudio.h:9927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9927) · [Адаптер LMX: audio.lm2:47272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47272) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [Адаптер LMX: audio.lm2:47272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-47272)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_78b66bd9d107d0c0).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_vfs_close`](../../docs/core_catalog/bindings/audio.lm2#L52011)

  **Форма вызова [`ma_vfs_close`](../../docs/core_catalog/bindings/audio.lm2#L52011):**

  ```lm2
  audio\miniaudio\ma_vfs_close(input_pVFS input_file)
  ```

  <a id="worked-capi_deea74e2c4b8925c"></a>
  **Пример на LMX · `ma_vfs_close`**

  Последний звуковой блок прочитан. Закроем файл через ту же виртуальную файловую систему, которая его открыла.

  ```lm2
  CloseTrack:
      @audio\miniaudio\ma_vfs: filesystem
      audio\miniaudio\ma_vfs_file: file
      return: audio\miniaudio\ma_result
      run:
          return: audio\miniaudio\ma_vfs_close(filesystem file)
  ```

  Код 0 означает успех. Закрытый файл больше нельзя передавать на чтение.

  **Реализация в заголовке:** [miniaudio.h:61150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-61150) · [Адаптер LMX: audio.lm2:52003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52003)

  Источник: [miniaudio.h:9913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9913) · [Адаптер LMX: audio.lm2:52003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52003) · [miniaudio.h:61150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-61150) · [Адаптер LMX: audio.lm2:52003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52003)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_deea74e2c4b8925c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_vfs_info`](../../docs/core_catalog/bindings/audio.lm2#L52081)

  **Форма вызова [`ma_vfs_info`](../../docs/core_catalog/bindings/audio.lm2#L52081):**

  ```lm2
  audio\miniaudio\ma_vfs_info(input_pVFS input_file input_pInfo)
  ```

  **Реализация в заголовке:** [miniaudio.h:61251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-61251) · [Адаптер LMX: audio.lm2:52071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52071)

  Источник: [miniaudio.h:9918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9918) · [Адаптер LMX: audio.lm2:52071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52071) · [miniaudio.h:61251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-61251) · [Адаптер LMX: audio.lm2:52071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52071)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f05222c598e35c8f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_vfs_open`](../../docs/core_catalog/bindings/audio.lm2#L51859)

  **Форма вызова [`ma_vfs_open`](../../docs/core_catalog/bindings/audio.lm2#L51859):**

  ```lm2
  audio\miniaudio\ma_vfs_open(input_pVFS input_pFilePath input_openMode input_pFile)
  ```

  **Реализация в заголовке:** [miniaudio.h:61108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-61108) · [Адаптер LMX: audio.lm2:51846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51846)

  Источник: [miniaudio.h:9911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9911) · [Адаптер LMX: audio.lm2:51846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51846) · [miniaudio.h:61108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-61108) · [Адаптер LMX: audio.lm2:51846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51846)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_0bd70dd418dcc516).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_vfs_open_and_read_file`](../../docs/core_catalog/bindings/audio.lm2#L51941)

  **Форма вызова [`ma_vfs_open_and_read_file`](../../docs/core_catalog/bindings/audio.lm2#L51941):**

  ```lm2
  audio\miniaudio\ma_vfs_open_and_read_file(input_pVFS input_pFilePath input_ppData input_pSize input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [miniaudio.h:62116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-62116) · [Адаптер LMX: audio.lm2:51926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51926)

  Источник: [miniaudio.h:9919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9919) · [Адаптер LMX: audio.lm2:51926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51926) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [Адаптер LMX: audio.lm2:51926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51926)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_77ce59f72ce1ad2b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_vfs_open_w`](../../docs/core_catalog/bindings/audio.lm2#L51959)

  **Форма вызова [`ma_vfs_open_w`](../../docs/core_catalog/bindings/audio.lm2#L51959):**

  ```lm2
  audio\miniaudio\ma_vfs_open_w(input_pVFS input_pFilePath input_openMode input_pFile)
  ```

  **Реализация в заголовке:** [miniaudio.h:61129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-61129) · [Адаптер LMX: audio.lm2:51946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51946)

  Источник: [miniaudio.h:9912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9912) · [Адаптер LMX: audio.lm2:51946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51946) · [miniaudio.h:61129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-61129) · [Адаптер LMX: audio.lm2:51946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51946)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_9abf3cec4a6c7ab9).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_vfs_read`](../../docs/core_catalog/bindings/audio.lm2#L52066)

  **Форма вызова [`ma_vfs_read`](../../docs/core_catalog/bindings/audio.lm2#L52066):**

  ```lm2
  audio\miniaudio\ma_vfs_read(input_pVFS input_file input_pDst input_sizeInBytes input_pBytesRead)
  ```

  **Реализация в заголовке:** [miniaudio.h:61165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-61165) · [Адаптер LMX: audio.lm2:52052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52052)

  Источник: [miniaudio.h:9914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9914) · [Адаптер LMX: audio.lm2:52052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52052) · [miniaudio.h:61165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-61165) · [Адаптер LMX: audio.lm2:52052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52052)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_c3bc5073b5bff6e5).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_vfs_seek`](../../docs/core_catalog/bindings/audio.lm2#L52047)

  **Форма вызова [`ma_vfs_seek`](../../docs/core_catalog/bindings/audio.lm2#L52047):**

  ```lm2
  audio\miniaudio\ma_vfs_seek(input_pVFS input_file input_offset input_origin)
  ```

  **Реализация в заголовке:** [miniaudio.h:61215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-61215) · [Адаптер LMX: audio.lm2:52035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52035)

  Источник: [miniaudio.h:9916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9916) · [Адаптер LMX: audio.lm2:52035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52035) · [miniaudio.h:61215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-61215) · [Адаптер LMX: audio.lm2:52035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52035)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_e35fceaaf42b58c0).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_vfs_tell`](../../docs/core_catalog/bindings/audio.lm2#L52096)

  **Форма вызова [`ma_vfs_tell`](../../docs/core_catalog/bindings/audio.lm2#L52096):**

  ```lm2
  audio\miniaudio\ma_vfs_tell(input_pVFS input_file input_pCursor)
  ```

  **Реализация в заголовке:** [miniaudio.h:61230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-61230) · [Адаптер LMX: audio.lm2:52086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52086)

  Источник: [miniaudio.h:9917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9917) · [Адаптер LMX: audio.lm2:52086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52086) · [miniaudio.h:61230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-61230) · [Адаптер LMX: audio.lm2:52086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52086)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_98263fe2cefc4ba3).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_vfs_write`](../../docs/core_catalog/bindings/audio.lm2#L52030)

  **Форма вызова [`ma_vfs_write`](../../docs/core_catalog/bindings/audio.lm2#L52030):**

  ```lm2
  audio\miniaudio\ma_vfs_write(input_pVFS input_file input_pSrc input_sizeInBytes input_pBytesWritten)
  ```

  **Реализация в заголовке:** [miniaudio.h:61196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-61196) · [Адаптер LMX: audio.lm2:52016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52016)

  Источник: [miniaudio.h:9915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9915) · [Адаптер LMX: audio.lm2:52016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52016) · [miniaudio.h:61196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-61196) · [Адаптер LMX: audio.lm2:52016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52016)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_3774d5b3b896801e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
