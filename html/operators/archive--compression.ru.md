# Сжатие

Сжатие — библиотеки heatshrink, LZ4, LZMA SDK, miniz, zlib и Zstandard.

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `archive`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LZMA SDK | [Справка](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L3224) | Кодирование LZMA/LZMA2, архивные операции и контрольные суммы. |
| Zstandard | [Справка](../../docs/core_catalog/bindings/archives_zstd.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L13903) | Быстрое сжатие без потерь с однократными и потоковыми операциями. |
| zlib | [Справка](../../docs/core_catalog/bindings/base_zlib.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_zlib.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L12291) | Сжатие DEFLATE/zlib, контрольные суммы и потоковое состояние. |
| heatshrink | [Справка](../../docs/core_catalog/bindings/storage_extra_heatshrink.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/storage_extra_heatshrink.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L12) | Потоковое сжатие для ограниченных систем с состояниями sink, poll и finish. |
| LZ4 | [Справка](../../docs/core_catalog/bindings/systems_lz4.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L991) | Быстрое сжатие блоков без потерь. |
| miniz | [Справка](../../docs/core_catalog/bindings/systems_miniz.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L8557) | Deflate, zlib-совместимое сжатие, ZIP и самостоятельные операции контрольных сумм. |

<a id="purpose-compression"></a>
## Сжатие

Однократное сжатие обрабатывает готовый буфер; потоковое — последовательность порций с сохранением контекста. Размер назначения выбирают по функции оценки, а после сжатия сохраняют фактическое число полученных байтов.

### Преобразования и шифрование блоков

AES, BCJ2 и Delta преобразуют блоки своими алгоритмами; их состояние отделено от состояния кодека сжатия.

| Аргументы | Назначение и использование |
| --- | --- |
| `ivAes`, `aes`, `key`, `keySize` | `ivAes` хранит состояние CBC и развёрнутый ключ. `Aes_SetKey_Enc` подготавливает `aes` по входному `key`; `keySize` — 16, 24 или 32 байта. |
| `data`, `numBlocks`, `state`, `delta`, `size` | AES изменяет `data` на месте, `numBlocks` считает 16-байтовые блоки. Delta также изменяет `data` на месте: `size` — число байтов, `delta` — расстояние до предыдущего байта, `state` сохраняет историю между порциями. |
| `p` | Состояние BCJ2: содержит позиции его входных и выходных потоков. `Init` подготавливает состояние, `Encode` или `Decode` обрабатывает доступные данные. |

- [`archive\AesCbc_Encode`](../../docs/core_catalog/bindings/archive.lm2#L6488)

  **Форма вызова [`AesCbc_Encode`](../../docs/core_catalog/bindings/archive.lm2#L6488):**

  ```lm2
  archive\lzma_sdk\AesCbc_Encode(input_ivAes input_data input_numBlocks)
  ```

  Источник: [Aes.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAes.h&lang=ru#line-47) · [Адаптер LMX: archive.lm2:6454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6454)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_6c112a4d19b29c3e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\AesCbc_Encode_HW`](../../docs/core_catalog/bindings/archive.lm2#L6496)

  **Форма вызова [`AesCbc_Encode_HW`](../../docs/core_catalog/bindings/archive.lm2#L6496):**

  ```lm2
  archive\lzma_sdk\AesCbc_Encode_HW(input_ivAes input_data input_numBlocks)
  ```

  Источник: [Aes.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAes.h&lang=ru#line-51) · [Адаптер LMX: archive.lm2:6454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6454)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_27a1ccc3c5d43a84).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Aes_SetKey_Enc`](../../docs/core_catalog/bindings/archive.lm2#L6553)

  **Форма вызова [`Aes_SetKey_Enc`](../../docs/core_catalog/bindings/archive.lm2#L6553):**

  ```lm2
  archive\lzma_sdk\Aes_SetKey_Enc(input_aes input_key input_keySize)
  ```

  Источник: [Aes.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAes.h&lang=ru#line-24) · [Адаптер LMX: archive.lm2:6537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6537)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_d846925604349a1c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Bcj2Enc_Encode`](../../docs/core_catalog/bindings/archive.lm2#L7036)

  при выходе: p->State < BCJ2_NUM_STREAMS : нам нужно больше буферного пространства для output stream (bufs[p->State] == lims[p->State]) p->State == BCJ2_ENC_STATE_ORIG : нам нужно больше данных во входном stream src (src == srcLim) p->State == BCJ2_ENC_STATE_FINISHED : после полностью закодированного stream.

  **Форма вызова [`Bcj2Enc_Encode`](../../docs/core_catalog/bindings/archive.lm2#L7036):**

  ```lm2
  archive\lzma_sdk\Bcj2Enc_Encode(input_p)
  ```

  Источник: [Bcj2.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBcj2.h&lang=ru#line-294) · [Адаптер LMX: archive.lm2:7028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7028) · [Bcj2.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBcj2.h&lang=ru#line-302) · [Адаптер LMX: archive.lm2:7028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7028)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_8059e7128a56d11b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Bcj2Enc_Init`](../../docs/core_catalog/bindings/archive.lm2#L7042)

  **Форма вызова [`Bcj2Enc_Init`](../../docs/core_catalog/bindings/archive.lm2#L7042):**

  ```lm2
  archive\lzma_sdk\Bcj2Enc_Init(input_p)
  ```

  <a id="worked-capi_df1b693f0808e2ca"></a>
  **Пример на LMX · `Bcj2Enc_Init`**

  Вызовем `Bcj2Enc_Init` только при изменении настроек.

  ```lm2
  if: settingsChanged
      archive\lzma_sdk\Bcj2Enc_Init(p)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  Источник: [Bcj2.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBcj2.h&lang=ru#line-291) · [Адаптер LMX: archive.lm2:7028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7028) · [Bcj2.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBcj2.h&lang=ru#line-289) · [Адаптер LMX: archive.lm2:7028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7028)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_df1b693f0808e2ca).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Delta_Encode`](../../docs/core_catalog/bindings/archive.lm2#L5389)

  **Форма вызова [`Delta_Encode`](../../docs/core_catalog/bindings/archive.lm2#L5389):**

  ```lm2
  archive\lzma_sdk\Delta_Encode(input_state input_delta input_data input_size)
  ```

  **Реализация C:** [Delta.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FDelta.c&lang=ru#line-16)

  Источник: [Delta.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FDelta.h&lang=ru#line-14) · [Адаптер LMX: archive.lm2:5369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5369)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_bc446e375607c66a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

  <a id="scenario-more_data_lzma_delta"></a>
  **Подготовить отсчёты дельта-фильтром**

  Дельта-фильтр заменяет байты разностями с предыдущими отсчётами; повторяющиеся разности затем легче сжать. Для ряда 10, 13, 16, 19 выберем расстояние один байт.

  ```lm3
  include: "../bindings/archive.lm2"
  include: "../bindings/standard.lm2"

  LzmaDelta:
      return: int
      run:
          [256]uint8_t: state
          [4]uint8_t:
              samples := [10, 13, 16, 19]
              original := [10, 13, 16, 19]
          archive\Delta_Init(@state[0])
          archive\Delta_Encode(@state[0], 1, @samples[0], 4)
          Standard\assert(samples[0] = 10 && samples[1] = 3 && samples[2] = 3 && samples[3] = 3)
          archive\Delta_Init(@state[0])
          archive\Delta_Decode(@state[0], 1, @samples[0], 4)
          Standard\assert(Standard\memcmp(@samples[0], @original[0], 4) = 0)
          Standard\puts("delta: 10, 3, 3, 3; restored 4 samples")
          return: 0
  ```

  Закодированный ряд равен 10, 3, 3, 3. После сброса состояния декодирование точно восстанавливает исходные четыре отсчёта.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_lzma_delta.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_lzma_delta.lm3&lang=ru&ref=main#line-1)

### Оценка размеров и параметры

| Аргументы | Назначение и использование |
| --- | --- |
| `src`, `srcSize`, `sourceLen`, `source_len`, `inputSize` | `src` — входной буфер; остальные параметры задают размер входа в байтах. `compressBound` оценивает выходную ёмкость, а `ZSTD_sequenceBound` — число элементов `ZSTD_Sequence`. |
| `dst`, `targetDstSize` | Назначение и доступная ёмкость в байтах. Фактический объём результата получают отдельно: из результата вызова или счётчика, указанного в контракте метода. |
| `p`, `strm`, `pStream`, `LZ4_streamHCPtr`, `stateHC`, `state` | Рабочее состояние кодера. В `*Props_Init` и `*Props_Normalize` параметр `p` обозначает изменяемый набор настроек, в `Xz_GetPackSize` — описание потока XZ. |
| `props`, `props2`, `compressionLevel`, `level`, `acceleration`, `preferencesPtr`, `prefsPtr`, `params`, `strategy` | Входные настройки сжатия: уровень и стратегия, параметры LZMA либо кадра LZ4. `acceleration` выбирает скорость поиска совпадений LZ4. |
| `srcSizePtr` | В `LZ4_*_destSize` перед вызовом содержит доступную длину `src`, после — число использованных байтов. `targetDstSize` ограничивает выход; возвращённое значение сообщает число записанных байтов. |
| `sequenceProducer`, `sequenceProducerState` | Callback Zstandard строит последовательности литералов и совпадений; ему передаётся связанное пользовательское состояние. |
| `expectedDataSiize` | Ожидаемый полный размер исходных данных LZMA/XZ в байтах. Имя `expectedDataSiize` сохранено как в адаптере. |
| `properties`, `size` | `LzmaEnc_WriteProperties` записывает свойства формата в `properties`; `size` сначала задаёт ёмкость, затем получает записанный размер. |
| `good_length`, `max_lazy`, `nice_length`, `max_chain` | Параметры `deflateTune`: длины совпадений и пределы поиска. `max_chain` ограничивает число проверяемых звеньев цепочки. |

- [`archive\LZ4F_compressBound`](../../docs/core_catalog/bindings/archive.lm2#L2683)

  Предоставляет минимум dstCapacity, необходимый для гарантии успеха LZ4F_compressUpdate(), с учетом srcSize и предпочтений для наихудшего сценария. Допускаются меньшие мощности, но тогда операция может не удаться. Когда srcSize==0, LZ4F_compressBound()  предоставляет dstCapacity для LZ4F_flush() и LZ4F_compressEnd() вместо этого: в однопоточном режиме их вывод остается строго под ним, так что их завершает один вызов; с nbWorkers >= 1, каждый вызов генерирует по крайней мере одно задание, см.

  **Результат:** всегда одинаков для srcSize и prefsPtr.
  prefsPtr . Это необязательно: если указан NULL, предпочтения будут установлены для покрытия наихудшего сценария.
  технические подробности:
  если автоматическая промывка не включена, учитывается (блоки srcSize / blockSize + 1) , хранятся в несжатом виде:
  внутренний buffer может быть уже заполнен (до (blockSize-1) byte), созданный как отдельный частичный блок при переключении между сжатым и несжатым вводом или оставшийся от неполного LZ4F_flush().

  При использовании nbWorkers >= 1 ( и без autoFlush задания заменяют блоки: учитывается ceil(srcSize / jobSize) jobs (1 job, если srcSize == 0),
  см. LZ4F_preferences_t.nbWorkers.
  ). Он также включает нижний колонтитул frame (окончание + контрольную сумму), поскольку он может быть сгенерирован LZ4F_compressEnd().
  не включает заголовок frame, поскольку он уже был сгенерирован LZ4F_compressBegin().

  минимальная емкость dstBuffer для данного srcSize для обработки наихудшего сценария.
  structure LZ4F_preferences_t не является обязательной: если NULL, настройки будут установлены для покрытия наихудшего сценария.
  Эта function не может дать сбой.

  **Форма вызова [`LZ4F_compressBound`](../../docs/core_catalog/bindings/archive.lm2#L2683):**

  ```lm2
  archive\lz4\LZ4F_compressBound(input_srcSize input_prefsPtr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Предоставляет минимум dstCapacity, необходимый для гарантии успеха LZ4F_compressUpdate(), с учетом srcSize и предпочтений для наихудшего сценария. Допускаются меньшие мощности, но тогда операция может не удаться. Когда srcSize==0, LZ4F_compressBound()  предоставляет dstCapacity для LZ4F_flush() и LZ4F_compressEnd() вместо этого: в однопоточном режиме их вывод остается строго под ним, так что их завершает один вызов; с nbWorkers >= 1, каждый вызов генерирует по крайней мере одно задание, см.

  LZ4F_preferences_t.nbWorkers. . Обратите внимание, что результат действителен только для одного вызова LZ4F_compressUpdate(). При многократном вызове LZ4F_compressUpdate(), если output buffer постепенно заполняется, а не очищается и повторно используется с самого начала, перед каждым вызовом необходимо проверять, достаточно ли осталось емкости, используя LZ4F_compressBound().

  LZ4F_compressBound() :

  </details>

  **Реализация C:** [lz4frame.c:1128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-1128)

  Источник: [lz4frame.c:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-1123) · [lz4frame.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-390) · [Адаптер LMX: archive.lm2:2662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2662)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_6d7e0d1c4c02c5e9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Исходник C: lz4frame.h:412 (lz4: LZ4F_compressBound)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-412) · [Адаптер LMX: archive.lm2:2662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2662)

- [`archive\LZ4F_compressFrameBound`](../../docs/core_catalog/bindings/archive.lm2#L2658)

  Возвращает максимально возможный сжатый размер с помощью LZ4F_compressFrame() с учетом srcSize и предпочтений. `preferencesPtr` является необязательным. Его можно заменить на NULL, и в этом случае function примет настройки по умолчанию.

  **Форма вызова [`LZ4F_compressFrameBound`](../../docs/core_catalog/bindings/archive.lm2#L2658):**

  ```lm2
  archive\lz4\LZ4F_compressFrameBound(input_srcSize input_preferencesPtr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает максимально возможный сжатый размер с помощью LZ4F_compressFrame() с учетом srcSize и предпочтений. `preferencesPtr` является необязательным. Его можно заменить на NULL, и в этом случае function примет настройки по умолчанию.

  Примечание: этот результат можно использовать только с LZ4F_compressFrame(). Это также может относиться к LZ4F_compressUpdate() _only if_ никакая операция сброса() никогда не выполняется.

  </details>

  **Реализация C:** [lz4frame.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-470)

  Источник: [lz4frame.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-288) · [Адаптер LMX: archive.lm2:2646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2646) · [lz4frame.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-294) · [Адаптер LMX: archive.lm2:2646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2646)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_edec6f0d099544d1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Исходник C: lz4frame.h:294 (lz4: LZ4F_compressFrameBound)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-294) · [Адаптер LMX: archive.lm2:2646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2646)

- [`archive\compressBound`](../../docs/core_catalog/bindings/archive.lm2#L1313)

  Обеспечивает максимальный размер, который может вывести сжатие LZ4 в сценарии "worst case" (входные данные не сжимаются). Эта function в первую очередь полезна для целей распределения memory (размера целевого buffer). Макрос LZ4_COMPRESSBOUND() также предусмотрен для оценки во время компиляции (например, memory allocation stack). Обратите внимание, что LZ4_compress_default() сжимается быстрее, если dstCapacity >= LZ4_compressBound(srcSize).

  **Результат:** максимальный выходной размер в сценарии "worst case" или 0, если входной размер неверен (слишком большой или отрицательный)

  **Пример LMX:**

  ```lm2
  archive\lz4\compressBound(0)
  ```

  Ожидаемый результат — `16`.

  **Форма вызова [`LZ4_compressBound`](../../docs/core_catalog/bindings/archive.lm2#L1313):**

  ```lm2
  archive\lz4\compressBound(input_inputSize)
  ```

  **Реализация C:** [lz4.c:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-779)

  Источник: [lz4.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=ru#line-224) · [Адаптер LMX: archive.lm2:1303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1303) · [lz4.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=ru#line-233) · [Адаптер LMX: archive.lm2:1303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1303)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_0ee85d15bc2c0093).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Исходник C: lz4.h:233 (lz4: LZ4_compressBound)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=ru#line-233) · [Адаптер LMX: archive.lm2:1303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1303)

- [`archive\compress_HC_continue_destSize`](../../docs/core_catalog/bindings/archive.lm2#L2086)

  v1.9.0+ Аналогичен LZ4_compress_HC_continue(), но будет считывать как можно больше данных из `src`, чтобы уложиться в бюджет `targetDstSize`. Результат представлен в частях 2:

  **Результат:** : количество byte, записанных в 'dst' (обязательно <= targetDstSize) или 0, если сжатие не удалось.
  `srcSizePtr` : в случае успеха *srcSizePtr будет обновлено, чтобы указать, сколько byte было прочитано из `src`.
  Обратите внимание, что эта function может не использовать весь ввод.

  **Форма вызова [`LZ4_compress_HC_continue_destSize`](../../docs/core_catalog/bindings/archive.lm2#L2086):**

  ```lm2
  archive\lz4\compress_HC_continue_destSize(input_LZ4_streamHCPtr input_src input_dst input_srcSizePtr input_targetDstSize)
  ```

  **Реализация C:** [lz4hc.c:1845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=ru#line-1845)

  Источник: [lz4hc.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.h&lang=ru#line-167) · [Адаптер LMX: archive.lm2:2066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2066) · [lz4hc.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.h&lang=ru#line-177) · [Адаптер LMX: archive.lm2:2066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2066)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_2ecfc1ead01a8e0b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)

- [`archive\compress_HC_destSize`](../../docs/core_catalog/bindings/archive.lm2#L2465)

  v1.9.0+ Будет сжимать как можно больше данных из `src`, чтобы уложиться в бюджет `targetDstSize`. Результат представлен в частях 2:

  **Результат:** : количество byte, записанных в 'dst' (обязательно <= targetDstSize) или 0, если сжатие не удалось.
  `srcSizePtr` : в случае успеха *srcSizePtr обновляется, чтобы указать, сколько byte было прочитано из `src`.

  **Форма вызова [`LZ4_compress_HC_destSize`](../../docs/core_catalog/bindings/archive.lm2#L2465):**

  ```lm2
  archive\lz4\compress_HC_destSize(input_stateHC input_src input_dst input_srcSizePtr input_targetDstSize input_compressionLevel)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Предполагается, что состояние имеет правильный размер (>= sizeof(LZ4_streamHC_t))

  </details>

  **Реализация C:** [lz4hc.c:1639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=ru#line-1639)

  Источник: [lz4hc.c:1638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=ru#line-1638) · [lz4hc.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.h&lang=ru#line-86) · [Адаптер LMX: archive.lm2:2445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2445)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_1da1619925921289).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)

- [`archive\compress_destSize`](../../docs/core_catalog/bindings/archive.lm2#L1561)

  Обратная логика: сжимает как можно больше данных из buffer 'src' в уже выделенный buffer 'dst' размером >= 'dstCapacity'. Эта function либо сжимает все содержимое 'src' в 'dst', если оно достаточно велико, либо полностью заполняет buffer 'dst' как можно большим количеством данных из 'src'. примечание: parameter ускорения имеет фиксированное значение "default".

  **Результат:** : Nb byte, записанных в 'dst' (обязательно <= dstCapacity) или 0, если сжатие не удалось.

  Примечание. 'targetDstSize' должен быть >= 1, поскольку это наименьшая допустимая payload lz4.

  Примечание 2: начиная с версии 1.8.2 до версии 1.9.1, в этой function была ошибка (исправлена в версии 1.9.2+):
  созданный сжатый контент в редких случаях может потребоваться распаковать в buffer назначения, размер которого как минимум на 1 byte больше, чем decompressesSize.
  Если приложение использует `LZ4_compress_destSize()`, настоятельно рекомендуется обновить liblz4 до версии 1.9.2 или выше.
  Если это невозможно сделать или гарантировать, принимающая function декомпрессии должна предоставить dstCapacity, который > decompressedSize, по крайней мере, на 1 byte.
  Подробности см. в https://github.com/lz4/lz4/issues/859.

  **Форма вызова [`LZ4_compress_destSize`](../../docs/core_catalog/bindings/archive.lm2#L1561):**

  ```lm2
  archive\lz4\compress_destSize(input_src input_dst input_srcSizePtr input_targetDstSize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  *srcSizePtr : parameter входа+выхода. Изначально содержит размер ввода.
  Будет изменено, чтобы указать, сколько byte было прочитано из 'src' для заполнения 'dst'.
  Новое значение обязательно <= входное значение.

  </details>

  **Реализация C:** [lz4.c:1636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-1636)

  Источник: [lz4.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=ru#line-255) · [Адаптер LMX: archive.lm2:1538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1538) · [lz4.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=ru#line-281) · [Адаптер LMX: archive.lm2:1538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1538)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_d81facf8a6b1433c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Исходник C: lz4.h:281 (lz4: LZ4_compress_destSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=ru#line-281) · [Адаптер LMX: archive.lm2:1538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1538)

- [`archive\compress_destSize_extState`](../../docs/core_catalog/bindings/archive.lm2#L2487)

  представлено в версии 1.10.0 То же, что и LZ4_compress_destSize(), но с использованием внешнего выделенного состояния. Также: раскрывает @acceleration

  **Форма вызова [`LZ4_compress_destSize_extState`](../../docs/core_catalog/bindings/archive.lm2#L2487):**

  ```lm2
  archive\lz4\compress_destSize_extState(input_state input_src input_dst input_srcSizePtr input_targetDstSize input_acceleration)
  ```

  **Реализация C:** [lz4.c:1627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-1627)

  Источник: [lz4.h:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=ru#line-630) · [Адаптер LMX: archive.lm2:2469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2469) · [lz4.h:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=ru#line-634) · [Адаптер LMX: archive.lm2:2469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2469)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_8515a2519fe9eb72).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Исходник C: lz4.h:634 (lz4: LZ4_compress_destSize_extState)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=ru#line-634) · [Адаптер LMX: archive.lm2:2469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2469)

- [`archive\Lzma2EncProps_Init`](../../docs/core_catalog/bindings/archive.lm2#L7180)

  **Форма вызова [`Lzma2EncProps_Init`](../../docs/core_catalog/bindings/archive.lm2#L7180):**

  ```lm2
  archive\lzma_sdk\Lzma2EncProps_Init(input_p)
  ```

  Источник: [Lzma2Enc.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Enc.h&lang=ru#line-24) · [Адаптер LMX: archive.lm2:7175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7175) · [Lzma2Enc.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Enc.h&lang=ru#line-22) · [Адаптер LMX: archive.lm2:7175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7175)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_e2b0589698563d9d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Lzma2EncProps_Normalize`](../../docs/core_catalog/bindings/archive.lm2#L7186)

  **Форма вызова [`Lzma2EncProps_Normalize`](../../docs/core_catalog/bindings/archive.lm2#L7186):**

  ```lm2
  archive\lzma_sdk\Lzma2EncProps_Normalize(input_p)
  ```

  Источник: [Lzma2Enc.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Enc.h&lang=ru#line-25) · [Адаптер LMX: archive.lm2:7175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7175) · [Lzma2Enc.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Enc.h&lang=ru#line-22) · [Адаптер LMX: archive.lm2:7175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7175)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_51f8e6813c822bd5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Lzma2Enc_SetDataSize`](../../docs/core_catalog/bindings/archive.lm2#L4619)

  **Форма вызова [`Lzma2Enc_SetDataSize`](../../docs/core_catalog/bindings/archive.lm2#L4619):**

  ```lm2
  archive\lzma_sdk\Lzma2Enc_SetDataSize(input_p input_expectedDataSiize)
  ```

  Источник: [Lzma2Enc.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Enc.h&lang=ru#line-47) · [Адаптер LMX: archive.lm2:4613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-4613)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_151d319bdff3ecf1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Lzma2Enc_SetProps`](../../docs/core_catalog/bindings/archive.lm2#L4632)

  **Форма вызова [`Lzma2Enc_SetProps`](../../docs/core_catalog/bindings/archive.lm2#L4632):**

  ```lm2
  archive\lzma_sdk\Lzma2Enc_SetProps(input_p input_props)
  ```

  Источник: [Lzma2Enc.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Enc.h&lang=ru#line-46) · [Адаптер LMX: archive.lm2:4624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-4624) · [Lzma2Enc.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Enc.h&lang=ru#line-22) · [Адаптер LMX: archive.lm2:4624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-4624)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_ca29934f029a232d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Lzma2Enc_WriteProperties`](../../docs/core_catalog/bindings/archive.lm2#L3494)

  **Форма вызова [`Lzma2Enc_WriteProperties`](../../docs/core_catalog/bindings/archive.lm2#L3494):**

  ```lm2
  archive\lzma_sdk\Lzma2Enc_WriteProperties(input_p)
  ```

  Источник: [Lzma2Enc.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Enc.h&lang=ru#line-48) · [Адаптер LMX: archive.lm2:3489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-3489)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_ebd4f68894271d78).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LzmaEncProps_GetDictSize`](../../docs/core_catalog/bindings/archive.lm2#L7690)

  **Форма вызова [`LzmaEncProps_GetDictSize`](../../docs/core_catalog/bindings/archive.lm2#L7690):**

  ```lm2
  archive\lzma_sdk\LzmaEncProps_GetDictSize(input_props2)
  ```

  Источник: [LzmaEnc.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaEnc.h&lang=ru#line-43) · [Адаптер LMX: archive.lm2:7684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7684) · [LzmaEnc.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaEnc.h&lang=ru#line-39) · [Адаптер LMX: archive.lm2:7684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7684)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_aa6ea01878db3f15).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LzmaEncProps_Init`](../../docs/core_catalog/bindings/archive.lm2#L7205)

  **Форма вызова [`LzmaEncProps_Init`](../../docs/core_catalog/bindings/archive.lm2#L7205):**

  ```lm2
  archive\lzma_sdk\LzmaEncProps_Init(input_p)
  ```

  Источник: [LzmaEnc.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaEnc.h&lang=ru#line-41) · [Адаптер LMX: archive.lm2:7200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7200) · [LzmaEnc.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaEnc.h&lang=ru#line-39) · [Адаптер LMX: archive.lm2:7200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7200)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_34172ad2da898484).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LzmaEncProps_Normalize`](../../docs/core_catalog/bindings/archive.lm2#L7211)

  **Форма вызова [`LzmaEncProps_Normalize`](../../docs/core_catalog/bindings/archive.lm2#L7211):**

  ```lm2
  archive\lzma_sdk\LzmaEncProps_Normalize(input_p)
  ```

  Источник: [LzmaEnc.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaEnc.h&lang=ru#line-42) · [Адаптер LMX: archive.lm2:7200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7200) · [LzmaEnc.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaEnc.h&lang=ru#line-39) · [Адаптер LMX: archive.lm2:7200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7200)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_d33cd1e66e3ff8dd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LzmaEnc_IsWriteEndMark`](../../docs/core_catalog/bindings/archive.lm2#L3548)

  **Форма вызова [`LzmaEnc_IsWriteEndMark`](../../docs/core_catalog/bindings/archive.lm2#L3548):**

  ```lm2
  archive\lzma_sdk\LzmaEnc_IsWriteEndMark(input_p)
  ```

  Источник: [LzmaEnc.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaEnc.h&lang=ru#line-69) · [Адаптер LMX: archive.lm2:3543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-3543)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_b51c9756c01df2e8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LzmaEnc_SetDataSize`](../../docs/core_catalog/bindings/archive.lm2#L4674)

  **Форма вызова [`LzmaEnc_SetDataSize`](../../docs/core_catalog/bindings/archive.lm2#L4674):**

  ```lm2
  archive\lzma_sdk\LzmaEnc_SetDataSize(input_p input_expectedDataSiize)
  ```

  Источник: [LzmaEnc.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaEnc.h&lang=ru#line-67) · [Адаптер LMX: archive.lm2:4668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-4668)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_00806b834bf773df).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LzmaEnc_SetProps`](../../docs/core_catalog/bindings/archive.lm2#L4726)

  **Форма вызова [`LzmaEnc_SetProps`](../../docs/core_catalog/bindings/archive.lm2#L4726):**

  ```lm2
  archive\lzma_sdk\LzmaEnc_SetProps(input_p input_props)
  ```

  Источник: [LzmaEnc.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaEnc.h&lang=ru#line-66) · [Адаптер LMX: archive.lm2:4718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-4718) · [LzmaEnc.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaEnc.h&lang=ru#line-39) · [Адаптер LMX: archive.lm2:4718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-4718)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_edbef6ce52337374).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LzmaEnc_WriteProperties`](../../docs/core_catalog/bindings/archive.lm2#L4688)

  **Форма вызова [`LzmaEnc_WriteProperties`](../../docs/core_catalog/bindings/archive.lm2#L4688):**

  ```lm2
  archive\lzma_sdk\LzmaEnc_WriteProperties(input_p input_properties input_size)
  ```

  Источник: [LzmaEnc.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaEnc.h&lang=ru#line-68) · [Адаптер LMX: archive.lm2:4679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-4679)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_e44bc8909a8ba438).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzEnc_SetDataSize`](../../docs/core_catalog/bindings/archive.lm2#L4782)

  **Форма вызова [`XzEnc_SetDataSize`](../../docs/core_catalog/bindings/archive.lm2#L4782):**

  ```lm2
  archive\lzma_sdk\XzEnc_SetDataSize(input_p input_expectedDataSiize)
  ```

  Источник: [XzEnc.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXzEnc.h&lang=ru#line-52) · [Адаптер LMX: archive.lm2:4776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-4776)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_5eae06bea828ca52).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzEnc_SetProps`](../../docs/core_catalog/bindings/archive.lm2#L4795)

  **Форма вызова [`XzEnc_SetProps`](../../docs/core_catalog/bindings/archive.lm2#L4795):**

  ```lm2
  archive\lzma_sdk\XzEnc_SetProps(input_p input_props)
  ```

  Источник: [XzEnc.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXzEnc.h&lang=ru#line-51) · [Адаптер LMX: archive.lm2:4787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-4787) · [XzEnc.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXzEnc.h&lang=ru#line-41) · [Адаптер LMX: archive.lm2:4787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-4787)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_d0a72de0f62d9f8f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzFilterProps_Init`](../../docs/core_catalog/bindings/archive.lm2#L7593)

  **Форма вызова [`XzFilterProps_Init`](../../docs/core_catalog/bindings/archive.lm2#L7593):**

  ```lm2
  archive\lzma_sdk\XzFilterProps_Init(input_p)
  ```

  Источник: [XzEnc.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXzEnc.h&lang=ru#line-26) · [Адаптер LMX: archive.lm2:7588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7588) · [XzEnc.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXzEnc.h&lang=ru#line-24) · [Адаптер LMX: archive.lm2:7588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7588)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_96735bd0cda0115f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzProps_Init`](../../docs/core_catalog/bindings/archive.lm2#L7603)

  **Форма вызова [`XzProps_Init`](../../docs/core_catalog/bindings/archive.lm2#L7603):**

  ```lm2
  archive\lzma_sdk\XzProps_Init(input_p)
  ```

  Источник: [XzEnc.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXzEnc.h&lang=ru#line-43) · [Адаптер LMX: archive.lm2:7598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7598) · [XzEnc.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXzEnc.h&lang=ru#line-41) · [Адаптер LMX: archive.lm2:7598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7598)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_a35956fddf606937).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Xz_GetPackSize`](../../docs/core_catalog/bindings/archive.lm2#L7701)

  **Форма вызова [`Xz_GetPackSize`](../../docs/core_catalog/bindings/archive.lm2#L7701):**

  ```lm2
  archive\lzma_sdk\Xz_GetPackSize(input_p)
  ```

  Источник: [Xz.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=ru#line-131) · [Адаптер LMX: archive.lm2:7695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7695) · [Xz.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=ru#line-122) · [Адаптер LMX: archive.lm2:7695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7695)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_b39f2d9f97fe21f0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CCtxParams_registerSequenceProducer`](../../docs/core_catalog/bindings/archive.lm2#L14990)

  То же, что ZSTD_registerSequenceProducer(), но работает с ZSTD_CCtx_params. Это используется для точной оценки размера с помощью ZSTD_estimateCCtxSize_usingCCtxParams(), что необходимо при создании ZSTD_CCtx с помощью ZSTD_initStaticCCtx().

  **Форма вызова [`ZSTD_CCtxParams_registerSequenceProducer`](../../docs/core_catalog/bindings/archive.lm2#L14990):**

  ```lm2
  archive\zstd\CCtxParams_registerSequenceProducer(input_params input_sequenceProducerState input_sequenceProducer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если вы используете внешний производитель последовательности API в сценарии, где требуется ZSTD_initStaticCCtx(), то эта function для вас. В противном случае, вам, вероятно, это не нужно.

  См. тесты/zstreamtest.c для примера использования.

  </details>

  **Реализация C:** [zstd.c:32088](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-32088)

  Источник: [zstd.h:3038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3038) · [Адаптер LMX: archive.lm2:14978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14978) · [zstd.h:3048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3048) · [Адаптер LMX: archive.lm2:14978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14978)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_ec358fa1f7ee7801).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:3048 (zstd: ZSTD_CCtxParams_registerSequenceProducer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3048) · [Адаптер LMX: archive.lm2:14978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14978)

- [`archive\zstd\compressBound`](../../docs/core_catalog/bindings/archive.lm2#L16610)

  < максимальный сжатый размер в худшем случае при однопроходном сценарии

  **Фрагмент исходного примера:**

  ```c

  static void compress_orDie(const char* fname, const char* oname)
  {
      size_t fSize;
      void* const fBuff = mallocAndLoadFile_orDie(fname, &fSize);
      size_t const cBuffSize = ZSTD_compressBound(fSize);
      void* const cBuff = malloc_orDie(cBuffSize);

      /* Compress.
       * If you are doing many compressions, you may want to reuse the context.
       * See the multiple_simple_compression.c example.
       */
      size_t const cSize = ZSTD_compress(cBuff, cBuffSize, fBuff, fSize, 1);
  ```

  Укажите исходные файлы. Примерам `dictionary_*` также нужен файл словаря. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`ZSTD_compressBound`](../../docs/core_catalog/bindings/archive.lm2#L16610):**

  ```lm2
  archive\zstd\compressBound(input_srcSize)
  ```

  **Реализация C:** [zstd.c:23641](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-23641)

  Источник: [zstd.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-272) · [Адаптер LMX: archive.lm2:16604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16604) · [simple_compression.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fsimple_compression.c&lang=ru#line-21)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_c8501e55fe98b393).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:272 (zstd: ZSTD_compressBound)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-272) · [Адаптер LMX: archive.lm2:16604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16604)

- [`archive\findFrameCompressedSize`](../../docs/core_catalog/bindings/archive.lm2#L14542)

  Требуется v1.4.0+ `src`  должен указывать на начало frame ZSTD или frame с возможностью пропуска. `srcSize` должен быть >= первого размера frame

  **Результат:** : сжатый размер первого frame, начиная с `src`, подходящий для передачи от `srcSize` до `ZSTD_decompress` или аналогичного, или error code, если введенные данные недействительны. Примечание 1: этот method называется _find*(), потому что недостаточно прочитать заголовок, возможно, ему придется сканировать содержимое frame, чтобы достичь его конца.
  Примечание 2: этот method также работает с пропускаемыми frame. В этом случае он возвращает размер всего пропускаемого frame, который всегда равен размеру его содержимого + 8 byte для заголовков.

  **Форма вызова [`ZSTD_findFrameCompressedSize`](../../docs/core_catalog/bindings/archive.lm2#L14542):**

  ```lm2
  archive\zstd\findFrameCompressedSize(input_src input_srcSize)
  ```

  <a id="worked-capi_aa79a7c76921c349"></a>
  **Пример на LMX · `ZSTD_findFrameCompressedSize`**

  Сверим ответ `findFrameCompressedSize` с контрольным значением `expected` того же типа.

  ```lm2
  size_t: observed := archive\zstd\findFrameCompressedSize(src srcSize)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [zstd.c:43946](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43946)

  Источник: [zstd.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-216) · [Адаптер LMX: archive.lm2:14512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14512) · [zstd.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-227) · [Адаптер LMX: archive.lm2:14512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14512)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_aa79a7c76921c349).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:227 (zstd: ZSTD_findFrameCompressedSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-227) · [Адаптер LMX: archive.lm2:14512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14512)

- [`archive\sequenceBound`](../../docs/core_catalog/bindings/archive.lm2#L16618)

  `srcSize` : размер input buffer.

  **Результат:** : верхняя граница количества последовательностей, которые могут быть сгенерированы из buffer размером srcSize byte.

  примечание: возвращает количество последовательностей — чтобы получить byte, умножьте на sizeof(ZSTD_Sequence).

  **Форма вызова [`ZSTD_sequenceBound`](../../docs/core_catalog/bindings/archive.lm2#L16618):**

  ```lm2
  archive\zstd\sequenceBound(input_srcSize)
  ```

  **Реализация C:** [zstd.c:27044](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-27044)

  Источник: [zstd.h:1656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1656) · [Адаптер LMX: archive.lm2:16604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16604) · [zstd.h:1663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1663) · [Адаптер LMX: archive.lm2:16604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16604)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_7dbefc9b47df67de).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1663 (zstd: ZSTD_sequenceBound)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1663) · [Адаптер LMX: archive.lm2:16604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16604)

- [`archive\compressBound_z`](../../docs/core_catalog/bindings/archive.lm2#L13604)

  ====================================================================== Если memLevel или windowBits для deflateInit() изменен, то эту function необходимо обновить.

  **Форма вызова [`compressBound_z`](../../docs/core_catalog/bindings/archive.lm2#L13604):**

  ```lm2
  archive\zlib\compressBound_z(input_sourceLen)
  ```

  **Реализация C:** [compress.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcompress.c&lang=ru#line-91)

  Источник: [compress.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcompress.c&lang=ru#line-87) · [zlib.h:1312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1312) · [Адаптер LMX: archive.lm2:13597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-13597)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_c30b04673b66d467).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\deflateBound_z`](../../docs/core_catalog/bindings/archive.lm2#L13385)

  ===================================================================== Для windowBits по умолчанию для 15 и memLevel из 8, эта function возвращает близкую к точной, а также небольшую верхнюю границу сжатого размера. Это расширение ~0.03% плюс небольшая константа.

  **Форма вызова [`deflateBound_z`](../../docs/core_catalog/bindings/archive.lm2#L13385):**

  ```lm2
  archive\zlib\deflateBound_z(input_strm input_sourceLen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Для любых настроек, отличных от значений по умолчанию для windowBits и memLevel, возвращается одна из двух границ наихудшего случая. Это максимум расширение на ~4% или ~13% плюс небольшая константа.

  И 0.03%, и 4% происходят из служебных данных хранимых блоков. Первый предназначен для сохраненных блоков размером 16383 byte (memLevel == 8), , тогда как второй предназначен для сохраненных блоков размером 127 byte (наихудший случай memLevel == 1). ). Расширение происходит за счет пяти byte заголовка для каждого сохраненного блока.

  Большее расширение 13% является результатом размера окна, меньшего или равного размеру buffer символов (windowBits <= memLevel + 7). ). В этом случае некоторые из сжимаемых данных могут выскользнуть из скользящего окна, препятствуя выдаче сохраненного блока. Тогда единственным выбором является фиксированный или динамический блок, где фиксированный блок ограничивает максимальное расширение до 9 bit на единицу. 8-битовый byte плюс bit 10 для каждого блока. Наименьший размер блока, для которого это может произойти, — 255 (memLevel == 2).

  . Сдвиги используются для аппроксимации делений для ускорения.

  </details>

  **Реализация C:** [deflate.c:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=ru#line-875)

  Источник: [deflate.c:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=ru#line-851) · [zlib.h:771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-771) · [Адаптер LMX: archive.lm2:13375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-13375)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_e2879a1aa3425556).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\deflateParams`](../../docs/core_catalog/bindings/archive.lm2#L13205)

  Эта function эквивалентна deflateEnd, за которой следует deflateInit, но не освобождает и не перераспределяет внутреннее состояние сжатия. stream оставит без изменений уровень сжатия и любые другие атрибуты, которые могли быть установлены. total_in, total_out, adler и msg инициализируются.

  **Форма вызова [`deflateParams`](../../docs/core_catalog/bindings/archive.lm2#L13205):**

  ```lm2
  archive\zlib\deflateParams(input_strm input_level input_strategy)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  deflateReset возвращает Z_OK в случае успеха или Z_STREAM_ERROR, если состояние исходного stream было противоречивым (например, zalloc или состояние Z_NULL).

  </details>

  **Реализация C:** [deflate.c:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=ru#line-793)

  Источник: [zlib.h:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-705) · [Адаптер LMX: archive.lm2:13193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-13193) · [zlib.h:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-715) · [Адаптер LMX: archive.lm2:13193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-13193)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_dac5e153fedd9bb1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\deflateTune`](../../docs/core_catalog/bindings/archive.lm2#L13224)

  Динамически обновляйте уровень сжатия и стратегию сжатия. Интерпретация уровня и стратегии аналогична deflateInit2(). Это можно использовать для переключения между сжатием и прямым копированием входных данных или для переключения на другой тип входных данных, требующий другой стратегии.

  **Форма вызова [`deflateTune`](../../docs/core_catalog/bindings/archive.lm2#L13224):**

  ```lm2
  archive\zlib\deflateTune(input_strm input_good_length input_max_lazy input_nice_length input_max_chain)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Динамически обновляйте уровень сжатия и стратегию сжатия. Интерпретация уровня и стратегии аналогична deflateInit2(). Это можно использовать для переключения между сжатием и прямым копированием входных данных или для переключения на другой тип входных данных, требующий другой стратегии.

  Если метод сжатия (который является function уровня) или стратегия изменены, и если с момента инициализации или сброса состояния были какие-либо вызовы deflate(), то доступные на данный момент входные данные сжимаются со старым уровнем и стратегией с использованием deflate(strm, Z_BLOCK). Существует три подхода к уровням сжатия 0, 1..3,  и 4..9  соответственно. Новый уровень и стратегия вступят в силу при следующем вызове deflate().

  Если функция deflate(strm, Z_BLOCK) выполняется функцией deflateParams() и для ее завершения недостаточно места на выходе, то изменение parameter не вступит в силу.  В этом случае deflateParams() можно вызвать снова с теми же parameter и большим количеством выходного пространства, чтобы повторить попытку.

  Чтобы гарантировать изменение parameter с первой попытки, перед вызовом deflateParams() stream deflate должен быть сброшен с помощью deflate() с Z_BLOCK или другим запросом на сброс до тех пор, пока strm.avail_out не станет равным нулю.
  Тогда перед вызовом deflateParams() больше не нужно предоставлять входные данные.
  Если это будет сделано, старый уровень и стратегия будут применены к данным, сжатым до deflateParams(), а новый уровень и стратегия будут применены к данным, сжатым после deflateParams().

  deflateParams . В случае успеха возвращается Z_OK, Z_STREAM_ERROR, если состояние исходного stream было противоречивым или если parameter недействителен, или Z_BUF_ERROR, если не хватало выходного пространства для завершения сжатия доступных входных данных перед изменением стратегии или подхода.  Обратите внимание, что в случае Z_BUF_ERROR parameter не изменяются.  return value Z_BUF_ERROR не является фатальным, и в этом случае deflateParams() можно повторить с большим количеством выходного пространства.

  </details>

  **Реализация C:** [deflate.c:838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=ru#line-838)

  Источник: [zlib.h:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-718) · [Адаптер LMX: archive.lm2:13210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-13210) · [zlib.h:753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-753) · [Адаптер LMX: archive.lm2:13210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-13210)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_6a181ca348b0264d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\miniz\compressBound`](../../docs/core_catalog/bindings/archive.lm2#L10330)

  **Форма вызова [`compressBound`](../../docs/core_catalog/bindings/archive.lm2#L10330):**

  ```lm2
  archive\miniz\compressBound(input_source_len)
  ```

  **Реализация в заголовке:** [miniz.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-534) · [Адаптер LMX: archive.lm2:10325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10325)

  Источник: [miniz.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-534) · [Адаптер LMX: archive.lm2:10325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10325)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_176c324ae8a006ed).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:534 (miniz: compressBound)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-534) · [Адаптер LMX: archive.lm2:10325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10325)

- [`archive\deflateBound`](../../docs/core_catalog/bindings/archive.lm2#L8979)

  **Форма вызова [`deflateBound`](../../docs/core_catalog/bindings/archive.lm2#L8979):**

  ```lm2
  archive\miniz\deflateBound(input_pStream input_source_len)
  ```

  **Реализация в заголовке:** [miniz.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-522) · [Адаптер LMX: archive.lm2:8972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8972)

  Источник: [miniz.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-522) · [Адаптер LMX: archive.lm2:8972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8972)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_d3d8d8ba3bad46b9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:522 (miniz: deflateBound)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-522) · [Адаптер LMX: archive.lm2:8972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8972)

- [`archive\mz_compressBound`](../../docs/core_catalog/bindings/archive.lm2#L10337)

  mz_compressBound() возвращает (очень) консервативную верхнюю границу объема данных, которые могут быть сгенерированы при вызове mz_compress().

  **Форма вызова [`mz_compressBound`](../../docs/core_catalog/bindings/archive.lm2#L10337):**

  ```lm2
  archive\miniz\mz_compressBound(input_source_len)
  ```

  **Реализация C:** [miniz.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-353)

  Источник: [miniz.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-405) · [Адаптер LMX: archive.lm2:10325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10325) · [miniz.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-406) · [Адаптер LMX: archive.lm2:10325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10325)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_f3b4f0cf04ba26ce).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:406 (miniz: mz_compressBound)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-406) · [Адаптер LMX: archive.lm2:10325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10325)

- [`archive\mz_deflateBound`](../../docs/core_catalog/bindings/archive.lm2#L8987)

  mz_deflateBound() возвращает (очень) консервативную верхнюю границу объема данных, которые могут быть сгенерированы функцией deflate(), при условии, что для параметра flash установлено только значение MZ_NO_FLUSH или MZ_FINISH.

  **Форма вызова [`mz_deflateBound`](../../docs/core_catalog/bindings/archive.lm2#L8987):**

  ```lm2
  archive\miniz\mz_deflateBound(input_pStream input_source_len)
  ```

  **Реализация C:** [miniz.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-311)

  Источник: [miniz.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-397) · [Адаптер LMX: archive.lm2:8972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8972) · [miniz.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-398) · [Адаптер LMX: archive.lm2:8972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8972)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_05b18431bedbddd3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:398 (miniz: mz_deflateBound)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-398) · [Адаптер LMX: archive.lm2:8972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8972)

- [`archive\zlib\compressBound`](../../docs/core_catalog/bindings/archive.lm2#L13476)

  Сжимает исходный buffer в целевой buffer. parameter level имеет то же значение, что и в deflateInit. sourceLen  — это длина исходного buffer в byte. При вводе destLen — это общий размер целевого buffer, который должен быть не меньше значения, возвращаемого compressBound(sourceLen). . При выходе destLen — это фактический размер сжатых данных.

  **Форма вызова [`compressBound`](../../docs/core_catalog/bindings/archive.lm2#L13476):**

  ```lm2
  archive\zlib\compressBound(input_sourceLen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  compress2 возвращает Z_OK в случае успеха, Z_MEM_ERROR, если недостаточно memory, Z_BUF_ERROR, если в output buffer недостаточно места, Z_STREAM_ERROR, если parameter уровня недействителен.

  </details>

  **Реализация C:** [compress.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcompress.c&lang=ru#line-96)

  Источник: [zlib.h:1298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1298) · [Адаптер LMX: archive.lm2:13467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-13467) · [zlib.h:1311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1311) · [Адаптер LMX: archive.lm2:13467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-13467)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_c96172ff21b7735e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\zlib\deflateBound`](../../docs/core_catalog/bindings/archive.lm2#L13370)

  Точная настройка parameter внутреннего сжатия deflate. Это должен использовать только тот, кто понимает алгоритм, используемый zlib deflate для поиска наиболее подходящей string, и даже в этом случае только самый фанатичный оптимизатор, пытающийся выжать последний сжатый bit для своих конкретных входных данных. Прочтите исходный код deflate.c, чтобы узнать значение parameter max_lazy, good_length, nice_length,  и max_chain.

  **Форма вызова [`deflateBound`](../../docs/core_catalog/bindings/archive.lm2#L13370):**

  ```lm2
  archive\zlib\deflateBound(input_strm input_sourceLen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  deflateTune() может быть вызван после deflateInit() или deflateInit2() и возвращает Z_OK в случае успеха или Z_STREAM_ERROR в случае недопустимого stream выкачивания.

  </details>

  **Реализация C:** [deflate.c:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=ru#line-948)

  Источник: [zlib.h:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-758) · [Адаптер LMX: archive.lm2:13359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-13359) · [zlib.h:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-770) · [Адаптер LMX: archive.lm2:13359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-13359)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_2f397ebbe75c4840).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

<a id="example-capi_0ee85d15bc2c0093"></a>
#### Пример на LMX · `LZ4_compressBound`

Перед сжатием десяти байтов LZ4 запланируем ещё четыре байта для заголовка блока.

```lm2
BlockWithHeader:
    return: int
    run:
        int: sourceBytes := 10, capacity := archive\lz4\compressBound(sourceBytes)
        if: capacity = 0
            return: 0
        return: capacity + 4
```

Для результата сжатия достаточно 26 байтов. С заголовком потребуется 30 байтов. После записи сохраняют фактическую длину блока.

[`LZ4_compressBound`](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_0ee85d15bc2c0093) · [Исходные данные](../../docs/core_catalog/bindings/systems_lz4.help.lm2#L52) · [Проверка вызова](../../docs/core_catalog/bindings/systems_lz4.help.lm2#L65)

**Практические примеры**

- [Передать сжатый блок LZ4 с его длиной](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#scenario-lz4-block-roundtrip)
- [Выбрать более тщательный поиск повторов LZ4](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#scenario-lz4-high-compression)

<a id="example-capi_c96172ff21b7735e"></a>
#### Пример на LMX · `compressBound`

Перед сжатием 100 байтов выясним, сколько места выделить сверх исходной длины. `compressBound` даёт верхнюю границу размера результата.

```lm2
CompressionMargin:
    return: archive\zlib\uLong
    run:
        archive\zlib\uLong: sourceBytes := 100
        archive\zlib\uLong: capacity := archive\zlib\compressBound(sourceBytes)
        return: capacity - sourceBytes
```

Достаточно 113 байтов, то есть запас равен 13. После сжатия сохраняют фактическую длину полученных данных.

[`compressBound`](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_c96172ff21b7735e) · [Исходные данные](../../docs/core_catalog/bindings/base_zlib.help.lm2#L57) · [Проверка вызова](../../docs/core_catalog/bindings/base_zlib.help.lm2#L71)

**Практические примеры**

- [Собрать контрольную сумму из двух блоков](../../docs/core_catalog/bindings/help/base_zlib.ru.md#scenario-zlib-combine-checksums)
- [Обновлять Adler-32 при чтении порциями](../../docs/core_catalog/bindings/help/base_zlib.ru.md#scenario-zlib-incremental-adler)
- [Сжать сообщение и восстановить каждый байт](../../docs/core_catalog/bindings/help/base_zlib.ru.md#scenario-zlib-message-roundtrip)

### Создание, сброс и освобождение контекста

| Аргументы | Назначение и использование |
| --- | --- |
| `src`, `srcSize` | Исходные байты и их доступная длина либо входной поток. В потоковых API состояние input также хранит текущую позицию чтения. |
| `dst`, `dstCapacity` | Назначение и доступная ёмкость в байтах. Фактический объём результата получают отдельно: из результата вызова или счётчика, указанного в контракте метода. |
| `pStream`, `strm`, `p`, `hse`, `cctx` | Контекст кодера, декодера или подготовленный словарь выбранного семейства. Потоковые вызовы продолжают состояние этого объекта. |
| `level`, `strategy`, `window_bits`, `compressionLevel`, `acceleration`, `windowBits`, `method`, `mem_level`, `memLevel` | Уровень и стратегия задают сжатие. В zlib/miniz `method` выбирает метод, `windowBits`/`window_bits` — размер окна и формат потока, `memLevel`/`mem_level` — объём рабочей памяти. |
| `alloc`, `allocBig`, `customMem`, `pPut_buf_func`, `pPut_buf_user` | `alloc` и дополнительные аллокаторы управляют памятью LZMA/XZ; `customMem` задаёт выделение и освобождение памяти LZ4F. В miniz `pPut_buf_func` принимает готовые выходные порции вместе с `pPut_buf_user`. |
| `window_sz2`, `lookahead_sz2` | Heatshrink задаёт размер окна и буфера поиска как степени двойки: значение `n` означает `2^n` байтов. |
| `cctxPtr`, `version`, `stream_size` | `cctxPtr` принимает созданный контекст LZ4F, `version` передаёт `LZ4F_VERSION`. В zlib `version` — строка `ZLIB_VERSION`, `stream_size` — размер структуры `z_stream`. |
| `d`, `pComp`, `flags` | `d`/`pComp` — состояние miniz tdefl; `flags` настраивает кодирование при `tdefl_init`. |

- [`archive\LZ4F_createCompressionContext`](../../docs/core_catalog/bindings/archive.lm2#L2553)

  Первое, что нужно сделать, — это создать object compressionContext, который будет отслеживать состояние работы во время потокового сжатия. Это достигается с помощью LZ4F_createCompressionContext(), который принимает в качестве argument версию и pointer на LZ4F_cctx*, в который нужно записать полученный pointer. предоставленный файл должен быть LZ4F_VERSION. Он предназначен для отслеживания потенциального несоответствия версий, особенно при использовании DLL. function предоставляет pointer на полностью выделенный object LZ4F_cctx. должно быть != NULL.

  **Форма вызова [`LZ4F_createCompressionContext`](../../docs/core_catalog/bindings/archive.lm2#L2553):**

  ```lm2
  archive\lz4\LZ4F_createCompressionContext(input_cctxPtr input_version)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Первое, что нужно сделать, — это создать object compressionContext, который будет отслеживать состояние работы во время потокового сжатия. Это достигается с помощью LZ4F_createCompressionContext(), который принимает в качестве argument версию и pointer на LZ4F_cctx*, в который нужно записать полученный pointer. предоставленный файл должен быть LZ4F_VERSION. Он предназначен для отслеживания потенциального несоответствия версий, особенно при использовании DLL. function предоставляет pointer на полностью выделенный object LZ4F_cctx. должно быть != NULL.

  Если @return != ноль, создание context не удалось. Созданный context сжатия можно использовать несколько раз для последовательных операций потоковой передачи. После завершения всех заданий потокового сжатия object состояния можно освободить с помощью LZ4F_freeCompressionContext().

  Примечание 1. LZ4F_freeCompressionContext() всегда выполняется успешно. Его return value можно игнорировать.

  Примечание 2. LZ4F_freeCompressionContext() отлично работает с pointer ввода NULL (ничего не делать).

  LZ4F_createCompressionContext() :
  Сначала следует создать object compressionContext, который будет использоваться во всех операциях compression.
  Для этого служит LZ4F_createCompressionContext(), принимающая версию и structure LZ4F_preferences_t.
  Переданная версия должна быть LZ4F_VERSION. Она позволяет отслеживать возможные несовместимые различия между binaries.
  function предоставит pointer на выделенный object LZ4F_compressionContext_t.
  Если результат LZ4F_errorCode_t не OK_NoError, при создании context произошла ошибка.
  object может освободить свою memory с помощью LZ4F_freeCompressionContext();

  </details>

  **Реализация C:** [lz4frame.c:785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-785)

  Источник: [lz4frame.c:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-776) · [lz4frame.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-339) · [Адаптер LMX: archive.lm2:2542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2542)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_5f4bfc960aab214d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Исходник C: lz4frame.h:354 (lz4: LZ4F_createCompressionContext)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-354) · [Адаптер LMX: archive.lm2:2542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2542)

- [`archive\LZ4F_createCompressionContext_advanced`](../../docs/core_catalog/bindings/archive.lm2#L1358)

  -********************************* Расширенные function сжатия *********************************

  **Форма вызова [`LZ4F_createCompressionContext_advanced`](../../docs/core_catalog/bindings/archive.lm2#L1358):**

  ```lm2
  archive\lz4\LZ4F_createCompressionContext_advanced(input_customMem input_version)
  ```

  **Реализация C:** [lz4frame.c:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-763)

  Источник: [lz4frame.c:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-758) · [lz4frame.h:898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-898) · [Адаптер LMX: archive.lm2:1349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1349)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_cc52dedfe58be919).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Исходник C: lz4frame.h:898 (lz4: LZ4F_createCompressionContext_advanced)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-898) · [Адаптер LMX: archive.lm2:1349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1349)

- [`archive\LZ4F_freeCompressionContext`](../../docs/core_catalog/bindings/archive.lm2#L2814)

  **Форма вызова [`LZ4F_freeCompressionContext`](../../docs/core_catalog/bindings/archive.lm2#L2814):**

  ```lm2
  archive\lz4\LZ4F_freeCompressionContext(input_cctx)
  ```

  **Реализация C:** [lz4frame.c:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-796)

  Источник: [lz4frame.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-355) · [Адаптер LMX: archive.lm2:2808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2808)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_f5c52f591f5cb304).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Исходник C: lz4frame.h:355 (lz4: LZ4F_freeCompressionContext)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-355) · [Адаптер LMX: archive.lm2:2808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2808)

- [`archive\compress_HC_extStateHC_fastReset`](../../docs/core_catalog/bindings/archive.lm2#L2440)

  Вариант LZ4_compress_HC_extStateHC().

  **Форма вызова [`LZ4_compress_HC_extStateHC_fastReset`](../../docs/core_catalog/bindings/archive.lm2#L2440):**

  ```lm2
  archive\lz4\compress_HC_extStateHC_fastReset(input_state input_src input_dst input_srcSize input_dstCapacity input_compressionLevel)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Использование этого варианта позволяет избежать дорогостоящего этапа инициализации. Вызов безопасен только в том случае, если известно, что buffer состояния уже правильно инициализирован (см. комментарий выше к LZ4_resetStreamHC_fast() для определения "correctly initialized"). На высоком уровне разница заключается в том, что эта function инициализирует предоставленное состояние вызовом LZ4_resetStreamHC_fast(), тогда как LZ4_compress_HC_extStateHC() начинается с вызова LZ4_initStreamHC().

  предполагается, что состояние правильно инициализировано, и в этом случае его размер и alignment уже проверены.

  </details>

  **Реализация C:** [lz4hc.c:1600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=ru#line-1600)

  Источник: [lz4hc.c:1598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=ru#line-1598) · [lz4hc.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.h&lang=ru#line-380) · [Адаптер LMX: archive.lm2:2425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2425)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_45470915828328f6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)

- [`archive\compress_fast_extState_fastReset`](../../docs/core_catalog/bindings/archive.lm2#L2421)

  Вариант LZ4_compress_fast_extState().

  **Форма вызова [`LZ4_compress_fast_extState_fastReset`](../../docs/core_catalog/bindings/archive.lm2#L2421):**

  ```lm2
  archive\lz4\compress_fast_extState_fastReset(input_state input_src input_dst input_srcSize input_dstCapacity input_acceleration)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Использование этого варианта позволяет избежать дорогостоящего этапа инициализации.
  Вызов безопасен только в том случае, если известно, что buffer состояния уже правильно инициализирован (см. комментарий выше к LZ4_resetStream_fast() для определения "correctly initialized").
  На высоком уровне разница заключается в том, что эта function инициализирует предоставленное состояние вызовом чего-то вроде LZ4_resetStream_fast(), тогда как LZ4_compress_fast_extState() начинается с вызова LZ4_initStream().

  LZ4_compress_fast_extState_fastReset() :
  A варианта LZ4_compress_fast_extState().

  Использование этого варианта позволяет избежать дорогостоящего этапа инициализации. Вызов безопасен только в том случае, если известно, что buffer состояния уже правильно инициализирован (см. комментарий в lz4.h к LZ4_resetStream_fast() для определения "correctly initialized").

  </details>

  **Реализация C:** [lz4.c:1569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-1569)

  Источник: [lz4.c:1560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-1560) · [lz4.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=ru#line-618) · [Адаптер LMX: archive.lm2:2395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2395)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_96bf5921acdc9697).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Исходник C: lz4.h:628 (lz4: LZ4_compress_fast_extState_fastReset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=ru#line-628) · [Адаптер LMX: archive.lm2:2395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2395)

- [`archive\Lzma2Enc_Create`](../../docs/core_catalog/bindings/archive.lm2#L4256)

  Z7_DECLARE_HANDLE(CLzma2EncHandle)

  **Форма вызова [`Lzma2Enc_Create`](../../docs/core_catalog/bindings/archive.lm2#L4256):**

  ```lm2
  archive\lzma_sdk\Lzma2Enc_Create(input_alloc input_allocBig)
  ```

  Источник: [Lzma2Enc.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Enc.h&lang=ru#line-42) · [Адаптер LMX: archive.lm2:4249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-4249) · [Lzma2Enc.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Enc.h&lang=ru#line-44) · [Адаптер LMX: archive.lm2:4249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-4249)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_756b24afadc650b9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Lzma2Enc_Destroy`](../../docs/core_catalog/bindings/archive.lm2#L3502)

  **Форма вызова [`Lzma2Enc_Destroy`](../../docs/core_catalog/bindings/archive.lm2#L3502):**

  ```lm2
  archive\lzma_sdk\Lzma2Enc_Destroy(input_p)
  ```

  Источник: [Lzma2Enc.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Enc.h&lang=ru#line-45) · [Адаптер LMX: archive.lm2:3498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-3498)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_c0d11dec3f9aa958).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LzmaEnc_Create`](../../docs/core_catalog/bindings/archive.lm2#L4298)

  Z7_DECLARE_HANDLE(CLzmaEncHandle)

  **Форма вызова [`LzmaEnc_Create`](../../docs/core_catalog/bindings/archive.lm2#L4298):**

  ```lm2
  archive\lzma_sdk\LzmaEnc_Create(input_alloc)
  ```

  Источник: [LzmaEnc.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaEnc.h&lang=ru#line-61) · [Адаптер LMX: archive.lm2:4292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-4292) · [LzmaEnc.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaEnc.h&lang=ru#line-63) · [Адаптер LMX: archive.lm2:4292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-4292)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_94339ddec32d49c6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LzmaEnc_Destroy`](../../docs/core_catalog/bindings/archive.lm2#L4663)

  **Форма вызова [`LzmaEnc_Destroy`](../../docs/core_catalog/bindings/archive.lm2#L4663):**

  ```lm2
  archive\lzma_sdk\LzmaEnc_Destroy(input_p input_alloc input_allocBig)
  ```

  Источник: [LzmaEnc.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaEnc.h&lang=ru#line-64) · [Адаптер LMX: archive.lm2:4656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-4656)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_932e9d642a4e8b86).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzEnc_Create`](../../docs/core_catalog/bindings/archive.lm2#L4267)

  Z7_DECLARE_HANDLE(CXzEncHandle)

  **Форма вызова [`XzEnc_Create`](../../docs/core_catalog/bindings/archive.lm2#L4267):**

  ```lm2
  archive\lzma_sdk\XzEnc_Create(input_alloc input_allocBig)
  ```

  Источник: [XzEnc.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXzEnc.h&lang=ru#line-47) · [Адаптер LMX: archive.lm2:4260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-4260) · [XzEnc.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXzEnc.h&lang=ru#line-49) · [Адаптер LMX: archive.lm2:4260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-4260)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_e4e67b2a14f85836).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzEnc_Destroy`](../../docs/core_catalog/bindings/archive.lm2#L3914)

  **Форма вызова [`XzEnc_Destroy`](../../docs/core_catalog/bindings/archive.lm2#L3914):**

  ```lm2
  archive\lzma_sdk\XzEnc_Destroy(input_p)
  ```

  Источник: [XzEnc.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXzEnc.h&lang=ru#line-50) · [Адаптер LMX: archive.lm2:3910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-3910)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_838816b18ad119c8).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\deflateInit`](../../docs/core_catalog/bindings/archive.lm2#L8906)

  Совместимость с zlib API. См. вызываемые function для документации.

  **Форма вызова [`deflateInit`](../../docs/core_catalog/bindings/archive.lm2#L8906):**

  ```lm2
  archive\miniz\deflateInit(input_pStream input_level)
  ```

  **Реализация в заголовке:** [miniz.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-502) · [Адаптер LMX: archive.lm2:8896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8896)

  Источник: [miniz.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-501) · [Адаптер LMX: archive.lm2:8896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8896) · [miniz.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-502) · [Адаптер LMX: archive.lm2:8896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8896)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_3ee4f2b0d810cc13).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:502 (miniz: deflateInit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-502) · [Адаптер LMX: archive.lm2:8896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8896)

- [`archive\deflateInit2`](../../docs/core_catalog/bindings/archive.lm2#L8953)

  **Форма вызова [`deflateInit2`](../../docs/core_catalog/bindings/archive.lm2#L8953):**

  ```lm2
  archive\miniz\deflateInit2(input_pStream input_level input_method input_window_bits input_mem_level input_strategy)
  ```

  **Реализация в заголовке:** [miniz.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-506) · [Адаптер LMX: archive.lm2:8939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8939)

  Источник: [miniz.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-506) · [Адаптер LMX: archive.lm2:8939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8939)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_4e91f329c21442f9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:506 (miniz: deflateInit2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-506) · [Адаптер LMX: archive.lm2:8939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8939)

- [`archive\deflateInit2_`](../../docs/core_catalog/bindings/archive.lm2#L13245)

  **Форма вызова [`deflateInit2_`](../../docs/core_catalog/bindings/archive.lm2#L13245):**

  ```lm2
  archive\zlib\deflateInit2_(input_strm input_level input_method input_windowBits input_memLevel input_strategy input_version input_stream_size)
  ```

  **Реализация C:** [deflate.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=ru#line-387)

  Источник: [zlib.h:1917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1917) · [Адаптер LMX: archive.lm2:13229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-13229)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_c302209dfbb81ea5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\deflateInit_`](../../docs/core_catalog/bindings/archive.lm2#L13147)

  deflateInit и inflateInit — это макросы, позволяющие проверить версию zlib и представление z_stream compiler:

  **Форма вызова [`deflateInit_`](../../docs/core_catalog/bindings/archive.lm2#L13147):**

  ```lm2
  archive\zlib\deflateInit_(input_strm input_level input_version input_stream_size)
  ```

  **Реализация C:** [deflate.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=ru#line-379)

  Источник: [zlib.h:1910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1910) · [Адаптер LMX: archive.lm2:13134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-13134) · [zlib.h:1913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1913) · [Адаптер LMX: archive.lm2:13134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-13134)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_db085480176c5ee7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\deflateResetKeep`](../../docs/core_catalog/bindings/archive.lm2#L13626)

  **Форма вызова [`deflateResetKeep`](../../docs/core_catalog/bindings/archive.lm2#L13626):**

  ```lm2
  archive\zlib\deflateResetKeep(input_arg1)
  ```

  **Реализация C:** [deflate.c:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=ru#line-644)

  Источник: [zlib.h:2051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-2051) · [Адаптер LMX: archive.lm2:13621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-13621) · [deflate.c:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=ru#line-644)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_d4317138babdac47).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\heatshrink_encoder_alloc`](../../docs/core_catalog/bindings/archive.lm2#L268)

  Выделите новую структуру кодировщика и ее buffer. Возвращает NULL в случае ошибки.

  **Форма вызова [`heatshrink_encoder_alloc`](../../docs/core_catalog/bindings/archive.lm2#L268):**

  ```lm2
  archive\heatshrink\heatshrink_encoder_alloc(input_window_sz2 input_lookahead_sz2)
  ```

  **Реализация C:** [heatshrink_encoder.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.c&lang=ru#line-70)

  Источник: [heatshrink_encoder.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=ru#line-81) · [Адаптер LMX: archive.lm2:261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-261) · [heatshrink_encoder.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=ru#line-83) · [Адаптер LMX: archive.lm2:261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-261)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_heatshrink.ru.md#method-capi_fd628a7f774b29bc).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZSS](https://ru.wikipedia.org/wiki/LZSS) · [Исходник C: heatshrink_encoder.h:83 (heatshrink: heatshrink_encoder_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=ru#line-83) · [Адаптер LMX: archive.lm2:261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-261)

- [`archive\heatshrink_encoder_free`](../../docs/core_catalog/bindings/archive.lm2#L249)

  Освободите кодировщик.

  **Форма вызова [`heatshrink_encoder_free`](../../docs/core_catalog/bindings/archive.lm2#L249):**

  ```lm2
  archive\heatshrink\heatshrink_encoder_free(input_hse)
  ```

  **Реализация C:** [heatshrink_encoder.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.c&lang=ru#line-106)

  Источник: [heatshrink_encoder.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=ru#line-86) · [Адаптер LMX: archive.lm2:243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-243) · [heatshrink_encoder.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=ru#line-87) · [Адаптер LMX: archive.lm2:243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-243)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_heatshrink.ru.md#method-capi_8d6e64b00066c6c1).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: LZSS](https://ru.wikipedia.org/wiki/LZSS) · [Исходник C: heatshrink_encoder.h:87 (heatshrink: heatshrink_encoder_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=ru#line-87) · [Адаптер LMX: archive.lm2:243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-243)

- [`archive\heatshrink_encoder_reset`](../../docs/core_catalog/bindings/archive.lm2#L256)

  Сбросьте кодировщик.

  **Форма вызова [`heatshrink_encoder_reset`](../../docs/core_catalog/bindings/archive.lm2#L256):**

  ```lm2
  archive\heatshrink\heatshrink_encoder_reset(input_hse)
  ```

  **Реализация C:** [heatshrink_encoder.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.c&lang=ru#line-118)

  Источник: [heatshrink_encoder.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=ru#line-90) · [Адаптер LMX: archive.lm2:243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-243) · [heatshrink_encoder.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=ru#line-91) · [Адаптер LMX: archive.lm2:243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-243)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_heatshrink.ru.md#method-capi_4f059dbaf5fcefb3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZSS](https://ru.wikipedia.org/wiki/LZSS) · [Исходник C: heatshrink_encoder.h:91 (heatshrink: heatshrink_encoder_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=ru#line-91) · [Адаптер LMX: archive.lm2:243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-243)

- [`archive\deflateReset`](../../docs/core_catalog/bindings/archive.lm2#L10200)

  **Форма вызова [`deflateReset`](../../docs/core_catalog/bindings/archive.lm2#L10200):**

  ```lm2
  archive\miniz\deflateReset(input_pStream)
  ```

  **Реализация в заголовке:** [miniz.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-510) · [Адаптер LMX: archive.lm2:10190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10190)

  Источник: [miniz.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-510) · [Адаптер LMX: archive.lm2:10190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10190)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_9d26dff42507450a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:510 (miniz: deflateReset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-510) · [Адаптер LMX: archive.lm2:10190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10190)

- [`archive\mz_deflateInit`](../../docs/core_catalog/bindings/archive.lm2#L8915)

  MZ_MEM_ERROR Недостаточно memory.

  **Форма вызова [`mz_deflateInit`](../../docs/core_catalog/bindings/archive.lm2#L8915):**

  ```lm2
  archive\miniz\mz_deflateInit(input_pStream input_level)
  ```

  **Реализация C:** [miniz.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-191)

  Источник: [miniz.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-366) · [Адаптер LMX: archive.lm2:8896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8896) · [miniz.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-367) · [Адаптер LMX: archive.lm2:8896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8896)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_8b160baf0bceddbb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:367 (miniz: mz_deflateInit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-367) · [Адаптер LMX: archive.lm2:8896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8896)

- [`archive\mz_deflateInit2`](../../docs/core_catalog/bindings/archive.lm2#L8967)

  mem_level должен находиться между [1, 9] (it проверено, но игнорируется miniz.c)

  **Форма вызова [`mz_deflateInit2`](../../docs/core_catalog/bindings/archive.lm2#L8967):**

  ```lm2
  archive\miniz\mz_deflateInit2(input_pStream input_level input_method input_window_bits input_mem_level input_strategy)
  ```

  **Реализация C:** [miniz.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-196)

  Источник: [miniz.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-373) · [Адаптер LMX: archive.lm2:8939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8939) · [miniz.h:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-374) · [Адаптер LMX: archive.lm2:8939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8939)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_09a1b5e3c4e812f4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:374 (miniz: mz_deflateInit2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-374) · [Адаптер LMX: archive.lm2:8939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8939)

- [`archive\mz_deflateReset`](../../docs/core_catalog/bindings/archive.lm2#L10229)

  Быстро сбрасывает компрессор без необходимости ничего перераспределять. То же, что вызов mz_deflateEnd() с последующим mz_deflateInit()/mz_deflateInit2()..

  **Форма вызова [`mz_deflateReset`](../../docs/core_catalog/bindings/archive.lm2#L10229):**

  ```lm2
  archive\miniz\mz_deflateReset(input_pStream)
  ```

  **Реализация C:** [miniz.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-232)

  Источник: [miniz.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-376) · [Адаптер LMX: archive.lm2:10190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10190) · [miniz.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-377) · [Адаптер LMX: archive.lm2:10190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10190)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_98558f4f5728cb97).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:377 (miniz: mz_deflateReset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-377) · [Адаптер LMX: archive.lm2:10190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10190)

- [`archive\tdefl_compressor_alloc`](../../docs/core_catalog/bindings/archive.lm2#L10438)

  размер structure и механизм распределения.

  **Форма вызова [`tdefl_compressor_alloc`](../../docs/core_catalog/bindings/archive.lm2#L10438):**

  ```lm2
  archive\miniz\tdefl_compressor_alloc()
  ```

  **Реализация C:** [miniz_tdef.c:1583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1583)

  Источник: [miniz_tdef.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-190) · [Адаптер LMX: archive.lm2:10432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10432) · [miniz_tdef.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-191) · [Адаптер LMX: archive.lm2:10432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10432)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_3322e95e25579dd6).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_tdef.h:191 (miniz: tdefl_compressor_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-191) · [Адаптер LMX: archive.lm2:10432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10432)

- [`archive\tdefl_compressor_free`](../../docs/core_catalog/bindings/archive.lm2#L10637)

  **Форма вызова [`tdefl_compressor_free`](../../docs/core_catalog/bindings/archive.lm2#L10637):**

  ```lm2
  archive\miniz\tdefl_compressor_free(input_pComp)
  ```

  **Реализация C:** [miniz_tdef.c:1588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1588)

  Источник: [miniz_tdef.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-192) · [Адаптер LMX: archive.lm2:10632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10632)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_ee4ddda6c61f487b).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_tdef.h:192 (miniz: tdefl_compressor_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-192) · [Адаптер LMX: archive.lm2:10632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10632)

- [`archive\tdefl_init`](../../docs/core_catalog/bindings/archive.lm2#L10016)

  **Форма вызова [`tdefl_init`](../../docs/core_catalog/bindings/archive.lm2#L10016):**

  ```lm2
  archive\miniz\tdefl_init(input_d input_pPut_buf_func input_pPut_buf_user input_flags)
  ```

  **Реализация C:** [miniz_tdef.c:1340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1340)

  Источник: [miniz_tdef.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-168) · [Адаптер LMX: archive.lm2:10003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10003) · [miniz_tdef.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-169) · [Адаптер LMX: archive.lm2:10003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10003)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_50d50212ecf3a801).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_tdef.h:169 (miniz: tdefl_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-169) · [Адаптер LMX: archive.lm2:10003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10003)

- [`archive\zlib\deflateReset`](../../docs/core_catalog/bindings/archive.lm2#L13689)

  Устанавливает stream назначения как полную копию исходного stream.

  **Форма вызова [`deflateReset`](../../docs/core_catalog/bindings/archive.lm2#L13689):**

  ```lm2
  archive\zlib\deflateReset(input_strm)
  ```

  <a id="worked-capi_0199d8daa46d846b"></a>
  **Пример на LMX · `deflateReset`**

  Сверим ответ `deflateReset` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed := archive\zlib\deflateReset(strm), matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function может быть полезна, когда будет опробовано несколько стратегий сжатия, например, когда существует несколько способов предварительной обработки входных данных с помощью фильтра.  stream, которые будут отброшены, затем следует освободить вызовом deflateEnd.  Обратите внимание, что deflateCopy дублирует состояние внутреннего сжатия, которое может быть довольно большим, поэтому эта стратегия медленная и может потреблять много memory.

  deflateCopy возвращает Z_OK в случае успеха, Z_MEM_ERROR, если недостаточно memory, Z_STREAM_ERROR, если состояние исходного stream было противоречивым (например, zalloc был Z_NULL).  msg остается неизменным как в источнике, так и в пункте назначения.  Если deflateCopy завершается сбоем и dest не Z_NULL, тогда dest->state устанавливается в Z_NULL, а dest в противном случае не изменяется, так что deflateEnd(dest) можно вызывать безопасно, хотя dest не является пригодным для использования stream.

  </details>

  **Реализация C:** [deflate.c:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=ru#line-718)

  Источник: [zlib.h:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-686) · [Адаптер LMX: archive.lm2:13675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-13675) · [zlib.h:704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-704) · [Адаптер LMX: archive.lm2:13675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-13675)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_0199d8daa46d846b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

### Словари и подготовленные состояния

| Аргументы | Назначение и использование |
| --- | --- |
| `src`, `srcSize` | Исходные байты и их доступная длина либо входной поток. В потоковых API состояние input также хранит текущую позицию чтения. |
| `dstCapacity`, `dst`, `dstBuffer` | Назначение и доступная ёмкость в байтах. Фактический объём результата получают отдельно: из результата вызова или счётчика, указанного в контракте метода. |
| `cctx`, `cdict`, `strm` | Контекст кодера, декодера или подготовленный словарь выбранного семейства. Потоковые вызовы продолжают состояние этого объекта. |
| `dict`, `dictBuffer`, `dictSize`, `dictionary`, `dictLength` | Входной словарь и его размер в байтах. В `deflateSetDictionary`/`inflateSetDictionary` читаются `dictionary` и `dictLength`; в `*GetDictionary` оба параметра принимают результат: байты текущего словаря и их число. |
| `compressionLevel`, `prefsPtr`, `preferencesPtr` | Уровень, скорость и параметры формата. props/propsSize передают свойства LZMA, а preferences/params — настройки конкретного кодека. |
| `sequenceProducer`, `sequenceProducerState` | Callback Zstandard формирует последовательности литералов и совпадений; вторым параметром передаётся его пользовательское состояние. |
| `cdict`, `fParams`, `pledgedSrcSize` | `cdict` — подготовленный словарь сжатия. `fParams` задаёт параметры кадра Zstandard, `pledgedSrcSize` — обещанный полный размер входа в байтах. |

- [`archive\LZ4F_compressBegin_usingCDict`](../../docs/core_catalog/bindings/archive.lm2#L1749)

  стабильно с версии 1.10 Инициирует сжатие словаря потоковой передачи и записывает заголовок frame в dstBuffer. Успех гарантирован при @dstCapacity >= LZ4F_HEADER_SIZE_MAX bytes (см. LZ4F_compressBegin()). не является обязательным: можно указать NULL в качестве argument, однако обратите внимание, что это единственный способ вставить @dictID в заголовок frame. должен пережить сеанс сжатия.

  **Результат:** : количество byte, записанных в dstBuffer для заголовка или error code, который можно проверить с помощью LZ4F_isError().

  **Форма вызова [`LZ4F_compressBegin_usingCDict`](../../docs/core_catalog/bindings/archive.lm2#L1749):**

  ```lm2
  archive\lz4\LZ4F_compressBegin_usingCDict(input_cctx input_dstBuffer input_dstCapacity input_cdict input_prefsPtr)
  ```

  **Реализация C:** [lz4frame.c:1112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-1112)

  Источник: [lz4frame.h:731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-731) · [Адаптер LMX: archive.lm2:1728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1728) · [lz4frame.h:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-740) · [Адаптер LMX: archive.lm2:1728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1728)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_6e734cddaa8451e5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Исходник C: lz4frame.h:740 (lz4: LZ4F_compressBegin_usingCDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-740) · [Адаптер LMX: archive.lm2:1728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1728)

- [`archive\LZ4F_compressBegin_usingDict`](../../docs/core_catalog/bindings/archive.lm2#L1723)

  стабильно с версии 1.10 Инициирует потоковую передачу сжатия по словарю и записывает заголовок frame в dstBuffer. Успех гарантирован при @dstCapacity >= LZ4F_HEADER_SIZE_MAX bytes (см. LZ4F_compressBegin()). не является обязательным: можно указать NULL в качестве argument, однако это единственный способ указать dictID в заголовке frame. должен пережить сеанс сжатия.

  **Результат:** : количество byte, записанных в dstBuffer для заголовка, или error code (который можно проверить с помощью LZ4F_isError()). В случае независимых блоков каждый блок использует словарь, как и в случае с CDict (LZ4F_compressBegin_usingCDict()), а также в случае связанных блоков при многопоточном сжатии nbWorkers >= 1 ().
  Связанные блоки с nbWorkers == 0  используют словарь как историю, предшествующую первому блоку.
  Словарь переваривается при каждом запуске frame для его уровня сжатия: быстрее, чем LZ4F_createCDict(), но менее тщательно на быстрых уровнях (frame могут быть немного больше, чем при использовании CDict, или меньше на уровне 2).
  Чтобы сжать несколько frame, выберите CDict.

  **Форма вызова [`LZ4F_compressBegin_usingDict`](../../docs/core_catalog/bindings/archive.lm2#L1723):**

  ```lm2
  archive\lz4\LZ4F_compressBegin_usingDict(input_cctx input_dstBuffer input_dstCapacity input_dictBuffer input_dictSize input_prefsPtr)
  ```

  **Реализация C:** [lz4frame.c:1102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-1102)

  Источник: [lz4frame.h:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-656) · [Адаптер LMX: archive.lm2:1696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1696) · [lz4frame.h:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-672) · [Адаптер LMX: archive.lm2:1696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1696)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_bf973f07b73f3eb5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Исходник C: lz4frame.h:672 (lz4: LZ4F_compressBegin_usingDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-672) · [Адаптер LMX: archive.lm2:1696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1696)

- [`archive\LZ4F_compressFrame_usingCDict`](../../docs/core_catalog/bindings/archive.lm2#L1661)

  стабильно с версии 1.10 Сжимайте весь srcBuffer в действительный frame LZ4, используя обработанный словарь. должен указывать на context, созданный LZ4F_createCompressionContext().

  **Результат:** : количество byte, записанных в dstBuffer.
  или error code в случае сбоя (можно проверить с помощью LZ4F_isError())
  Примечание. Для более крупных входных данных, генерирующих несколько независимых блоков, эта точка входа использует словарь для каждого блока.

  : количество byte, записанных в dstBuffer, или error code в случае сбоя (можно проверить с помощью LZ4F_isError())

  **Форма вызова [`LZ4F_compressFrame_usingCDict`](../../docs/core_catalog/bindings/archive.lm2#L1661):**

  ```lm2
  archive\lz4\LZ4F_compressFrame_usingCDict(input_cctx input_dst input_dstCapacity input_src input_srcSize input_cdict input_preferencesPtr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  стабильно с версии 1.10 Сжимайте весь srcBuffer в действительный frame LZ4, используя обработанный словарь. должен указывать на context, созданный LZ4F_createCompressionContext(). Если @cdict==NULL, сжимайте без словаря. Успех гарантирован, если разрешен @dstCapacity >= LZ4F_compressFrameBound(srcSize, preferencesPtr). A меньшего размера @dstCapacity: предпринимается попытка сжатия, которая завершается неудачей с LZ4F_ERROR_dstCapacity_tooSmall, если frame не помещается. structure LZ4F_preferences_t необязательна: можно указать NULL в качестве argument, но это не рекомендуется, поскольку это единственный способ указать @dictID в заголовке frame.

  LZ4F_compressFrame_usingCDict() :
  Сжать srcBuffer с использованием dictionary за один шаг.
  cdict может быть NULL; в этом случае dictionary не используется.
  Успех гарантирован при dstCapacity >= LZ4F_compressFrameBound(srcSize, preferencesPtr).
  Иначе, если frame не помещается, сжатие завершается ошибкой dstCapacity_tooSmall.
  Structure LZ4F_preferences_t необязательна: в качестве argument можно передать NULL.
  Однако только через неё можно передать dictID, поэтому такой вариант не рекомендуется.

  </details>

  **Реализация C:** [lz4frame.c:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-580)

  Источник: [lz4frame.c:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-570) · [lz4frame.h:711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-711) · [Адаптер LMX: archive.lm2:1633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1633)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_315fd6294166b280).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Исходник C: lz4frame.h:725 (lz4: LZ4F_compressFrame_usingCDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-725) · [Адаптер LMX: archive.lm2:1633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1633)

- [`archive\compressBegin_usingCDict`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_bbbbd21d58448763)

  < примечание: произойдет сбой, если cdict==NULL

  **Форма вызова `ZSTD_compressBegin_usingCDict`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [zstd.c:29471](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29471)

  Источник: [zstd.h:3104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3104) · [Описание LMX: archives_zstd.lmx:120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-120)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_bbbbd21d58448763).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:3104 (zstd: ZSTD_compressBegin_usingCDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3104) · [Описание LMX: archives_zstd.lmx:120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-120)

- [`archive\compressBegin_usingCDict_advanced`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_c233b9717fb39d2c)

  parameter сжатия уже установлены в cdict. pledgedSrcSize должен быть правильным. Если srcSize неизвестен, используйте макрос ZSTD_CONTENTSIZE_UNKNOWN.

  **Форма вызова `ZSTD_compressBegin_usingCDict_advanced`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [zstd.c:29456](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29456)

  Источник: [zstd.h:3117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3117) · [Описание LMX: archives_zstd.lmx:121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-121)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_c233b9717fb39d2c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:3117 (zstd: ZSTD_compressBegin_usingCDict_advanced)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3117) · [Описание LMX: archives_zstd.lmx:121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-121)

- [`archive\compressBegin_usingDict`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_0186d65c5b0142f6)

  **Форма вызова `ZSTD_compressBegin_usingDict`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [zstd.c:28882](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-28882)

  Источник: [zstd.h:3102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3102) · [Описание LMX: archives_zstd.lmx:122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-122)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_0186d65c5b0142f6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:3102 (zstd: ZSTD_compressBegin_usingDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3102) · [Описание LMX: archives_zstd.lmx:122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-122)

- [`archive\compress_usingCDict`](../../docs/core_catalog/bindings/archive.lm2#L15134)

  Сжатие с использованием переваренного словаря. Рекомендуется, когда один и тот же словарь используется несколько раз. Примечание. Уровень сжатия _определяется при создании словаря time_, а parameter frame жестко запрограммированы (dictID=да, contentSize=да, контрольная сумма=нет).

  **Фрагмент исходного примера:**

  ```c
   * advanced API: ZSTD_CCtx_setParameter(), ZSTD_CCtx_refCDict(),
   * and ZSTD_compress2().
   */
  ZSTD_CCtx* const cctx = ZSTD_createCCtx();
  CHECK(cctx != NULL, "ZSTD_createCCtx() failed!");
  size_t const cSize = ZSTD_compress_usingCDict(cctx, cBuff, cBuffSize, fBuff, fSize, cdict);
  CHECK_ZSTD(cSize);

  saveFile_orDie(oname, cBuff, cSize);

  /* success */
  printf("%25s : %6u -> %7u - %s \n", fname, (unsigned)fSize, (unsigned)cSize, oname);

  ```

  Укажите исходные файлы. Примерам `dictionary_*` также нужен файл словаря. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`ZSTD_compress_usingCDict`](../../docs/core_catalog/bindings/archive.lm2#L15134):**

  ```lm2
  archive\zstd\compress_usingCDict(input_cctx input_dst input_dstCapacity input_src input_srcSize input_cdict)
  ```

  **Реализация C:** [zstd.c:29504](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29504)

  Источник: [zstd.h:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1042) · [Адаптер LMX: archive.lm2:15116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15116) · [zstd.h:1047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1047) · [Адаптер LMX: archive.lm2:15116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15116)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_6769cf30a5489526).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1047 (zstd: ZSTD_compress_usingCDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1047) · [Адаптер LMX: archive.lm2:15116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15116)

- [`archive\compress_usingCDict_advanced`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_21ea11cd55880e80)

  **Форма вызова `ZSTD_compress_usingCDict_advanced`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [zstd.c:29491](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29491)

  Источник: [zstd.h:2079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2079) · [Описание LMX: archives_zstd.lmx:135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-135)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_21ea11cd55880e80).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2079 (zstd: ZSTD_compress_usingCDict_advanced)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2079) · [Описание LMX: archives_zstd.lmx:135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-135)

- [`archive\compress_usingDict`](../../docs/core_catalog/bindings/archive.lm2#L15088)

  Сжатие на явном уровне сжатия с использованием словаря. Словарем может быть любой произвольный сегмент данных (также называемый префиксом) или buffer с указанной информацией (см. zdict.h). Примечание. Эта function загружает словарь, что приводит к значительной задержке запуска. Он предназначен для словаря, используемого только один раз. Примечание 2: При `dict == NULL || dictSize < 8` словарь не используется.

  **Форма вызова [`ZSTD_compress_usingDict`](../../docs/core_catalog/bindings/archive.lm2#L15088):**

  ```lm2
  archive\zstd\compress_usingDict(input_ctx input_dst input_dstCapacity input_src input_srcSize input_dict input_dictSize input_compressionLevel)
  ```

  **Реализация C:** [zstd.c:29024](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29024)

  Источник: [zstd.h:990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-990) · [Адаптер LMX: archive.lm2:15065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15065) · [zstd.h:997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-997) · [Адаптер LMX: archive.lm2:15065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15065)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_7a8d2bfc173590cd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:997 (zstd: ZSTD_compress_usingDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-997) · [Адаптер LMX: archive.lm2:15065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15065)

- [`archive\registerSequenceProducer`](../../docs/core_catalog/bindings/archive.lm2#L15037)

  Укажите zstd использовать function внешнего производителя последовательности на уровне блока.

  **Форма вызова [`ZSTD_registerSequenceProducer`](../../docs/core_catalog/bindings/archive.lm2#L15037):**

  ```lm2
  archive\zstd\registerSequenceProducer(input_cctx input_sequenceProducerState input_sequenceProducer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  sequenceProducerState должен быть инициализирован вызывающей стороной, и вызывающая сторона несет ответственность за управление ее lifetime. Этот parameter является неизменным для всех видов сжатия. Он останется установленным до тех пор, пока пользователь явно не сбросит parameter сжатия.

  Регистрация производителя последовательности считается "advanced parameter", частью "advanced API". Это означает, что это повлияет только на API сжатия, которые учитывают расширенные parameter, такие как compress2() и compressStream2().
  Старые API сжатия, такие как compressCCtx(), появившиеся до появления "advanced parameters", будут игнорировать любые настройки внешнего производителя последовательности.

  Производителем последовательности может быть "cleared" путем регистрации pointer function NULL. Это снимает все ограничения, описанные выше в разделе "LIMITATIONS" документации API.

  Пользователю настоятельно рекомендуется прочитать полную документацию API (выше) перед вызовом этой function.

  </details>

  **Реализация C:** [zstd.c:32077](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-32077)

  Источник: [zstd.h:3012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3012) · [Адаптер LMX: archive.lm2:15027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15027) · [zstd.h:3032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3032) · [Адаптер LMX: archive.lm2:15027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15027)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_0204a01127fc15e3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:3032 (zstd: ZSTD_registerSequenceProducer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3032) · [Адаптер LMX: archive.lm2:15027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15027)

- [`archive\deflateGetDictionary`](../../docs/core_catalog/bindings/archive.lm2#L13284)

  Инициализирует словарь сжатия из заданной последовательности byte без создания сжатого вывода.

  **Форма вызова [`deflateGetDictionary`](../../docs/core_catalog/bindings/archive.lm2#L13284):**

  ```lm2
  archive\zlib\deflateGetDictionary(input_strm input_dictionary input_dictLength)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Инициализирует словарь сжатия из заданной последовательности byte без создания сжатого вывода. При использовании format zlib эту function необходимо вызывать сразу после deflateInit, deflateInit2  или deflateReset и перед любым вызовом deflate. При выполнении необработанного выкачивания эту function необходимо вызывать либо перед любым вызовом выкачивания, либо сразу после завершения блока выкачивания, т. е. после того, как весь ввод был использован и весь вывод был доставлен при использовании любой из опций сброса Z_BLOCK, Z_PARTIAL_FLUSH, Z_SYNC_FLUSH,  или Z_FULL_FLUSH. Компрессор и декомпрессор должны использовать один и тот же словарь (см. inflateSetDictionary).

  Словарь должен состоять из string (последовательностей byte), которые могут позже встретиться в данных, подлежащих сжатию, при этом наиболее часто используемые string желательно помещать в конец словаря.  Использование словаря наиболее полезно, когда данные, подлежащие сжатию, короткие и могут быть предсказаны с хорошей точностью; тогда данные можно сжать лучше, чем с пустым словарем по умолчанию.

  В зависимости от размера structure данных сжатия, выбранного deflateInit или deflateInit2, часть словаря фактически может быть отброшена, например, если словарь больше, чем размер окна, указанный в deflateInit или deflateInit2.  Таким образом, string, которые могут оказаться наиболее полезными, следует помещать в конец словаря, а не в начало.  Кроме того, текущая реализация deflate будет использовать максимум размер окна минус 262 byte предоставленного словаря.

  По возвращении из этой function для strm->adler устанавливается значение словаря Adler-32; декомпрессор может позже использовать это значение, чтобы определить, какой словарь использовался компрессором.  (Значение Adler-32 применяется ко всему словарю, даже если компрессором фактически используется только часть словаря.) Если было запрошено необработанное дефлирование, то значение Adler-32 не вычисляется и strm->adler не устанавливается.

  deflateSetDictionary возвращает Z_OK в случае успеха или Z_STREAM_ERROR, если parameter недействителен (например, словарь имеет значение Z_NULL) или состояние stream противоречиво (например, если для этого stream уже была вызвана дефляция или если не на границе блока для необработанного дефляции).  deflateSetDictionary не выполняет никакого сжатия: это будет сделано с помощью deflate().

  </details>

  **Реализация C:** [deflate.c:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=ru#line-625)

  Источник: [zlib.h:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-621) · [Адаптер LMX: archive.lm2:13271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-13271) · [zlib.h:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-662) · [Адаптер LMX: archive.lm2:13271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-13271)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_d8ae9843d9ba0e0a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\deflateSetDictionary`](../../docs/core_catalog/bindings/archive.lm2#L13311)

  ZEXTERN int ZEXPORT deflateInit2(z_streamp strm, уровень int, method int, стратегия int windowBits, int memLevel, int );

  **Форма вызова [`deflateSetDictionary`](../../docs/core_catalog/bindings/archive.lm2#L13311):**

  ```lm2
  archive\zlib\deflateSetDictionary(input_strm input_dictionary input_dictLength)
  ```

  <a id="worked-capi_0c48af9d462f9377"></a>
  **Пример на LMX · `deflateSetDictionary`**

  Сверим ответ `deflateSetDictionary` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := archive\zlib\deflateSetDictionary(strm dictionary dictLength)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это еще одна версия deflateInit с большим количеством возможностей сжатия.  field zalloc, zfree и opaque должны быть предварительно инициализированы вызывающей стороной.

  parameter method — это method сжатия.  В этой версии библиотеки это должен быть Z_DEFLATED.

  parameter windowBits представляет собой логарифм по основанию два от размера окна (размера buffer истории).  Для этой версии библиотеки оно должно находиться в диапазоне 8..15 .  Большие значения этого parameter приводят к лучшему сжатию за счет использования memory.  Значением по умолчанию является 15, если вместо него используется deflateInit.

  Для текущей реализации deflate() значение windowBits 8 (размер окна 256 byte) не поддерживается.  В результате запрос 8 приведет к 9 (окно 512-byte).  В этом случае передача 8 в inflateInit2() приведет к ошибке, когда заголовок zlib с 9 сверяется с инициализацией inflate().  Решение состоит в том, чтобы не использовать 8 с deflateInit2() с этой инициализацией или, по крайней мере, в этом случае использовать 9 с inflateInit2().

  windowBits  (также может быть -8..-15  для необработанного дефлирования).  В данном случае -windowBits определяет размер окна.  deflate() затем сгенерирует необработанные данные deflate без заголовка или концевика zlib и не будет вычислять проверочное значение.

  windowBits также может быть больше 15 для дополнительного кодирования gzip.  Добавьте 16 к windowBits, чтобы записать простой заголовок и трейлер gzip вокруг сжатых данных вместо оболочки zlib.  Заголовок gzip не будет иметь ни имени файла, ни дополнительных данных, ни комментариев, ни времени модификации (установлено в ноль), ни CRC заголовка, а для операционной системы будет установлено соответствующее значение, если операционная система была определена во время компиляции.  Если записывается stream gzip, strm->adler — это CRC-32  вместо Adler-32.

  Для кодирования raw deflate или gzip запрос на байтовое окно 256 отклоняется как недействительный, поскольку только заголовок zlib предоставляет средство передачи размера окна декомпрессору.

  parameter memLevel указывает, сколько memory следует выделить для состояния внутреннего сжатия.  memLevel=1  использует минимум memory, но работает медленно и снижает степень сжатия; memLevel=9  использует максимум memory для оптимальной скорости.  Значение по умолчанию — 8.  См. zconf.h, чтобы узнать общее использование memory в зависимости от windowBits и memLevel.

  parameter стратегии используется для настройки алгоритма сжатия. Используйте значение Z_DEFAULT_STRATEGY для обычных данных, Z_FILTERED для данных, созданных фильтром (или предиктором), Z_RLE, чтобы ограничить расстояния совпадения единицей (кодирование длин серий), или Z_HUFFMAN_ONLY, чтобы принудительно использовать только кодирование Хаффмана (без сопоставления string). Отфильтрованные данные состоят в основном из небольших значений с несколько случайным распределением, создаваемых фильтрами PNG.

  В этом случае алгоритм сжатия настроен на лучшее сжатие. Эффект Z_FILTERED заключается в том, чтобы принудительно использовать больше кода Хаффмана и меньше совпадений string, чем по умолчанию; он занимает промежуточное положение между Z_DEFAULT_STRATEGY и Z_HUFFMAN_ONLY. Z_RLE , почти так же быстр, как Z_HUFFMAN_ONLY, но должен обеспечивать лучшее сжатие данных изображения PNG, чем только Huffman.

  Степень совпадения string от большинства до отсутствия: Z_DEFAULT_STRATEGY, Z_FILTERED, Z_RLE, , затем Z_HUFFMAN_ONLY. parameter стратегии влияет на степень сжатия, но никогда не влияет на правильность сжатого вывода, даже если он не установлен оптимально для данных данных. Z_FIXED использует сопоставление string по умолчанию, но предотвращает использование динамических кодов Хаффмана, что позволяет использовать более простой декодер для специальных приложений.

  deflateInit2 возвращает Z_OK в случае успеха, Z_MEM_ERROR, если недостаточно memory, Z_STREAM_ERROR, если какой-либо parameter недействителен (например, недопустимый parameter).
  method) или Z_VERSION_ERROR, если версия библиотеки zlib (zlib_version) несовместима с версией, принятой вызывающей стороной (ZLIB_VERSION).  msg имеет значение null, если нет сообщения об ошибке.  deflateInit2 не выполняет никаких действий.
  сжатие: это будет сделано с помощью deflate().

  </details>

  **Реализация C:** [deflate.c:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=ru#line-558)

  Источник: [zlib.h:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-542) · [Адаптер LMX: archive.lm2:13299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-13299) · [zlib.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-618) · [Адаптер LMX: archive.lm2:13299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-13299)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_0c48af9d462f9377).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

### Обработка последовательных порций

| Аргументы | Назначение и использование |
| --- | --- |
| `srcSize`, `src`, `srcBuffer`, `input`, `in_buf` | Исходные данные и доступная длина в байтах. В Zstandard `input` хранит буфер, размер и текущую позицию `pos`, которую вызов обновляет. |
| `dstCapacity`, `dst`, `dstBuffer`, `output`, `out_buf`, `maxDstSize` | Выходной буфер и его ёмкость в байтах. Zstandard обновляет `output.pos`. В `inflateCopy`/`deflateCopy` параметры `source` и `dest` обозначают исходный поток и место для копии его состояния. |
| `cctx`, `strm`, `hse`, `pStream`, `streamPtr`, `streamHCPtr`, `zcs` | Контекст кодера, декодера или подготовленный словарь выбранного семейства. Потоковые вызовы продолжают состояние этого объекта. |
| `dict`, `dictSize` | Содержимое словаря или префикса и его длина в байтах. В вариантах byReference исходные байты сохраняют до завершения использования контекстом. |
| `compressionLevel`, `acceleration`, `prefsPtr`, `params` | Уровень, скорость и параметры формата. props/propsSize передают свойства LZMA, а preferences/params — настройки конкретного кодека. |
| `endOp`, `input_size`, `output_size`, `srcPos`, `dstPos` | `srcPos` и `dstPos` — позиции чтения и записи в байтах; Zstandard обновляет их после вызова. `endOp` выбирает продолжение, flush или завершение. В Heatshrink `input_size` и `output_size` принимают число использованных и выданных байтов. |
| `in_buf`, `size`, `out_buf`, `out_buf_size` | Heatshrink `sink` читает не более `size` байтов из `in_buf`; `poll` записывает не более `out_buf_size` байтов в `out_buf`. |
| `bits`, `value` | В `*Prime` значение `bits` задаёт число младших битов `value`, добавляемых в битовый буфер потока. |
| `pending`, `head` | `deflatePending` записывает в `pending` число ожидающих байтов, а в `bits` — оставшиеся биты. `deflateUsed` записывает число использованных битов последнего байта. `head` передаёт заголовок gzip для записи. |
| `cOptPtr`, `pledgedSrcSize` | `cOptPtr` задаёт настройки порции LZ4F; `pledgedSrcSize` — обещанный полный размер потока Zstandard в байтах. |

- [`archive\LZ4F_compressBegin`](../../docs/core_catalog/bindings/archive.lm2#L1815)

  запишет заголовок frame в dstBuffer. Успех гарантирован при dstCapacity >= LZ4F_HEADER_SIZE_MAX bytes. Фактический размер заголовка находится между LZ4F_HEADER_SIZE_MIN и LZ4F_HEADER_SIZE_MAX, в зависимости от предпочтений, и требуется только этот размер. argument сначала проверяются: их отклонение (например, dstCapacity слишком мал) не изменяет `cctx`, поэтому текущий frame продолжается. Другие сбои (например, распределение) делают его недействительным (см. LZ4F_compressUpdate()). `prefsPtr` , это необязательно: NULL может быть предоставлен для установки всех настроек по умолчанию.

  **Результат:** : количество byte, записанных в dstBuffer для заголовка или error code (который можно проверить с помощью LZ4F_isError())

  **Форма вызова [`LZ4F_compressBegin`](../../docs/core_catalog/bindings/archive.lm2#L1815):**

  ```lm2
  archive\lz4\LZ4F_compressBegin(input_cctx input_dstBuffer input_dstCapacity input_prefsPtr)
  ```

  **Реализация C:** [lz4frame.c:1093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-1093)

  Источник: [lz4frame.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-375) · [Адаптер LMX: archive.lm2:1796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1796) · [lz4frame.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-386) · [Адаптер LMX: archive.lm2:1796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1796)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_2e464b35b2defd0e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Исходник C: lz4frame.h:386 (lz4: LZ4F_compressBegin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-386) · [Адаптер LMX: archive.lm2:1796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1796)

- [`archive\LZ4F_compressEnd`](../../docs/core_catalog/bindings/archive.lm2#L1773)

  Чтобы правильно завершить frame LZ4, вызовите LZ4F_compressEnd(). Он очистит все данные, оставшиеся в `cctx` (например, LZ4_flush()), и правильно финализирует frame с помощью endMark и контрольной суммы. Каждый вызов заполняет dstBuffer или завершает frame (v1.11.0+): хотя он возвращает dstCapacity, вывод может остаться: снова вызовите LZ4F_compressEnd() с любым dstCapacity.

  **Результат:** : количество byte, записанных в dstBuffer, или error code в случае сбоя (который можно проверить с помощью LZ4F_isError())
  dstCapacity == 0  отклонен (LZ4F_ERROR_dstCapacity_tooSmall), без изменения frame.
  После завершения или после ошибки `cctx` снова доступен для другой задачи сжатия.

  **Форма вызова [`LZ4F_compressEnd`](../../docs/core_catalog/bindings/archive.lm2#L1773):**

  ```lm2
  archive\lz4\LZ4F_compressEnd(input_cctx input_dstBuffer input_dstCapacity input_cOptPtr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Чтобы правильно завершить frame LZ4, вызовите LZ4F_compressEnd(). Он очистит все данные, оставшиеся в `cctx` (например, LZ4_flush()), и правильно финализирует frame с помощью endMark и контрольной суммы. Каждый вызов заполняет dstBuffer или завершает frame (v1.11.0+): хотя он возвращает dstCapacity, вывод может остаться: снова вызовите LZ4F_compressEnd() с любым dstCapacity.

  В однопоточном режиме один вызов завершает frame, когда dstCapacity >= LZ4F_compressBound(0, prefsPtr). До завершения только LZ4F_compressEnd() может продолжить frame (LZ4F_compressBegin() покидает его). `cOptPtr` не является обязательным: можно указать NULL, и в этом случае для всех параметров будут установлены значения по умолчанию.

  LZ4F_compressEnd() :
  Для корректного завершения сжатого frame вызовите LZ4F_compressEnd().
  Функция выполнит flush всех данных, оставшихся в compressionContext (как LZ4_flush()),
  а также корректно завершит frame, добавив endMark и (optional) checksum.
  Вызов заполняет @dstBuffer либо завершает frame:
  пока return равен @dstCapacity, может оставаться output: вызовите LZ4F_compressEnd() ещё раз.
  structure LZ4F_compressOptions_t необязательна: в качестве argument можно передать NULL.

  </details>

  **Реализация C:** [lz4frame.c:2656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-2656)

  Источник: [lz4frame.c:2645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-2645) · [lz4frame.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-452) · [Адаптер LMX: archive.lm2:1754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1754)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_956619cc8a84e6e8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Исходник C: lz4frame.h:466 (lz4: LZ4F_compressEnd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-466) · [Адаптер LMX: archive.lm2:1754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1754)

- [`archive\LZ4F_compressUpdate`](../../docs/core_catalog/bindings/archive.lm2#L1691)

  LZ4F_compressUpdate() можно вызывать повторно, чтобы сжать столько данных, сколько необходимо. Успех гарантирован, если разрешен dstCapacity >= LZ4F_compressBound(srcSize, prefsPtr). A меньшего размера dstCapacity: предпринимается попытка сжатия, но с LZ4F_ERROR_dstCapacity_tooSmall происходит сбой, если выходные данные не подходят.

  **Результат:** : количество byte, записанных в `dstBuffer` (оно может быть нулевым, что означает, что входные данные были только что буферизованы).
  или error code в случае сбоя (который можно проверить с помощью LZ4F_isError())

  : количество byte, записанных в dstBuffer. Оно может быть нулевым, что означает, что входные данные были только что буферизованы.
  или error code в случае сбоя (который можно проверить с помощью LZ4F_isError()). После ошибки frame становится недействительным и его необходимо перезапустить с помощью LZ4F_compressBegin().

  **Форма вызова [`LZ4F_compressUpdate`](../../docs/core_catalog/bindings/archive.lm2#L1691):**

  ```lm2
  archive\lz4\LZ4F_compressUpdate(input_cctx input_dstBuffer input_dstCapacity input_srcBuffer input_srcSize input_cOptPtr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  LZ4F_compressUpdate() можно вызывать повторно, чтобы сжать столько данных, сколько необходимо. Успех гарантирован, если разрешен dstCapacity >= LZ4F_compressBound(srcSize, prefsPtr). A меньшего размера dstCapacity: предпринимается попытка сжатия, но с LZ4F_ERROR_dstCapacity_tooSmall происходит сбой, если выходные данные не подходят.

  После ошибки frame становится недействительным: его невозможно продолжить, и последующие операции завершаются неудачно, пока новый frame не будет запущен с помощью LZ4F_compressBegin(). При использовании cOptPtr->несжатый == 1 (v1.11.0+) вместо этого src сохраняется в виде несжатых блоков. Переключение между сжатыми и несжатыми входными данными сначала сбрасывает буферизованные данные как отдельный блок.

  В однопоточном режиме со связанными блоками блоки, сжатые после несжатого ввода, не ссылаются ни на что перед ними (коэффициент сжатия может быть немного ниже). `cOptPtr` не является обязательным: можно указать NULL, и в этом случае все параметры будут установлены по умолчанию.

  LZ4F_compressUpdate() :
  LZ4F_compressUpdate()  можно вызывать повторно, чтобы сжать столько данных, сколько необходимо. В случае успеха function всегда полностью потребляет @srcBuffer. Данные src либо буферизуются, либо сжимаются в @dstBuffer.

  При использовании @compressOptionsPtr->uncompressed == 1 данные src вместо этого сохраняются в виде несжатых блоков. В случае связанных блоков блоки, сжатые следующими, не ссылаются на предшествующие им данные (однопоточный режим) и не ссылаются на несжатые данные (многопоточный режим, см. LZ4F_compressJob()).

  Переключение между сжатыми и несжатыми входными данными сначала сбрасывает буферизованные данные. Успех гарантирован, если @dstCapacity >= LZ4F_compressBound(srcSize, preferencesPtr). В противном случае операция завершится неудачей с dstCapacity_tooSmall, если ее выходные данные не подходят.
  необязательно: укажите NULL для обозначения "default".

  </details>

  **Реализация C:** [lz4frame.c:2538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-2538)

  Источник: [lz4frame.c:2523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-2523) · [lz4frame.h:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-414) · [Адаптер LMX: archive.lm2:1666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1666)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_5b4eef8c2c74fc46).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Исходник C: lz4frame.h:429 (lz4: LZ4F_compressUpdate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-429) · [Адаптер LMX: archive.lm2:1666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1666)

- [`archive\LZ4F_uncompressedUpdate`](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_cdd2c47964ea3cd7)

  устаревший LZ4F_compressUpdate() с опцией несжатия.

  **Форма вызова `LZ4F_uncompressedUpdate`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [lz4frame.c:2554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-2554)

  Источник: [lz4frame.c:2551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-2551) · [lz4frame.h:841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-841) · [Описание LMX: systems_lz4.lmx:105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fsystems_lz4.lmx&lang=ru#line-105)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_cdd2c47964ea3cd7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Исходник C: lz4frame.h:841 (lz4: LZ4F_uncompressedUpdate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-841) · [Описание LMX: systems_lz4.lmx:105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fsystems_lz4.lmx&lang=ru#line-105)

- [`archive\compress_HC_continue`](../../docs/core_catalog/bindings/archive.lm2#L2061)

  **Форма вызова [`LZ4_compress_HC_continue`](../../docs/core_catalog/bindings/archive.lm2#L2061):**

  ```lm2
  archive\lz4\compress_HC_continue(input_streamHCPtr input_src input_dst input_srcSize input_maxDstSize)
  ```

  **Реализация C:** [lz4hc.c:1836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=ru#line-1836)

  Источник: [lz4hc.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.h&lang=ru#line-163) · [Адаптер LMX: archive.lm2:2048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2048)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_a4504e2aa87b25fe).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)

- [`archive\compress_fast_continue`](../../docs/core_catalog/bindings/archive.lm2#L2223)

  Сжимайте контент 'src', используя данные из ранее сжатых блоков, для лучшей степени сжатия. buffer 'dst' должен быть уже выделен. Если dstCapacity >= LZ4_compressBound(srcSize), сжатие гарантированно пройдет успешно и будет работать быстрее.

  **Результат:** : размер сжатого блока или 0, если есть ошибка (обычно не помещается в 'dst').

  Примечание 1: каждый вызов LZ4_compress_fast_continue() генерирует новый блок.
  Каждый блок имеет четкие границы.
  Каждый блок необходимо распаковать отдельно, вызвав LZ4_decompress_*() с соответствующими метаданными.
  Невозможно соединить блоки вместе и ожидать, что один вызов LZ4_decompress_*() распакует их вместе.

  Примечание 2: предыдущие 64 КБ исходных данных — __assumed__, чтобы оставаться в неизмененном виде по тому же адресу в memory!

  Примечание 3: Когда ввод структурирован как buffer double, каждый buffer может иметь любой размер, включая < 64 KB.
  . Убедитесь, что buffer разделены хотя бы одним byte.
  Эта конструкция гарантирует, что каждый блок зависит только от предыдущего блока.

  Примечание 4: Если input buffer является кольцевым, он может иметь любой размер, включая < 64 KB.

  . Примечание 5: После ошибки статус stream не определен (недействителен), его можно только сбросить или освободить.

  **Форма вызова [`LZ4_compress_fast_continue`](../../docs/core_catalog/bindings/archive.lm2#L2223):**

  ```lm2
  archive\lz4\compress_fast_continue(input_streamPtr input_src input_dst input_srcSize input_dstCapacity input_acceleration)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  от этого входного размера (2 KB по умолчанию, не более 4 KB),
  ). Копирование таблиц прикрепленного словаря выполняется быстрее, чем просмотр обеих таблиц.
  Стоимость копирования соответствует размеру таблицы.

  </details>

  **Реализация C:** [lz4.c:1854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-1854)

  Источник: [lz4.c:1848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-1848) · [lz4.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=ru#line-427) · [Адаптер LMX: archive.lm2:2198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2198)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_cc10d850e9ac99a4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Исходник C: lz4.h:450 (lz4: LZ4_compress_fast_continue)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=ru#line-450) · [Адаптер LMX: archive.lm2:2198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2198)

- [`archive\compressBegin`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_e7c80db3af5ed6a9)

  **Форма вызова `ZSTD_compressBegin`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [zstd.c:28887](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-28887)

  Источник: [zstd.h:3100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3100) · [Описание LMX: archives_zstd.lmx:118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-118)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_e7c80db3af5ed6a9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:3100 (zstd: ZSTD_compressBegin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3100) · [Описание LMX: archives_zstd.lmx:118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-118)

- [`archive\compressBegin_advanced`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_ed54e9830079d9da)

  < pledgedSrcSize: если srcSize неизвестен во время инициализации, используйте ZSTD_CONTENTSIZE_UNKNOWN.

  **Форма вызова `ZSTD_compressBegin_advanced`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [zstd.c:28857](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-28857)

  Источник: [zstd.h:3114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3114) · [Описание LMX: archives_zstd.lmx:119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-119)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_ed54e9830079d9da).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:3114 (zstd: ZSTD_compressBegin_advanced)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3114) · [Описание LMX: archives_zstd.lmx:119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-119)

- [`archive\compressContinue`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_5ce93dc50fcf0be6)

  **Форма вызова `ZSTD_compressContinue`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [zstd.c:28395](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-28395)

  Источник: [zstd.h:3107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3107) · [Описание LMX: archives_zstd.lmx:126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-126)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_5ce93dc50fcf0be6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:3107 (zstd: ZSTD_compressContinue)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3107) · [Описание LMX: archives_zstd.lmx:126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-126)

- [`archive\compressEnd`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_f1da51615ff14a8d)

  **Форма вызова `ZSTD_compressEnd`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [zstd.c:28986](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-28986)

  Источник: [zstd.h:3109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3109) · [Описание LMX: archives_zstd.lmx:127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-127)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_f1da51615ff14a8d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:3109 (zstd: ZSTD_compressEnd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3109) · [Описание LMX: archives_zstd.lmx:127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-127)

- [`archive\compressStream`](../../docs/core_catalog/bindings/archive.lm2#L15325)

  Альтернатива для ZSTD_compressStream2(zcs,output,input,ZSTD_e_continue). Примечание. return value отличается. ZSTD_compressStream() возвращает подсказку для следующего размера чтения (если оно не равно нулю и не является ошибкой). ZSTD_compressStream2() возвращает минимальное количество byte, оставшихся для сброса (если оно не равно нулю и не является ошибкой).

  **Форма вызова [`ZSTD_compressStream`](../../docs/core_catalog/bindings/archive.lm2#L15325):**

  ```lm2
  archive\zstd\compressStream(input_zcs input_output input_input)
  ```

  **Реализация C:** [zstd.c:29893](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29893)

  Источник: [zstd.h:893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-893) · [Адаптер LMX: archive.lm2:15313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15313) · [zstd.h:899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-899) · [Адаптер LMX: archive.lm2:15313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15313)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_3f70e5f5fba5fa85).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:899 (zstd: ZSTD_compressStream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-899) · [Адаптер LMX: archive.lm2:15313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15313)

- [`archive\compressStream2`](../../docs/core_catalog/bindings/archive.lm2#L15010)

  Требуется v1.4.0+. Действует примерно так же, как ZSTD_compressStream, с дополнительным контролем в конечной директиве. - parameter сжатия помещаются в CCtx перед началом сжатия с помощью ZSTD_CCtx_set*() - parameter сжатия не могут быть изменены после начала сжатия (сохраните список исключений в многопоточном режиме) - вывод->pos должен быть <= dstCapacity, вход->pos должен быть <= srcSize - вывод->pos и ввод->pos будут обновлены.

  **Фрагмент исходного примера:**

  ```c
  do {
      /* Compress into the output buffer and write all of the output to
       * the file so we can reuse the buffer next iteration.
       */
      ZSTD_outBuffer output = { buffOut, buffOutSize, 0 };
      size_t const remaining = ZSTD_compressStream2(cctx, &output , &input, mode);
      CHECK_ZSTD(remaining);
      fwrite_orDie(buffOut, output.pos, fout);
      /* If we're on the last chunk we're finished when zstd returns 0,
       * which means its consumed all the input AND finished the frame.
       * Otherwise, we're finished when we've consumed all the input.
       */
      finished = lastChunk ? (remaining == 0) : (input.pos == input.size);
  ```

  Укажите исходные файлы. Примерам `dictionary_*` также нужен файл словаря. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`ZSTD_compressStream2`](../../docs/core_catalog/bindings/archive.lm2#L15010):**

  ```lm2
  archive\zstd\compressStream2(input_cctx input_output input_input input_endOp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Требуется v1.4.0+. Действует примерно так же, как ZSTD_compressStream, с дополнительным контролем в конечной директиве. - parameter сжатия помещаются в CCtx перед началом сжатия с помощью ZSTD_CCtx_set*() - parameter сжатия не могут быть изменены после начала сжатия (сохраните список исключений в многопоточном режиме) - вывод->pos должен быть <= dstCapacity, вход->pos должен быть <= srcSize - вывод->pos и ввод->pos будут обновлены.

  Они гарантированно останутся ниже соответствующего предела. - endOp должна быть допустимой директивой. - Если nbWorkers==0 (default), function блокируется: она завершает свою работу перед возвратом к вызывающей стороне. - Когда function nbWorkers>=1,  неблокируется: она копирует часть входных данных, распределяет задания по внутренним worker thread, сбрасывает на вывод все доступное, а затем немедленно возвращает, просто указывая, что остались некоторые данные, которые необходимо сбросить.

  Тем не менее, function гарантирует прогресс вперед: она вернется только после того, как прочитает или запишет хотя бы 1+ byte. - Исключение: если первый вызов запрашивает директиву ZSTD_e_end и предоставляет достаточно dstCapacity, function делегирует ZSTD_compress2(), которая всегда блокируется. - @return предоставляет минимальный объем данных, оставшихся для очистки из внутренних buffer, или error code, который можно проверить с помощью ZSTD_isError(). если @return != 0, очистка не завершена полностью, во внутренних buffer еще остались некоторые данные.

  Это полезно для ZSTD_e_flush, так как в этом случае необходимо больше сбросов для очистки всех buffer. Для ZSTD_e_end @return == 0, когда внутренние buffer полностью очищены и frame завершен. - после директивы ZSTD_e_end, если внутренний buffer не полностью очищен (@return != 0), разрешены только операции ZSTD_e_end или ZSTD_e_flush. Перед началом нового задания сжатия или изменением parameter сжатия необходимо полностью очистить внутренние buffer. - примечание: если операция завершается с ошибкой, @cctx может остаться в неопределенном состоянии.

  Следовательно, UB вызывает ZSTD_compressStream2() из ZSTD_compressStream() в таком состоянии. Для повторного использования после ошибки состояние должно быть сброшено, что можно сделать явно (ZSTD_CCtx_reset()) или иногда подразумевается method, запускающими новое задание сжатия (ZSTD_initCStream(), ZSTD_compressCCtx())

  </details>

  **Реализация C:** [zstd.c:30039](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-30039)

  Источник: [zstd.h:826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-826) · [Адаптер LMX: archive.lm2:14995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14995) · [zstd.h:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-853) · [Адаптер LMX: archive.lm2:14995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14995)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_9f378ce5eb81d8eb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:853 (zstd: ZSTD_compressStream2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-853) · [Адаптер LMX: archive.lm2:14995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14995)

- [`archive\compressStream2_simpleArgs`](../../docs/core_catalog/bindings/archive.lm2#L15218)

  То же, что ZSTD_compressStream2(), но использует в качестве argument только целочисленные type. Этот вариант может быть полезен для связующих из динамических языков, у которых возникают проблемы с обработкой structure, содержащих pointer на memory.

  **Форма вызова [`ZSTD_compressStream2_simpleArgs`](../../docs/core_catalog/bindings/archive.lm2#L15218):**

  ```lm2
  archive\zstd\compressStream2_simpleArgs(input_cctx input_dst input_dstCapacity input_dstPos input_src input_srcSize input_srcPos input_endOp)
  ```

  **Реализация C:** [zstd.c:30157](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-30157)

  Источник: [zstd.h:2501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2501) · [Адаптер LMX: archive.lm2:15197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15197) · [zstd.h:2507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2507) · [Адаптер LMX: archive.lm2:15197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15197)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_1324394bcea9a01a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2507 (zstd: ZSTD_compressStream2_simpleArgs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2507) · [Адаптер LMX: archive.lm2:15197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15197)

- [`archive\deflateCopy`](../../docs/core_catalog/bindings/archive.lm2#L13663)

  Возвращает скользящий словарь, поддерживаемый функцией deflate. dictLength установлено на количество byte в словаре, и это количество byte копируется в словарь. словарь должен иметь достаточно места, где byte 32768 всегда достаточно. Если deflateGetDictionary() вызывается со словарем, равным Z_NULL, то возвращается только длина словаря и ничего не копируется. Аналогично, если dictLength равен Z_NULL, то он не установлен.

  **Форма вызова [`deflateCopy`](../../docs/core_catalog/bindings/archive.lm2#L13663):**

  ```lm2
  archive\zlib\deflateCopy(input_dest input_source)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  deflateGetDictionary() может возвращать длину, меньшую размера окна, даже если во входных данных было указано значение, превышающее размер окна. В этом случае он может вернуть до 258 byte меньше из-за того, как реализация deflate в zlib управляет скользящим окном и упреждающим поиском совпадений, где совпадения могут иметь длину до 258 byte. Если приложению нужны последние введенные byte размера окна, то приложение должно будет сохранить их за пределами zlib.

  deflateGetDictionary возвращает Z_OK в случае успеха или Z_STREAM_ERROR, если состояние stream противоречиво.

  ====================================================================== Скопируйте исходное состояние в состояние назначения.
  Чтобы упростить исходный код, это не поддерживается для 16-bit MSDOS (у которого все равно недостаточно memory для дублирования состояний сжатия).

  </details>

  **Реализация C:** [deflate.c:1336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=ru#line-1336)

  Источник: [deflate.c:1331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=ru#line-1331) · [zlib.h:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-665) · [Адаптер LMX: archive.lm2:13653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-13653)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_e82eb228d2f5d3e6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\deflatePending`](../../docs/core_catalog/bindings/archive.lm2#L13354)

  deflateBound() возвращает верхнюю границу сжатого размера после дефляции sourceLen byte. Его необходимо вызывать после deflateInit() или deflateInit2(), а также после deflateSetHeader() или deflateSetDictionary(), если они используются. Это будет использоваться для выделения output buffer для дефляции за один проход и поэтому будет вызываться перед deflate().

  **Форма вызова [`deflatePending`](../../docs/core_catalog/bindings/archive.lm2#L13354):**

  ```lm2
  archive\zlib\deflatePending(input_strm input_pending input_bits)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  deflateBound() возвращает верхнюю границу сжатого размера после дефляции sourceLen byte. Его необходимо вызывать после deflateInit() или deflateInit2(), а также после deflateSetHeader() или deflateSetDictionary(), если они используются. Это будет использоваться для выделения output buffer для дефляции за один проход и поэтому будет вызываться перед deflate().

  Если этот первый вызов deflate() предоставляет входные byte sourceLen, output buffer, выделенный для размера, возвращаемого deflateBound(), и значение сброса Z_FINISH, то deflate() гарантированно вернет Z_STREAM_END. Обратите внимание, что сжатый размер может оказаться больше значения, возвращаемого функцией deflateBound(), если используются параметры очистки, отличные от Z_FINISH или Z_NO_FLUSH.

  deflateBound_z() — то же самое, но принимает и возвращает длину size_t.  Обратите внимание, что в Windows long — это bit 32.

  </details>

  **Реализация C:** [deflate.c:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=ru#line-736)

  Источник: [zlib.h:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-772) · [Адаптер LMX: archive.lm2:13342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-13342) · [zlib.h:788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-788) · [Адаптер LMX: archive.lm2:13342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-13342)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_c9b9bfdb872fe6a4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\deflatePrime`](../../docs/core_catalog/bindings/archive.lm2#L13178)

  deflateUsed() возвращает в *bit самое последнее количество bit выкачивания, использованных в последнем byte при сбросе до границы byte. Результат будет 1..8,  или 0, если сброса еще не было. Это помогает определить местоположение последнего bit stream выкачивания.

  **Форма вызова [`deflatePrime`](../../docs/core_catalog/bindings/archive.lm2#L13178):**

  ```lm2
  archive\zlib\deflatePrime(input_strm input_bits input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  deflateUsed возвращает Z_OK в случае успеха или Z_STREAM_ERROR, если состояние исходного stream было противоречивым.

  </details>

  **Реализация C:** [deflate.c:759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=ru#line-759)

  Источник: [zlib.h:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-808) · [Адаптер LMX: archive.lm2:13167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-13167) · [zlib.h:818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-818) · [Адаптер LMX: archive.lm2:13167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-13167)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_5b4cc48e2fc4e58c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\deflateSetHeader`](../../docs/core_catalog/bindings/archive.lm2#L13029)

  deflatePrime() вставляет bit в output stream выкачивания. Цель состоит в том, чтобы эта function использовалась для запуска вывода выкачивания с bit, оставшимися от предыдущего stream выкачивания при добавлении к нему. Таким образом, эту function можно использовать только для необработанного дефлирования и ее необходимо использовать перед первым вызовом deflate() после deflateInit2() или deflateReset(). bit должны быть меньше или равны 16, и что многие из младших bit значения будут вставлены в выходные данные.

  **Форма вызова [`deflateSetHeader`](../../docs/core_catalog/bindings/archive.lm2#L13029):**

  ```lm2
  archive\zlib\deflateSetHeader(input_strm input_head)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  deflatePrime возвращает Z_OK в случае успеха, Z_BUF_ERROR, если во внутреннем buffer недостаточно места для вставки bit, или Z_STREAM_ERROR, если состояние исходного stream было противоречивым.

  </details>

  **Реализация C:** [deflate.c:728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=ru#line-728)

  Источник: [zlib.h:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-821) · [Адаптер LMX: archive.lm2:13018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-13018) · [zlib.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-835) · [Адаптер LMX: archive.lm2:13018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-13018)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_b5680217daa75adf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\deflateUsed`](../../docs/core_catalog/bindings/archive.lm2#L13337)

  deflatePending() возвращает количество byte и bit вывода, которые были сгенерированы, но еще не представлены в доступном выводе. Непредоставленные byte могут быть связаны с использованием доступного выходного пространства. Количество непредоставленных выходных bit находится между 0 и 7, где они ожидают присоединения дополнительных bit для заполнения полного byte. Если ожидание или bit равны Z_NULL, то эти значения не устанавливаются.

  **Форма вызова [`deflateUsed`](../../docs/core_catalog/bindings/archive.lm2#L13337):**

  ```lm2
  archive\zlib\deflateUsed(input_strm input_bits)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  deflatePending возвращает Z_OK в случае успеха или Z_STREAM_ERROR, если состояние исходного stream было противоречивым.  Если int — это bit 16, а memLevel — это 9, то количество ожидающих byte может не поместиться в unsigned число. В этом случае возвращается Z_BUF_ERROR, а *pending устанавливается в максимальное значение без знака.

  </details>

  **Реализация C:** [deflate.c:751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=ru#line-751)

  Источник: [zlib.h:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-791) · [Адаптер LMX: archive.lm2:13325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-13325) · [zlib.h:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-806) · [Адаптер LMX: archive.lm2:13325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-13325)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_892497a51e2ef979).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\heatshrink_encoder_finish`](../../docs/core_catalog/bindings/archive.lm2#L239)

  Сообщите кодировщику, что input stream завершен. Если return value — HSER_FINISH_MORE, выходных данных все равно больше, поэтому вызовите heatshrink_encoder_poll и повторите.

  **Форма вызова [`heatshrink_encoder_finish`](../../docs/core_catalog/bindings/archive.lm2#L239):**

  ```lm2
  archive\heatshrink\heatshrink_encoder_finish(input_hse)
  ```

  **Реализация C:** [heatshrink_encoder.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.c&lang=ru#line-252)

  Источник: [heatshrink_encoder.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=ru#line-104) · [Адаптер LMX: archive.lm2:231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-231) · [heatshrink_encoder.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=ru#line-107) · [Адаптер LMX: archive.lm2:231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-231)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_heatshrink.ru.md#method-capi_b8588be1a24e967b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZSS](https://ru.wikipedia.org/wiki/LZSS) · [Исходник C: heatshrink_encoder.h:107 (heatshrink: heatshrink_encoder_finish)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=ru#line-107) · [Адаптер LMX: archive.lm2:231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-231)

- [`archive\heatshrink_encoder_poll`](../../docs/core_catalog/bindings/archive.lm2#L180)

  Опрос выходных данных кодировщика, копирование не более byte OUT_BUF_SIZE в OUT_BUF (установка *OUTPUT_SIZE для фактического скопированного объема).

  **Форма вызова [`heatshrink_encoder_poll`](../../docs/core_catalog/bindings/archive.lm2#L180):**

  ```lm2
  archive\heatshrink\heatshrink_encoder_poll(input_hse input_out_buf input_out_buf_size input_output_size)
  ```

  **Реализация C:** [heatshrink_encoder.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.c&lang=ru#line-190)

  Источник: [heatshrink_encoder.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=ru#line-99) · [Адаптер LMX: archive.lm2:166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-166) · [heatshrink_encoder.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=ru#line-101) · [Адаптер LMX: archive.lm2:166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-166)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_heatshrink.ru.md#method-capi_856c4373ec4ffde1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZSS](https://ru.wikipedia.org/wiki/LZSS) · [Исходник C: heatshrink_encoder.h:101 (heatshrink: heatshrink_encoder_poll)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=ru#line-101) · [Адаптер LMX: archive.lm2:166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-166)

- [`archive\heatshrink_encoder_sink`](../../docs/core_catalog/bindings/archive.lm2#L162)

  Погрузить до SIZE byte из IN_BUF в кодер. INPUT_SIZE устанавливается на количество фактически потерянных byte (в случае, если buffer был заполнен).

  **Форма вызова [`heatshrink_encoder_sink`](../../docs/core_catalog/bindings/archive.lm2#L162):**

  ```lm2
  archive\heatshrink\heatshrink_encoder_sink(input_hse input_in_buf input_size input_input_size)
  ```

  **Реализация C:** [heatshrink_encoder.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.c&lang=ru#line-137)

  Источник: [heatshrink_encoder.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=ru#line-93) · [Адаптер LMX: archive.lm2:148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-148) · [heatshrink_encoder.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=ru#line-96) · [Адаптер LMX: archive.lm2:148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-148)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_heatshrink.ru.md#method-capi_658a875594e807c2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZSS](https://ru.wikipedia.org/wiki/LZSS) · [Исходник C: heatshrink_encoder.h:96 (heatshrink: heatshrink_encoder_sink)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=ru#line-96) · [Адаптер LMX: archive.lm2:148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-148)

  <a id="scenario-more_data_heatshrink_roundtrip"></a>
  **Сжать повторяющиеся данные потоком heatshrink**

  Передадим 32 байта повторяющегося текста кодировщику с окном 256 байтов. Завершение ввода и выборка выхода — отдельные операции: опрашиваем кодировщик, пока не забраны все данные.

  ```lm3
  include: "../bindings/archive.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/storage_extra_heatshrink.lm2"

  HeatshrinkRoundtrip:
      return: int
      run:
          []char: input := "abababababababababababababababab\0"
          [64]uint8_t: compressed restored
          @archive\heatshrink\heatshrink_encoder: encoder := archive\heatshrink_encoder_alloc(8, 4)
          @archive\heatshrink\heatshrink_decoder: decoder := archive\heatshrink_decoder_alloc(64, 8, 4)
          size_t:
              accepted
              produced
              encoded := 0
              decoded := 0
          int: finished := 0
          Standard\assert(encoder != 0 && decoder != 0)
          Standard\assert(archive\heatshrink_encoder_sink(encoder, (cast: (@uint8_t) @input[0]), 32, @accepted) = HeatshrinkNative\HSER_SINK_OK() && accepted = 32)
          while: !finished
              archive\heatshrink\HSE_finish_res: finish := archive\heatshrink_encoder_finish(encoder)
              Standard\assert(finish >= 0)
              archive\heatshrink\HSE_poll_res: poll := HeatshrinkNative\HSER_POLL_MORE()
              while: poll = HeatshrinkNative\HSER_POLL_MORE()
                  Standard\assert(encoded < 64)
                  poll := archive\heatshrink_encoder_poll(encoder, @compressed[encoded], 64 - encoded, @produced)
                  Standard\assert(poll >= 0)
                  encoded := encoded + produced
              finished := finish = HeatshrinkNative\HSER_FINISH_DONE()
          Standard\assert(encoded < 32)
          Standard\assert(archive\heatshrink_decoder_sink(decoder, @compressed[0], encoded, @accepted) = HeatshrinkNative\HSDR_SINK_OK() && accepted = encoded)
          archive\heatshrink\HSD_poll_res: decodePoll := HeatshrinkNative\HSDR_POLL_MORE()
          while: decodePoll = HeatshrinkNative\HSDR_POLL_MORE()
              Standard\assert(decoded < 64)
              decodePoll := archive\heatshrink_decoder_poll(decoder, @restored[decoded], 64 - decoded, @produced)
              Standard\assert(decodePoll >= 0)
              decoded := decoded + produced
          Standard\assert(archive\heatshrink_decoder_finish(decoder) = HeatshrinkNative\HSDR_FINISH_DONE())
          Standard\assert(decoded = 32 && Standard\memcmp(@input[0], @restored[0], 32) = 0)
          archive\heatshrink_decoder_free(decoder)
          archive\heatshrink_encoder_free(encoder)
          Standard\puts("heatshrink: compressed and restored 32 bytes")
          return: 0
  ```

  Сжатое представление короче исходного; декодер с теми же параметрами восстанавливает все 32 байта. Каждый вызов проверяет фактическое число принятых или выданных байтов и свободное место буфера.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_heatshrink_roundtrip.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_heatshrink_roundtrip.lm3&lang=ru&ref=main#line-1)

- [`archive\deflateEnd`](../../docs/core_catalog/bindings/archive.lm2#L10195)

  **Форма вызова [`deflateEnd`](../../docs/core_catalog/bindings/archive.lm2#L10195):**

  ```lm2
  archive\miniz\deflateEnd(input_pStream)
  ```

  **Реализация в заголовке:** [miniz.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-518) · [Адаптер LMX: archive.lm2:10190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10190)

  Источник: [miniz.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-518) · [Адаптер LMX: archive.lm2:10190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10190)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_39dd0fd99208c9a9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:518 (miniz: deflateEnd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-518) · [Адаптер LMX: archive.lm2:10190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10190)

- [`archive\mz_deflateEnd`](../../docs/core_catalog/bindings/archive.lm2#L10222)

  MZ_STREAM_ERROR, если stream фиктивный.

  **Форма вызова [`mz_deflateEnd`](../../docs/core_catalog/bindings/archive.lm2#L10222):**

  ```lm2
  archive\miniz\mz_deflateEnd(input_pStream)
  ```

  <a id="worked-capi_fd55cfad963f3f8e"></a>
  **Пример на LMX · `mz_deflateEnd`**

  Сверим ответ `mz_deflateEnd` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed := archive\miniz\mz_deflateEnd(pStream), matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [miniz.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-299)

  Источник: [miniz.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-394) · [Адаптер LMX: archive.lm2:10190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10190) · [miniz.h:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-395) · [Адаптер LMX: archive.lm2:10190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10190)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_fd55cfad963f3f8e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:395 (miniz: mz_deflateEnd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-395) · [Адаптер LMX: archive.lm2:10190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10190)

- [`archive\zlib\deflateEnd`](../../docs/core_catalog/bindings/archive.lm2#L13683)

  deflate сжимает как можно больше данных и останавливается, когда input buffer становится пустым или output buffer заполняется. Это может привести к некоторой задержке вывода (чтение входных данных без создания каких-либо выходных данных), за исключением случаев принудительной очистки.

  **Форма вызова [`deflateEnd`](../../docs/core_catalog/bindings/archive.lm2#L13683):**

  ```lm2
  archive\zlib\deflateEnd(input_strm)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Подробная семантика следующая.  deflate выполняет одно или оба следующих действия:

  - Сжимайте больше входных данных, начиная с next_in, и обновляйте next_in и avail_in соответственно.  Если не все входные данные могут быть обработаны (поскольку в output buffer недостаточно места), next_in и avail_in обновляются, и обработка возобновляется с этого момента для следующего вызова deflate().

  - Создайте больше выходных данных, начиная с next_out, и обновите next_out и avail_out соответственно.  Это действие является обязательным, если сброс parameter не равен нулю.
  Принудительная очистка часто ухудшает степень сжатия, поэтому этот parameter следует устанавливать только при необходимости.  Некоторые выходные данные могут быть предоставлены, даже если сброс равен нулю.

  Перед вызовом deflate() приложение должно убедиться, что хотя бы одно из действий возможно, предоставив больше входных данных и/или потребляя больше выходных данных, и обновив avail_in или avail_out соответственно; avail_out никогда не должен быть нулевым перед вызовом. Приложение может использовать сжатый вывод, когда оно хочет, например, когда output buffer полон (avail_out
  == 0), или после каждого вызова deflate().

  Если deflate возвращает Z_OK и с нулевым значением avail_out, его необходимо вызвать снова после освобождения места в output buffer, поскольку может быть еще больше выходных данных. См. deflatePending(), который можно использовать при желании, чтобы определить, есть ли в очереди output buffer или нет. в этом случае выход больше.

  Обычно для parameter сброса установлено значение Z_NO_FLUSH, что позволяет deflate решить, какой объем данных нужно накопить перед выводом, чтобы максимизировать сжатие.

  Если parameter сброс установлен на Z_SYNC_FLUSH, весь ожидающий вывод сбрасывается в output buffer, а вывод выравнивается по границе byte, так что декомпрессор может получить все доступные входные данные.  (В частности, avail_in равен нулю после вызова, если было достаточно места для вывода.
  предоставляется перед вызовом.) Сброс может ухудшить сжатие для некоторых алгоритмов сжатия, поэтому его следует использовать только при необходимости.  Это завершает текущий блок выкачивания и следует за ним пустой сохраненный блок, состоящий из трех bit плюс bit-заполнители для следующего byte, за которым следуют четыре byte (00 00 ff ff).

  Если для parameter сброс установлено значение Z_PARTIAL_FLUSH, весь ожидающий вывод сбрасывается в output buffer, но вывод не выравнивается по границе byte.  Все входные данные на данный момент будут доступны декомпрессору, как и для Z_SYNC_FLUSH.
  На этом текущий блок выкачивания завершается, а за ним следует пустой блок фиксированных кодов длиной 10 bit.  Это гарантирует, что будет выведено достаточно byte, чтобы декомпрессор завершил блок до появления пустого блока с фиксированными кодами.

  Если для parameter Flush установлено значение Z_BLOCK, блок дефлирования завершается и генерируется, как и в случае с Z_SYNC_FLUSH, но вывод не выравнивается по границе byte, и до семи bit текущего блока сохраняется для записи в качестве следующего byte после завершения следующего блока дефлирования.  В этом случае в этот момент декомпрессору может не быть предоставлено достаточно bit для завершения распаковки данных, переданных на данный момент в компрессор.  Возможно, ему придется дождаться выдачи следующего блока.  Это для продвинутых приложений, которым необходимо контролировать выброс блоков сдувания.

  Если для parameter сброс установлено значение Z_FULL_FLUSH, весь вывод сбрасывается, как и в случае с Z_SYNC_FLUSH, а состояние сжатия сбрасывается, так что распаковка может быть возобновлена ​​с этой точки, если предыдущие сжатые данные были повреждены или если требуется произвольный доступ.  Слишком частое использование Z_FULL_FLUSH может серьезно ухудшить сжатие.

  Если deflate возвращает avail_out == 0, , эту function необходимо вызвать еще раз с тем же значением параметраlush и большим объемом выходного пространства (обновленный avail_out), пока сброс не завершится (deflate возвращает ненулевой avail_out).  В случае Z_FULL_FLUSH или Z_SYNC_FLUSH убедитесь, что avail_out больше шести, когда начинается маркер сброса, чтобы избежать повторения маркеров сброса при повторном вызове deflate(), когда avail_out == 0.

  . Если parameter сброс установлен на Z_FINISH, ожидающий ввод обрабатывается, ожидающий вывод сбрасывается и deflate возвращается с Z_STREAM_END, если было достаточно места для вывода.  Если deflate возвращает Z_OK или Z_BUF_ERROR, эту function необходимо вызвать еще раз с Z_FINISH и большим выходным пространством (обновленный avail_out), но без входных данных, пока она не вернет Z_STREAM_END или ошибку.  После того, как deflate возвратил Z_STREAM_END, единственными возможными операциями с stream являются deflateReset или deflateEnd.

  Z_FINISH , которые можно использовать в первом вызове deflate после deflateInit, если все сжатие должно быть выполнено за один шаг.  Для завершения за один вызов avail_out должен быть не меньше значения, возвращаемого deflateBound (см. ниже).  Тогда deflate гарантированно вернет Z_STREAM_END.  Если предоставлено недостаточно места для вывода, deflate не вернет Z_STREAM_END, и его необходимо вызвать снова, как описано выше.

  deflate() устанавливает для strm->adler контрольную сумму Adler-32 всех прочитанных на данный момент входных данных (то есть total_in byte).  Если генерируется stream gzip, то strm->adler будет контрольной суммой CRC-32  прочитанного на данный момент ввода.  (См. deflateInit2 ниже.)

  deflate() может обновить strm->data_type, если сможет правильно предположить type входных данных (Z_BINARY или Z_TEXT).  В случае сомнений данные считаются двоичными.  Это field предназначено только для информационных целей и никак не влияет на алгоритм сжатия.

  deflate() возвращает Z_OK, если был достигнут некоторый прогресс (обработано больше входных данных или произведено больше выходных данных), Z_STREAM_END, если весь ввод был использован и весь вывод был произведен (только если для parameter сброс установлено значение
  Z_FINISH), Z_STREAM_ERROR , если состояние stream было противоречивым (например, если next_in или next_out было Z_NULL или состояние было случайно переписано приложением), или Z_BUF_ERROR, если прогресс невозможен (например, avail_in или avail_out) был равен нулю).

  Обратите внимание, что Z_BUF_ERROR не является фатальным, и deflate() можно вызвать снова с большим количеством входного и большего выходного пространства для продолжения сжатия.

  </details>

  **Реализация C:** [deflate.c:1312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=ru#line-1312)

  Источник: [zlib.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-255) · [Адаптер LMX: archive.lm2:13675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-13675) · [zlib.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-367) · [Адаптер LMX: archive.lm2:13675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-13675)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_1ffcad38347ab4e5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

### Обработка готового блока

| Аргументы | Назначение и использование |
| --- | --- |
| `src`, `srcSize`, `source`, `pSource`, `sourceLen`, `inStream`, `srcLen`, `pSrc_buf` | Исходные байты и их доступная длина либо входной поток. В потоковых API состояние input также хранит текущую позицию чтения. |
| `dst`, `dest`, `dstCapacity`, `destLen`, `pDest`, `outStream`, `dstBuffer`, `maxDstSize` | Назначение и доступная ёмкость в байтах. Фактический объём результата получают отдельно: из результата вызова или счётчика, указанного в контракте метода. |
| `cctx`, `p`, `pStream`, `strm` | Контекст кодера, декодера или подготовленный словарь выбранного семейства. Потоковые вызовы продолжают состояние этого объекта. |
| `dictSize`, `dict` | Содержимое словаря или префикса и его длина в байтах. В вариантах byReference исходные байты сохраняют до завершения использования контекстом. |
| `level`, `compressionLevel`, `acceleration`, `props`, `propsSize`, `preferencesPtr`, `params` | Уровень, скорость и параметры формата. props/propsSize передают свойства LZMA, а preferences/params — настройки конкретного кодека. |
| `destLen`, `pDest_len`, `pSource_len`, `pIn_buf_size`, `pOut_buf_size`, `flush` | Указатель длины назначения сначала содержит ёмкость, затем записанный размер. В `uncompress2` указатель длины источника также получает использованное число байтов. `tdefl_compress` обновляет оба счётчика буферов; `flush` управляет выдачей и завершением потока. |
| `progress`, `alloc`, `allocBig`, `pPut_buf_func`, `pPut_buf_user` | Аллокаторы, обработчик прогресса или callback передачи данных. Пользовательское состояние callback передают вместе с обработчиком. |
| `inSeqs`, `inSeqsSize`, `nbSequences`, `outSeqs`, `outSeqsCapacity` | Последовательности Zstandard: `inSeqs` — вход, `outSeqs` — назначение при генерации; размеры этих массивов считаются в элементах `ZSTD_Sequence`. |
| `literals`, `litSize`, `litBufCapacity`, `decompressedSize` | Вариант `compressSequencesAndLiterals` читает готовые литералы: `litSize` — их длина, `litBufCapacity` — ёмкость с запасом не менее 8 байтов, `decompressedSize` — полный исходный размер. |
| `outProps`, `outPropsSize`, `propsEncoded`, `propsSize` | Байты свойств LZMA записываются в `outProps` или `propsEncoded`; соответствующий указатель размера задаёт ёмкость и получает записанную длину. |
| `data`, `size`, `pc`, `state` | Фильтры `z7_BranchConv*` изменяют инструкции в `data` на месте: `size` — число байтов, `pc` — начальный адрес. X86-вариант сохраняет состояние между порциями в `state`. |
| `writeEndMark`, `filterMode`, `lc`, `lp`, `pb`, `fb`, `numThreads` | Параметры LZMA: маркер конца, x86-фильтр, биты контекста литералов/позиции, длина поиска быстрых совпадений и число потоков. |

- [`archive\LZ4F_compressFrame`](../../docs/core_catalog/bindings/archive.lm2#L2537)

  Сжимайте содержимое srcBuffer в frame, сжатый LZ4. Это одноразовая операция: весь входной контент потребляется, а весь выходной контент генерируется.

  **Результат:** : количество byte, записанных в dstBuffer.
  или error code в случае сбоя (можно проверить с помощью LZ4F_isError())

  **Форма вызова [`LZ4F_compressFrame`](../../docs/core_catalog/bindings/archive.lm2#L2537):**

  ```lm2
  archive\lz4\LZ4F_compressFrame(input_dstBuffer input_dstCapacity input_srcBuffer input_srcSize input_preferencesPtr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Это операция без сохранения состояния (состояние LZ4F_cctx не требуется). Чтобы уменьшить нагрузку на allocator, LZ4F_compressFrame() по умолчанию использует stack для выделения места для состояния сжатия и некоторой таблицы.

  Если такое использование stack слишком интенсивно для вашего приложения, рассмотрите возможность компиляции `lz4frame.c` с макросом времени компиляции LZ4F_HEAPMODE, установленным вместо 1. Все распределения состояний будут использовать heap. Это также означает, что каждый вызов LZ4F_compressFrame() будет запускать несколько внутренних вызовов alloc/free.

  Многопоточное сжатие (preferencesPtr->nbWorkers >= 1) также распределяет worker thread, состояния и buffer заданий.

  Успех гарантирован, если разрешен @dstCapacity >= LZ4F_compressFrameBound(srcSize, preferencesPtr).
  A меньшего размера @dstCapacity: предпринимается попытка сжатия, которая завершается неудачей с LZ4F_ERROR_dstCapacity_tooSmall, если frame не помещается.
  не является обязательным: можно указать NULL, и в этом случае все настройки будут установлены по умолчанию.

  LZ4F_compressFrame() :
  Сжать весь srcBuffer в действительный frame LZ4 за один шаг.
  Успех гарантирован при использовании dstCapacity >= LZ4F_compressFrameBound(srcSize, preferencesPtr).
  . В противном случае сжатие при использовании dstCapacity_tooSmall завершится неудачей, если frame не подходит.
  structure LZ4F_preferences_t не является обязательной: вы можете указать NULL в качестве argument. Все настройки будут установлены по умолчанию.

  </details>

  **Реализация C:** [lz4frame.c:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-649)

  Источник: [lz4frame.c:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-641) · [lz4frame.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-264) · [Адаптер LMX: archive.lm2:2519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2519)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_4c9e983d4377eba2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Исходник C: lz4frame.h:284 (lz4: LZ4F_compressFrame)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-284) · [Адаптер LMX: archive.lm2:2519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2519)

- [`archive\LZ4F_compressionLevel_max`](../../docs/core_catalog/bindings/archive.lm2#L2702)

  **Результат:** максимально допустимый уровень сжатия (на данный момент: 12)

  **Форма вызова [`LZ4F_compressionLevel_max`](../../docs/core_catalog/bindings/archive.lm2#L2702):**

  ```lm2
  archive\lz4\LZ4F_compressionLevel_max()
  ```

  <a id="worked-capi_519ff7bfd8138dc3"></a>
  **Пример на LMX · `LZ4F_compressionLevel_max`**

  Сверим ответ `LZ4F_compressionLevel_max` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed := archive\lz4\LZ4F_compressionLevel_max(), matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [lz4frame.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-409)

  Источник: [lz4frame.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-297) · [Адаптер LMX: archive.lm2:2696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2696) · [lz4frame.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-300) · [Адаптер LMX: archive.lm2:2696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2696)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_519ff7bfd8138dc3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Исходник C: lz4frame.h:300 (lz4: LZ4F_compressionLevel_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-300) · [Адаптер LMX: archive.lm2:2696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2696)

- [`archive\compress_HC`](../../docs/core_catalog/bindings/archive.lm2#L1481)

  Сжимает данные из `src` в `dst` более мощным, но медленным алгоритмом "HC". Для `dst` уже должна быть выделена memory. Compression гарантированно завершится успешно, если `dstCapacity >= LZ4_compressBound(srcSize)` (см. "lz4.h").

  **Результат:** : количество byte, записанных в 'dst' или 0 в случае сбоя сжатия.

  **Форма вызова [`LZ4_compress_HC`](../../docs/core_catalog/bindings/archive.lm2#L1481):**

  ```lm2
  archive\lz4\compress_HC(input_src input_dst input_srcSize input_dstCapacity input_compressionLevel)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Сжимает данные из `src` в `dst` более мощным, но медленным алгоритмом "HC". Для `dst` уже должна быть выделена memory. Compression гарантированно завершится успешно, если `dstCapacity >= LZ4_compressBound(srcSize)` (см. "lz4.h").

  Максимальное поддерживаемое значение `srcSize` — LZ4_MAX_INPUT_SIZE (см. "lz4.h"). `compressionLevel`: допустимо любое значение от 1 до LZ4HC_CLEVEL_MAX. Уровни 1 и 2 идентичны: самый быстрый режим HC (начиная с v1.10.0). Уровни от 3 до 9, скорость торговли по соотношению (LZ4HC_CLEVEL_DEFAULT — 9).

  Уровни от LZ4HC_CLEVEL_OPT_MIN (10)  Используйте оптимальный parser, самый медленный. Значения < 1 выберите LZ4HC_CLEVEL_DEFAULT. Значения > LZ4HC_CLEVEL_MAX ведут себя так же, как LZ4HC_CLEVEL_MAX.

  </details>

  **Реализация C:** [lz4hc.c:1619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=ru#line-1619)

  Источник: [lz4hc.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.h&lang=ru#line-55) · [Адаптер LMX: archive.lm2:1466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1466) · [lz4hc.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.h&lang=ru#line-69) · [Адаптер LMX: archive.lm2:1466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1466)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_5cf766a8517df0ea).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)

  <a id="scenario-lz4-high-compression"></a>
  **Выбрать более тщательный поиск повторов LZ4**

  Сформируем блок из 4096 байтов с повтором периода 37 и сожмём его обычным LZ4 и режимом HC, который дольше ищет совпадения.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/archive.lm2"

  Lz4HighCompression:
      return: int
      run:
          [4096]char: input
          [4200]char: fast dense
          [4096]char: restored
          int: i := 0
          while: i < 4096
              input[i] := i % 37
              i += 1
          int:
              fastSize := archive\compress_default(@input[0] @fast[0] 4096 4200)
              denseSize := archive\compress_HC(@input[0] @dense[0] 4096 4200 12)
          if: fastSize <= 0 || denseSize <= 0 || denseSize > fastSize
              return: 1
          if: archive\decompress_safe(@dense[0] @restored[0] denseSize 4096) != 4096
              return: 1
          if: Standard\memcmp(@input[0] @restored[0] 4096) != 0
              return: 1
          if: archive\decompress_safe(@fast[0] @restored[0] fastSize 4096) != 4096
              return: 1
          if: Standard\memcmp(@input[0] @restored[0] 4096) != 0
              return: 1
          Standard\puts("lz4-high-compression: ok")
          return: 0
  ```

  Оба представления распаковываются обычным декодером LZ4 в одинаковые данные. В этом блоке размер HC не превышает размер обычного результата.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flz4-high-compression.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flz4-high-compression.lm3&lang=ru&ref=main#line-1)

- [`archive\compress_HC_extStateHC`](../../docs/core_catalog/bindings/archive.lm2#L2391)

  **Форма вызова [`LZ4_compress_HC_extStateHC`](../../docs/core_catalog/bindings/archive.lm2#L2391):**

  ```lm2
  archive\lz4\compress_HC_extStateHC(input_stateHC input_src input_dst input_srcSize input_maxDstSize input_compressionLevel)
  ```

  **Реализация C:** [lz4hc.c:1612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=ru#line-1612)

  Источник: [lz4hc.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.h&lang=ru#line-83) · [Адаптер LMX: archive.lm2:2377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2377)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_c15dbbceb7724a9e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)

- [`archive\compress_default`](../../docs/core_catalog/bindings/archive.lm2#L1419)

  Сжимает byte 'srcSize' из buffer 'src' в уже выделенный buffer 'dst' размером 'dstCapacity'. Сжатие гарантированно будет успешным, если 'dstCapacity' >= LZ4_compressBound(srcSize). Он также работает быстрее, поэтому это рекомендуемая настройка. Если function не может сжать 'src' в более ограниченный бюджет 'dst', сжатие прекращается *немедленно*, и результат function равен нулю. В этом случае содержимое 'dst' не определено (недействительно).

  **Результат:** : количество byte, записанных в buffer 'dst' (обязательно <= dstCapacity) или 0 в случае сбоя сжатия. Примечание. Эта function защищена от сценариев переполнения buffer (никогда не записывает за пределы buffer 'dst' и не читает вне buffer 'source').

  **Форма вызова [`LZ4_compress_default`](../../docs/core_catalog/bindings/archive.lm2#L1419):**

  ```lm2
  archive\lz4\compress_default(input_src input_dst input_srcSize input_dstCapacity)
  ```

  **Реализация C:** [lz4.c:1602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-1602)

  Источник: [lz4.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=ru#line-181) · [Адаптер LMX: archive.lm2:1402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1402) · [lz4.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=ru#line-195) · [Адаптер LMX: archive.lm2:1402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1402)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_0ca034a42c30754a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Исходник C: lz4.h:195 (lz4: LZ4_compress_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=ru#line-195) · [Адаптер LMX: archive.lm2:1402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1402)

  <a id="scenario-lz4-block-roundtrip"></a>
  **Передать сжатый блок LZ4 с его длиной**

  Сожмём 48 повторяющихся байтов. Получателю передадим длину сжатого блока и ёмкость отдельного буфера для восстановления.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/archive.lm2"

  Lz4BlockRoundtrip:
      return: int
      run:
          []char: input := "abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd"
          [80]char: compressed
          [48]char: restored
          [8]char: tooSmall
          if: archive\compressBound(48) > 80
              return: 1
          int: count := archive\compress_default(@input[0] @compressed[0] 48 80)
          if: count <= 0
              return: 1
          int: decoded := archive\decompress_safe(@compressed[0] @restored[0] count 48)
          if: decoded != 48 || Standard\memcmp(@input[0] @restored[0] 48) != 0
              return: 1
          if: archive\decompress_safe(@compressed[0] @tooSmall[0] count 8) >= 0
              return: 1
          Standard\puts("lz4-block-roundtrip: ok")
          return: 0
  ```

  Распаковка возвращает 48 и восстанавливает исходные байты. Повтор с недостаточной выходной ёмкостью отвергается.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flz4-block-roundtrip.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flz4-block-roundtrip.lm3&lang=ru&ref=main#line-1)

- [`archive\compress_fast`](../../docs/core_catalog/bindings/archive.lm2#L1462)

  То же, что LZ4_compress_default(), но позволяет выбрать коэффициент "acceleration".

  **Форма вызова [`LZ4_compress_fast`](../../docs/core_catalog/bindings/archive.lm2#L1462):**

  ```lm2
  archive\lz4\compress_fast(input_src input_dst input_srcSize input_dstCapacity input_acceleration)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  То же, что LZ4_compress_default(), но позволяет выбрать коэффициент "acceleration". Чем больше значение ускорения, тем быстрее алгоритм, но и меньше сжатие. Это компромисс. Его можно точно настроить, при этом каждое последующее значение обеспечивает примерно +~3% к скорости. Значение ускорения "1" такое же, как и у обычного LZ4_compress_default(). Значения <= 0 будут заменены на LZ4_ACCELERATION_DEFAULT (в настоящее время == 1, см. раздел LZ4_STATIC_LINKING_ONLY). Значения > LZ4_ACCELERATION_MAX будут заменены на LZ4_ACCELERATION_MAX (в настоящее время == 65537, см. раздел LZ4_STATIC_LINKING_ONLY).

  </details>

  **Реализация C:** [lz4.c:1583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-1583)

  Источник: [lz4.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=ru#line-235) · [Адаптер LMX: archive.lm2:1447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1447) · [lz4.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=ru#line-243) · [Адаптер LMX: archive.lm2:1447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1447)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_b1e0a8d65957c079).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Исходник C: lz4.h:243 (lz4: LZ4_compress_fast)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=ru#line-243) · [Адаптер LMX: archive.lm2:1447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1447)

- [`archive\compress_fast_extState`](../../docs/core_catalog/bindings/archive.lm2#L2409)

  **Форма вызова [`LZ4_compress_fast_extState`](../../docs/core_catalog/bindings/archive.lm2#L2409):**

  ```lm2
  archive\lz4\compress_fast_extState(input_state input_src input_dst input_srcSize input_dstCapacity input_acceleration)
  ```

  **Реализация C:** [lz4.c:1552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-1552)

  Источник: [lz4.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=ru#line-253) · [Адаптер LMX: archive.lm2:2395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2395)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_88d9eb840c3b84e6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Исходник C: lz4.h:253 (lz4: LZ4_compress_fast_extState)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=ru#line-253) · [Адаптер LMX: archive.lm2:2395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2395)

- [`archive\setCompressionLevel`](../../docs/core_catalog/bindings/archive.lm2#L2100)

  v1.8.0+ (экспериментальная) Можно изменить уровень сжатия между последовательными вызовами LZ4_compress_HC_continue*() для динамической адаптации.

  **Форма вызова [`LZ4_setCompressionLevel`](../../docs/core_catalog/bindings/archive.lm2#L2100):**

  ```lm2
  archive\lz4\setCompressionLevel(input_LZ4_streamHCPtr input_compressionLevel)
  ```

  **Реализация C:** [lz4hc.c:1717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=ru#line-1717)

  Источник: [lz4hc.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.h&lang=ru#line-333) · [Адаптер LMX: archive.lm2:2091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2091) · [lz4hc.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.h&lang=ru#line-338) · [Адаптер LMX: archive.lm2:2091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2091)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_b22312df03c82294).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)

- [`archive\Lzma2Enc_Encode2`](../../docs/core_catalog/bindings/archive.lm2#L4608)

  **Форма вызова [`Lzma2Enc_Encode2`](../../docs/core_catalog/bindings/archive.lm2#L4608):**

  ```lm2
  archive\lzma_sdk\Lzma2Enc_Encode2(input_p input_outStream input_outBuf input_outBufSize input_inStream input_inData input_inDataSize input_progress)
  ```

  Источник: [Lzma2Enc.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Enc.h&lang=ru#line-49) · [Адаптер LMX: archive.lm2:4589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-4589)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_bbff482c048867b0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Lzma86_Encode`](../../docs/core_catalog/bindings/archive.lm2#L5364)

  **Форма вызова [`Lzma86_Encode`](../../docs/core_catalog/bindings/archive.lm2#L5364):**

  ```lm2
  archive\lzma_sdk\Lzma86_Encode(input_dest input_destLen input_src input_srcLen input_level input_dictSize input_filterMode)
  ```

  Источник: [Lzma86.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma86.h&lang=ru#line-71) · [Адаптер LMX: archive.lm2:5347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5347)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_85de16af4b40dca2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LzmaCompress`](../../docs/core_catalog/bindings/archive.lm2#L6767)

  LzmaCompress ------------

  **Результат:** SZ_OK               - OK
  SZ_ERROR_MEM        - Ошибка memory allocation SZ_ERROR_PARAM - Неверный параметр SZ_ERROR_OUTPUT_EOF - переполнение output buffer SZ_ERROR_THREAD - ошибки в function многопоточности (только для версии Mt)

  **Форма вызова [`LzmaCompress`](../../docs/core_catalog/bindings/archive.lm2#L6767):**

  ```lm2
  archive\lzma_sdk\LzmaCompress(input_dest input_destLen input_src input_srcLen input_outProps input_outPropsSize input_level input_dictSize input_lc input_lp input_pb input_fb input_numThreads)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  outPropsSize -
  In:  pointer на размер buffer outProps; *outPropsSize = LZMA_PROPS_SIZE = 5.
  Out: pointer на размер properties, записанных в buffer outProps; *outPropsSize = LZMA_PROPS_SIZE = 5.

  LZMA Encoder использует значения по умолчанию для любого parameter, если он равен
  -1  для любого из: level, loc, lp, pb, fb, numThreads
  0  для dictSize

  level - уровень compression: 0 <= level <= 9;

  level dictSize algo  fb
  0:    64 KB   0    32
  1:   256 KB   0    32
  2:     1 MB   0    32
  3:     4 MB   0    32
  4:    16 MB   0    32
  5:    16 MB   1    32
  6:    32 MB   1    32
  7:    32 MB   1    64
  8:    64 MB   1    64
  9:    64 MB   1    64

  Значение по умолчанию для "level" равно 5.

  algo = 0 означает быстрый method
  algo = 1 означает обычный method

  dictSize — Размер словаря в byte. Максимальное значение — 128 MB = (1 << 27) bytes для 32-битной версии. 1 GB = (1 << 30) bytes для 64-битной версии. Значение по умолчанию — 16 MB = (1 << 24) bytes.
  Рекомендуется использовать словарь размером больше 4 KB , который можно рассчитать как размеры (1 << N) или (3 << N).

  lc — количество bit context литерала (старшие bit предыдущего литерала).
  Оно может находиться в диапазоне от 0 до 8. Значение по умолчанию — 3.
  Иногда lc=4 дает выигрыш для больших файлов.

  lp — количество литеральных pos-bit (младшие bit текущей позиции литералов).
  Оно может находиться в диапазоне от 0 до 4. Значение по умолчанию — 0.
  Переключатель lp предназначен для периодических данных, период которых равен 2^lp.
  Например, для периодических данных 32-bit (4 byte) можно использовать lp=2. Часто лучше установить lc=0, если вы меняете переключатель lp.

  pb — количество pos bit (младших bit текущей позиции).
  Оно может находиться в диапазоне от 0 до 4. Значение по умолчанию — 2.
  Переключатель pb предназначен для периодических данных, когда период равен 2^pb.

  fb — Размер слова (количество быстрых byte).
  Оно может находиться в диапазоне от 5 до 273. Значение по умолчанию — 32.
  Обычно большое число дает немного лучшую степень сжатия и более медленный процесс сжатия.

  numThreads — Количество операций чтения. 1 или 2. Значение по умолчанию — 2.
  Быстрый режим (алгоритм = 0) может использовать только thread 1.

  В:
  dest - buffer выходных данных destLen - размер buffer выходных данных src - входные данные srcLen - размер входных данных
  Выход:
  destLen — размер обработанного вывода

  </details>

  Источник: [LzmaLib.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaLib.h&lang=ru#line-28) · [Адаптер LMX: archive.lm2:6728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6728) · [LzmaLib.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaLib.h&lang=ru#line-103) · [Адаптер LMX: archive.lm2:6728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6728)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_dbb5fe3d0f1a2708).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LzmaEnc_Encode`](../../docs/core_catalog/bindings/archive.lm2#L4651)

  **Форма вызова [`LzmaEnc_Encode`](../../docs/core_catalog/bindings/archive.lm2#L4651):**

  ```lm2
  archive\lzma_sdk\LzmaEnc_Encode(input_p input_outStream input_inStream input_progress input_alloc input_allocBig)
  ```

  Источник: [LzmaEnc.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaEnc.h&lang=ru#line-71) · [Адаптер LMX: archive.lm2:4637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-4637)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_3c868520d8d317e5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LzmaEnc_MemEncode`](../../docs/core_catalog/bindings/archive.lm2#L4713)

  **Форма вызова [`LzmaEnc_MemEncode`](../../docs/core_catalog/bindings/archive.lm2#L4713):**

  ```lm2
  archive\lzma_sdk\LzmaEnc_MemEncode(input_p input_dest input_destLen input_src input_srcLen input_writeEndMark input_progress input_alloc input_allocBig)
  ```

  Источник: [LzmaEnc.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaEnc.h&lang=ru#line-73) · [Адаптер LMX: archive.lm2:4693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-4693)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_20ac83f2ab6dd867).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LzmaEncode`](../../docs/core_catalog/bindings/archive.lm2#L5260)

  **Форма вызова [`LzmaEncode`](../../docs/core_catalog/bindings/archive.lm2#L5260):**

  ```lm2
  archive\lzma_sdk\LzmaEncode(input_dest input_destLen input_src input_srcLen input_props input_propsEncoded input_propsSize input_writeEndMark input_progress input_alloc input_allocBig)
  ```

  Источник: [LzmaEnc.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaEnc.h&lang=ru#line-79) · [Адаптер LMX: archive.lm2:5235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5235) · [LzmaEnc.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaEnc.h&lang=ru#line-39) · [Адаптер LMX: archive.lm2:5235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5235)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_93b2bea978caf310).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzEnc_Encode`](../../docs/core_catalog/bindings/archive.lm2#L4771)

  **Форма вызова [`XzEnc_Encode`](../../docs/core_catalog/bindings/archive.lm2#L4771):**

  ```lm2
  archive\lzma_sdk\XzEnc_Encode(input_p input_outStream input_inStream input_progress)
  ```

  Источник: [XzEnc.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXzEnc.h&lang=ru#line-53) · [Адаптер LMX: archive.lm2:4760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-4760)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_180a177dbb38e2f1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Xz_Encode`](../../docs/core_catalog/bindings/archive.lm2#L4900)

  **Форма вызова [`Xz_Encode`](../../docs/core_catalog/bindings/archive.lm2#L4900):**

  ```lm2
  archive\lzma_sdk\Xz_Encode(input_outStream input_inStream input_props input_progress)
  ```

  Источник: [XzEnc.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXzEnc.h&lang=ru#line-55) · [Адаптер LMX: archive.lm2:4888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-4888) · [XzEnc.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXzEnc.h&lang=ru#line-41) · [Адаптер LMX: archive.lm2:4888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-4888)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_31b9667a45821fde).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Xz_EncodeEmpty`](../../docs/core_catalog/bindings/archive.lm2#L4220)

  **Форма вызова [`Xz_EncodeEmpty`](../../docs/core_catalog/bindings/archive.lm2#L4220):**

  ```lm2
  archive\lzma_sdk\Xz_EncodeEmpty(input_outStream)
  ```

  Источник: [XzEnc.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXzEnc.h&lang=ru#line-58) · [Адаптер LMX: archive.lm2:4215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-4215)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_c69014159b831da0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\zstd\compress`](../../docs/core_catalog/bindings/archive.lm2#L16037)

  Сжимает содержимое `src` как один сжатый zstd frame в уже выделенный `dst`. Примечание. Предоставление `dstCapacity >= ZSTD_compressBound(srcSize)` гарантирует, что zstd будет иметь достаточно места для успешного сжатия данных.

  **Результат:** : сжатый размер, записанный в `dst` (<= `dstCapacity), или error code в случае сбоя (который можно проверить с помощью ZSTD_isError()).

  **Фрагмент исходного примера:**

  ```c

  /* Compress.
   * If you are doing many compressions, you may want to reuse the context.
   * See the multiple_simple_compression.c example.
   */
  size_t const cSize = ZSTD_compress(cBuff, cBuffSize, fBuff, fSize, 1);
  CHECK_ZSTD(cSize);

  saveFile_orDie(oname, cBuff, cSize);

  /* success */
  printf("%25s : %6u -> %7u - %s \n", fname, (unsigned)fSize, (unsigned)cSize, oname);

  ```

  Укажите исходные файлы. Примерам `dictionary_*` также нужен файл словаря. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`ZSTD_compress`](../../docs/core_catalog/bindings/archive.lm2#L16037):**

  ```lm2
  archive\zstd\compress(input_dst input_dstCapacity input_src input_srcSize input_compressionLevel)
  ```

  **Реализация C:** [zstd.c:29049](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29049)

  Источник: [zstd.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-154) · [Адаптер LMX: archive.lm2:16019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16019) · [zstd.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-160) · [Адаптер LMX: archive.lm2:16019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16019)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_401975d9a2ff1e21).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:160 (zstd: ZSTD_compress)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-160) · [Адаптер LMX: archive.lm2:16019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16019)

- [`archive\zstd\compress2`](../../docs/core_catalog/bindings/archive.lm2#L15060)

  Работает так же, как ZSTD_compressCCtx(), но parameter сжатия задаются с использованием расширенного API. (обратите внимание, что эта точка входа даже не предоставляет parameter уровня сжатия).

  **Результат:** : сжатый размер, записанный в `dst` (<= `dstCapacity), или error code в случае сбоя (который можно проверить с помощью ZSTD_isError()).

  **Форма вызова [`ZSTD_compress2`](../../docs/core_catalog/bindings/archive.lm2#L15060):**

  ```lm2
  archive\zstd\compress2(input_cctx input_dst input_dstCapacity input_src input_srcSize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Работает так же, как ZSTD_compressCCtx(), но parameter сжатия задаются с использованием расширенного API. (обратите внимание, что эта точка входа даже не предоставляет parameter уровня сжатия). ZSTD_compress2() всегда начинает новый frame. Если в cctx хранятся данные из ранее незавершенного frame, все о нем забывается. - parameter сжатия помещаются в CCtx перед началом сжатия с помощью ZSTD_CCtx_set*(). - function всегда блокируется и возвращается после завершения сжатия. Примечание. Предоставление `dstCapacity >= ZSTD_compressBound(srcSize)` гарантирует, что zstd будет иметь достаточно места для успешного сжатия данных, хотя возможен сбой по другим причинам.

  </details>

  **Реализация C:** [zstd.c:30179](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-30179)

  Источник: [zstd.h:637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-637) · [Адаптер LMX: archive.lm2:15042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15042) · [zstd.h:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-649) · [Адаптер LMX: archive.lm2:15042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15042)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_3168cdfe9fad46f0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:649 (zstd: ZSTD_compress2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-649) · [Адаптер LMX: archive.lm2:15042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15042)

- [`archive\compressBlock`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_fa9b04f6f2324929)

  **Форма вызова `ZSTD_compressBlock`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [zstd.c:28426](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-28426)

  Источник: [zstd.h:3285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3285) · [Описание LMX: archives_zstd.lmx:123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-123)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_fa9b04f6f2324929).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:3285 (zstd: ZSTD_compressBlock)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3285) · [Описание LMX: archives_zstd.lmx:123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-123)

- [`archive\compressCCtx`](../../docs/core_catalog/bindings/archive.lm2#L15111)

  То же, что и ZSTD_compress(), с использованием явного ZSTD_CCtx. Важно: чтобы отразить поведение `ZSTD_compress()`, эта function сжимает до запрошенного уровня сжатия __ignoring любой другой расширенный parameter__. Если какой-либо расширенный parameter был установлен с помощью расширенного API, все они будут сброшены. Остался только @compressionLevel.

  **Форма вызова [`ZSTD_compressCCtx`](../../docs/core_catalog/bindings/archive.lm2#L15111):**

  ```lm2
  archive\zstd\compressCCtx(input_cctx input_dst input_dstCapacity input_src input_srcSize input_compressionLevel)
  ```

  **Реализация C:** [zstd.c:29039](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29039)

  Источник: [zstd.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-306) · [Адаптер LMX: archive.lm2:15093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15093) · [zstd.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-314) · [Адаптер LMX: archive.lm2:15093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15093)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_4d2b4f8b1c29abc9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:314 (zstd: ZSTD_compressCCtx)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-314) · [Адаптер LMX: archive.lm2:15093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15093)

  <a id="scenario-zstd-reuse-context"></a>
  **Использовать один контекст для разных сообщений**

  Создадим контекст сжатия один раз и последовательно обработаем сообщения разной длины. Для второго сообщения поменяем уровень сжатия.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/archive.lm2"

  ZstdReuseContext:
      return: int
      run:
          []char:
              first := "first packet"
              second := "second packet: longer and independent"
          @archive\zstd\ZSTD_CCtx: context := archive\createCCtx()
          if: context = 0
              return: 1
          [128]uchar: packed
          [64]uchar: restored
          int:
              failed := 0
              i := 0
          while: i < 2
              @char: message := @first[0]
              size_t: messageSize := length(first)
              if: i = 1
                  message := @second[0]
                  messageSize := length(second)
              size_t: count := archive\compressCCtx(context @packed[0] 128 message messageSize (1 + i * 4))
              if: archive\isError(count) != 0
                  failed := 1
                  break
              size_t: decoded := archive\decompress(@restored[0] 64 @packed[0] count)
              if: archive\isError(decoded) != 0 || decoded != messageSize
                  failed := 1
                  break
              if: Standard\memcmp(@restored[0] message messageSize) != 0
                  failed := 1
                  break
              i += 1
          if: archive\isError(archive\freeCCtx(context)) != 0 || failed != 0
              return: 1
          Standard\puts("zstd-reuse-context: ok")
          return: 0
  ```

  Каждый полученный кадр распаковывается независимо. После двух операций контекст освобождается, а выходные буферы остаются собственностью вызывающего кода.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fzstd-reuse-context.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fzstd-reuse-context.lm3&lang=ru&ref=main#line-1)

- [`archive\compressSequences`](../../docs/core_catalog/bindings/archive.lm2#L15192)

  Сжать array ZSTD_Sequence, связанный с buffer @src, в dst. содержит весь ввод (а не только литералы). Если @srcSize > sum(sequence.length), оставшиеся byte считаются литералами. Если включен словарь, то cctx должен ссылаться на dict (см.: ZSTD_CCtx_refCDict(), ZSTD_CCtx_loadDictionary(), etc.). Весь исходник сжимается в один frame.

  **Результат:** : окончательный сжатый размер или error code ZSTD.

  **Форма вызова [`ZSTD_compressSequences`](../../docs/core_catalog/bindings/archive.lm2#L15192):**

  ```lm2
  archive\zstd\compressSequences(input_cctx input_dst input_dstCapacity input_inSeqs input_inSeqsSize input_src input_srcSize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Поведение сжатия меняется в зависимости от parameter cctx. В частности:
  Если ZSTD_c_blockDelimiters == ZSTD_sf_noBlockDelimiters, , ожидается, что array ZSTD_Sequence не будет содержать разделителей блоков (определенных в ZSTD_Sequence). Границы блоков грубо определяются на основе размера блока, полученного из cctx, и последовательности могут быть разделены. Это настройка по умолчанию.

  Если ZSTD_c_blockDelimiters == ZSTD_sf_explicitBlockDelimiters, , ожидается, что array ZSTD_Sequence будет содержать допустимые разделители блоков (определенные в ZSTD_Sequence). Поведение не определено, если не указаны разделители блоков.

  При ZSTD_c_blockDelimiters == ZSTD_sf_explicitBlockDelimiters,  можно принять решение о создании повторных кодов с помощью расширенного parameter ZSTD_c_repcodeResolution. Рекоды улучшат степень сжатия, хотя польза может сильно различаться в зависимости от последовательностей. С другой стороны, разрешение повторного кода — дорогостоящая операция.
  По умолчанию он отключен при низких уровнях сжатия (<10) и включается выше порогового значения (>=10).
  ZSTD_c_repcodeResolution , что позволяет напрямую управлять этой обработкой в любом направлении.

  Если ZSTD_c_validateSequences == 0, , эта function слепо принимает предоставленные последовательности. Недопустимые последовательности вызывают неопределенное поведение. Если ZSTD_c_validateSequences == 1, , то function обнаружит недопустимые последовательности (см. документ zstd_compression_format.md для получения подробной информации о требованиях к offset/длине соответствия), а затем выйдет из строя и вернет ошибку.

  Помимо двух настраиваемых экспериментальных parameter, есть и другие важные parameter cctx.
  - ZSTD_c_minMatch должен быть установлен меньше или равен наименьшему совпадению, сгенерированному средством поиска совпадений. Он имеет минимальное значение ZSTD_MINMATCH_MIN.
  - ZSTD_c_compressionLevel  и соответственно регулирует мощность энтропийного кодера, как при обычном сжатии.
  - ZSTD_c_windowLog влияет на проверку offset: эта function вернет ошибку на более высоких уровнях отладки, если предоставленное offset больше, чем разрешено спецификацией для данного журнала окна и словаря (если они есть). См.: документ/zstd_compression_format.md.

  Примечание. На данный момент реплики всегда пересчитываются внутри этой function, ZSTD_Sequence.rep фактически не используется.
  Примечание разработчика: как только станет доступна возможность приема репкодов, режим явного разделения блоков должен точно учитывать эти репкоды и не может создавать блок RLE, который не соответствует истории репкода.

  </details>

  **Реализация C:** [zstd.c:30679](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-30679)

  Источник: [zstd.h:1712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1712) · [Адаптер LMX: archive.lm2:15169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15169) · [zstd.h:1749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1749) · [Адаптер LMX: archive.lm2:15169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15169)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_6f432648a70fbf44).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1749 (zstd: ZSTD_compressSequences)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1749) · [Адаптер LMX: archive.lm2:15169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15169)

- [`archive\compressSequencesAndLiterals`](../../docs/core_catalog/bindings/archive.lm2#L15164)

  Это вариант ZSTD_compressSequences(), который вместо получения (src,srcSize) в качестве входного parameter получает (литералы, litSize), то есть все литералы, уже извлеченные и помещенные в один непрерывный buffer. Это может быть полезно, если процесс генерации последовательностей также генерирует buffer литералов, пропуская таким образом этап извлечения + кэширования.

  **Результат:** : окончательный сжатый размер или error code ZSTD.

  **Форма вызова [`ZSTD_compressSequencesAndLiterals`](../../docs/core_catalog/bindings/archive.lm2#L15164):**

  ```lm2
  archive\zstd\compressSequencesAndLiterals(input_cctx input_dst input_dstCapacity input_inSeqs input_nbSequences input_literals input_litSize input_litBufCapacity input_decompressedSize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это вариант ZSTD_compressSequences(), который вместо получения (src,srcSize) в качестве входного parameter получает (литералы, litSize), то есть все литералы, уже извлеченные и помещенные в один непрерывный buffer. Это может быть полезно, если процесс генерации последовательностей также генерирует buffer литералов, пропуская таким образом этап извлечения + кэширования.

  Это оптимизация скорости, полезная при соблюдении правильных условий, но она также имеет следующие ограничения: - Поддерживается только режим явного разделителя - В настоящее время не поддерживается проверка последовательностей (поэтому входным последовательностям доверяют) - Несовместимо с контрольной суммой frame, которую необходимо отключить - Если какой-либо блок несжимаем, произойдет сбой и вернет ошибку - @litSize должен быть == суммой всех field @.litLength в @ inSeqs.

  Любое несоответствие приведет к ошибке. - @litBufCapacity — это размер базового buffer, в который записываются литералы, начиная с адреса @literals. должен быть как минимум на 8 byte больше, чем @litSize. - @decompressedSize должен быть правильным и соответствовать сумме всех последовательностей. Любое несоответствие приведет к ошибке. - Каждый блок должен регенерировать не более ZSTD_BLOCKSIZE_MAX byte или меньше при меньшем окне или ZSTD_c_maxBlockSize. Блок большего размера вызовет ошибку.

  </details>

  **Реализация C:** [zstd.c:31706](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-31706)

  Источник: [zstd.h:1755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1755) · [Адаптер LMX: archive.lm2:15139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15139) · [zstd.h:1776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1776) · [Адаптер LMX: archive.lm2:15139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15139)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_35a5ef2b5d261329).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1776 (zstd: ZSTD_compressSequencesAndLiterals)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1776) · [Адаптер LMX: archive.lm2:15139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15139)

- [`archive\compress_advanced`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_c95e85baefd4e85b)

  **Форма вызова `ZSTD_compress_advanced`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [zstd.c:28993](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-28993)

  Источник: [zstd.h:2067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2067) · [Описание LMX: archives_zstd.lmx:133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-133)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_c95e85baefd4e85b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2067 (zstd: ZSTD_compress_advanced)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2067) · [Описание LMX: archives_zstd.lmx:133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-133)

- [`archive\generateSequences`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_90803b6c8419d2ee)

  **Форма вызова `ZSTD_generateSequences`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [zstd.c:27050](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-27050)

  Источник: [zstd.h:1695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1695) · [Описание LMX: archives_zstd.lmx:196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-196) · [zstd.c:6089](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-6089)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_90803b6c8419d2ee).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1695 (zstd: ZSTD_generateSequences)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1695) · [Описание LMX: archives_zstd.lmx:196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-196)

- [`archive\compress2_z`](../../docs/core_catalog/bindings/archive.lm2#L12856)

  ========================================================================= Сжимает исходный buffer в целевой buffer. parameter level имеет то же значение, что и в deflateInit. sourceLen  — это длина исходного buffer в byte. При вводе destLen — это общий размер целевого buffer, который должен быть как минимум на 0.1% больше, чем sourceLen плюс 12 byte. На выходе destLen — это фактический размер сжатого buffer.

  **Форма вызова [`compress2_z`](../../docs/core_catalog/bindings/archive.lm2#L12856):**

  ```lm2
  archive\zlib\compress2_z(input_dest input_destLen input_source input_sourceLen input_level)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  compress2 возвращает Z_OK в случае успеха, Z_MEM_ERROR, если недостаточно memory, Z_BUF_ERROR, если в output buffer недостаточно места, Z_STREAM_ERROR, если parameter уровня недействителен.

  Версии function _z принимают argument длины size_t.

  </details>

  **Реализация C:** [compress.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcompress.c&lang=ru#line-24)

  Источник: [compress.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcompress.c&lang=ru#line-11) · [zlib.h:1295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1295) · [Адаптер LMX: archive.lm2:12839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12839)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_8efb72d423249d2d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\compress_z`](../../docs/core_catalog/bindings/archive.lm2#L12826)

  **Форма вызова [`compress_z`](../../docs/core_catalog/bindings/archive.lm2#L12826):**

  ```lm2
  archive\zlib\compress_z(input_dest input_destLen input_source input_sourceLen)
  ```

  **Реализация C:** [compress.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcompress.c&lang=ru#line-77)

  Источник: [zlib.h:1277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1277) · [Адаптер LMX: archive.lm2:12815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12815)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_a9a44b5bf4e2afda).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\compress`](../../docs/core_catalog/bindings/archive.lm2#L10058)

  **Форма вызова [`compress`](../../docs/core_catalog/bindings/archive.lm2#L10058):**

  ```lm2
  archive\miniz\compress(input_pDest input_pDest_len input_pSource input_source_len)
  ```

  **Реализация в заголовке:** [miniz.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-526) · [Адаптер LMX: archive.lm2:10047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10047)

  Источник: [miniz.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-526) · [Адаптер LMX: archive.lm2:10047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10047)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_bc952607fe3b0677).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:526 (miniz: compress)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-526) · [Адаптер LMX: archive.lm2:10047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10047)

- [`archive\compress2`](../../docs/core_catalog/bindings/archive.lm2#L10103)

  **Форма вызова [`compress2`](../../docs/core_catalog/bindings/archive.lm2#L10103):**

  ```lm2
  archive\miniz\compress2(input_pDest input_pDest_len input_pSource input_source_len input_level)
  ```

  **Реализация в заголовке:** [miniz.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-530) · [Адаптер LMX: archive.lm2:10089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10089)

  Источник: [miniz.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-530) · [Адаптер LMX: archive.lm2:10089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10089)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_a4ba37a309eadc2d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:530 (miniz: compress2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-530) · [Адаптер LMX: archive.lm2:10089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10089)

- [`archive\deflate`](../../docs/core_catalog/bindings/archive.lm2#L8856)

  **Форма вызова [`deflate`](../../docs/core_catalog/bindings/archive.lm2#L8856):**

  ```lm2
  archive\miniz\deflate(input_pStream input_flush)
  ```

  **Реализация в заголовке:** [miniz.h:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-514) · [Адаптер LMX: archive.lm2:8847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8847)

  Источник: [miniz.h:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-514) · [Адаптер LMX: archive.lm2:8847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8847) · [miniz.h:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-514) · [Адаптер LMX: archive.lm2:8847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8847)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_c49669106104b040).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:514 (miniz: deflate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-514) · [Адаптер LMX: archive.lm2:8847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8847)

- [`archive\uncompress`](../../docs/core_catalog/bindings/archive.lm2#L10084)

  **Форма вызова [`uncompress`](../../docs/core_catalog/bindings/archive.lm2#L10084):**

  ```lm2
  archive\miniz\uncompress(input_pDest input_pDest_len input_pSource input_source_len)
  ```

  **Реализация в заголовке:** [miniz.h:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-567) · [Адаптер LMX: archive.lm2:10047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10047)

  Источник: [miniz.h:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-567) · [Адаптер LMX: archive.lm2:10047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10047)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_604230d50754f693).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:567 (miniz: uncompress)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-567) · [Адаптер LMX: archive.lm2:10047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10047)

- [`archive\uncompress2`](../../docs/core_catalog/bindings/archive.lm2#L10137)

  **Форма вызова [`uncompress2`](../../docs/core_catalog/bindings/archive.lm2#L10137):**

  ```lm2
  archive\miniz\uncompress2(input_pDest input_pDest_len input_pSource input_pSource_len)
  ```

  **Реализация в заголовке:** [miniz.h:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-572) · [Адаптер LMX: archive.lm2:10118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10118)

  Источник: [miniz.h:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-572) · [Адаптер LMX: archive.lm2:10118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10118)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_33dafdf976016d37).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:572 (miniz: uncompress2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-572) · [Адаптер LMX: archive.lm2:10118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10118)

- [`archive\mz_compress`](../../docs/core_catalog/bindings/archive.lm2#L10067)

  Возвращает MZ_OK в случае успеха или один из error code из mz_deflate() в случае неудачи.

  **Форма вызова [`mz_compress`](../../docs/core_catalog/bindings/archive.lm2#L10067):**

  ```lm2
  archive\miniz\mz_compress(input_pDest input_pDest_len input_pSource input_source_len)
  ```

  **Реализация C:** [miniz.c:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-348)

  Источник: [miniz.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-401) · [Адаптер LMX: archive.lm2:10047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10047) · [miniz.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-402) · [Адаптер LMX: archive.lm2:10047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10047)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_72023918e9f80a10).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:402 (miniz: mz_compress)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-402) · [Адаптер LMX: archive.lm2:10047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10047)

- [`archive\mz_compress2`](../../docs/core_catalog/bindings/archive.lm2#L10113)

  **Форма вызова [`mz_compress2`](../../docs/core_catalog/bindings/archive.lm2#L10113):**

  ```lm2
  archive\miniz\mz_compress2(input_pDest input_pDest_len input_pSource input_source_len input_level)
  ```

  **Реализация C:** [miniz.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-318)

  Источник: [miniz.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-403) · [Адаптер LMX: archive.lm2:10089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10089)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_555c2ee30d704c4f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:403 (miniz: mz_compress2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-403) · [Адаптер LMX: archive.lm2:10089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10089)

- [`archive\mz_deflate`](../../docs/core_catalog/bindings/archive.lm2#L8878)

  MZ_BUF_ERROR, если прогресс вперед невозможен, поскольку входной и/или output buffer пусты. (Заполните input buffer или освободите немного выходного пространства и повторите попытку.)

  **Форма вызова [`mz_deflate`](../../docs/core_catalog/bindings/archive.lm2#L8878):**

  ```lm2
  archive\miniz\mz_deflate(input_pStream input_flush)
  ```

  **Реализация C:** [miniz.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-241)

  Источник: [miniz.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-388) · [Адаптер LMX: archive.lm2:8847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8847) · [miniz.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-389) · [Адаптер LMX: archive.lm2:8847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8847)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_40d79121165e2875).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:389 (miniz: mz_deflate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-389) · [Адаптер LMX: archive.lm2:8847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8847)

- [`archive\mz_uncompress`](../../docs/core_catalog/bindings/archive.lm2#L10076)

  Возвращает MZ_OK в случае успеха или один из error code из mz_inflate() в случае неудачи.

  **Форма вызова [`mz_uncompress`](../../docs/core_catalog/bindings/archive.lm2#L10076):**

  ```lm2
  archive\miniz\mz_uncompress(input_pDest input_pDest_len input_pSource input_source_len)
  ```

  **Реализация C:** [miniz.c:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-592)

  Источник: [miniz.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-442) · [Адаптер LMX: archive.lm2:10047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10047) · [miniz.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-443) · [Адаптер LMX: archive.lm2:10047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10047)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_a6632eacde0ce3b4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:443 (miniz: mz_uncompress)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-443) · [Адаптер LMX: archive.lm2:10047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10047)

- [`archive\mz_uncompress2`](../../docs/core_catalog/bindings/archive.lm2#L10129)

  **Форма вызова [`mz_uncompress2`](../../docs/core_catalog/bindings/archive.lm2#L10129):**

  ```lm2
  archive\miniz\mz_uncompress2(input_pDest input_pDest_len input_pSource input_pSource_len)
  ```

  **Реализация C:** [miniz.c:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-561)

  Источник: [miniz.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-444) · [Адаптер LMX: archive.lm2:10118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10118)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_7b92bb30ed781088).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:444 (miniz: mz_uncompress2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-444) · [Адаптер LMX: archive.lm2:10118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10118)

- [`archive\tdefl_compress`](../../docs/core_catalog/bindings/archive.lm2#L9979)

  Сжимает блок данных, используя как можно большую часть указанного input buffer и записывая как можно больше сжатых данных в указанный output buffer.

  **Форма вызова [`tdefl_compress`](../../docs/core_catalog/bindings/archive.lm2#L9979):**

  ```lm2
  archive\miniz\tdefl_compress(input_d input_pIn_buf input_pIn_buf_size input_pOut_buf input_pOut_buf_size input_flush)
  ```

  **Реализация C:** [miniz_tdef.c:1266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1266)

  Источник: [miniz_tdef.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-171) · [Адаптер LMX: archive.lm2:9960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9960) · [miniz_tdef.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-172) · [Адаптер LMX: archive.lm2:9960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9960)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_0b5571d1266fa001).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_tdef.h:172 (miniz: tdefl_compress)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-172) · [Адаптер LMX: archive.lm2:9960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9960)

- [`archive\tdefl_compress_buffer`](../../docs/core_catalog/bindings/archive.lm2#L9998)

  tdefl_compress_buffer() всегда использует весь input buffer.

  **Форма вызова [`tdefl_compress_buffer`](../../docs/core_catalog/bindings/archive.lm2#L9998):**

  ```lm2
  archive\miniz\tdefl_compress_buffer(input_d input_pIn_buf input_in_buf_size input_flush)
  ```

  **Реализация C:** [miniz_tdef.c:1334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1334)

  Источник: [miniz_tdef.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-175) · [Адаптер LMX: archive.lm2:9984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9984) · [miniz_tdef.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-176) · [Адаптер LMX: archive.lm2:9984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9984)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_d0fc3ca227724ffa).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_tdef.h:176 (miniz: tdefl_compress_buffer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-176) · [Адаптер LMX: archive.lm2:9984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9984)

- [`archive\tdefl_compress_mem_to_heap`](../../docs/core_catalog/bindings/archive.lm2#L8808)

  Вызывающий должен free() заблокировать возвращенный блок, когда он больше не нужен.

  **Форма вызова [`tdefl_compress_mem_to_heap`](../../docs/core_catalog/bindings/archive.lm2#L8808):**

  ```lm2
  archive\miniz\tdefl_compress_mem_to_heap(input_pSrc_buf input_src_buf_len input_pOut_len input_flags)
  ```

  **Реализация C:** [miniz_tdef.c:1433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1433)

  Источник: [miniz_tdef.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-55) · [Адаптер LMX: archive.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8793) · [miniz_tdef.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-56) · [Адаптер LMX: archive.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8793)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_62a1477e58e0e8d6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_tdef.h:56 (miniz: tdefl_compress_mem_to_heap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-56) · [Адаптер LMX: archive.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8793)

  <a id="scenario-miniz-raw-deflate"></a>
  **Сжать поток DEFLATE без контейнера**

  Сожмём 256 байтов чередующегося узора в сырой поток DEFLATE: без заголовка zlib и без ZIP-каталога.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/archive.lm2"

  MinizRawDeflate:
      return: int
      run:
          [256]uchar: input restored
          size_t: i := 0
          while: i < 256
              input[i] := 0xaa
              if: i % 2 != 0
                  input[i] := 0x55
              i += 1
          size_t: packedSize := 0
          @: packed := archive\tdefl_compress_mem_to_heap(@input[0] 256 @packedSize 128)
          if: packed = 0
              return: 1
          size_t: decoded := archive\tinfl_decompress_mem_to_mem(@restored[0] 256 packed packedSize 0)
          archive\mz_free(packed)
          if: decoded != 256 || Standard\memcmp(@input[0] @restored[0] 256) != 0
              return: 1
          Standard\puts("miniz-raw-deflate: ok")
          return: 0
  ```

  Низкоуровневый декодер восстанавливает ровно 256 исходных байтов. Выделенный кодировщиком буфер освобождается через mz_free.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fminiz-raw-deflate.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fminiz-raw-deflate.lm3&lang=ru&ref=main#line-1)

- [`archive\tdefl_compress_mem_to_mem`](../../docs/core_catalog/bindings/archive.lm2#L9068)

  Возвращает 0 в случае ошибки.

  **Форма вызова [`tdefl_compress_mem_to_mem`](../../docs/core_catalog/bindings/archive.lm2#L9068):**

  ```lm2
  archive\miniz\tdefl_compress_mem_to_mem(input_pOut_buf input_out_buf_len input_pSrc_buf input_src_buf_len input_flags)
  ```

  **Реализация C:** [miniz_tdef.c:1448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1448)

  Источник: [miniz_tdef.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-59) · [Адаптер LMX: archive.lm2:9053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9053) · [miniz_tdef.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-60) · [Адаптер LMX: archive.lm2:9053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9053)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_ac070b74ea31a6c0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_tdef.h:60 (miniz: tdefl_compress_mem_to_mem)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-60) · [Адаптер LMX: archive.lm2:9053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9053)

- [`archive\tdefl_compress_mem_to_output`](../../docs/core_catalog/bindings/archive.lm2#L8842)

  tdefl_compress_mem_to_output() сжимает блок в output stream. Вышеупомянутые помощники используют эту function внутренне.

  **Форма вызова [`tdefl_compress_mem_to_output`](../../docs/core_catalog/bindings/archive.lm2#L8842):**

  ```lm2
  archive\miniz\tdefl_compress_mem_to_output(input_pBuf input_buf_len input_pPut_buf_func input_pPut_buf_user input_flags)
  ```

  **Реализация C:** [miniz_tdef.c:1386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1386)

  Источник: [miniz_tdef.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-78) · [Адаптер LMX: archive.lm2:8825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8825) · [miniz_tdef.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-79) · [Адаптер LMX: archive.lm2:8825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8825)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_f3be2dd189ecc18e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_tdef.h:79 (miniz: tdefl_compress_mem_to_output)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-79) · [Адаптер LMX: archive.lm2:8825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8825)

- [`archive\tdefl_get_prev_return_status`](../../docs/core_catalog/bindings/archive.lm2#L10628)

  **Форма вызова [`tdefl_get_prev_return_status`](../../docs/core_catalog/bindings/archive.lm2#L10628):**

  ```lm2
  archive\miniz\tdefl_get_prev_return_status(input_d)
  ```

  **Реализация C:** [miniz_tdef.c:1376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1376)

  Источник: [miniz_tdef.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-178) · [Адаптер LMX: archive.lm2:10622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10622)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_cb94c40d311a2973).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz_tdef.h:178 (miniz: tdefl_get_prev_return_status)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-178) · [Адаптер LMX: archive.lm2:10622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10622)

- [`archive\uncompress2_z`](../../docs/core_catalog/bindings/archive.lm2#L12810)

  ======================================================================== Распаковывает исходный buffer в целевой buffer. *sourceLen — длина исходного buffer в byte.

  **Форма вызова [`uncompress2_z`](../../docs/core_catalog/bindings/archive.lm2#L12810):**

  ```lm2
  archive\zlib\uncompress2_z(input_dest input_destLen input_source input_sourceLen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ======================================================================== Распаковывает исходный buffer в целевой buffer. *sourceLen — длина исходного buffer в byte. При вводе *destLen — это общий размер целевого buffer, который должен быть достаточно большим, чтобы вместить все несжатые данные. (Размер несжатых данных должен быть предварительно сохранен компрессором и передан в распаковщик каким-либо механизмом, выходящим за рамки этой библиотеки сжатия.) При выходе destLen — это размер распакованных данных, а *sourceLen — количество использованных исходных byte. При возврате source + *sourceLen указывает на первый неиспользуемый входной byte.

  uncompress возвращает Z_OK в случае успеха, Z_MEM_ERROR, если недостаточно memory, Z_BUF_ERROR, если в output buffer недостаточно места, или Z_DATA_ERROR, если входные данные были повреждены, в том числе, если входные данные представляют собой неполный stream zlib.

  Версии function _z принимают argument длины size_t.

  </details>

  **Реализация C:** [uncompr.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Funcompr.c&lang=ru#line-29)

  Источник: [uncompr.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Funcompr.c&lang=ru#line-11) · [zlib.h:1341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1341) · [Адаптер LMX: archive.lm2:12795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12795)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_20877c6265cc66a2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\uncompress_z`](../../docs/core_catalog/bindings/archive.lm2#L12834)

  **Форма вызова [`uncompress_z`](../../docs/core_catalog/bindings/archive.lm2#L12834):**

  ```lm2
  archive\zlib\uncompress_z(input_dest input_destLen input_source input_sourceLen)
  ```

  **Реализация C:** [uncompr.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Funcompr.c&lang=ru#line-92)

  Источник: [zlib.h:1321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1321) · [Адаптер LMX: archive.lm2:12815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12815)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_dbaa616433522d1d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\z7_BranchConvSt_X86_Enc`](../../docs/core_catalog/bindings/archive.lm2#L5218)

  **Форма вызова [`z7_BranchConvSt_X86_Enc`](../../docs/core_catalog/bindings/archive.lm2#L5218):**

  ```lm2
  archive\lzma_sdk\z7_BranchConvSt_X86_Enc(input_data input_size input_pc input_state)
  ```

  Источник: [Bra.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBra.h&lang=ru#line-28) · [Адаптер LMX: archive.lm2:5197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5197)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_b3f194cd65c394fe).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_BranchConv_ARM64_Enc`](../../docs/core_catalog/bindings/archive.lm2#L5096)

  **Форма вызова [`z7_BranchConv_ARM64_Enc`](../../docs/core_catalog/bindings/archive.lm2#L5096):**

  ```lm2
  archive\lzma_sdk\z7_BranchConv_ARM64_Enc(input_data input_size input_pc)
  ```

  Источник: [Bra.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBra.h&lang=ru#line-34) · [Адаптер LMX: archive.lm2:5078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5078)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_a2cf273a70493174).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_BranchConv_ARMT_Enc`](../../docs/core_catalog/bindings/archive.lm2#L5112)

  **Форма вызова [`z7_BranchConv_ARMT_Enc`](../../docs/core_catalog/bindings/archive.lm2#L5112):**

  ```lm2
  archive\lzma_sdk\z7_BranchConv_ARMT_Enc(input_data input_size input_pc)
  ```

  Источник: [Bra.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBra.h&lang=ru#line-36) · [Адаптер LMX: archive.lm2:5078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5078)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_1e5db40db9c4326a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_BranchConv_ARM_Enc`](../../docs/core_catalog/bindings/archive.lm2#L5128)

  **Форма вызова [`z7_BranchConv_ARM_Enc`](../../docs/core_catalog/bindings/archive.lm2#L5128):**

  ```lm2
  archive\lzma_sdk\z7_BranchConv_ARM_Enc(input_data input_size input_pc)
  ```

  Источник: [Bra.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBra.h&lang=ru#line-35) · [Адаптер LMX: archive.lm2:5078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5078)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_6af1ada2d827e494).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_BranchConv_IA64_Enc`](../../docs/core_catalog/bindings/archive.lm2#L5144)

  **Форма вызова [`z7_BranchConv_IA64_Enc`](../../docs/core_catalog/bindings/archive.lm2#L5144):**

  ```lm2
  archive\lzma_sdk\z7_BranchConv_IA64_Enc(input_data input_size input_pc)
  ```

  Источник: [Bra.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBra.h&lang=ru#line-39) · [Адаптер LMX: archive.lm2:5078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5078)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_c5f45196498a6485).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_BranchConv_PPC_Enc`](../../docs/core_catalog/bindings/archive.lm2#L5160)

  **Форма вызова [`z7_BranchConv_PPC_Enc`](../../docs/core_catalog/bindings/archive.lm2#L5160):**

  ```lm2
  archive\lzma_sdk\z7_BranchConv_PPC_Enc(input_data input_size input_pc)
  ```

  Источник: [Bra.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBra.h&lang=ru#line-37) · [Адаптер LMX: archive.lm2:5078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5078)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_28c433a141d7c620).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_BranchConv_RISCV_Enc`](../../docs/core_catalog/bindings/archive.lm2#L5176)

  **Форма вызова [`z7_BranchConv_RISCV_Enc`](../../docs/core_catalog/bindings/archive.lm2#L5176):**

  ```lm2
  archive\lzma_sdk\z7_BranchConv_RISCV_Enc(input_data input_size input_pc)
  ```

  Источник: [Bra.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBra.h&lang=ru#line-40) · [Адаптер LMX: archive.lm2:5078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5078)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_10658db91cc58661).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_BranchConv_SPARC_Enc`](../../docs/core_catalog/bindings/archive.lm2#L5192)

  **Форма вызова [`z7_BranchConv_SPARC_Enc`](../../docs/core_catalog/bindings/archive.lm2#L5192):**

  ```lm2
  archive\lzma_sdk\z7_BranchConv_SPARC_Enc(input_data input_size input_pc)
  ```

  Источник: [Bra.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBra.h&lang=ru#line-38) · [Адаптер LMX: archive.lm2:5078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5078)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_eaa9173fe6d60cde).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\zlib\compress`](../../docs/core_catalog/bindings/archive.lm2#L12757)

  Следующие служебные function реализованы поверх основных потоко-ориентированных function. Для упрощения интерфейса предполагаются некоторые опции по умолчанию (уровень сжатия и использование memory, стандартные function memory allocation). Исходный код этих служебных function можно изменить, если вам нужны специальные опции. Версии function _z используют для длины type size_t. Обратите внимание, что в Windows long — это bit 32.

  **Форма вызова [`compress`](../../docs/core_catalog/bindings/archive.lm2#L12757):**

  ```lm2
  archive\zlib\compress(input_dest input_destLen input_source input_sourceLen)
  ```

  **Реализация C:** [compress.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcompress.c&lang=ru#line-82)

  Источник: [zlib.h:1266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1266) · [Адаптер LMX: archive.lm2:12742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12742) · [zlib.h:1275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1275) · [Адаптер LMX: archive.lm2:12742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12742)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_f8a226c7916c7675).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\zlib\compress2`](../../docs/core_catalog/bindings/archive.lm2#L12790)

  Сжимает исходный buffer в целевой buffer. sourceLen — длина исходного buffer в byte. При вводе destLen — это общий размер целевого buffer, который должен быть не меньше значения, возвращаемого compressBound(sourceLen). . При выходе destLen — это фактический размер сжатых данных. compress() эквивалентен compress2() с parameter уровня Z_DEFAULT_COMPRESSION.

  **Форма вызова [`compress2`](../../docs/core_catalog/bindings/archive.lm2#L12790):**

  ```lm2
  archive\zlib\compress2(input_dest input_destLen input_source input_sourceLen input_level)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  compress возвращает Z_OK в случае успеха, Z_MEM_ERROR, если недостаточно memory, Z_BUF_ERROR, если в output buffer недостаточно места.

  </details>

  **Реализация C:** [compress.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcompress.c&lang=ru#line-67)

  Источник: [zlib.h:1279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1279) · [Адаптер LMX: archive.lm2:12772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12772) · [zlib.h:1292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1292) · [Адаптер LMX: archive.lm2:12772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12772)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_0732eecb50673d02).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

  <a id="scenario-zlib-message-roundtrip"></a>
  **Сжать сообщение и восстановить каждый байт**

  Сожмём строку «red green blue red green blue» в буфер, рассчитанный через compressBound. Затем распакуем её в отдельную область памяти.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/archive.lm2"

  # Adapter: ../bindings/archive.lm2; reference: ../bindings/help/base_zlib.md.
  ZlibMessageRoundtrip:
      return: int
      run:
          []uchar: input := [114 101 100 32 103 114 101 101 110 32 98 108 117 101 32 114 101 100 32 103 114 101 101 110 32 98 108 117 101]
          archive\zlib\uLong: inputSize := 29
          archive\zlib\uLongf: packedSize := archive\zlib\compressBound(inputSize)
          @archive\zlib\Bytef: packed := Standard\malloc(packedSize)
          if: packed = 0
              return: 1
          int: result := archive\zlib\compress2(packed @packedSize @input[0] inputSize 9)
          if: result != 0
              Standard\free(packed)
              return: 1
          [29]uchar: restored
          archive\zlib\uLongf: restoredSize := 29
          result := archive\zlib\uncompress(@restored[0] @restoredSize packed packedSize)
          Standard\free(packed)
          if: result != 0 || restoredSize != inputSize
              return: 1
          if: Standard\memcmp(@input[0] @restored[0] inputSize) != 0
              return: 1
          Standard\puts("zlib-message-roundtrip: ok")
          return: 0
  ```

  Длина восстановленного сообщения и все его байты совпадают с оригиналом. Ёмкость выделенного буфера и фактическая длина сжатых данных учитываются раздельно.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fzlib-message-roundtrip.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fzlib-message-roundtrip.lm3&lang=ru&ref=main#line-1)

- [`archive\zlib\deflate`](../../docs/core_catalog/bindings/archive.lm2#L13092)

  ZEXTERN int ZEXPORT deflateInit(z_streamp strm, int уровень);

  **Форма вызова [`deflate`](../../docs/core_catalog/bindings/archive.lm2#L13092):**

  ```lm2
  archive\zlib\deflate(input_strm input_flush)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Инициализирует состояние внутреннего stream для сжатия.  field zalloc, zfree и opaque должны быть предварительно инициализированы вызывающей стороной.  Если для zalloc и zfree установлено значение Z_NULL, deflateInit , они обновляются для использования function распределения по умолчанию.  total_in, total_out, adler и msg инициализируются.

  Уровень сжатия должен быть Z_DEFAULT_COMPRESSION или между 0 и 9:
  1 , что дает лучшую скорость, 9 дает лучшее сжатие, 0 вообще не дает сжатия (входные данные просто копируются блоком за раз).  Z_DEFAULT_COMPRESSION запрашивает компромисс по умолчанию между скоростью и сжатием (в настоящее время эквивалентен уровню 6).

  deflateInit  возвращает Z_OK в случае успеха, Z_MEM_ERROR, если недостаточно memory, Z_STREAM_ERROR, если уровень не является допустимым уровнем сжатия, или Z_VERSION_ERROR, если версия библиотеки zlib (zlib_version) несовместим с версией, принятой вызывающей стороной (ZLIB_VERSION имеет значение null, если нет сообщения об ошибке. deflateInit не выполняет никакого сжатия).
  это будет сделано с помощью deflate().

  </details>

  **Реализация C:** [deflate.c:1000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fdeflate.c&lang=ru#line-1000)

  Источник: [zlib.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-231) · [Адаптер LMX: archive.lm2:13083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-13083) · [zlib.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-254) · [Адаптер LMX: archive.lm2:13083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-13083)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_7ab0247d4e073e7f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\zlib\uncompress`](../../docs/core_catalog/bindings/archive.lm2#L12767)

  compressBound() возвращает верхнюю границу сжатого размера после сжатия() или compress2() для byte sourceLen. Он будет использоваться перед вызовом compress() или compress2() для выделения buffer назначения.

  **Форма вызова [`uncompress`](../../docs/core_catalog/bindings/archive.lm2#L12767):**

  ```lm2
  archive\zlib\uncompress(input_dest input_destLen input_source input_sourceLen)
  ```

  **Реализация C:** [uncompr.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Funcompr.c&lang=ru#line-97)

  Источник: [zlib.h:1313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1313) · [Адаптер LMX: archive.lm2:12742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12742) · [zlib.h:1319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1319) · [Адаптер LMX: archive.lm2:12742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12742)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_1b2367fd3fbb099e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\zlib\uncompress2`](../../docs/core_catalog/bindings/archive.lm2#L12737)

  Распаковывает исходный buffer в целевой buffer. sourceLen — длина исходного buffer в byte. При вводе *destLen — это общий размер целевого buffer, который должен быть достаточно большим, чтобы вместить все несжатые данные. (Размер несжатых данных должен быть предварительно сохранен компрессором и передан в распаковщик каким-либо механизмом, выходящим за рамки этой библиотеки сжатия.) При выходе *destLen — это фактический размер несжатых данных.

  **Форма вызова [`uncompress2`](../../docs/core_catalog/bindings/archive.lm2#L12737):**

  ```lm2
  archive\zlib\uncompress2(input_dest input_destLen input_source input_sourceLen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  uncompress возвращает Z_OK в случае успеха, Z_MEM_ERROR, если недостаточно memory, Z_BUF_ERROR, если в output buffer недостаточно места, или Z_DATA_ERROR, если входные данные повреждены или неполны.  В случае, когда места недостаточно, uncompress() заполнит output buffer несжатыми данными до этого момента.

  </details>

  **Реализация C:** [uncompr.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Funcompr.c&lang=ru#line-83)

  Источник: [zlib.h:1323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1323) · [Адаптер LMX: archive.lm2:12723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12723) · [zlib.h:1339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1339) · [Адаптер LMX: archive.lm2:12723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12723)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_fd975ff62d3200b7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)
