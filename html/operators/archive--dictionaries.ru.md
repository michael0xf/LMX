# Словари и параметры потока

Словари и параметры потока — библиотеки LZ4, LZMA SDK, zlib и Zstandard.

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `archive`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LZMA SDK | [Справка](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L3441) | Кодирование LZMA/LZMA2, архивные операции и контрольные суммы. |
| Zstandard | [Справка](../../docs/core_catalog/bindings/archives_zstd.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L15366) | Быстрое сжатие без потерь с однократными и потоковыми операциями. |
| zlib | [Справка](../../docs/core_catalog/bindings/base_zlib.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L13469) | Сжатие DEFLATE/zlib, контрольные суммы и потоковое состояние. |
| LZ4 | [Справка](../../docs/core_catalog/bindings/systems_lz4.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L1123) | Быстрое сжатие блоков без потерь. |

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

- [`archive\ZDICT_addEntropyTablesFromBuffer`](../../docs/core_catalog/bindings/archive.lm2#L19355)
- [`archive\ZDICT_finalizeDictionary`](../../docs/core_catalog/bindings/archive.lm2#L19356) — Завершить словарь zstd из заданной основы и образцов, добавив заголовки и статистику.
- [`archive\ZDICT_getDictHeaderSize`](../../docs/core_catalog/bindings/archive.lm2#L19357)
- [`archive\ZDICT_getDictID`](../../docs/core_catalog/bindings/archive.lm2#L19358)
- [`archive\ZDICT_getErrorName`](../../docs/core_catalog/bindings/archive.lm2#L19359)
- [`archive\ZDICT_isError`](../../docs/core_catalog/bindings/archive.lm2#L19360)
- [`archive\ZDICT_optimizeTrainFromBuffer_cover`](../../docs/core_catalog/bindings/archive.lm2#L19361)
- [`archive\ZDICT_optimizeTrainFromBuffer_fastCover`](../../docs/core_catalog/bindings/archive.lm2#L19362)
- [`archive\ZDICT_trainFromBuffer`](../../docs/core_catalog/bindings/archive.lm2#L19363) — Обучить словарь на массиве образцов.
- [`archive\ZDICT_trainFromBuffer_cover`](../../docs/core_catalog/bindings/archive.lm2#L19364) — Обучить словарь на массиве образцов алгоритмом COVER.
- [`archive\ZDICT_trainFromBuffer_fastCover`](../../docs/core_catalog/bindings/archive.lm2#L19365) — Обучить словарь на массиве образцов модифицированным алгоритмом COVER.
- [`archive\ZDICT_trainFromBuffer_legacy`](../../docs/core_catalog/bindings/archive.lm2#L19366) — Обучить словарь на массиве образцов.
- [`archive\getDictID_fromCDict`](../../docs/core_catalog/bindings/archive.lm2#L19523)
- [`archive\getDictID_fromDDict`](../../docs/core_catalog/bindings/archive.lm2#L19524)
- [`archive\getDictID_fromDict`](../../docs/core_catalog/bindings/archive.lm2#L19525)
- [`archive\getDictID_fromFrame`](../../docs/core_catalog/bindings/archive.lm2#L19526)

### Подготовка и подключение словаря

| Аргументы | Назначение и использование |
| --- | --- |
| `cctx`, `dctx`, `cdict`, `ddict`, `streamPtr`, `zcs`, `streamHCPtr`, `zds` | Контекст кодера, декодера или подготовленный словарь выбранного семейства. Потоковые вызовы продолжают состояние этого объекта. |
| `dictSize`, `dict`, `dictBuffer`, `dictionary` | Содержимое словаря или префикса и его длина в байтах. В вариантах byReference исходные байты сохраняют до завершения использования контекстом. |
| `customMem` | Аллокаторы, обработчик прогресса или callback передачи данных. Пользовательское состояние callback передают вместе с обработчиком. |
| `dictLoadMethod`, `dictContentType`, `workspace`, `workspaceSize`, `safeBuffer`, `maxDictSize` | Режим загрузки различает копирование и ссылку; тип содержимого — готовый словарь и сырые байты. workspace и safeBuffer предоставляют память с явно заданной ёмкостью. |

- [`archive\LZ4F_createCDict`](../../docs/core_catalog/bindings/archive.lm2#L19107)
- [`archive\LZ4F_createCDict_advanced`](../../docs/core_catalog/bindings/archive.lm2#L19108)
- [`archive\LZ4F_freeCDict`](../../docs/core_catalog/bindings/archive.lm2#L19117)
- [`archive\attach_HC_dictionary`](../../docs/core_catalog/bindings/archive.lm2#L19372)
- [`archive\attach_dictionary`](../../docs/core_catalog/bindings/archive.lm2#L19373)
- [`archive\loadDict`](../../docs/core_catalog/bindings/archive.lm2#L19626) — Связать `LZ4_stream_t` со статическим словарём.
- [`archive\loadDictHC`](../../docs/core_catalog/bindings/archive.lm2#L19627)
- [`archive\loadDictSlow`](../../docs/core_catalog/bindings/archive.lm2#L19628) — Загрузить словарь с более тщательной подготовкой ссылок за счёт дополнительных вычислений.
- [`archive\saveDict`](../../docs/core_catalog/bindings/archive.lm2#L19752) — Сохранить последние 64 КБ данных в `safeBuffer`, если их прежнее размещение больше не гарантировано.
- [`archive\saveDictHC`](../../docs/core_catalog/bindings/archive.lm2#L19753) — Сохранить до 64 КБ истории в предоставленный `safeBuffer`.
- [`archive\CCtx_loadDictionary`](../../docs/core_catalog/bindings/archive.lm2#L19010)
- [`archive\CCtx_loadDictionary_advanced`](../../docs/core_catalog/bindings/archive.lm2#L19011)
- [`archive\CCtx_refCDict`](../../docs/core_catalog/bindings/archive.lm2#L19013)
- [`archive\DCtx_loadDictionary`](../../docs/core_catalog/bindings/archive.lm2#L19054)
- [`archive\DCtx_loadDictionary_advanced`](../../docs/core_catalog/bindings/archive.lm2#L19055)
- [`archive\DCtx_refDDict`](../../docs/core_catalog/bindings/archive.lm2#L19057)
- [`archive\createCDict`](../../docs/core_catalog/bindings/archive.lm2#L19426) — Подготовить словарь для повторного использования при сжатии нескольких сообщений или блоков.
- [`archive\createCDict_advanced`](../../docs/core_catalog/bindings/archive.lm2#L19427)
- [`archive\createCDict_advanced2`](../../docs/core_catalog/bindings/archive.lm2#L19428)
- [`archive\createDDict`](../../docs/core_catalog/bindings/archive.lm2#L19434) — Создать подготовленный словарь распаковки; его данные копируются, поэтому исходный буфер можно освободить.
- [`archive\createDDict_advanced`](../../docs/core_catalog/bindings/archive.lm2#L19435)
- [`archive\estimateCDictSize`](../../docs/core_catalog/bindings/archive.lm2#L19491) — Оценить размер подготовленного словаря сжатия, предполагая небольшой исходный размер и копирование содержимого.
- [`archive\estimateCDictSize_advanced`](../../docs/core_catalog/bindings/archive.lm2#L19492)
- [`archive\estimateDDictSize`](../../docs/core_catalog/bindings/archive.lm2#L19497)
- [`archive\freeCDict`](../../docs/core_catalog/bindings/archive.lm2#L19510) — Освободить память, выделенную `ZSTD_createCDict()`.
- [`archive\freeDDict`](../../docs/core_catalog/bindings/archive.lm2#L19513) — Освободить память словаря `ZSTD_createDDict()`; при `NULL` ничего не делать.
- [`archive\initCStream_usingCDict`](../../docs/core_catalog/bindings/archive.lm2#L19607)
- [`archive\initCStream_usingCDict_advanced`](../../docs/core_catalog/bindings/archive.lm2#L19608)
- [`archive\initCStream_usingDict`](../../docs/core_catalog/bindings/archive.lm2#L19609)
- [`archive\initDStream_usingDDict`](../../docs/core_catalog/bindings/archive.lm2#L19611)
- [`archive\initDStream_usingDict`](../../docs/core_catalog/bindings/archive.lm2#L19612)
- [`archive\initStaticCDict`](../../docs/core_catalog/bindings/archive.lm2#L19614)
- [`archive\initStaticDDict`](../../docs/core_catalog/bindings/archive.lm2#L19617)
- [`archive\sizeof_CDict`](../../docs/core_catalog/bindings/archive.lm2#L19760)
- [`archive\sizeof_DDict`](../../docs/core_catalog/bindings/archive.lm2#L19763)
- [`archive\CCtx_loadDictionary_byReference`](../../docs/core_catalog/bindings/archive.lm2#L19012) — Загрузить словарь в `CCtx` по ссылке вместо копирования.
- [`archive\DCtx_loadDictionary_byReference`](../../docs/core_catalog/bindings/archive.lm2#L19056) — Загрузить словарь в `dctx` по ссылке вместо копирования.
- [`archive\createCDict_byReference`](../../docs/core_catalog/bindings/archive.lm2#L19429) — Создать подготовленный словарь сжатия, ссылающийся на исходные данные без их копирования.
- [`archive\createDDict_byReference`](../../docs/core_catalog/bindings/archive.lm2#L19436)

### Описание кадра и блоков

| Аргументы | Назначение и использование |
| --- | --- |
| `src`, `srcSize`, `srcBuffer`, `inStream` | Исходные байты и их доступная длина либо входной поток. В потоковых API состояние input также хранит текущую позицию чтения. |
| `dstCapacity`, `dst`, `dstBuffer` | Назначение и доступная ёмкость в байтах. Фактический объём результата получают отдельно: из результата вызова или счётчика, указанного в контракте метода. |
| `p`, `cctx`, `dctx` | Контекст кодера, декодера или подготовленный словарь выбранного семейства. Потоковые вызовы продолжают состояние этого объекта. |
| `dict`, `dictSize` | Содержимое словаря или префикса и его длина в байтах. В вариантах byReference исходные байты сохраняют до завершения использования контекстом. |
| `zfhPtr`, `magicVariant`, `frameInfoPtr`, `frameInfo`, `header`, `headerSizeRes`, `blockSizeID`, `format` | Описание кадра или заголовка, в которое читатель помещает параметры формата; идентификатор размера блока и вариант заголовка выбирают нужный режим. |

- [`archive\LZ4F_flush`](../../docs/core_catalog/bindings/archive.lm2#L19116) — Немедленно выдать накопленные данные, не дожидаясь заполнения блока.
- [`archive\LZ4F_getBlockSize`](../../docs/core_catalog/bindings/archive.lm2#L19120)
- [`archive\LZ4F_getFrameInfo`](../../docs/core_catalog/bindings/archive.lm2#L19123) — Извлечь параметры кадра, включая максимальный размер блока и `dictID`.
- [`archive\LZ4F_headerSize`](../../docs/core_catalog/bindings/archive.lm2#L19126) — Получить размер заголовка кадра по `src`; требуется не менее `LZ4F_MIN_SIZE_TO_KNOW_HEADER_LENGTH` байтов.
- [`archive\LZ4F_resumeFrame`](../../docs/core_catalog/bindings/archive.lm2#L19133)
- [`archive\MatchFinder_MoveBlock`](../../docs/core_catalog/bindings/archive.lm2#L19211)
- [`archive\XzBlock_Parse`](../../docs/core_catalog/bindings/archive.lm2#L19311)
- [`archive\XzBlock_ReadHeader`](../../docs/core_catalog/bindings/archive.lm2#L19312)
- [`archive\Xzs_GetNumBlocks`](../../docs/core_catalog/bindings/archive.lm2#L19352)
- [`archive\estimateDStreamSize_fromFrame`](../../docs/core_catalog/bindings/archive.lm2#L19499)
- [`archive\frameHeaderSize`](../../docs/core_catalog/bindings/archive.lm2#L19507) — Получить размер заголовка кадра; `srcSize` должен быть не меньше `ZSTD_FRAMEHEADERSIZE_PREFIX`.
- [`archive\getBlockSize`](../../docs/core_catalog/bindings/archive.lm2#L19520)
- [`archive\getFrameContentSize`](../../docs/core_catalog/bindings/archive.lm2#L19530)
- [`archive\getFrameHeader`](../../docs/core_catalog/bindings/archive.lm2#L19531)
- [`archive\getFrameHeader_advanced`](../../docs/core_catalog/bindings/archive.lm2#L19532) — Прочитать заголовок кадра с явным выбором формата, например `ZSTD_f_zstd1_magicless`.
- [`archive\getFrameProgression`](../../docs/core_catalog/bindings/archive.lm2#L19533) — Получить объёмы прочитанных, фактически сжатых и выданных данных текущего кадра.
- [`archive\insertBlock`](../../docs/core_catalog/bindings/archive.lm2#L19621)
- [`archive\isFrame`](../../docs/core_catalog/bindings/archive.lm2#L19624) — Проверить, начинается ли `buffer` с допустимого идентификатора кадра.
- [`archive\isSkippableFrame`](../../docs/core_catalog/bindings/archive.lm2#L19625) — Проверить, начинается ли `buffer` с допустимого идентификатора пропускаемого кадра.
- [`archive\mergeBlockDelimiters`](../../docs/core_catalog/bindings/archive.lm2#L19630) — Удалить разделители блоков и завершающие литералы из массива `ZSTD_Sequence`, присоединив их к литералам следующей последовательности.
- [`archive\readSkippableFrame`](../../docs/core_catalog/bindings/archive.lm2#L19744) — Извлечь содержимое пропускаемого кадра zstd из `src` в `dst`.
- [`archive\writeSkippableFrame`](../../docs/core_catalog/bindings/archive.lm2#L19825) — Записать данные `src` в `dst` как пропускаемый кадр zstd.

### Коды и сообщения ошибок

| Аргументы | Назначение и использование |
| --- | --- |
| `code`, `functionResult` | Результат операции или выделенный код ошибки. Его проверяют либо преобразуют в имя ошибки тем же семейством LZ4/Zstandard. |

- [`archive\LZ4F_getErrorCode`](../../docs/core_catalog/bindings/archive.lm2#L19121)
- [`archive\LZ4F_getErrorName`](../../docs/core_catalog/bindings/archive.lm2#L19122)
- [`archive\LZ4F_isError`](../../docs/core_catalog/bindings/archive.lm2#L19127)

### Параметры, память и версии

| Аргументы | Назначение и использование |
| --- | --- |
| `srcSize` | Исходные байты и их доступная длина либо входной поток. В потоковых API состояние input также хранит текущую позицию чтения. |
| `cctx`, `dctx` | Контекст кодера, декодера или подготовленный словарь выбранного семейства. Потоковые вызовы продолжают состояние этого объекта. |
| `prefix`, `prefixSize`, `dictSize` | Содержимое словаря или префикса и его длина в байтах. В вариантах byReference исходные байты сохраняют до завершения использования контекстом. |
| `params`, `param`, `value`, `compressionLevel`, `cctxParams`, `cParams`, `cparams`, `fparams` | Набор параметров, идентификатор изменяемого параметра и его значение. Параметры сжатия, кадра и декодирования имеют разные типы. |

- [`archive\LZ4F_cctx_size`](../../docs/core_catalog/bindings/archive.lm2#L19096) — Получить полный объём памяти, занимаемый контекстом.
- [`archive\LZ4F_dctx_size`](../../docs/core_catalog/bindings/archive.lm2#L19113)
- [`archive\LZ4F_getMaxNbWorkers`](../../docs/core_catalog/bindings/archive.lm2#L19124)
- [`archive\LZ4F_getVersion`](../../docs/core_catalog/bindings/archive.lm2#L19125)
- [`archive\CCtxParams_getParameter`](../../docs/core_catalog/bindings/archive.lm2#L19003)
- [`archive\CCtxParams_init`](../../docs/core_catalog/bindings/archive.lm2#L19004) — Инициализировать параметры `cctxParams` по уровню сжатия.
- [`archive\CCtxParams_init_advanced`](../../docs/core_catalog/bindings/archive.lm2#L19005) — Инициализировать параметры сжатия и кадра `cctxParams` из `params`.
- [`archive\CCtxParams_reset`](../../docs/core_catalog/bindings/archive.lm2#L19007) — Сбросить параметры к значениям по умолчанию.
- [`archive\CCtxParams_setParameter`](../../docs/core_catalog/bindings/archive.lm2#L19008)
- [`archive\CCtx_getParameter`](../../docs/core_catalog/bindings/archive.lm2#L19009) — Получить параметр сжатия, выбранный через `ZSTD_cParameter`, в `value`.
- [`archive\CCtx_refPrefix`](../../docs/core_catalog/bindings/archive.lm2#L19014)
- [`archive\CCtx_refPrefix_advanced`](../../docs/core_catalog/bindings/archive.lm2#L19015) — Задать префикс с явным выбором интерпретации: автоматической, сырой или полной.
- [`archive\CCtx_setCParams`](../../docs/core_catalog/bindings/archive.lm2#L19018) — Применить все параметры `cparams` к рабочему контексту `cctx`.
- [`archive\CCtx_setFParams`](../../docs/core_catalog/bindings/archive.lm2#L19019) — Применить все параметры `fparams` к рабочему контексту `cctx`.
- [`archive\CCtx_setParameter`](../../docs/core_catalog/bindings/archive.lm2#L19020) — Задать параметр сжатия, выбранный через `ZSTD_cParameter`.
- [`archive\CCtx_setParametersUsingCCtxParams`](../../docs/core_catalog/bindings/archive.lm2#L19021) — Применить набор `ZSTD_CCtx_params` к контексту сжатия.
- [`archive\CCtx_setParams`](../../docs/core_catalog/bindings/archive.lm2#L19022) — Применить все параметры `params` к рабочему контексту `cctx`.
- [`archive\DCtx_getParameter`](../../docs/core_catalog/bindings/archive.lm2#L19053) — Получить параметр распаковки, выбранный через `ZSTD_dParameter`, в `value`.
- [`archive\DCtx_refPrefix`](../../docs/core_catalog/bindings/archive.lm2#L19058)
- [`archive\DCtx_refPrefix_advanced`](../../docs/core_catalog/bindings/archive.lm2#L19059) — Задать префикс распаковки с явным выбором интерпретации: автоматической, сырой или полной.
- [`archive\DCtx_setFormat`](../../docs/core_catalog/bindings/archive.lm2#L19061)
- [`archive\DCtx_setMaxWindowSize`](../../docs/core_catalog/bindings/archive.lm2#L19062) — Ограничить размер окна распаковки, запретив внутренние буферы для кадров с большим окном.
- [`archive\DCtx_setParameter`](../../docs/core_catalog/bindings/archive.lm2#L19063) — Задать параметр распаковки, выбранный через `ZSTD_dParameter`.
- [`archive\adjustCParams`](../../docs/core_catalog/bindings/archive.lm2#L19367) — Подобрать параметры для `srcSize` и `dictSize`, ограничив их допустимыми диапазонами; неизвестный размер — `ZSTD_CONTENTSIZE_UNKNOWN`, отсутствие словаря — `dictSize = 0`.
- [`archive\cParam_getBounds`](../../docs/core_catalog/bindings/archive.lm2#L19374) — Получить нижнюю и верхнюю границы параметра; выход за них вызывает ошибку или автоматическое ограничение значения.
- [`archive\checkCParams`](../../docs/core_catalog/bindings/archive.lm2#L19378) — Проверить допустимость значений параметров сжатия.
- [`archive\createCCtxParams`](../../docs/core_catalog/bindings/archive.lm2#L19424)
- [`archive\dParam_getBounds`](../../docs/core_catalog/bindings/archive.lm2#L19443) — Получить нижнюю и верхнюю границы параметра; выход за них вызывает ошибку или автоматическое ограничение значения.
- [`archive\estimateCCtxSize_usingCCtxParams`](../../docs/core_catalog/bindings/archive.lm2#L19489)
- [`archive\estimateCCtxSize_usingCParams`](../../docs/core_catalog/bindings/archive.lm2#L19490)
- [`archive\estimateCStreamSize_usingCCtxParams`](../../docs/core_catalog/bindings/archive.lm2#L19494)
- [`archive\estimateCStreamSize_usingCParams`](../../docs/core_catalog/bindings/archive.lm2#L19495)
- [`archive\freeCCtxParams`](../../docs/core_catalog/bindings/archive.lm2#L19509)
- [`archive\getCParams`](../../docs/core_catalog/bindings/archive.lm2#L19521)
- [`archive\getParams`](../../docs/core_catalog/bindings/archive.lm2#L19534) — Получить полный `ZSTD_parameters` вместо отдельного `ZSTD_compressionParameters`.
- [`archive\gzsetparams`](../../docs/core_catalog/bindings/archive.lm2#L19563) — Изменить уровень и стратегию сжатия файла во время работы.

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)
