# Файлы, контейнеры и позиционирование

Файлы, контейнеры и позиционирование — библиотеки dr_wav и miniaudio.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio`.

Файловый интерфейс управляет контейнером и положением чтения. Для звуковых данных длина и позиция часто выражаются в PCM-кадрах; байтовые операции работают с самим контейнером. Открытый файл закрывается после завершения чтения или записи.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| dr_wav | [Справка](../../docs/core_catalog/bindings/media_dr_wav.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L2905) | Чтение и запись WAV и преобразование упакованных отсчётов независимо от порядка байтов платформы. |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L39573) | Создание аудиоустройств и обработка PCM с явным владением. |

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

- [`audio\drwav_alaw_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4213)

  function низкого уровня для преобразования выборок по закону A в выборки с плавающей запятой IEEE 32-bit.

  **Форма вызова [`drwav_alaw_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4213):**

  ```lm2
  audio\dr_wav\drwav_alaw_to_f32(input_pOut input_pIn input_sampleCount)
  ```

  **Реализация в заголовке:** [dr_wav.h:7689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7689) · [Адаптер LMX: audio.lm2:4204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4204)

  Источник: [dr_wav.h:1193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1193) · [Адаптер LMX: audio.lm2:4204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4204) · [dr_wav.h:1194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1194) · [Адаптер LMX: audio.lm2:4204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4204)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_50ba181697b2e286).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1194 (dr_wav: drwav_alaw_to_f32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1194) · [Адаптер LMX: audio.lm2:4204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4204)

- [`audio\drwav_alaw_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L3824)

  function низкого уровня для преобразования выборок A-law в подписанные 16-битные выборки PCM.

  **Форма вызова [`drwav_alaw_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L3824):**

  ```lm2
  audio\dr_wav\drwav_alaw_to_s16(input_pOut input_pIn input_sampleCount)
  ```

  **Реализация в заголовке:** [dr_wav.h:7258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7258) · [Адаптер LMX: audio.lm2:3815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3815)

  Источник: [dr_wav.h:1158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1158) · [Адаптер LMX: audio.lm2:3815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3815) · [dr_wav.h:1159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1159) · [Адаптер LMX: audio.lm2:3815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3815)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_ab16f5d45c205097).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1159 (dr_wav: drwav_alaw_to_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1159) · [Адаптер LMX: audio.lm2:3815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3815)

- [`audio\drwav_alaw_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L3905)

  function низкого уровня для преобразования выборок A-law в подписанные 32-битные выборки PCM.

  **Форма вызова [`drwav_alaw_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L3905):**

  ```lm2
  audio\dr_wav\drwav_alaw_to_s32(input_pOut input_pIn input_sampleCount)
  ```

  **Реализация в заголовке:** [dr_wav.h:8137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8137) · [Адаптер LMX: audio.lm2:3896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3896)

  Источник: [dr_wav.h:1228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1228) · [Адаптер LMX: audio.lm2:3896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3896) · [dr_wav.h:1229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1229) · [Адаптер LMX: audio.lm2:3896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3896)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_f88f3b8907790d75).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1229 (dr_wav: drwav_alaw_to_s32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1229) · [Адаптер LMX: audio.lm2:3896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3896)

- [`audio\drwav_bytes_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4323)

  **Форма вызова [`drwav_bytes_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4323):**

  ```lm2
  audio\dr_wav\drwav_bytes_to_f32(input_data)
  ```

  **Реализация в заголовке:** [dr_wav.h:8594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8594) · [Адаптер LMX: audio.lm2:4318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4318)

  Источник: [dr_wav.h:1337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1337) · [Адаптер LMX: audio.lm2:4318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4318) · [dr_wav.h:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1330) · [Адаптер LMX: audio.lm2:4318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4318)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_a879fc2356f232b2).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1337 (dr_wav: drwav_bytes_to_f32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1337) · [Адаптер LMX: audio.lm2:4318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4318)

- [`audio\drwav_bytes_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L4268)

  **Форма вызова [`drwav_bytes_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L4268):**

  ```lm2
  audio\dr_wav\drwav_bytes_to_s16(input_data)
  ```

  **Реализация в заголовке:** [dr_wav.h:8584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8584) · [Адаптер LMX: audio.lm2:4263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4263)

  Источник: [dr_wav.h:1332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1332) · [Адаптер LMX: audio.lm2:4263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4263) · [dr_wav.h:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1330) · [Адаптер LMX: audio.lm2:4263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4263)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_019ad58396e9b129).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1332 (dr_wav: drwav_bytes_to_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1332) · [Адаптер LMX: audio.lm2:4263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4263)

- [`audio\drwav_bytes_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4277)

  **Форма вызова [`drwav_bytes_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4277):**

  ```lm2
  audio\dr_wav\drwav_bytes_to_s32(input_data)
  ```

  **Реализация в заголовке:** [dr_wav.h:8605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8605) · [Адаптер LMX: audio.lm2:4272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4272)

  Источник: [dr_wav.h:1334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1334) · [Адаптер LMX: audio.lm2:4272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4272) · [dr_wav.h:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1330) · [Адаптер LMX: audio.lm2:4272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4272)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_d3ac8e0380cf3b81).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1334 (dr_wav: drwav_bytes_to_s32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1334) · [Адаптер LMX: audio.lm2:4272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4272)

- [`audio\drwav_bytes_to_s64`](../../docs/core_catalog/bindings/audio.lm2#L4286)

  **Форма вызова [`drwav_bytes_to_s64`](../../docs/core_catalog/bindings/audio.lm2#L4286):**

  ```lm2
  audio\dr_wav\drwav_bytes_to_s64(input_data)
  ```

  **Реализация в заголовке:** [dr_wav.h:8617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8617) · [Адаптер LMX: audio.lm2:4281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4281)

  Источник: [dr_wav.h:1336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1336) · [Адаптер LMX: audio.lm2:4281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4281) · [dr_wav.h:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1330) · [Адаптер LMX: audio.lm2:4281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4281)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_282be5d5b487e620).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1336 (dr_wav: drwav_bytes_to_s64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1336) · [Адаптер LMX: audio.lm2:4281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4281)

- [`audio\drwav_bytes_to_u16`](../../docs/core_catalog/bindings/audio.lm2#L4296)

  Преобразует byte из stream WAV в размерный type с собственным порядком byte.

  **Форма вызова [`drwav_bytes_to_u16`](../../docs/core_catalog/bindings/audio.lm2#L4296):**

  ```lm2
  audio\dr_wav\drwav_bytes_to_u16(input_data)
  ```

  <a id="worked-capi_2a94760335a88863"></a>
  **Пример на LMX · `drwav_bytes_to_u16`**

  Соберём входные данные для `drwav_bytes_to_u16` в одном описании метода.

  ```lm2
  ReadDrwavBytesToU16:
      const: data :@audio\dr_wav\drwav_uint8
      return: audio\dr_wav\drwav_uint16
      run:
          return: audio\dr_wav\drwav_bytes_to_u16(data)
  ```

  При вызове `run` получим значение типа `drwav_uint16`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [dr_wav.h:8579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8579) · [Адаптер LMX: audio.lm2:4290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4290)

  Источник: [dr_wav.h:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1330) · [Адаптер LMX: audio.lm2:4290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4290) · [dr_wav.h:1331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1331) · [Адаптер LMX: audio.lm2:4290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4290)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_2a94760335a88863).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1331 (dr_wav: drwav_bytes_to_u16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1331) · [Адаптер LMX: audio.lm2:4290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4290)

- [`audio\drwav_bytes_to_u32`](../../docs/core_catalog/bindings/audio.lm2#L4305)

  **Форма вызова [`drwav_bytes_to_u32`](../../docs/core_catalog/bindings/audio.lm2#L4305):**

  ```lm2
  audio\dr_wav\drwav_bytes_to_u32(input_data)
  ```

  **Реализация в заголовке:** [dr_wav.h:8589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8589) · [Адаптер LMX: audio.lm2:4300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4300)

  Источник: [dr_wav.h:1333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1333) · [Адаптер LMX: audio.lm2:4300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4300) · [dr_wav.h:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1330) · [Адаптер LMX: audio.lm2:4300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4300)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_b21078314434359a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1333 (dr_wav: drwav_bytes_to_u32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1333) · [Адаптер LMX: audio.lm2:4300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4300)

- [`audio\drwav_bytes_to_u64`](../../docs/core_catalog/bindings/audio.lm2#L4314)

  **Форма вызова [`drwav_bytes_to_u64`](../../docs/core_catalog/bindings/audio.lm2#L4314):**

  ```lm2
  audio\dr_wav\drwav_bytes_to_u64(input_data)
  ```

  **Реализация в заголовке:** [dr_wav.h:8610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8610) · [Адаптер LMX: audio.lm2:4309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4309)

  Источник: [dr_wav.h:1335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1335) · [Адаптер LMX: audio.lm2:4309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4309) · [dr_wav.h:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1330) · [Адаптер LMX: audio.lm2:4309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4309)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_a30e011ce2be5874).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1335 (dr_wav: drwav_bytes_to_u64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1335) · [Адаптер LMX: audio.lm2:4309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4309)

- [`audio\drwav_f32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L3796)

  function низкого уровня для преобразования выборок с плавающей запятой IEEE 32-bit в выборки 16-bit PCM со знаком.

  **Форма вызова [`drwav_f32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L3796):**

  ```lm2
  audio\dr_wav\drwav_f32_to_s16(input_pOut input_pIn input_sampleCount)
  ```

  **Реализация в заголовке:** [dr_wav.h:7224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7224) · [Адаптер LMX: audio.lm2:3787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3787)

  Источник: [dr_wav.h:1152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1152) · [Адаптер LMX: audio.lm2:3787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3787) · [dr_wav.h:1153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1153) · [Адаптер LMX: audio.lm2:3787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3787)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_5cb3d4533bf79bda).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1153 (dr_wav: drwav_f32_to_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1153) · [Адаптер LMX: audio.lm2:3787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3787)

- [`audio\drwav_f32_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L3877)

  function низкого уровня для преобразования выборок с плавающей запятой IEEE 32-bit в выборки 32-bit PCM со знаком.

  **Форма вызова [`drwav_f32_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L3877):**

  ```lm2
  audio\dr_wav\drwav_f32_to_s32(input_pOut input_pIn input_sampleCount)
  ```

  **Реализация в заголовке:** [dr_wav.h:8103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8103) · [Адаптер LMX: audio.lm2:3868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3868)

  Источник: [dr_wav.h:1222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1222) · [Адаптер LMX: audio.lm2:3868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3868) · [dr_wav.h:1223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1223) · [Адаптер LMX: audio.lm2:3868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3868)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_57774f7e9170ec67).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1223 (dr_wav: drwav_f32_to_s32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1223) · [Адаптер LMX: audio.lm2:3868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3868)

- [`audio\drwav_f64_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4171)

  function низкого уровня для преобразования выборок с плавающей запятой IEEE 64-bit в выборки с плавающей запятой IEEE 32-bit.

  **Форма вызова [`drwav_f64_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4171):**

  ```lm2
  audio\dr_wav\drwav_f64_to_f32(input_pOut input_pIn input_sampleCount)
  ```

  **Реализация в заголовке:** [dr_wav.h:7676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7676) · [Адаптер LMX: audio.lm2:4162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4162)

  Источник: [dr_wav.h:1190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1190) · [Адаптер LMX: audio.lm2:4162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4162) · [dr_wav.h:1191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1191) · [Адаптер LMX: audio.lm2:4162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4162)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_489b6061adc0fe7f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1191 (dr_wav: drwav_f64_to_f32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1191) · [Адаптер LMX: audio.lm2:4162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4162)

- [`audio\drwav_f64_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L3782)

  function низкого уровня для преобразования выборок с плавающей запятой IEEE 64-bit в выборки 16-bit PCM со знаком.

  **Форма вызова [`drwav_f64_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L3782):**

  ```lm2
  audio\dr_wav\drwav_f64_to_s16(input_pOut input_pIn input_sampleCount)
  ```

  **Реализация в заголовке:** [dr_wav.h:7241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7241) · [Адаптер LMX: audio.lm2:3773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3773)

  Источник: [dr_wav.h:1155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1155) · [Адаптер LMX: audio.lm2:3773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3773) · [dr_wav.h:1156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1156) · [Адаптер LMX: audio.lm2:3773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3773)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_68c40252bc7395a7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1156 (dr_wav: drwav_f64_to_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1156) · [Адаптер LMX: audio.lm2:3773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3773)

- [`audio\drwav_f64_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L3863)

  function низкого уровня для преобразования выборок с плавающей запятой IEEE 64-bit в выборки 32-bit PCM со знаком.

  **Форма вызова [`drwav_f64_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L3863):**

  ```lm2
  audio\dr_wav\drwav_f64_to_s32(input_pOut input_pIn input_sampleCount)
  ```

  **Реализация в заголовке:** [dr_wav.h:8120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8120) · [Адаптер LMX: audio.lm2:3854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3854)

  Источник: [dr_wav.h:1225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1225) · [Адаптер LMX: audio.lm2:3854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3854) · [dr_wav.h:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1226) · [Адаптер LMX: audio.lm2:3854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3854)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_d1769036ef2fabe2).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1226 (dr_wav: drwav_f64_to_s32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1226) · [Адаптер LMX: audio.lm2:3854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3854)

- [`audio\drwav_fmt_get_format`](../../docs/core_catalog/bindings/audio.lm2#L4258)

  **Форма вызова [`drwav_fmt_get_format`](../../docs/core_catalog/bindings/audio.lm2#L4258):**

  ```lm2
  audio\dr_wav\drwav_fmt_get_format(input_pFMT)
  ```

  **Реализация в заголовке:** [dr_wav.h:3157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-3157) · [Адаптер LMX: audio.lm2:4252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4252)

  Источник: [dr_wav.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-381) · [Адаптер LMX: audio.lm2:4252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4252) · [dr_wav.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-381) · [Адаптер LMX: audio.lm2:4252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4252)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_889c7ea4839bccac).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:381 (dr_wav: drwav_fmt_get_format)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-381) · [Адаптер LMX: audio.lm2:4252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4252)

- [`audio\drwav_fourcc_equal`](../../docs/core_catalog/bindings/audio.lm2#L3204)

  Сравнивает четырехсимвольный код с целью проверки type фрагмента RIFF.

  **Форма вызова [`drwav_fourcc_equal`](../../docs/core_catalog/bindings/audio.lm2#L3204):**

  ```lm2
  audio\dr_wav\drwav_fourcc_equal(input_a input_b)
  ```

  **Реализация в заголовке:** [dr_wav.h:8635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8635) · [Адаптер LMX: audio.lm2:3196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3196)

  Источник: [dr_wav.h:1342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1342) · [Адаптер LMX: audio.lm2:3196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3196) · [dr_wav.h:1343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1343) · [Адаптер LMX: audio.lm2:3196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3196)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_001fdb51ec9c13d9).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1343 (dr_wav: drwav_fourcc_equal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1343) · [Адаптер LMX: audio.lm2:3196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3196)

- [`audio\drwav_free`](../../docs/core_catalog/bindings/audio.lm2#L3170)

  Освобождает данные, которые были выделены внутри dr_wav.

  **Форма вызова [`drwav_free`](../../docs/core_catalog/bindings/audio.lm2#L3170):**

  ```lm2
  audio\dr_wav\drwav_free(input_p input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_wav.h:8570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8570) · [Адаптер LMX: audio.lm2:3162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3162)

  Источник: [dr_wav.h:1327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1327) · [Адаптер LMX: audio.lm2:3162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3162) · [dr_wav.h:1328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1328) · [Адаптер LMX: audio.lm2:3162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3162)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_4a4b1f85831acf7e).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1328 (dr_wav: drwav_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1328) · [Адаптер LMX: audio.lm2:3162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3162)

- [`audio\drwav_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L4045)

  Получает текущую позицию чтения в frame PCM.

  **Форма вызова [`drwav_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L4045):**

  ```lm2
  audio\dr_wav\drwav_get_cursor_in_pcm_frames(input_pWav input_pCursor)
  ```

  **Реализация в заголовке:** [dr_wav.h:6252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-6252) · [Адаптер LMX: audio.lm2:4036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4036)

  Источник: [dr_wav.h:1097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1097) · [Адаптер LMX: audio.lm2:4036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4036) · [dr_wav.h:1100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1100) · [Адаптер LMX: audio.lm2:4036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4036)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_68d4c98938a7aa04).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1100 (dr_wav: drwav_get_cursor_in_pcm_frames)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1100) · [Адаптер LMX: audio.lm2:4036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4036)

- [`audio\drwav_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L4057)

  Получает длину файла.

  **Форма вызова [`drwav_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L4057):**

  ```lm2
  audio\dr_wav\drwav_get_length_in_pcm_frames(input_pWav input_pLength)
  ```

  **Реализация в заголовке:** [dr_wav.h:6269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-6269) · [Адаптер LMX: audio.lm2:4049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4049)

  Источник: [dr_wav.h:1102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1102) · [Адаптер LMX: audio.lm2:4049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4049) · [dr_wav.h:1105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1105) · [Адаптер LMX: audio.lm2:4049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4049)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_f215a85078f5a346).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1105 (dr_wav: drwav_get_length_in_pcm_frames)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1105) · [Адаптер LMX: audio.lm2:4049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4049)

- [`audio\drwav_guid_equal`](../../docs/core_catalog/bindings/audio.lm2#L2916)

  Сравнивает GUID с целью проверки type чанка Wave64.

  **Форма вызова [`drwav_guid_equal`](../../docs/core_catalog/bindings/audio.lm2#L2916):**

  ```lm2
  audio\dr_wav\drwav_guid_equal(input_a input_b)
  ```

  **Реализация в заголовке:** [dr_wav.h:8623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8623) · [Адаптер LMX: audio.lm2:2909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2909)

  Источник: [dr_wav.h:1339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1339) · [Адаптер LMX: audio.lm2:2909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2909) · [dr_wav.h:1340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1340) · [Адаптер LMX: audio.lm2:2909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2909)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_38e735d69d31ee59).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1340 (dr_wav: drwav_guid_equal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1340) · [Адаптер LMX: audio.lm2:2909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-2909)

- [`audio\drwav_init`](../../docs/core_catalog/bindings/audio.lm2#L3579)

  Инициализирует предварительно выделенный object drwav для чтения.

  **Форма вызова [`drwav_init`](../../docs/core_catalog/bindings/audio.lm2#L3579):**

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

  **Реализация в заголовке:** [dr_wav.h:4019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-4019) · [Адаптер LMX: audio.lm2:3560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3560)

  Источник: [dr_wav.h:967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-967) · [Адаптер LMX: audio.lm2:3560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3560) · [dr_wav.h:996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-996) · [Адаптер LMX: audio.lm2:3560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3560)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_bf92eed806b5b001).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:996 (dr_wav: drwav_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-996) · [Адаптер LMX: audio.lm2:3560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3560)

- [`audio\drwav_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L3529)

  **Форма вызова [`drwav_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L3529):**

  ```lm2
  audio\dr_wav\drwav_init_ex(input_pWav input_onRead input_onSeek input_onTell input_onChunk input_pReadSeekTellUserData input_pChunkUserData input_flags input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_wav.h:4024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-4024) · [Адаптер LMX: audio.lm2:3504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3504)

  Источник: [dr_wav.h:997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-997) · [Адаптер LMX: audio.lm2:3504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3504) · [dr_wav.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-290) · [Адаптер LMX: audio.lm2:3504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3504)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_664a01799b441110).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:997 (dr_wav: drwav_init_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-997) · [Адаптер LMX: audio.lm2:3504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3504)

- [`audio\drwav_init_file`](../../docs/core_catalog/bindings/audio.lm2#L3261)

  Помощник для инициализации волнового файла для чтения с помощью stdio.

  **Форма вызова [`drwav_init_file`](../../docs/core_catalog/bindings/audio.lm2#L3261):**

  ```lm2
  audio\dr_wav\drwav_init_file(input_pWav input_filename input_pAllocationCallbacks)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Он удерживает внутренний object FILE до вызова drwav_uninit(). Имейте это в виду, если вы кэшируете object drwav, поскольку операционная система может ограничить количество file handle, которые приложение может открыть в любой момент времени.

  </details>

  **Реализация в заголовке:** [dr_wav.h:5459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5459) · [Адаптер LMX: audio.lm2:3250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3250)

  Источник: [dr_wav.h:1240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1240) · [Адаптер LMX: audio.lm2:3250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3250) · [dr_wav.h:1247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1247) · [Адаптер LMX: audio.lm2:3250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3250)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_1d78958808f43284).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1247 (dr_wav: drwav_init_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1247) · [Адаптер LMX: audio.lm2:3250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3250)

- [`audio\drwav_init_file_ex`](../../docs/core_catalog/bindings/audio.lm2#L3227)

  **Форма вызова [`drwav_init_file_ex`](../../docs/core_catalog/bindings/audio.lm2#L3227):**

  ```lm2
  audio\dr_wav\drwav_init_file_ex(input_pWav input_filename input_onChunk input_pChunkUserData input_flags input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_wav.h:5484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5484) · [Адаптер LMX: audio.lm2:3209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3209)

  Источник: [dr_wav.h:1248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1248) · [Адаптер LMX: audio.lm2:3209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3209) · [dr_wav.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-290) · [Адаптер LMX: audio.lm2:3209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3209)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_bdb4ba251bae1f39).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1248 (dr_wav: drwav_init_file_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1248) · [Адаптер LMX: audio.lm2:3209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3209)

- [`audio\drwav_init_file_ex_w`](../../docs/core_catalog/bindings/audio.lm2#L3407)

  **Форма вызова [`drwav_init_file_ex_w`](../../docs/core_catalog/bindings/audio.lm2#L3407):**

  ```lm2
  audio\dr_wav\drwav_init_file_ex_w(input_pWav input_filename input_onChunk input_pChunkUserData input_flags input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_wav.h:5501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5501) · [Адаптер LMX: audio.lm2:3389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3389)

  Источник: [dr_wav.h:1250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1250) · [Адаптер LMX: audio.lm2:3389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3389) · [dr_wav.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-290) · [Адаптер LMX: audio.lm2:3389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3389)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_0dbcb2b914e434eb).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1250 (dr_wav: drwav_init_file_ex_w)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1250) · [Адаптер LMX: audio.lm2:3389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3389)

- [`audio\drwav_init_file_w`](../../docs/core_catalog/bindings/audio.lm2#L3440)

  **Форма вызова [`drwav_init_file_w`](../../docs/core_catalog/bindings/audio.lm2#L3440):**

  ```lm2
  audio\dr_wav\drwav_init_file_w(input_pWav input_filename input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_wav.h:5496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5496) · [Адаптер LMX: audio.lm2:3430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3430)

  Источник: [dr_wav.h:1249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1249) · [Адаптер LMX: audio.lm2:3430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3430)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_ae6952e90e5b4c19).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1249 (dr_wav: drwav_init_file_w)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1249) · [Адаптер LMX: audio.lm2:3430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3430)

- [`audio\drwav_init_file_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L3245)

  **Форма вызова [`drwav_init_file_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L3245):**

  ```lm2
  audio\dr_wav\drwav_init_file_with_metadata(input_pWav input_filename input_flags input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_wav.h:5513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5513) · [Адаптер LMX: audio.lm2:3232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3232)

  Источник: [dr_wav.h:1251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1251) · [Адаптер LMX: audio.lm2:3232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3232) · [dr_wav.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-290) · [Адаптер LMX: audio.lm2:3232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3232)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_2f4312725931e61f).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1251 (dr_wav: drwav_init_file_with_metadata)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1251) · [Адаптер LMX: audio.lm2:3232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3232)

- [`audio\drwav_init_file_with_metadata_w`](../../docs/core_catalog/bindings/audio.lm2#L3425)

  **Форма вызова [`drwav_init_file_with_metadata_w`](../../docs/core_catalog/bindings/audio.lm2#L3425):**

  ```lm2
  audio\dr_wav\drwav_init_file_with_metadata_w(input_pWav input_filename input_flags input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_wav.h:5525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5525) · [Адаптер LMX: audio.lm2:3412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3412)

  Источник: [dr_wav.h:1252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1252) · [Адаптер LMX: audio.lm2:3412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3412) · [dr_wav.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-290) · [Адаптер LMX: audio.lm2:3412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3412)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_bc9efb2203fd2538).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1252 (dr_wav: drwav_init_file_with_metadata_w)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1252) · [Адаптер LMX: audio.lm2:3412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3412)

- [`audio\drwav_init_memory`](../../docs/core_catalog/bindings/audio.lm2#L3384)

  Помощник для инициализации loader из заранее выделенного buffer memory.

  **Форма вызова [`drwav_init_memory`](../../docs/core_catalog/bindings/audio.lm2#L3384):**

  ```lm2
  audio\dr_wav\drwav_init_memory(input_pWav input_data input_dataSize input_pAllocationCallbacks)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это не создает копию данных. Приложение должно гарантировать, что buffer остается действительным в течение всего времени существования object drwav.

  buffer должен содержать содержимое всего волнового файла, а не только данные выборки.

  </details>

  **Реализация в заголовке:** [dr_wav.h:5759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5759) · [Адаптер LMX: audio.lm2:3371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3371)

  Источник: [dr_wav.h:1270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1270) · [Адаптер LMX: audio.lm2:3371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3371) · [dr_wav.h:1278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1278) · [Адаптер LMX: audio.lm2:3371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3371)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_6ed06742887fccb8).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1278 (dr_wav: drwav_init_memory)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1278) · [Адаптер LMX: audio.lm2:3371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3371)

- [`audio\drwav_init_memory_ex`](../../docs/core_catalog/bindings/audio.lm2#L3346)

  **Форма вызова [`drwav_init_memory_ex`](../../docs/core_catalog/bindings/audio.lm2#L3346):**

  ```lm2
  audio\dr_wav\drwav_init_memory_ex(input_pWav input_data input_dataSize input_onChunk input_pChunkUserData input_flags input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_wav.h:5764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5764) · [Адаптер LMX: audio.lm2:3326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3326)

  Источник: [dr_wav.h:1279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1279) · [Адаптер LMX: audio.lm2:3326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3326) · [dr_wav.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-290) · [Адаптер LMX: audio.lm2:3326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3326)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_9bb5d557a237e455).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1279 (dr_wav: drwav_init_memory_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1279) · [Адаптер LMX: audio.lm2:3326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3326)

- [`audio\drwav_init_memory_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L3366)

  **Форма вызова [`drwav_init_memory_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L3366):**

  ```lm2
  audio\dr_wav\drwav_init_memory_with_metadata(input_pWav input_data input_dataSize input_flags input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_wav.h:5781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5781) · [Адаптер LMX: audio.lm2:3351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3351)

  Источник: [dr_wav.h:1280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1280) · [Адаптер LMX: audio.lm2:3351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3351) · [dr_wav.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-290) · [Адаптер LMX: audio.lm2:3351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3351)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_f3e6635e89d45395).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1280 (dr_wav: drwav_init_memory_with_metadata)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1280) · [Адаптер LMX: audio.lm2:3351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3351)

- [`audio\drwav_init_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L3555)

  **Форма вызова [`drwav_init_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L3555):**

  ```lm2
  audio\dr_wav\drwav_init_with_metadata(input_pWav input_onRead input_onSeek input_onTell input_pUserData input_flags input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [dr_wav.h:4033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-4033) · [Адаптер LMX: audio.lm2:3534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3534)

  Источник: [dr_wav.h:998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-998) · [Адаптер LMX: audio.lm2:3534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3534) · [dr_wav.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-290) · [Адаптер LMX: audio.lm2:3534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3534)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_a4d5473131f1a8f2).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:998 (dr_wav: drwav_init_with_metadata)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-998) · [Адаптер LMX: audio.lm2:3534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3534)

- [`audio\drwav_mulaw_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4221)

  function низкого уровня для преобразования выборок U-law в выборки IEEE 32-bit с плавающей запятой.

  **Форма вызова [`drwav_mulaw_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4221):**

  ```lm2
  audio\dr_wav\drwav_mulaw_to_f32(input_pOut input_pIn input_sampleCount)
  ```

  **Реализация в заголовке:** [dr_wav.h:7702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7702) · [Адаптер LMX: audio.lm2:4204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4204)

  Источник: [dr_wav.h:1196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1196) · [Адаптер LMX: audio.lm2:4204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4204) · [dr_wav.h:1197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1197) · [Адаптер LMX: audio.lm2:4204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4204)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_d109876f7a7ed32f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1197 (dr_wav: drwav_mulaw_to_f32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1197) · [Адаптер LMX: audio.lm2:4204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4204)

- [`audio\drwav_mulaw_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L3832)

  function низкого уровня для преобразования выборок U-law в подписанные 16-битные выборки PCM.

  **Форма вызова [`drwav_mulaw_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L3832):**

  ```lm2
  audio\dr_wav\drwav_mulaw_to_s16(input_pOut input_pIn input_sampleCount)
  ```

  **Реализация в заголовке:** [dr_wav.h:7266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7266) · [Адаптер LMX: audio.lm2:3815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3815)

  Источник: [dr_wav.h:1161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1161) · [Адаптер LMX: audio.lm2:3815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3815) · [dr_wav.h:1162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1162) · [Адаптер LMX: audio.lm2:3815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3815)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_76893a747d24d299).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1162 (dr_wav: drwav_mulaw_to_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1162) · [Адаптер LMX: audio.lm2:3815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3815)

- [`audio\drwav_mulaw_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L3913)

  function низкого уровня для преобразования выборок U-law в подписанные 32-битные выборки PCM.

  **Форма вызова [`drwav_mulaw_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L3913):**

  ```lm2
  audio\dr_wav\drwav_mulaw_to_s32(input_pOut input_pIn input_sampleCount)
  ```

  **Реализация в заголовке:** [dr_wav.h:8150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8150) · [Адаптер LMX: audio.lm2:3896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3896)

  Источник: [dr_wav.h:1231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1231) · [Адаптер LMX: audio.lm2:3896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3896) · [dr_wav.h:1232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1232) · [Адаптер LMX: audio.lm2:3896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3896)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_aa01665184b3d8e7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1232 (dr_wav: drwav_mulaw_to_s32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1232) · [Адаптер LMX: audio.lm2:3896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3896)

- [`audio\drwav_s16_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4185)

  function низкого уровня для преобразования signed 16-битных выборок PCM в IEEE 32-bit выборки с плавающей запятой.

  **Форма вызова [`drwav_s16_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4185):**

  ```lm2
  audio\dr_wav\drwav_s16_to_f32(input_pOut input_pIn input_sampleCount)
  ```

  **Реализация в заголовке:** [dr_wav.h:7638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7638) · [Адаптер LMX: audio.lm2:4176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4176)

  Источник: [dr_wav.h:1181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1181) · [Адаптер LMX: audio.lm2:4176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4176) · [dr_wav.h:1182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1182) · [Адаптер LMX: audio.lm2:4176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4176)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_ce6ed1c6f5da1a71).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1182 (dr_wav: drwav_s16_to_f32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1182) · [Адаптер LMX: audio.lm2:4176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4176)

- [`audio\drwav_s16_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L3891)

  function низкого уровня для преобразования signed 16-битных выборок PCM в подписанные 32-битовые выборки PCM.

  **Форма вызова [`drwav_s16_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L3891):**

  ```lm2
  audio\dr_wav\drwav_s16_to_s32(input_pOut input_pIn input_sampleCount)
  ```

  **Реализация в заголовке:** [dr_wav.h:8077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8077) · [Адаптер LMX: audio.lm2:3882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3882)

  Источник: [dr_wav.h:1216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1216) · [Адаптер LMX: audio.lm2:3882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3882) · [dr_wav.h:1217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1217) · [Адаптер LMX: audio.lm2:3882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3882)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_ff26cbd7a1b69c77).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1217 (dr_wav: drwav_s16_to_s32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1217) · [Адаптер LMX: audio.lm2:3882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3882)

- [`audio\drwav_s24_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4230)

  function низкого уровня для преобразования упакованных образцов 24-bit PCM в собственном byte order в образцы IEEE 32-bit с плавающей запятой.

  **Форма вызова [`drwav_s24_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4230):**

  ```lm2
  audio\dr_wav\drwav_s24_to_f32(input_pOut input_pIn input_sampleCount)
  ```

  **Реализация в заголовке:** [dr_wav.h:7651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7651) · [Адаптер LMX: audio.lm2:4204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4204)

  Источник: [dr_wav.h:1184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1184) · [Адаптер LMX: audio.lm2:4204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4204) · [dr_wav.h:1185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1185) · [Адаптер LMX: audio.lm2:4204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4204)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_d58252c9ef3ae40e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1185 (dr_wav: drwav_s24_to_f32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1185) · [Адаптер LMX: audio.lm2:4204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4204)

- [`audio\drwav_s24_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L3841)

  function низкого уровня для преобразования упакованных образцов 24-bit PCM в собственном byte order в образцы 16-bit PCM со знаком.

  **Форма вызова [`drwav_s24_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L3841):**

  ```lm2
  audio\dr_wav\drwav_s24_to_s16(input_pOut input_pIn input_sampleCount)
  ```

  **Реализация в заголовке:** [dr_wav.h:7205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7205) · [Адаптер LMX: audio.lm2:3815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3815)

  Источник: [dr_wav.h:1146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1146) · [Адаптер LMX: audio.lm2:3815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3815) · [dr_wav.h:1147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1147) · [Адаптер LMX: audio.lm2:3815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3815)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_9ad4e033e44ef42a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1147 (dr_wav: drwav_s24_to_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1147) · [Адаптер LMX: audio.lm2:3815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3815)

- [`audio\drwav_s24_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L3922)

  function низкого уровня для преобразования упакованных образцов 24-bit PCM в собственном byte order в образцы 32-bit PCM со знаком.

  **Форма вызова [`drwav_s24_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L3922):**

  ```lm2
  audio\dr_wav\drwav_s24_to_s32(input_pOut input_pIn input_sampleCount)
  ```

  **Реализация в заголовке:** [dr_wav.h:8090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8090) · [Адаптер LMX: audio.lm2:3896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3896)

  Источник: [dr_wav.h:1219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1219) · [Адаптер LMX: audio.lm2:3896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3896) · [dr_wav.h:1220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1220) · [Адаптер LMX: audio.lm2:3896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3896)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_bd1512e94bf85461).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1220 (dr_wav: drwav_s24_to_s32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1220) · [Адаптер LMX: audio.lm2:3896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3896)

- [`audio\drwav_s32_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4199)

  function низкого уровня для преобразования signed 32-битных выборок PCM в IEEE 32-bit выборки с плавающей запятой.

  **Форма вызова [`drwav_s32_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4199):**

  ```lm2
  audio\dr_wav\drwav_s32_to_f32(input_pOut input_pIn input_sampleCount)
  ```

  **Реализация в заголовке:** [dr_wav.h:7664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7664) · [Адаптер LMX: audio.lm2:4190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4190)

  Источник: [dr_wav.h:1187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1187) · [Адаптер LMX: audio.lm2:4190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4190) · [dr_wav.h:1188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1188) · [Адаптер LMX: audio.lm2:4190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4190)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_5455c8aeab8280ee).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1188 (dr_wav: drwav_s32_to_f32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1188) · [Адаптер LMX: audio.lm2:4190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4190)

- [`audio\drwav_s32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L3810)

  function низкого уровня для преобразования signed 32-битных выборок PCM в подписанные 16-битовые выборки PCM.

  **Форма вызова [`drwav_s32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L3810):**

  ```lm2
  audio\dr_wav\drwav_s32_to_s16(input_pOut input_pIn input_sampleCount)
  ```

  **Реализация в заголовке:** [dr_wav.h:7213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7213) · [Адаптер LMX: audio.lm2:3801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3801)

  Источник: [dr_wav.h:1149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1149) · [Адаптер LMX: audio.lm2:3801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3801) · [dr_wav.h:1150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1150) · [Адаптер LMX: audio.lm2:3801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3801)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_10f3c5c600bbb7b1).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1150 (dr_wav: drwav_s32_to_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1150) · [Адаптер LMX: audio.lm2:3801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3801)

- [`audio\drwav_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L3593)

  Ищет заданный frame PCM.

  **Форма вызова [`drwav_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L3593):**

  ```lm2
  audio\dr_wav\drwav_seek_to_pcm_frame(input_pWav input_targetFrameIndex)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает true в случае успеха; ложь в противном случае.

  </details>

  **Реализация в заголовке:** [dr_wav.h:6144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-6144) · [Адаптер LMX: audio.lm2:3584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3584)

  Источник: [dr_wav.h:1090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1090) · [Адаптер LMX: audio.lm2:3584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3584) · [dr_wav.h:1095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1095) · [Адаптер LMX: audio.lm2:3584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3584)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_820ca0f0465b43c5).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1095 (dr_wav: drwav_seek_to_pcm_frame)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1095) · [Адаптер LMX: audio.lm2:3584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3584)

- [`audio\drwav_take_ownership_of_metadata`](../../docs/core_catalog/bindings/audio.lm2#L4345)

  Возьмите на себя ответственность за object метаданных, которые были выделены с помощью одного из вызовов function init_with_metadata(). function init_with_metdata выполняют выделение одной heap для этих метаданных.

  **Форма вызова [`drwav_take_ownership_of_metadata`](../../docs/core_catalog/bindings/audio.lm2#L4345):**

  ```lm2
  audio\dr_wav\drwav_take_ownership_of_metadata(input_pWav)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Полезно, если вы хотите, чтобы данные сохранялись после срока существования object drwav.

  Вы должны освободить данные, возвращаемые этой function, с помощью drwav_free().

  </details>

  **Реализация в заголовке:** [dr_wav.h:4042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-4042) · [Адаптер LMX: audio.lm2:4338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4338)

  Источник: [dr_wav.h:1040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1040) · [Адаптер LMX: audio.lm2:4338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4338) · [dr_wav.h:1047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1047) · [Адаптер LMX: audio.lm2:4338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4338)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_4871cdaee08a9380).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1047 (dr_wav: drwav_take_ownership_of_metadata)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1047) · [Адаптер LMX: audio.lm2:4338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4338)

- [`audio\drwav_u8_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4238)

  function низкого уровня для преобразования unsigned выборок 8-bit PCM в выборки с плавающей запятой IEEE 32-bit.

  **Форма вызова [`drwav_u8_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4238):**

  ```lm2
  audio\dr_wav\drwav_u8_to_f32(input_pOut input_pIn input_sampleCount)
  ```

  **Реализация в заголовке:** [dr_wav.h:7625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7625) · [Адаптер LMX: audio.lm2:4204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4204)

  Источник: [dr_wav.h:1178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1178) · [Адаптер LMX: audio.lm2:4204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4204) · [dr_wav.h:1179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1179) · [Адаптер LMX: audio.lm2:4204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4204)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_f698380d4dca2a05).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1179 (dr_wav: drwav_u8_to_f32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1179) · [Адаптер LMX: audio.lm2:4204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4204)

- [`audio\drwav_u8_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L3849)

  function низкого уровня для преобразования unsigned 8-битных выборок PCM в signed 16-битовые выборки PCM.

  **Форма вызова [`drwav_u8_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L3849):**

  ```lm2
  audio\dr_wav\drwav_u8_to_s16(input_pOut input_pIn input_sampleCount)
  ```

  **Реализация в заголовке:** [dr_wav.h:7184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7184) · [Адаптер LMX: audio.lm2:3815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3815)

  Источник: [dr_wav.h:1143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1143) · [Адаптер LMX: audio.lm2:3815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3815) · [dr_wav.h:1144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1144) · [Адаптер LMX: audio.lm2:3815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3815)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_409274b761970e24).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1144 (dr_wav: drwav_u8_to_s16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1144) · [Адаптер LMX: audio.lm2:3815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3815)

- [`audio\drwav_u8_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L3930)

  function низкого уровня для преобразования unsigned 8-битных выборок PCM в signed 32-битовые выборки PCM.

  **Форма вызова [`drwav_u8_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L3930):**

  ```lm2
  audio\dr_wav\drwav_u8_to_s32(input_pOut input_pIn input_sampleCount)
  ```

  **Реализация в заголовке:** [dr_wav.h:8064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8064) · [Адаптер LMX: audio.lm2:3896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3896)

  Источник: [dr_wav.h:1213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1213) · [Адаптер LMX: audio.lm2:3896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3896) · [dr_wav.h:1214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1214) · [Адаптер LMX: audio.lm2:3896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3896)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_678a7efe1fc214b3).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1214 (dr_wav: drwav_u8_to_s32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1214) · [Адаптер LMX: audio.lm2:3896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-3896)

- [`audio\drwav_uninit`](../../docs/core_catalog/bindings/audio.lm2#L4334)

  Деинициализирует данный object drwav.

  **Форма вызова [`drwav_uninit`](../../docs/core_catalog/bindings/audio.lm2#L4334):**

  ```lm2
  audio\dr_wav\drwav_uninit(input_pWav)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Используйте это только для object, инициализированных с помощью function drwav_init*() (drwav_init(), drwav_init_ex(), drwav_init_write(), drwav_init_write_sequential()).

  </details>

  **Реализация в заголовке:** [dr_wav.h:5903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5903) · [Адаптер LMX: audio.lm2:4328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4328)

  Источник: [dr_wav.h:1049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1049) · [Адаптер LMX: audio.lm2:4328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4328) · [dr_wav.h:1054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1054) · [Адаптер LMX: audio.lm2:4328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4328)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_ca3865903a08d756).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:1054 (dr_wav: drwav_uninit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1054) · [Адаптер LMX: audio.lm2:4328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4328)

- [`audio\drwav_version`](../../docs/core_catalog/bindings/audio.lm2#L4357)

  flag для передачи в drwav_init_ex() и т. д.

  **Форма вызова [`drwav_version`](../../docs/core_catalog/bindings/audio.lm2#L4357):**

  ```lm2
  audio\dr_wav\drwav_version(input_pMajor input_pMinor input_pRevision)
  ```

  **Реализация в заголовке:** [dr_wav.h:1492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1492) · [Адаптер LMX: audio.lm2:4350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4350)

  Источник: [dr_wav.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-290) · [Адаптер LMX: audio.lm2:4350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4350) · [dr_wav.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-294) · [Адаптер LMX: audio.lm2:4350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4350)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_4fc665aa28ce59d9).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:294 (dr_wav: drwav_version)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-294) · [Адаптер LMX: audio.lm2:4350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4350)

- [`audio\drwav_version_string`](../../docs/core_catalog/bindings/audio.lm2#L4247)

  **Форма вызова [`drwav_version_string`](../../docs/core_catalog/bindings/audio.lm2#L4247):**

  ```lm2
  audio\dr_wav\drwav_version_string()
  ```

  **Реализация в заголовке:** [dr_wav.h:1507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1507) · [Адаптер LMX: audio.lm2:4242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4242)

  Источник: [dr_wav.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-295) · [Адаптер LMX: audio.lm2:4242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4242)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_79e3a0ca719132df).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Исходник C: dr_wav.h:295 (dr_wav: drwav_version_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-295) · [Адаптер LMX: audio.lm2:4242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-4242)

<a id="example-capi_019ad58396e9b129"></a>
#### Пример на LMX · `drwav_bytes_to_s16`

В записи WAV два байта отсчёта идут от младшего к старшему. Прочитаем байты `34 12` в шестнадцатеричной записи.

```lm2
WaveSample:
    const: bytes :@audio\dr_wav\drwav_uint8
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

- [`audio\ma_default_vfs_init`](../../docs/core_catalog/bindings/audio.lm2#L44688)

  **Форма вызова [`ma_default_vfs_init`](../../docs/core_catalog/bindings/audio.lm2#L44688):**

  ```lm2
  audio\miniaudio\ma_default_vfs_init(input_pVFS input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [miniaudio.h:61959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-61959) · [Адаптер LMX: audio.lm2:44679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44679)

  Источник: [miniaudio.h:9927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9927) · [Адаптер LMX: audio.lm2:44679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44679) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [Адаптер LMX: audio.lm2:44679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44679)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_78b66bd9d107d0c0).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_vfs_close`](../../docs/core_catalog/bindings/audio.lm2#L49377)

  **Форма вызова [`ma_vfs_close`](../../docs/core_catalog/bindings/audio.lm2#L49377):**

  ```lm2
  audio\miniaudio\ma_vfs_close(input_pVFS input_file)
  ```

  <a id="worked-capi_deea74e2c4b8925c"></a>
  **Пример на LMX · `ma_vfs_close`**

  Последний звуковой блок прочитан. Закроем файл через ту же виртуальную файловую систему, которая его открыла.

  ```lm2
  CloseTrack:
      filesystem :@audio\miniaudio\ma_vfs
      file :audio\miniaudio\ma_vfs_file
      return: audio\miniaudio\ma_result
      run:
          return: audio\miniaudio\ma_vfs_close(filesystem file)
  ```

  Код 0 означает успех. Закрытый файл больше нельзя передавать на чтение.

  **Реализация в заголовке:** [miniaudio.h:61150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-61150) · [Адаптер LMX: audio.lm2:49369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49369)

  Источник: [miniaudio.h:9913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9913) · [Адаптер LMX: audio.lm2:49369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49369) · [miniaudio.h:61150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-61150) · [Адаптер LMX: audio.lm2:49369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49369)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_deea74e2c4b8925c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_vfs_info`](../../docs/core_catalog/bindings/audio.lm2#L49447)

  **Форма вызова [`ma_vfs_info`](../../docs/core_catalog/bindings/audio.lm2#L49447):**

  ```lm2
  audio\miniaudio\ma_vfs_info(input_pVFS input_file input_pInfo)
  ```

  **Реализация в заголовке:** [miniaudio.h:61251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-61251) · [Адаптер LMX: audio.lm2:49437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49437)

  Источник: [miniaudio.h:9918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9918) · [Адаптер LMX: audio.lm2:49437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49437) · [miniaudio.h:61251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-61251) · [Адаптер LMX: audio.lm2:49437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49437)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f05222c598e35c8f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_vfs_open`](../../docs/core_catalog/bindings/audio.lm2#L49225)

  **Форма вызова [`ma_vfs_open`](../../docs/core_catalog/bindings/audio.lm2#L49225):**

  ```lm2
  audio\miniaudio\ma_vfs_open(input_pVFS input_pFilePath input_openMode input_pFile)
  ```

  **Реализация в заголовке:** [miniaudio.h:61108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-61108) · [Адаптер LMX: audio.lm2:49212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49212)

  Источник: [miniaudio.h:9911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9911) · [Адаптер LMX: audio.lm2:49212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49212) · [miniaudio.h:61108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-61108) · [Адаптер LMX: audio.lm2:49212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49212)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_0bd70dd418dcc516).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_vfs_open_and_read_file`](../../docs/core_catalog/bindings/audio.lm2#L49307)

  **Форма вызова [`ma_vfs_open_and_read_file`](../../docs/core_catalog/bindings/audio.lm2#L49307):**

  ```lm2
  audio\miniaudio\ma_vfs_open_and_read_file(input_pVFS input_pFilePath input_ppData input_pSize input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [miniaudio.h:62116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-62116) · [Адаптер LMX: audio.lm2:49292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49292)

  Источник: [miniaudio.h:9919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9919) · [Адаптер LMX: audio.lm2:49292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49292) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [Адаптер LMX: audio.lm2:49292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49292)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_77ce59f72ce1ad2b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_vfs_open_w`](../../docs/core_catalog/bindings/audio.lm2#L49325)

  **Форма вызова [`ma_vfs_open_w`](../../docs/core_catalog/bindings/audio.lm2#L49325):**

  ```lm2
  audio\miniaudio\ma_vfs_open_w(input_pVFS input_pFilePath input_openMode input_pFile)
  ```

  **Реализация в заголовке:** [miniaudio.h:61129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-61129) · [Адаптер LMX: audio.lm2:49312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49312)

  Источник: [miniaudio.h:9912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9912) · [Адаптер LMX: audio.lm2:49312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49312) · [miniaudio.h:61129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-61129) · [Адаптер LMX: audio.lm2:49312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49312)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_9abf3cec4a6c7ab9).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_vfs_read`](../../docs/core_catalog/bindings/audio.lm2#L49432)

  **Форма вызова [`ma_vfs_read`](../../docs/core_catalog/bindings/audio.lm2#L49432):**

  ```lm2
  audio\miniaudio\ma_vfs_read(input_pVFS input_file input_pDst input_sizeInBytes input_pBytesRead)
  ```

  **Реализация в заголовке:** [miniaudio.h:61165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-61165) · [Адаптер LMX: audio.lm2:49418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49418)

  Источник: [miniaudio.h:9914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9914) · [Адаптер LMX: audio.lm2:49418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49418) · [miniaudio.h:61165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-61165) · [Адаптер LMX: audio.lm2:49418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49418)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_c3bc5073b5bff6e5).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_vfs_seek`](../../docs/core_catalog/bindings/audio.lm2#L49413)

  **Форма вызова [`ma_vfs_seek`](../../docs/core_catalog/bindings/audio.lm2#L49413):**

  ```lm2
  audio\miniaudio\ma_vfs_seek(input_pVFS input_file input_offset input_origin)
  ```

  **Реализация в заголовке:** [miniaudio.h:61215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-61215) · [Адаптер LMX: audio.lm2:49401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49401)

  Источник: [miniaudio.h:9916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9916) · [Адаптер LMX: audio.lm2:49401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49401) · [miniaudio.h:61215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-61215) · [Адаптер LMX: audio.lm2:49401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49401)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_e35fceaaf42b58c0).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_vfs_tell`](../../docs/core_catalog/bindings/audio.lm2#L49462)

  **Форма вызова [`ma_vfs_tell`](../../docs/core_catalog/bindings/audio.lm2#L49462):**

  ```lm2
  audio\miniaudio\ma_vfs_tell(input_pVFS input_file input_pCursor)
  ```

  **Реализация в заголовке:** [miniaudio.h:61230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-61230) · [Адаптер LMX: audio.lm2:49452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49452)

  Источник: [miniaudio.h:9917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9917) · [Адаптер LMX: audio.lm2:49452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49452) · [miniaudio.h:61230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-61230) · [Адаптер LMX: audio.lm2:49452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49452)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_98263fe2cefc4ba3).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_vfs_write`](../../docs/core_catalog/bindings/audio.lm2#L49396)

  **Форма вызова [`ma_vfs_write`](../../docs/core_catalog/bindings/audio.lm2#L49396):**

  ```lm2
  audio\miniaudio\ma_vfs_write(input_pVFS input_file input_pSrc input_sizeInBytes input_pBytesWritten)
  ```

  **Реализация в заголовке:** [miniaudio.h:61196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-61196) · [Адаптер LMX: audio.lm2:49382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49382)

  Источник: [miniaudio.h:9915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-9915) · [Адаптер LMX: audio.lm2:49382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49382) · [miniaudio.h:61196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-61196) · [Адаптер LMX: audio.lm2:49382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49382)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_3774d5b3b896801e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
