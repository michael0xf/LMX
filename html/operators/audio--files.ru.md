# Файлы, контейнеры и позиционирование

Файлы, контейнеры и позиционирование — библиотеки dr_wav и miniaudio.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio`.

Файловый интерфейс управляет контейнером и положением чтения. Для звуковых данных длина и позиция часто выражаются в PCM-кадрах; байтовые операции работают с самим контейнером. Открытый файл закрывается после завершения чтения или записи.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| dr_wav | [Справка](../../docs/core_catalog/bindings/media_dr_wav.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L2886) | Чтение и запись WAV и преобразование упакованных отсчётов независимо от порядка байтов платформы. |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L40077) | Создание аудиоустройств и обработка PCM с явным владением. |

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

- [`audio\drwav_alaw_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4298)

  function низкого уровня для преобразования выборок по закону A в выборки с плавающей запятой IEEE 32-bit.

  **Форма вызова [`drwav_alaw_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4298):**

  ```lm2
  audio\dr_wav\drwav_alaw_to_f32(input_pOut input_pIn input_sampleCount)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [dr_wav.h:7689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7689)

  Источник: [dr_wav.h:1193](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1193) · [dr_wav.h:1194](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1194)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_50ba181697b2e286).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_alaw_to_f32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1194)

- [`audio\drwav_alaw_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L3939)

  function низкого уровня для преобразования выборок A-law в подписанные 16-битные выборки PCM.

  **Форма вызова [`drwav_alaw_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L3939):**

  ```lm2
  audio\dr_wav\drwav_alaw_to_s16(input_pOut input_pIn input_sampleCount)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [dr_wav.h:7258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7258)

  Источник: [dr_wav.h:1158](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1158) · [dr_wav.h:1159](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1159)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_ab16f5d45c205097).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_alaw_to_s16](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1159)

- [`audio\drwav_alaw_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4020)

  function низкого уровня для преобразования выборок A-law в подписанные 32-битные выборки PCM.

  **Форма вызова [`drwav_alaw_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4020):**

  ```lm2
  audio\dr_wav\drwav_alaw_to_s32(input_pOut input_pIn input_sampleCount)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [dr_wav.h:8137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8137)

  Источник: [dr_wav.h:1228](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1228) · [dr_wav.h:1229](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1229)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_f88f3b8907790d75).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_alaw_to_s32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1229)

- [`audio\drwav_bytes_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4407)

  **Форма вызова [`drwav_bytes_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4407):**

  ```lm2
  audio\dr_wav\drwav_bytes_to_f32(input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [dr_wav.h:8594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8594)

  Источник: [dr_wav.h:1337](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1337) · [dr_wav.h:1330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1330)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_a879fc2356f232b2).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_bytes_to_f32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1337)

- [`audio\drwav_bytes_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L4352)

  **Форма вызова [`drwav_bytes_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L4352):**

  ```lm2
  audio\dr_wav\drwav_bytes_to_s16(input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [dr_wav.h:8584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8584)

  Источник: [dr_wav.h:1332](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1332) · [dr_wav.h:1330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1330)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_019ad58396e9b129).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_bytes_to_s16](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1332)

- [`audio\drwav_bytes_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4361)

  **Форма вызова [`drwav_bytes_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4361):**

  ```lm2
  audio\dr_wav\drwav_bytes_to_s32(input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [dr_wav.h:8605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8605)

  Источник: [dr_wav.h:1334](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1334) · [dr_wav.h:1330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1330)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_d3ac8e0380cf3b81).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_bytes_to_s32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1334)

- [`audio\drwav_bytes_to_s64`](../../docs/core_catalog/bindings/audio.lm2#L4370)

  **Форма вызова [`drwav_bytes_to_s64`](../../docs/core_catalog/bindings/audio.lm2#L4370):**

  ```lm2
  audio\dr_wav\drwav_bytes_to_s64(input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [dr_wav.h:8617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8617)

  Источник: [dr_wav.h:1336](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1336) · [dr_wav.h:1330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1330)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_282be5d5b487e620).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_bytes_to_s64](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1336)

- [`audio\drwav_bytes_to_u16`](../../docs/core_catalog/bindings/audio.lm2#L4380)

  Преобразует byte из stream WAV в размерный type с собственным порядком byte.

  **Форма вызова [`drwav_bytes_to_u16`](../../docs/core_catalog/bindings/audio.lm2#L4380):**

  ```lm2
  audio\dr_wav\drwav_bytes_to_u16(input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [dr_wav.h:8579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8579)

  Источник: [dr_wav.h:1330](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1330) · [dr_wav.h:1331](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1331)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_2a94760335a88863).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_bytes_to_u16](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1331)

- [`audio\drwav_bytes_to_u32`](../../docs/core_catalog/bindings/audio.lm2#L4389)

  **Форма вызова [`drwav_bytes_to_u32`](../../docs/core_catalog/bindings/audio.lm2#L4389):**

  ```lm2
  audio\dr_wav\drwav_bytes_to_u32(input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [dr_wav.h:8589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8589)

  Источник: [dr_wav.h:1333](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1333) · [dr_wav.h:1330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1330)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_b21078314434359a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_bytes_to_u32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1333)

- [`audio\drwav_bytes_to_u64`](../../docs/core_catalog/bindings/audio.lm2#L4398)

  **Форма вызова [`drwav_bytes_to_u64`](../../docs/core_catalog/bindings/audio.lm2#L4398):**

  ```lm2
  audio\dr_wav\drwav_bytes_to_u64(input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [dr_wav.h:8610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8610)

  Источник: [dr_wav.h:1335](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1335) · [dr_wav.h:1330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L1330)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_a30e011ce2be5874).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_bytes_to_u64](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1335)

- [`audio\drwav_f32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L3911)

  function низкого уровня для преобразования выборок с плавающей запятой IEEE 32-bit в выборки 16-bit PCM со знаком.

  **Форма вызова [`drwav_f32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L3911):**

  ```lm2
  audio\dr_wav\drwav_f32_to_s16(input_pOut input_pIn input_sampleCount)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [dr_wav.h:7224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7224)

  Источник: [dr_wav.h:1152](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1152) · [dr_wav.h:1153](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1153)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_5cb3d4533bf79bda).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_f32_to_s16](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1153)

- [`audio\drwav_f32_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L3992)

  function низкого уровня для преобразования выборок с плавающей запятой IEEE 32-bit в выборки 32-bit PCM со знаком.

  **Форма вызова [`drwav_f32_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L3992):**

  ```lm2
  audio\dr_wav\drwav_f32_to_s32(input_pOut input_pIn input_sampleCount)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [dr_wav.h:8103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8103)

  Источник: [dr_wav.h:1222](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1222) · [dr_wav.h:1223](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1223)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_57774f7e9170ec67).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_f32_to_s32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1223)

- [`audio\drwav_f64_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4256)

  function низкого уровня для преобразования выборок с плавающей запятой IEEE 64-bit в выборки с плавающей запятой IEEE 32-bit.

  **Форма вызова [`drwav_f64_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4256):**

  ```lm2
  audio\dr_wav\drwav_f64_to_f32(input_pOut input_pIn input_sampleCount)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [dr_wav.h:7676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7676)

  Источник: [dr_wav.h:1190](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1190) · [dr_wav.h:1191](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1191)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_489b6061adc0fe7f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_f64_to_f32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1191)

- [`audio\drwav_f64_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L3897)

  function низкого уровня для преобразования выборок с плавающей запятой IEEE 64-bit в выборки 16-bit PCM со знаком.

  **Форма вызова [`drwav_f64_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L3897):**

  ```lm2
  audio\dr_wav\drwav_f64_to_s16(input_pOut input_pIn input_sampleCount)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [dr_wav.h:7241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7241)

  Источник: [dr_wav.h:1155](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1155) · [dr_wav.h:1156](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1156)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_68c40252bc7395a7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_f64_to_s16](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1156)

- [`audio\drwav_f64_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L3978)

  function низкого уровня для преобразования выборок с плавающей запятой IEEE 64-bit в выборки 32-bit PCM со знаком.

  **Форма вызова [`drwav_f64_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L3978):**

  ```lm2
  audio\dr_wav\drwav_f64_to_s32(input_pOut input_pIn input_sampleCount)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [dr_wav.h:8120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8120)

  Источник: [dr_wav.h:1225](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1225) · [dr_wav.h:1226](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1226)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_d1769036ef2fabe2).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_f64_to_s32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1226)

- [`audio\drwav_fmt_get_format`](../../docs/core_catalog/bindings/audio.lm2#L4342)

  **Форма вызова [`drwav_fmt_get_format`](../../docs/core_catalog/bindings/audio.lm2#L4342):**

  ```lm2
  audio\dr_wav\drwav_fmt_get_format(input_pFMT)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [dr_wav.h:3157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-3157)

  Источник: [dr_wav.h:381](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L381) · [dr_wav.h:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L381)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_889c7ea4839bccac).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_fmt_get_format](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L381)

- [`audio\drwav_fourcc_equal`](../../docs/core_catalog/bindings/audio.lm2#L3395)

  Сравнивает четырехсимвольный код с целью проверки type фрагмента RIFF.

  **Форма вызова [`drwav_fourcc_equal`](../../docs/core_catalog/bindings/audio.lm2#L3395):**

  ```lm2
  audio\dr_wav\drwav_fourcc_equal(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [dr_wav.h:8635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8635)

  Источник: [dr_wav.h:1342](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1342) · [dr_wav.h:1343](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1343)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_001fdb51ec9c13d9).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_fourcc_equal](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1343)

- [`audio\drwav_free`](../../docs/core_catalog/bindings/audio.lm2#L3364)

  Освобождает данные, которые были выделены внутри dr_wav.

  **Форма вызова [`drwav_free`](../../docs/core_catalog/bindings/audio.lm2#L3364):**

  ```lm2
  audio\dr_wav\drwav_free(input_p input_pAllocationCallbacks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [dr_wav.h:8570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8570)

  Источник: [dr_wav.h:1327](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1327) · [dr_wav.h:1328](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1328)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_4a4b1f85831acf7e).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_free](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1328)

- [`audio\drwav_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L4142)

  Получает текущую позицию чтения в frame PCM.

  **Форма вызова [`drwav_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L4142):**

  ```lm2
  audio\dr_wav\drwav_get_cursor_in_pcm_frames(input_pWav input_pCursor)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [dr_wav.h:6252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-6252)

  Источник: [dr_wav.h:1097](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1097) · [dr_wav.h:1100](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1100)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_68d4c98938a7aa04).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_get_cursor_in_pcm_frames](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1100)

- [`audio\drwav_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L4154)

  Получает длину файла.

  **Форма вызова [`drwav_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L4154):**

  ```lm2
  audio\dr_wav\drwav_get_length_in_pcm_frames(input_pWav input_pLength)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [dr_wav.h:6269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-6269)

  Источник: [dr_wav.h:1102](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1102) · [dr_wav.h:1105](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1105)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_f215a85078f5a346).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_get_length_in_pcm_frames](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1105)

- [`audio\drwav_guid_equal`](../../docs/core_catalog/bindings/audio.lm2#L2967)

  Сравнивает GUID с целью проверки type чанка Wave64.

  **Форма вызова [`drwav_guid_equal`](../../docs/core_catalog/bindings/audio.lm2#L2967):**

  ```lm2
  audio\dr_wav\drwav_guid_equal(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [dr_wav.h:8623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8623)

  Источник: [dr_wav.h:1339](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1339) · [dr_wav.h:1340](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1340)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_38e735d69d31ee59).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_guid_equal](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1340)

- [`audio\drwav_init`](../../docs/core_catalog/bindings/audio.lm2#L3725)

  Инициализирует предварительно выделенный object drwav для чтения.

  **Форма вызова [`drwav_init`](../../docs/core_catalog/bindings/audio.lm2#L3725):**

  ```lm2
  audio\dr_wav\drwav_init(input_pWav input_onRead input_onSeek input_onTell input_pUserData input_pAllocationCallbacks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [dr_wav.h:4019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-4019)

  Источник: [dr_wav.h:967](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L967) · [dr_wav.h:996](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L996)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_bf92eed806b5b001).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_init](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L996)

- [`audio\drwav_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L3682)

  **Форма вызова [`drwav_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L3682):**

  ```lm2
  audio\dr_wav\drwav_init_ex(input_pWav input_onRead input_onSeek input_onTell input_onChunk input_pReadSeekTellUserData input_pChunkUserData input_flags input_pAllocationCallbacks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [dr_wav.h:4024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-4024)

  Источник: [dr_wav.h:997](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L997) · [dr_wav.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L290)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_664a01799b441110).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_init_ex](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L997)

- [`audio\drwav_init_file`](../../docs/core_catalog/bindings/audio.lm2#L3446)

  Помощник для инициализации волнового файла для чтения с помощью stdio.

  **Форма вызова [`drwav_init_file`](../../docs/core_catalog/bindings/audio.lm2#L3446):**

  ```lm2
  audio\dr_wav\drwav_init_file(input_pWav input_filename input_pAllocationCallbacks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [dr_wav.h:5459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5459)

  Источник: [dr_wav.h:1240](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1240) · [dr_wav.h:1247](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1247)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_1d78958808f43284).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_init_file](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1247)

- [`audio\drwav_init_file_ex`](../../docs/core_catalog/bindings/audio.lm2#L3415)

  **Форма вызова [`drwav_init_file_ex`](../../docs/core_catalog/bindings/audio.lm2#L3415):**

  ```lm2
  audio\dr_wav\drwav_init_file_ex(input_pWav input_filename input_onChunk input_pChunkUserData input_flags input_pAllocationCallbacks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [dr_wav.h:5484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5484)

  Источник: [dr_wav.h:1248](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1248) · [dr_wav.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L290)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_bdb4ba251bae1f39).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_init_file_ex](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1248)

- [`audio\drwav_init_file_ex_w`](../../docs/core_catalog/bindings/audio.lm2#L3575)

  **Форма вызова [`drwav_init_file_ex_w`](../../docs/core_catalog/bindings/audio.lm2#L3575):**

  ```lm2
  audio\dr_wav\drwav_init_file_ex_w(input_pWav input_filename input_onChunk input_pChunkUserData input_flags input_pAllocationCallbacks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [dr_wav.h:5501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5501)

  Источник: [dr_wav.h:1250](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1250) · [dr_wav.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L290)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_0dbcb2b914e434eb).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_init_file_ex_w](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1250)

- [`audio\drwav_init_file_w`](../../docs/core_catalog/bindings/audio.lm2#L3605)

  **Форма вызова [`drwav_init_file_w`](../../docs/core_catalog/bindings/audio.lm2#L3605):**

  ```lm2
  audio\dr_wav\drwav_init_file_w(input_pWav input_filename input_pAllocationCallbacks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [dr_wav.h:5496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5496)

  Источник: [dr_wav.h:1249](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1249)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_ae6952e90e5b4c19).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_init_file_w](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1249)

- [`audio\drwav_init_file_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L3431)

  **Форма вызова [`drwav_init_file_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L3431):**

  ```lm2
  audio\dr_wav\drwav_init_file_with_metadata(input_pWav input_filename input_flags input_pAllocationCallbacks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [dr_wav.h:5513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5513)

  Источник: [dr_wav.h:1251](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1251) · [dr_wav.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L290)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_2f4312725931e61f).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_init_file_with_metadata](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1251)

- [`audio\drwav_init_file_with_metadata_w`](../../docs/core_catalog/bindings/audio.lm2#L3591)

  **Форма вызова [`drwav_init_file_with_metadata_w`](../../docs/core_catalog/bindings/audio.lm2#L3591):**

  ```lm2
  audio\dr_wav\drwav_init_file_with_metadata_w(input_pWav input_filename input_flags input_pAllocationCallbacks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [dr_wav.h:5525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5525)

  Источник: [dr_wav.h:1252](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1252) · [dr_wav.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L290)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_bc9efb2203fd2538).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_init_file_with_metadata_w](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1252)

- [`audio\drwav_init_memory`](../../docs/core_catalog/bindings/audio.lm2#L3555)

  Помощник для инициализации loader из заранее выделенного buffer memory.

  **Форма вызова [`drwav_init_memory`](../../docs/core_catalog/bindings/audio.lm2#L3555):**

  ```lm2
  audio\dr_wav\drwav_init_memory(input_pWav input_data input_dataSize input_pAllocationCallbacks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [dr_wav.h:5759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5759)

  Источник: [dr_wav.h:1270](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1270) · [dr_wav.h:1278](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1278)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_6ed06742887fccb8).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_init_memory](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1278)

- [`audio\drwav_init_memory_ex`](../../docs/core_catalog/bindings/audio.lm2#L3520)

  **Форма вызова [`drwav_init_memory_ex`](../../docs/core_catalog/bindings/audio.lm2#L3520):**

  ```lm2
  audio\dr_wav\drwav_init_memory_ex(input_pWav input_data input_dataSize input_onChunk input_pChunkUserData input_flags input_pAllocationCallbacks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [dr_wav.h:5764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5764)

  Источник: [dr_wav.h:1279](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1279) · [dr_wav.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L290)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_9bb5d557a237e455).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_init_memory_ex](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1279)

- [`audio\drwav_init_memory_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L3538)

  **Форма вызова [`drwav_init_memory_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L3538):**

  ```lm2
  audio\dr_wav\drwav_init_memory_with_metadata(input_pWav input_data input_dataSize input_flags input_pAllocationCallbacks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [dr_wav.h:5781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5781)

  Источник: [dr_wav.h:1280](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1280) · [dr_wav.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L290)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_f3e6635e89d45395).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_init_memory_with_metadata](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1280)

- [`audio\drwav_init_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L3704)

  **Форма вызова [`drwav_init_with_metadata`](../../docs/core_catalog/bindings/audio.lm2#L3704):**

  ```lm2
  audio\dr_wav\drwav_init_with_metadata(input_pWav input_onRead input_onSeek input_onTell input_pUserData input_flags input_pAllocationCallbacks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [dr_wav.h:4033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-4033)

  Источник: [dr_wav.h:998](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L998) · [dr_wav.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h#L290)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_a4d5473131f1a8f2).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_init_with_metadata](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L998)

- [`audio\drwav_mulaw_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4306)

  function низкого уровня для преобразования выборок U-law в выборки IEEE 32-bit с плавающей запятой.

  **Форма вызова [`drwav_mulaw_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4306):**

  ```lm2
  audio\dr_wav\drwav_mulaw_to_f32(input_pOut input_pIn input_sampleCount)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [dr_wav.h:7702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7702)

  Источник: [dr_wav.h:1196](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1196) · [dr_wav.h:1197](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1197)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_d109876f7a7ed32f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_mulaw_to_f32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1197)

- [`audio\drwav_mulaw_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L3947)

  function низкого уровня для преобразования выборок U-law в подписанные 16-битные выборки PCM.

  **Форма вызова [`drwav_mulaw_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L3947):**

  ```lm2
  audio\dr_wav\drwav_mulaw_to_s16(input_pOut input_pIn input_sampleCount)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [dr_wav.h:7266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7266)

  Источник: [dr_wav.h:1161](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1161) · [dr_wav.h:1162](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1162)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_76893a747d24d299).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_mulaw_to_s16](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1162)

- [`audio\drwav_mulaw_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4028)

  function низкого уровня для преобразования выборок U-law в подписанные 32-битные выборки PCM.

  **Форма вызова [`drwav_mulaw_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4028):**

  ```lm2
  audio\dr_wav\drwav_mulaw_to_s32(input_pOut input_pIn input_sampleCount)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [dr_wav.h:8150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8150)

  Источник: [dr_wav.h:1231](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1231) · [dr_wav.h:1232](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1232)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_aa01665184b3d8e7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_mulaw_to_s32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1232)

- [`audio\drwav_s16_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4270)

  function низкого уровня для преобразования signed 16-битных выборок PCM в IEEE 32-bit выборки с плавающей запятой.

  **Форма вызова [`drwav_s16_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4270):**

  ```lm2
  audio\dr_wav\drwav_s16_to_f32(input_pOut input_pIn input_sampleCount)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [dr_wav.h:7638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7638)

  Источник: [dr_wav.h:1181](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1181) · [dr_wav.h:1182](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1182)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_ce6ed1c6f5da1a71).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_s16_to_f32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1182)

- [`audio\drwav_s16_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4006)

  function низкого уровня для преобразования signed 16-битных выборок PCM в подписанные 32-битовые выборки PCM.

  **Форма вызова [`drwav_s16_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4006):**

  ```lm2
  audio\dr_wav\drwav_s16_to_s32(input_pOut input_pIn input_sampleCount)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [dr_wav.h:8077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8077)

  Источник: [dr_wav.h:1216](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1216) · [dr_wav.h:1217](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1217)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_ff26cbd7a1b69c77).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_s16_to_s32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1217)

- [`audio\drwav_s24_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4315)

  function низкого уровня для преобразования упакованных образцов 24-bit PCM в собственном byte order в образцы IEEE 32-bit с плавающей запятой.

  **Форма вызова [`drwav_s24_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4315):**

  ```lm2
  audio\dr_wav\drwav_s24_to_f32(input_pOut input_pIn input_sampleCount)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [dr_wav.h:7651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7651)

  Источник: [dr_wav.h:1184](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1184) · [dr_wav.h:1185](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1185)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_d58252c9ef3ae40e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_s24_to_f32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1185)

- [`audio\drwav_s24_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L3956)

  function низкого уровня для преобразования упакованных образцов 24-bit PCM в собственном byte order в образцы 16-bit PCM со знаком.

  **Форма вызова [`drwav_s24_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L3956):**

  ```lm2
  audio\dr_wav\drwav_s24_to_s16(input_pOut input_pIn input_sampleCount)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [dr_wav.h:7205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7205)

  Источник: [dr_wav.h:1146](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1146) · [dr_wav.h:1147](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1147)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_9ad4e033e44ef42a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_s24_to_s16](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1147)

- [`audio\drwav_s24_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4037)

  function низкого уровня для преобразования упакованных образцов 24-bit PCM в собственном byte order в образцы 32-bit PCM со знаком.

  **Форма вызова [`drwav_s24_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4037):**

  ```lm2
  audio\dr_wav\drwav_s24_to_s32(input_pOut input_pIn input_sampleCount)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [dr_wav.h:8090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8090)

  Источник: [dr_wav.h:1219](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1219) · [dr_wav.h:1220](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1220)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_bd1512e94bf85461).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_s24_to_s32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1220)

- [`audio\drwav_s32_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4284)

  function низкого уровня для преобразования signed 32-битных выборок PCM в IEEE 32-bit выборки с плавающей запятой.

  **Форма вызова [`drwav_s32_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4284):**

  ```lm2
  audio\dr_wav\drwav_s32_to_f32(input_pOut input_pIn input_sampleCount)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [dr_wav.h:7664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7664)

  Источник: [dr_wav.h:1187](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1187) · [dr_wav.h:1188](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1188)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_5455c8aeab8280ee).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_s32_to_f32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1188)

- [`audio\drwav_s32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L3925)

  function низкого уровня для преобразования signed 32-битных выборок PCM в подписанные 16-битовые выборки PCM.

  **Форма вызова [`drwav_s32_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L3925):**

  ```lm2
  audio\dr_wav\drwav_s32_to_s16(input_pOut input_pIn input_sampleCount)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [dr_wav.h:7213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7213)

  Источник: [dr_wav.h:1149](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1149) · [dr_wav.h:1150](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1150)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_10f3c5c600bbb7b1).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_s32_to_s16](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1150)

- [`audio\drwav_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L3738)

  Ищет заданный frame PCM.

  **Форма вызова [`drwav_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L3738):**

  ```lm2
  audio\dr_wav\drwav_seek_to_pcm_frame(input_pWav input_targetFrameIndex)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [dr_wav.h:6144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-6144)

  Источник: [dr_wav.h:1090](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1090) · [dr_wav.h:1095](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1095)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_820ca0f0465b43c5).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_seek_to_pcm_frame](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1095)

- [`audio\drwav_take_ownership_of_metadata`](../../docs/core_catalog/bindings/audio.lm2#L4429)

  Возьмите на себя ответственность за object метаданных, которые были выделены с помощью одного из вызовов function init_with_metadata(). function init_with_metdata выполняют выделение одной heap для этих метаданных.

  **Форма вызова [`drwav_take_ownership_of_metadata`](../../docs/core_catalog/bindings/audio.lm2#L4429):**

  ```lm2
  audio\dr_wav\drwav_take_ownership_of_metadata(input_pWav)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [dr_wav.h:4042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-4042)

  Источник: [dr_wav.h:1040](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1040) · [dr_wav.h:1047](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1047)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_4871cdaee08a9380).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_take_ownership_of_metadata](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1047)

- [`audio\drwav_u8_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4323)

  function низкого уровня для преобразования unsigned выборок 8-bit PCM в выборки с плавающей запятой IEEE 32-bit.

  **Форма вызова [`drwav_u8_to_f32`](../../docs/core_catalog/bindings/audio.lm2#L4323):**

  ```lm2
  audio\dr_wav\drwav_u8_to_f32(input_pOut input_pIn input_sampleCount)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [dr_wav.h:7625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7625)

  Источник: [dr_wav.h:1178](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1178) · [dr_wav.h:1179](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1179)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_f698380d4dca2a05).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_u8_to_f32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1179)

- [`audio\drwav_u8_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L3964)

  function низкого уровня для преобразования unsigned 8-битных выборок PCM в signed 16-битовые выборки PCM.

  **Форма вызова [`drwav_u8_to_s16`](../../docs/core_catalog/bindings/audio.lm2#L3964):**

  ```lm2
  audio\dr_wav\drwav_u8_to_s16(input_pOut input_pIn input_sampleCount)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [dr_wav.h:7184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-7184)

  Источник: [dr_wav.h:1143](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1143) · [dr_wav.h:1144](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1144)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_409274b761970e24).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_u8_to_s16](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1144)

- [`audio\drwav_u8_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4045)

  function низкого уровня для преобразования unsigned 8-битных выборок PCM в signed 32-битовые выборки PCM.

  **Форма вызова [`drwav_u8_to_s32`](../../docs/core_catalog/bindings/audio.lm2#L4045):**

  ```lm2
  audio\dr_wav\drwav_u8_to_s32(input_pOut input_pIn input_sampleCount)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [dr_wav.h:8064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-8064)

  Источник: [dr_wav.h:1213](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1213) · [dr_wav.h:1214](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1214)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_678a7efe1fc214b3).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_u8_to_s32](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1214)

- [`audio\drwav_uninit`](../../docs/core_catalog/bindings/audio.lm2#L4418)

  Деинициализирует данный object drwav.

  **Форма вызова [`drwav_uninit`](../../docs/core_catalog/bindings/audio.lm2#L4418):**

  ```lm2
  audio\dr_wav\drwav_uninit(input_pWav)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [dr_wav.h:5903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-5903)

  Источник: [dr_wav.h:1049](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1049) · [dr_wav.h:1054](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1054)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_ca3865903a08d756).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_uninit](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L1054)

- [`audio\drwav_version`](../../docs/core_catalog/bindings/audio.lm2#L4443)

  flag для передачи в drwav_init_ex() и т. д.

  **Форма вызова [`drwav_version`](../../docs/core_catalog/bindings/audio.lm2#L4443):**

  ```lm2
  audio\dr_wav\drwav_version(input_pMajor input_pMinor input_pRevision)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [dr_wav.h:1492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1492)

  Источник: [dr_wav.h:290](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L290) · [dr_wav.h:294](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L294)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_4fc665aa28ce59d9).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_version](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L294)

- [`audio\drwav_version_string`](../../docs/core_catalog/bindings/audio.lm2#L4332)

  **Форма вызова [`drwav_version_string`](../../docs/core_catalog/bindings/audio.lm2#L4332):**

  ```lm2
  audio\dr_wav\drwav_version_string()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [dr_wav.h:1507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdr_libs%2Fdr_wav.h&lang=ru#line-1507)

  Источник: [dr_wav.h:295](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L295)

  [Полная справка](../../docs/core_catalog/bindings/help/media_dr_wav.ru.md#method-capi_79e3a0ca719132df).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: WAV](https://ru.wikipedia.org/wiki/WAV) · [Репозиторий: dr_wav: drwav_version_string](https://github.com/mackron/dr_libs/blob/e381981afa52800b9a3864df548353ff67252fbc/dr_wav.h#L295)

<a id="example-capi_019ad58396e9b129"></a>
#### Шаблон вызова: `audio\drwav_bytes_to_s16`

Преобразование байтов [52,18] в знаковый отсчёт 4660 (0x1234).

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        @audio\dr_wav\const_drwav_uint8: data
        return: audio\dr_wav\drwav_int16
        run:
            return: audio\drwav_bytes_to_s16(data)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `data` | Two readable uint8_t bytes [52,18], least significant byte first. |

Проверка ожидает нативный результат: `4660`.

[Пример LMX](../../docs/core_catalog/bindings/media_dr_wav.help.lm2#L46) · [Проверка LMX](../../docs/core_catalog/bindings/media_dr_wav.help.lm2#L59)

Статус исполнения проверок: `NOT_RUN`.

<a id="family-audio-file"></a>
### Чтение файлов и виртуальный ввод-вывод

| Аргументы | Назначение и использование |
| --- | --- |
| `pVFS`, `file`, `pFile`, `pFilePath`, `openMode` | Интерфейс виртуального ввода-вывода, открытый файл либо место для его handle, путь и режим открытия. |
| `pDst`, `pSrc`, `sizeInBytes`, `pBytesRead`, `pBytesWritten` | Буфер чтения/записи, запрошенный размер в байтах и фактически переданное число байтов. |
| `offset`, `origin`, `pCursor` | Смещение в байтах, точка отсчёта для seek и место для текущей позиции. |
| `ppData`, `pSize`, `pInfo` | Результат чтения всего файла, его размер либо сведения о файле. |

- [`audio\ma_default_vfs_init`](../../docs/core_catalog/bindings/audio.lm2#L47780)

  **Форма вызова [`ma_default_vfs_init`](../../docs/core_catalog/bindings/audio.lm2#L47780):**

  ```lm2
  audio\miniaudio\ma_default_vfs_init(input_pVFS input_pAllocationCallbacks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [miniaudio.h:61959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-61959)

  Источник: [miniaudio.h:9927](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9927) · [miniaudio.h:4379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4379)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_78b66bd9d107d0c0).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_vfs_close`](../../docs/core_catalog/bindings/audio.lm2#L52228)

  **Форма вызова [`ma_vfs_close`](../../docs/core_catalog/bindings/audio.lm2#L52228):**

  ```lm2
  audio\miniaudio\ma_vfs_close(input_pVFS input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [miniaudio.h:61150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-61150)

  Источник: [miniaudio.h:9913](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9913) · [miniaudio.h:61150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L61150)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_deea74e2c4b8925c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_vfs_info`](../../docs/core_catalog/bindings/audio.lm2#L52294)

  **Форма вызова [`ma_vfs_info`](../../docs/core_catalog/bindings/audio.lm2#L52294):**

  ```lm2
  audio\miniaudio\ma_vfs_info(input_pVFS input_file input_pInfo)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [miniaudio.h:61251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-61251)

  Источник: [miniaudio.h:9918](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9918) · [miniaudio.h:61251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L61251)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f05222c598e35c8f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_vfs_open`](../../docs/core_catalog/bindings/audio.lm2#L52087)

  **Форма вызова [`ma_vfs_open`](../../docs/core_catalog/bindings/audio.lm2#L52087):**

  ```lm2
  audio\miniaudio\ma_vfs_open(input_pVFS input_pFilePath input_openMode input_pFile)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [miniaudio.h:61108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-61108)

  Источник: [miniaudio.h:9911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9911) · [miniaudio.h:61108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L61108)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_0bd70dd418dcc516).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_vfs_open_and_read_file`](../../docs/core_catalog/bindings/audio.lm2#L52164)

  **Форма вызова [`ma_vfs_open_and_read_file`](../../docs/core_catalog/bindings/audio.lm2#L52164):**

  ```lm2
  audio\miniaudio\ma_vfs_open_and_read_file(input_pVFS input_pFilePath input_ppData input_pSize input_pAllocationCallbacks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [miniaudio.h:62116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-62116)

  Источник: [miniaudio.h:9919](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9919) · [miniaudio.h:4379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L4379)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_77ce59f72ce1ad2b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_vfs_open_w`](../../docs/core_catalog/bindings/audio.lm2#L52180)

  **Форма вызова [`ma_vfs_open_w`](../../docs/core_catalog/bindings/audio.lm2#L52180):**

  ```lm2
  audio\miniaudio\ma_vfs_open_w(input_pVFS input_pFilePath input_openMode input_pFile)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [miniaudio.h:61129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-61129)

  Источник: [miniaudio.h:9912](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9912) · [miniaudio.h:61129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L61129)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_9abf3cec4a6c7ab9).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_vfs_read`](../../docs/core_catalog/bindings/audio.lm2#L52280)

  **Форма вызова [`ma_vfs_read`](../../docs/core_catalog/bindings/audio.lm2#L52280):**

  ```lm2
  audio\miniaudio\ma_vfs_read(input_pVFS input_file input_pDst input_sizeInBytes input_pBytesRead)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [miniaudio.h:61165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-61165)

  Источник: [miniaudio.h:9914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9914) · [miniaudio.h:61165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L61165)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_c3bc5073b5bff6e5).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_vfs_seek`](../../docs/core_catalog/bindings/audio.lm2#L52262)

  **Форма вызова [`ma_vfs_seek`](../../docs/core_catalog/bindings/audio.lm2#L52262):**

  ```lm2
  audio\miniaudio\ma_vfs_seek(input_pVFS input_file input_offset input_origin)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [miniaudio.h:61215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-61215)

  Источник: [miniaudio.h:9916](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9916) · [miniaudio.h:61215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L61215)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_e35fceaaf42b58c0).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_vfs_tell`](../../docs/core_catalog/bindings/audio.lm2#L52308)

  **Форма вызова [`ma_vfs_tell`](../../docs/core_catalog/bindings/audio.lm2#L52308):**

  ```lm2
  audio\miniaudio\ma_vfs_tell(input_pVFS input_file input_pCursor)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [miniaudio.h:61230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-61230)

  Источник: [miniaudio.h:9917](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9917) · [miniaudio.h:61230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L61230)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_98263fe2cefc4ba3).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_vfs_write`](../../docs/core_catalog/bindings/audio.lm2#L52246)

  **Форма вызова [`ma_vfs_write`](../../docs/core_catalog/bindings/audio.lm2#L52246):**

  ```lm2
  audio\miniaudio\ma_vfs_write(input_pVFS input_file input_pSrc input_sizeInBytes input_pBytesWritten)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [miniaudio.h:61196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-61196)

  Источник: [miniaudio.h:9915](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L9915) · [miniaudio.h:61196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h#L61196)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_3774d5b3b896801e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
