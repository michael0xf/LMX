# Словари и параметры потока

Словари и параметры потока — библиотеки LZ4, LZMA SDK, zlib и Zstandard.

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `archive`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LZMA SDK | [Справка](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3) | Кодирование LZMA/LZMA2, архивные операции и контрольные суммы. |
| Zstandard | [Справка](../../docs/core_catalog/bindings/archives_zstd.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archives_zstd.lm3) | Быстрое сжатие без потерь с однократными и потоковыми операциями. |
| zlib | [Справка](../../docs/core_catalog/bindings/base_zlib.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_zlib.lm3) | Сжатие DEFLATE/zlib, контрольные суммы и потоковое состояние. |
| LZ4 | [Справка](../../docs/core_catalog/bindings/systems_lz4.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/systems_lz4.lm3) | Быстрое сжатие блоков без потерь. |

<a id="purpose-dictionaries"></a>
## Словари и параметры потока

Словарь подготавливают для выбранного формата, затем передают кодеру или декодеру. Параметры кадра, уровень сжатия и контекст задаются отдельно; результат проверяют по правилам соответствующего семейства.

### Обучение и идентификация словаря

| Аргументы | Назначение и использование |
| --- | --- |
| `samplesBuffer`, `samplesSizes`, `nbSamples` | Обучающие образцы лежат подряд в `samplesBuffer`. `samplesSizes` хранит длину каждого образца в байтах, `nbSamples` — число образцов. |
| `dictBuffer`, `dictBufferCapacity` | В `trainFromBuffer*` буфер принимает обученный словарь, ёмкость задаётся в байтах. В `getDictID`/`getDictHeaderSize` тот же параметр обозначает готовый входной словарь. |
| `dstDictBuffer`, `maxDictSize`, `dictContent`, `dictContentSize` | `finalizeDictionary` читает подготовленные байты `dictContent` и записывает готовый словарь в `dstDictBuffer`. Размер содержимого и выходная ёмкость измеряются в байтах; `addEntropyTablesFromBuffer` дополняет словарь в самом `dictBuffer`. |
| `parameters` | Параметры выбранного алгоритма обучения. В `optimizeTrainFromBuffer*` передаётся изменяемая структура: в неё также записываются подобранные настройки. |
| `dict`, `dictSize`, `cdict`, `ddict` | Запрос ID читает словарь из `dict`/`dictBuffer` с длиной `dictSize` либо из подготовленного объекта `cdict`/`ddict`. |
| `src`, `srcSize`, `errorCode` | `src` и `srcSize` задают кадр и его доступную длину для чтения ID словаря. `errorCode` — возвращённый результат, проверяемый через `ZDICT_isError` или преобразуемый в текст ошибки. |

- [`archive\ZDICT_addEntropyTablesFromBuffer`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1650)
- [`archive\ZDICT_finalizeDictionary`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1667) — Завершить словарь zstd из заданной основы и образцов, добавив заголовки и статистику.
- [`archive\ZDICT_getDictHeaderSize`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1686)
- [`archive\ZDICT_getDictID`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1699)
- [`archive\ZDICT_getErrorName`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1712)
- [`archive\ZDICT_isError`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1523)
- [`archive\ZDICT_optimizeTrainFromBuffer_cover`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1724)
- [`archive\ZDICT_optimizeTrainFromBuffer_fastCover`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1741)
- [`archive\ZDICT_trainFromBuffer`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1758) — Обучить словарь на массиве образцов.
- [`archive\ZDICT_trainFromBuffer_cover`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1774) — Обучить словарь на массиве образцов алгоритмом COVER.
- [`archive\ZDICT_trainFromBuffer_fastCover`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1791) — Обучить словарь на массиве образцов модифицированным алгоритмом COVER.
- [`archive\ZDICT_trainFromBuffer_legacy`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1808) — Обучить словарь на массиве образцов.
- [`archive\ZSTD_getDictID_fromCDict`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3372)
- [`archive\ZSTD_getDictID_fromDDict`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3384)
- [`archive\ZSTD_getDictID_fromDict`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3396)
- [`archive\ZSTD_getDictID_fromFrame`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3409)

### Подготовка и подключение словаря

| Аргументы | Назначение и использование |
| --- | --- |
| `cctx`, `dctx`, `cdict`, `ddict`, `streamPtr`, `zcs`, `streamHCPtr`, `zds` | Контекст кодера, декодера или подготовленный словарь выбранного семейства. Потоковые вызовы продолжают состояние этого объекта. |
| `dictSize`, `dict`, `dictBuffer`, `dictionary` | Содержимое словаря или префикса и его длина в байтах. В вариантах byReference исходные байты сохраняют до завершения использования контекстом. |
| `customMem` | Аллокаторы, обработчик прогресса или callback передачи данных. Пользовательское состояние callback передают вместе с обработчиком. |
| `dictLoadMethod`, `dictContentType`, `workspace`, `workspaceSize`, `safeBuffer`, `maxDictSize` | Режим загрузки различает копирование и ссылку; тип содержимого — готовый словарь и сырые байты. workspace и safeBuffer предоставляют память с явно заданной ёмкостью. |

- [`archive\LZ4F_createCDict`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1161)
- [`archive\LZ4F_createCDict_advanced`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1174)
- [`archive\LZ4F_freeCDict`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1303)
- [`archive\LZ4_attach_HC_dictionary`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1594)
- [`archive\LZ4_attach_dictionary`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1607)
- [`archive\LZ4_loadDict`](../../docs/core_catalog/bindings/systems_lz4.lm3#L2068) — Связать `LZ4_stream_t` со статическим словарём.
- [`archive\LZ4_loadDictHC`](../../docs/core_catalog/bindings/systems_lz4.lm3#L2082)
- [`archive\LZ4_loadDictSlow`](../../docs/core_catalog/bindings/systems_lz4.lm3#L2096) — Загрузить словарь с более тщательной подготовкой ссылок за счёт дополнительных вычислений.
- [`archive\LZ4_saveDict`](../../docs/core_catalog/bindings/systems_lz4.lm3#L2160) — Сохранить последние 64 КБ данных в `safeBuffer`, если их прежнее размещение больше не гарантировано.
- [`archive\LZ4_saveDictHC`](../../docs/core_catalog/bindings/systems_lz4.lm3#L2174) — Сохранить до 64 КБ истории в предоставленный `safeBuffer`.
- [`archive\ZSTD_CCtx_loadDictionary`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1919)
- [`archive\ZSTD_CCtx_loadDictionary_advanced`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1933)
- [`archive\ZSTD_CCtx_refCDict`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1963)
- [`archive\ZSTD_DCtx_loadDictionary`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2124)
- [`archive\ZSTD_DCtx_loadDictionary_advanced`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2138)
- [`archive\ZSTD_DCtx_refDDict`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2168)
- [`archive\ZSTD_createCDict`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2663) — Подготовить словарь для повторного использования при сжатии нескольких сообщений или блоков.
- [`archive\ZSTD_createCDict_advanced`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2677)
- [`archive\ZSTD_createCDict_advanced2`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2694)
- [`archive\ZSTD_createDDict`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2771) — Создать подготовленный словарь распаковки; его данные копируются, поэтому исходный буфер можно освободить.
- [`archive\ZSTD_createDDict_advanced`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2784)
- [`archive\ZSTD_estimateCDictSize`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1577) — Оценить размер подготовленного словаря сжатия, предполагая небольшой исходный размер и копирование содержимого.
- [`archive\ZSTD_estimateCDictSize_advanced`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3105)
- [`archive\ZSTD_estimateDDictSize`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3143)
- [`archive\ZSTD_freeCDict`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3245) — Освободить память, выделенную `ZSTD_createCDict()`.
- [`archive\ZSTD_freeDDict`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3281) — Освободить память словаря `ZSTD_createDDict()`; при `NULL` ничего не делать.
- [`archive\ZSTD_initCStream_usingCDict`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3569)
- [`archive\ZSTD_initCStream_usingCDict_advanced`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3582)
- [`archive\ZSTD_initCStream_usingDict`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3597)
- [`archive\ZSTD_initDStream_usingDDict`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3624)
- [`archive\ZSTD_initDStream_usingDict`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3637)
- [`archive\ZSTD_initStaticCDict`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3664)
- [`archive\ZSTD_initStaticDDict`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3708)
- [`archive\ZSTD_sizeof_CDict`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3882)
- [`archive\ZSTD_sizeof_DDict`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3918)
- [`archive\ZSTD_CCtx_loadDictionary_byReference`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1949) — Загрузить словарь в `CCtx` по ссылке вместо копирования.
- [`archive\ZSTD_DCtx_loadDictionary_byReference`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2154) — Загрузить словарь в `dctx` по ссылке вместо копирования.
- [`archive\ZSTD_createCDict_byReference`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2711) — Создать подготовленный словарь сжатия, ссылающийся на исходные данные без их копирования.
- [`archive\ZSTD_createDDict_byReference`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2800)

### Описание кадра и блоков

| Аргументы | Назначение и использование |
| --- | --- |
| `src`, `srcSize`, `srcBuffer`, `inStream` | Исходные байты и их доступная длина либо входной поток. В потоковых API состояние input также хранит текущую позицию чтения. |
| `dstCapacity`, `dst`, `dstBuffer` | Назначение и доступная ёмкость в байтах. Фактический объём результата получают отдельно: из результата вызова или счётчика, указанного в контракте метода. |
| `p`, `cctx`, `dctx` | Контекст кодера, декодера или подготовленный словарь выбранного семейства. Потоковые вызовы продолжают состояние этого объекта. |
| `dict`, `dictSize` | Содержимое словаря или префикса и его длина в байтах. В вариантах byReference исходные байты сохраняют до завершения использования контекстом. |
| `zfhPtr`, `magicVariant`, `frameInfoPtr`, `frameInfo`, `header`, `headerSizeRes`, `blockSizeID`, `format` | Описание кадра или заголовка, в которое читатель помещает параметры формата; идентификатор размера блока и вариант заголовка выбирают нужный режим. |

- [`archive\LZ4F_flush`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1288) — Немедленно выдать накопленные данные, не дожидаясь заполнения блока.
- [`archive\LZ4F_getBlockSize`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1339)
- [`archive\LZ4F_getFrameInfo`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1375) — Извлечь параметры кадра, включая максимальный размер блока и `dictID`.
- [`archive\LZ4F_headerSize`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1390) — Получить размер заголовка кадра по `src`; требуется не менее `LZ4F_MIN_SIZE_TO_KNOW_HEADER_LENGTH` байтов.
- [`archive\LZ4F_resumeFrame`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1480)
- [`archive\MatchFinder_MoveBlock`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4769)
- [`archive\XzBlock_Parse`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5803)
- [`archive\XzBlock_ReadHeader`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5816)
- [`archive\Xzs_GetNumBlocks`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L6347)
- [`archive\ZSTD_estimateDStreamSize_fromFrame`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3156)
- [`archive\ZSTD_frameHeaderSize`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3208) — Получить размер заголовка кадра; `srcSize` должен быть не меньше `ZSTD_FRAMEHEADERSIZE_PREFIX`.
- [`archive\ZSTD_getBlockSize`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3333)
- [`archive\ZSTD_getFrameContentSize`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3458)
- [`archive\ZSTD_getFrameHeader`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3471)
- [`archive\ZSTD_getFrameHeader_advanced`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3485) — Прочитать заголовок кадра с явным выбором формата, например `ZSTD_f_zstd1_magicless`.
- [`archive\ZSTD_getFrameProgression`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3500) — Получить объёмы прочитанных, фактически сжатых и выданных данных текущего кадра.
- [`archive\ZSTD_insertBlock`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3738)
- [`archive\ZSTD_isFrame`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3752) — Проверить, начинается ли `buffer` с допустимого идентификатора кадра.
- [`archive\ZSTD_isSkippableFrame`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3765) — Проверить, начинается ли `buffer` с допустимого идентификатора пропускаемого кадра.
- [`archive\ZSTD_mergeBlockDelimiters`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3778) — Удалить разделители блоков и завершающие литералы из массива `ZSTD_Sequence`, присоединив их к литералам следующей последовательности.
- [`archive\ZSTD_readSkippableFrame`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3815) — Извлечь содержимое пропускаемого кадра zstd из `src` в `dst`.
- [`archive\ZSTD_writeSkippableFrame`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3965) — Записать данные `src` в `dst` как пропускаемый кадр zstd.

### Коды и сообщения ошибок

| Аргументы | Назначение и использование |
| --- | --- |
| `code`, `functionResult` | Результат операции или выделенный код ошибки. Его проверяют либо преобразуют в имя ошибки тем же семейством LZ4/Zstandard. |

- [`archive\LZ4F_getErrorCode`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1351)
- [`archive\LZ4F_getErrorName`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1363)
- [`archive\LZ4F_isError`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1403)

### Параметры, память и версии

| Аргументы | Назначение и использование |
| --- | --- |
| `srcSize` | Исходные байты и их доступная длина либо входной поток. В потоковых API состояние input также хранит текущую позицию чтения. |
| `cctx`, `dctx` | Контекст кодера, декодера или подготовленный словарь выбранного семейства. Потоковые вызовы продолжают состояние этого объекта. |
| `prefix`, `prefixSize`, `dictSize` | Содержимое словаря или префикса и его длина в байтах. В вариантах byReference исходные байты сохраняют до завершения использования контекстом. |
| `params`, `param`, `value`, `compressionLevel`, `cctxParams`, `cParams`, `cparams`, `fparams` | Набор параметров, идентификатор изменяемого параметра и его значение. Параметры сжатия, кадра и декодирования имеют разные типы. |

- [`archive\LZ4F_cctx_size`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1009) — Получить полный объём памяти, занимаемый контекстом.
- [`archive\LZ4F_dctx_size`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1240)
- [`archive\LZ4F_getMaxNbWorkers`](../../docs/core_catalog/bindings/systems_lz4.lm3#L955)
- [`archive\LZ4F_getVersion`](../../docs/core_catalog/bindings/systems_lz4.lm3#L961)
- [`archive\ZSTD_CCtxParams_getParameter`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1825)
- [`archive\ZSTD_CCtxParams_init`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1839) — Инициализировать параметры `cctxParams` по уровню сжатия.
- [`archive\ZSTD_CCtxParams_init_advanced`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1852) — Инициализировать параметры сжатия и кадра `cctxParams` из `params`.
- [`archive\ZSTD_CCtxParams_reset`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1879) — Сбросить параметры к значениям по умолчанию.
- [`archive\ZSTD_CCtxParams_setParameter`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1891)
- [`archive\ZSTD_CCtx_getParameter`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1905) — Получить параметр сжатия, выбранный через `ZSTD_cParameter`, в `value`.
- [`archive\ZSTD_CCtx_refPrefix`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1976)
- [`archive\ZSTD_CCtx_refPrefix_advanced`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1990) — Задать префикс с явным выбором интерпретации: автоматической, сырой или полной.
- [`archive\ZSTD_CCtx_setCParams`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2031) — Применить все параметры `cparams` к рабочему контексту `cctx`.
- [`archive\ZSTD_CCtx_setFParams`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2044) — Применить все параметры `fparams` к рабочему контексту `cctx`.
- [`archive\ZSTD_CCtx_setParameter`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2057) — Задать параметр сжатия, выбранный через `ZSTD_cParameter`.
- [`archive\ZSTD_CCtx_setParametersUsingCCtxParams`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2071) — Применить набор `ZSTD_CCtx_params` к контексту сжатия.
- [`archive\ZSTD_CCtx_setParams`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2084) — Применить все параметры `params` к рабочему контексту `cctx`.
- [`archive\ZSTD_DCtx_getParameter`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2110) — Получить параметр распаковки, выбранный через `ZSTD_dParameter`, в `value`.
- [`archive\ZSTD_DCtx_refPrefix`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2181)
- [`archive\ZSTD_DCtx_refPrefix_advanced`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2195) — Задать префикс распаковки с явным выбором интерпретации: автоматической, сырой или полной.
- [`archive\ZSTD_DCtx_setFormat`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2223)
- [`archive\ZSTD_DCtx_setMaxWindowSize`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2236) — Ограничить размер окна распаковки, запретив внутренние буферы для кадров с большим окном.
- [`archive\ZSTD_DCtx_setParameter`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2249) — Задать параметр распаковки, выбранный через `ZSTD_dParameter`.
- [`archive\ZSTD_adjustCParams`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2263) — Подобрать параметры для `srcSize` и `dictSize`, ограничив их допустимыми диапазонами; неизвестный размер — `ZSTD_CONTENTSIZE_UNKNOWN`, отсутствие словаря — `dictSize = 0`.
- [`archive\ZSTD_cParam_getBounds`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2277) — Получить нижнюю и верхнюю границы параметра; выход за них вызывает ошибку или автоматическое ограничение значения.
- [`archive\ZSTD_checkCParams`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2289) — Проверить допустимость значений параметров сжатия.
- [`archive\ZSTD_createCCtxParams`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2640)
- [`archive\ZSTD_dParam_getBounds`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2848) — Получить нижнюю и верхнюю границы параметра; выход за них вызывает ошибку или автоматическое ограничение значения.
- [`archive\ZSTD_estimateCCtxSize_usingCCtxParams`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3081)
- [`archive\ZSTD_estimateCCtxSize_usingCParams`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3093)
- [`archive\ZSTD_estimateCStreamSize_usingCCtxParams`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3119)
- [`archive\ZSTD_estimateCStreamSize_usingCParams`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3131)
- [`archive\ZSTD_freeCCtxParams`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3233)
- [`archive\ZSTD_getCParams`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3345)
- [`archive\ZSTD_getParams`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3512) — Получить полный `ZSTD_parameters` вместо отдельного `ZSTD_compressionParameters`.
- [`archive\gzsetparams`](../../docs/core_catalog/bindings/base_zlib.lm3#L1703) — Изменить уровень и стратегию сжатия файла во время работы.

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)
