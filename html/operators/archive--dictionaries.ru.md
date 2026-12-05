# Словари и параметры потока

Словари и параметры потока — библиотеки LZ4, LZMA SDK, zlib и Zstandard.

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `archive`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LZMA SDK | [Справка](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L3111) | Кодирование LZMA/LZMA2, архивные операции и контрольные суммы. |
| Zstandard | [Справка](../../docs/core_catalog/bindings/archives_zstd.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L13821) | Быстрое сжатие без потерь с однократными и потоковыми операциями. |
| zlib | [Справка](../../docs/core_catalog/bindings/base_zlib.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L12116) | Сжатие DEFLATE/zlib, контрольные суммы и потоковое состояние. |
| LZ4 | [Справка](../../docs/core_catalog/bindings/systems_lz4.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L1010) | Быстрое сжатие блоков без потерь. |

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

- [`archive\ZDICT_addEntropyTablesFromBuffer`](../../docs/core_catalog/bindings/archive.lm2#L14998)
- [`archive\ZDICT_finalizeDictionary`](../../docs/core_catalog/bindings/archive.lm2#L14905) — Завершить словарь zstd из заданной основы и образцов, добавив заголовки и статистику.
- [`archive\ZDICT_getDictHeaderSize`](../../docs/core_catalog/bindings/archive.lm2#L14631)
- [`archive\ZDICT_getDictID`](../../docs/core_catalog/bindings/archive.lm2#L14636)
- [`archive\ZDICT_getErrorName`](../../docs/core_catalog/bindings/archive.lm2#L15470)
- [`archive\ZDICT_isError`](../../docs/core_catalog/bindings/archive.lm2#L16749)
- [`archive\ZDICT_optimizeTrainFromBuffer_cover`](../../docs/core_catalog/bindings/archive.lm2#L14841)
- [`archive\ZDICT_optimizeTrainFromBuffer_fastCover`](../../docs/core_catalog/bindings/archive.lm2#L14846)
- [`archive\ZDICT_trainFromBuffer`](../../docs/core_catalog/bindings/archive.lm2#L14861) — Обучить словарь на массиве образцов.
- [`archive\ZDICT_trainFromBuffer_cover`](../../docs/core_catalog/bindings/archive.lm2#L14877) — Обучить словарь на массиве образцов алгоритмом COVER.
- [`archive\ZDICT_trainFromBuffer_fastCover`](../../docs/core_catalog/bindings/archive.lm2#L14882) — Обучить словарь на массиве образцов модифицированным алгоритмом COVER.
- [`archive\ZDICT_trainFromBuffer_legacy`](../../docs/core_catalog/bindings/archive.lm2#L14887) — Обучить словарь на массиве образцов.
- [`archive\getDictID_fromCDict`](../../docs/core_catalog/bindings/archive.lm2#L15251)
- [`archive\getDictID_fromDDict`](../../docs/core_catalog/bindings/archive.lm2#L15317)
- [`archive\getDictID_fromDict`](../../docs/core_catalog/bindings/archive.lm2#L14657)
- [`archive\getDictID_fromFrame`](../../docs/core_catalog/bindings/archive.lm2#L14714)

### Подготовка и подключение словаря

| Аргументы | Назначение и использование |
| --- | --- |
| `cctx`, `dctx`, `cdict`, `ddict`, `streamPtr`, `zcs`, `streamHCPtr`, `zds` | Контекст кодера, декодера или подготовленный словарь выбранного семейства. Потоковые вызовы продолжают состояние этого объекта. |
| `dictSize`, `dict`, `dictBuffer`, `dictionary` | Содержимое словаря или префикса и его длина в байтах. В вариантах byReference исходные байты сохраняют до завершения использования контекстом. |
| `customMem` | Аллокаторы, обработчик прогресса или callback передачи данных. Пользовательское состояние callback передают вместе с обработчиком. |
| `dictLoadMethod`, `dictContentType`, `workspace`, `workspaceSize`, `safeBuffer`, `maxDictSize` | Режим загрузки различает копирование и ссылку; тип содержимого — готовый словарь и сырые байты. workspace и safeBuffer предоставляют память с явно заданной ёмкостью. |

- [`archive\LZ4F_createCDict`](../../docs/core_catalog/bindings/archive.lm2#L1676)
- [`archive\LZ4F_createCDict_advanced`](../../docs/core_catalog/bindings/archive.lm2#L1018)
- [`archive\LZ4F_freeCDict`](../../docs/core_catalog/bindings/archive.lm2#L1887)
- [`archive\attach_HC_dictionary`](../../docs/core_catalog/bindings/archive.lm2#L2116)
- [`archive\attach_dictionary`](../../docs/core_catalog/bindings/archive.lm2#L2105)
- [`archive\loadDict`](../../docs/core_catalog/bindings/archive.lm2#L1148) — Связать `LZ4_stream_t` со статическим словарём.
- [`archive\loadDictHC`](../../docs/core_catalog/bindings/archive.lm2#L1124)
- [`archive\loadDictSlow`](../../docs/core_catalog/bindings/archive.lm2#L1153) — Загрузить словарь с более тщательной подготовкой ссылок за счёт дополнительных вычислений.
- [`archive\saveDict`](../../docs/core_catalog/bindings/archive.lm2#L1165) — Сохранить последние 64 КБ данных в `safeBuffer`, если их прежнее размещение больше не гарантировано.
- [`archive\saveDictHC`](../../docs/core_catalog/bindings/archive.lm2#L1136) — Сохранить до 64 КБ истории в предоставленный `safeBuffer`.
- [`archive\CCtx_loadDictionary`](../../docs/core_catalog/bindings/archive.lm2#L14125)
- [`archive\CCtx_loadDictionary_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14287)
- [`archive\CCtx_refCDict`](../../docs/core_catalog/bindings/archive.lm2#L15214)
- [`archive\DCtx_loadDictionary`](../../docs/core_catalog/bindings/archive.lm2#L14166)
- [`archive\DCtx_loadDictionary_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14301)
- [`archive\DCtx_refDDict`](../../docs/core_catalog/bindings/archive.lm2#L15297)
- [`archive\createCDict`](../../docs/core_catalog/bindings/archive.lm2#L14758) — Подготовить словарь для повторного использования при сжатии нескольких сообщений или блоков.
- [`archive\createCDict_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14810)
- [`archive\createCDict_advanced2`](../../docs/core_catalog/bindings/archive.lm2#L14794)
- [`archive\createDDict`](../../docs/core_catalog/bindings/archive.lm2#L14641) — Создать подготовленный словарь распаковки; его данные копируются, поэтому исходный буфер можно освободить.
- [`archive\createDDict_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14778)
- [`archive\estimateCDictSize`](../../docs/core_catalog/bindings/archive.lm2#L15532) — Оценить размер подготовленного словаря сжатия, предполагая небольшой исходный размер и копирование содержимого.
- [`archive\estimateCDictSize_advanced`](../../docs/core_catalog/bindings/archive.lm2#L15046)
- [`archive\estimateDDictSize`](../../docs/core_catalog/bindings/archive.lm2#L15033)
- [`archive\freeCDict`](../../docs/core_catalog/bindings/archive.lm2#L15173) — Освободить память, выделенную `ZSTD_createCDict()`.
- [`archive\freeDDict`](../../docs/core_catalog/bindings/archive.lm2#L15312) — Освободить память словаря `ZSTD_createDDict()`; при `NULL` ничего не делать.
- [`archive\initCStream_usingCDict`](../../docs/core_catalog/bindings/archive.lm2#L15383)
- [`archive\initCStream_usingCDict_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14112)
- [`archive\initCStream_usingDict`](../../docs/core_catalog/bindings/archive.lm2#L14239)
- [`archive\initDStream_usingDDict`](../../docs/core_catalog/bindings/archive.lm2#L15447)
- [`archive\initDStream_usingDict`](../../docs/core_catalog/bindings/archive.lm2#L14200)
- [`archive\initStaticCDict`](../../docs/core_catalog/bindings/archive.lm2#L14938)
- [`archive\initStaticDDict`](../../docs/core_catalog/bindings/archive.lm2#L14921)
- [`archive\sizeof_CDict`](../../docs/core_catalog/bindings/archive.lm2#L15256)
- [`archive\sizeof_DDict`](../../docs/core_catalog/bindings/archive.lm2#L15322)
- [`archive\CCtx_loadDictionary_byReference`](../../docs/core_catalog/bindings/archive.lm2#L14130) — Загрузить словарь в `CCtx` по ссылке вместо копирования.
- [`archive\DCtx_loadDictionary_byReference`](../../docs/core_catalog/bindings/archive.lm2#L14171) — Загрузить словарь в `dctx` по ссылке вместо копирования.
- [`archive\createCDict_byReference`](../../docs/core_catalog/bindings/archive.lm2#L14763) — Создать подготовленный словарь сжатия, ссылающийся на исходные данные без их копирования.
- [`archive\createDDict_byReference`](../../docs/core_catalog/bindings/archive.lm2#L14646)

### Описание кадра и блоков

| Аргументы | Назначение и использование |
| --- | --- |
| `src`, `srcSize`, `srcBuffer`, `inStream` | Исходные байты и их доступная длина либо входной поток. В потоковых API состояние input также хранит текущую позицию чтения. |
| `dstCapacity`, `dst`, `dstBuffer` | Назначение и доступная ёмкость в байтах. Фактический объём результата получают отдельно: из результата вызова или счётчика, указанного в контракте метода. |
| `p`, `cctx`, `dctx` | Контекст кодера, декодера или подготовленный словарь выбранного семейства. Потоковые вызовы продолжают состояние этого объекта. |
| `dict`, `dictSize` | Содержимое словаря или префикса и его длина в байтах. В вариантах byReference исходные байты сохраняют до завершения использования контекстом. |
| `zfhPtr`, `magicVariant`, `frameInfoPtr`, `frameInfo`, `header`, `headerSizeRes`, `blockSizeID`, `format` | Описание кадра или заголовка, в которое читатель помещает параметры формата; идентификатор размера блока и вариант заголовка выбирают нужный режим. |

- [`archive\LZ4F_flush`](../../docs/core_catalog/bindings/archive.lm2#L1589) — Немедленно выдать накопленные данные, не дожидаясь заполнения блока.
- [`archive\LZ4F_getBlockSize`](../../docs/core_catalog/bindings/archive.lm2#L1876)
- [`archive\LZ4F_getFrameInfo`](../../docs/core_catalog/bindings/archive.lm2#L1960) — Извлечь параметры кадра, включая максимальный размер блока и `dictID`.
- [`archive\LZ4F_headerSize`](../../docs/core_catalog/bindings/archive.lm2#L1687) — Получить размер заголовка кадра по `src`; требуется не менее `LZ4F_MIN_SIZE_TO_KNOW_HEADER_LENGTH` байтов.
- [`archive\LZ4F_resumeFrame`](../../docs/core_catalog/bindings/archive.lm2#L1653)
- [`archive\MatchFinder_MoveBlock`](../../docs/core_catalog/bindings/archive.lm2#L5074)
- [`archive\XzBlock_Parse`](../../docs/core_catalog/bindings/archive.lm2#L5412)
- [`archive\XzBlock_ReadHeader`](../../docs/core_catalog/bindings/archive.lm2#L3666)
- [`archive\Xzs_GetNumBlocks`](../../docs/core_catalog/bindings/archive.lm2#L5319)
- [`archive\estimateDStreamSize_fromFrame`](../../docs/core_catalog/bindings/archive.lm2#L14689)
- [`archive\frameHeaderSize`](../../docs/core_catalog/bindings/archive.lm2#L14704) — Получить размер заголовка кадра; `srcSize` должен быть не меньше `ZSTD_FRAMEHEADERSIZE_PREFIX`.
- [`archive\getBlockSize`](../../docs/core_catalog/bindings/archive.lm2#L15188)
- [`archive\getFrameContentSize`](../../docs/core_catalog/bindings/archive.lm2#L14719)
- [`archive\getFrameHeader`](../../docs/core_catalog/bindings/archive.lm2#L14212)
- [`archive\getFrameHeader_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14413) — Прочитать заголовок кадра с явным выбором формата, например `ZSTD_f_zstd1_magicless`.
- [`archive\getFrameProgression`](../../docs/core_catalog/bindings/archive.lm2#L15193) — Получить объёмы прочитанных, фактически сжатых и выданных данных текущего кадра.
- [`archive\insertBlock`](../../docs/core_catalog/bindings/archive.lm2#L14154)
- [`archive\isFrame`](../../docs/core_catalog/bindings/archive.lm2#L14604) — Проверить, начинается ли `buffer` с допустимого идентификатора кадра.
- [`archive\isSkippableFrame`](../../docs/core_catalog/bindings/archive.lm2#L14609) — Проверить, начинается ли `buffer` с допустимого идентификатора пропускаемого кадра.
- [`archive\mergeBlockDelimiters`](../../docs/core_catalog/bindings/archive.lm2#L14668) — Удалить разделители блоков и завершающие литералы из массива `ZSTD_Sequence`, присоединив их к литералам следующей последовательности.
- [`archive\readSkippableFrame`](../../docs/core_catalog/bindings/archive.lm2#L14825) — Извлечь содержимое пропускаемого кадра zstd из `src` в `dst`.
- [`archive\writeSkippableFrame`](../../docs/core_catalog/bindings/archive.lm2#L14982) — Записать данные `src` в `dst` как пропускаемый кадр zstd.

### Коды и сообщения ошибок

| Аргументы | Назначение и использование |
| --- | --- |
| `code`, `functionResult` | Результат операции или выделенный код ошибки. Его проверяют либо преобразуют в имя ошибки тем же семейством LZ4/Zstandard. |

- [`archive\LZ4F_getErrorCode`](../../docs/core_catalog/bindings/archive.lm2#L2142)
- [`archive\LZ4F_getErrorName`](../../docs/core_catalog/bindings/archive.lm2#L2127)
- [`archive\LZ4F_isError`](../../docs/core_catalog/bindings/archive.lm2#L2132)

### Параметры, память и версии

| Аргументы | Назначение и использование |
| --- | --- |
| `srcSize` | Исходные байты и их доступная длина либо входной поток. В потоковых API состояние input также хранит текущую позицию чтения. |
| `cctx`, `dctx` | Контекст кодера, декодера или подготовленный словарь выбранного семейства. Потоковые вызовы продолжают состояние этого объекта. |
| `prefix`, `prefixSize`, `dictSize` | Содержимое словаря или префикса и его длина в байтах. В вариантах byReference исходные байты сохраняют до завершения использования контекстом. |
| `params`, `param`, `value`, `compressionLevel`, `cctxParams`, `cParams`, `cparams`, `fparams` | Набор параметров, идентификатор изменяемого параметра и его значение. Параметры сжатия, кадра и декодирования имеют разные типы. |

- [`archive\LZ4F_cctx_size`](../../docs/core_catalog/bindings/archive.lm2#L1907) — Получить полный объём памяти, занимаемый контекстом.
- [`archive\LZ4F_dctx_size`](../../docs/core_catalog/bindings/archive.lm2#L1922)
- [`archive\LZ4F_getMaxNbWorkers`](../../docs/core_catalog/bindings/archive.lm2#L2175)
- [`archive\LZ4F_getVersion`](../../docs/core_catalog/bindings/archive.lm2#L2177)
- [`archive\CCtxParams_getParameter`](../../docs/core_catalog/bindings/archive.lm2#L14046)
- [`archive\CCtxParams_init`](../../docs/core_catalog/bindings/archive.lm2#L13859) — Инициализировать параметры `cctxParams` по уровню сжатия.
- [`archive\CCtxParams_init_advanced`](../../docs/core_catalog/bindings/archive.lm2#L13906) — Инициализировать параметры сжатия и кадра `cctxParams` из `params`.
- [`archive\CCtxParams_reset`](../../docs/core_catalog/bindings/archive.lm2#L15332) — Сбросить параметры к значениям по умолчанию.
- [`archive\CCtxParams_setParameter`](../../docs/core_catalog/bindings/archive.lm2#L14009)
- [`archive\CCtx_getParameter`](../../docs/core_catalog/bindings/archive.lm2#L14022) — Получить параметр сжатия, выбранный через `ZSTD_cParameter`, в `value`.
- [`archive\CCtx_refPrefix`](../../docs/core_catalog/bindings/archive.lm2#L14142)
- [`archive\CCtx_refPrefix_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14387) — Задать префикс с явным выбором интерпретации: автоматической, сырой или полной.
- [`archive\CCtx_setCParams`](../../docs/core_catalog/bindings/archive.lm2#L13917) — Применить все параметры `cparams` к рабочему контексту `cctx`.
- [`archive\CCtx_setFParams`](../../docs/core_catalog/bindings/archive.lm2#L13928) — Применить все параметры `fparams` к рабочему контексту `cctx`.
- [`archive\CCtx_setParameter`](../../docs/core_catalog/bindings/archive.lm2#L13985) — Задать параметр сжатия, выбранный через `ZSTD_cParameter`.
- [`archive\CCtx_setParametersUsingCCtxParams`](../../docs/core_catalog/bindings/archive.lm2#L15230) — Применить набор `ZSTD_CCtx_params` к контексту сжатия.
- [`archive\CCtx_setParams`](../../docs/core_catalog/bindings/archive.lm2#L13939) — Применить все параметры `params` к рабочему контексту `cctx`.
- [`archive\DCtx_getParameter`](../../docs/core_catalog/bindings/archive.lm2#L14034) — Получить параметр распаковки, выбранный через `ZSTD_dParameter`, в `value`.
- [`archive\DCtx_refPrefix`](../../docs/core_catalog/bindings/archive.lm2#L14188)
- [`archive\DCtx_refPrefix_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14400) — Задать префикс распаковки с явным выбором интерпретации: автоматической, сырой или полной.
- [`archive\DCtx_setFormat`](../../docs/core_catalog/bindings/archive.lm2#L13961)
- [`archive\DCtx_setMaxWindowSize`](../../docs/core_catalog/bindings/archive.lm2#L14620) — Ограничить размер окна распаковки, запретив внутренние буферы для кадров с большим окном.
- [`archive\DCtx_setParameter`](../../docs/core_catalog/bindings/archive.lm2#L13997) — Задать параметр распаковки, выбранный через `ZSTD_dParameter`.
- [`archive\adjustCParams`](../../docs/core_catalog/bindings/archive.lm2#L13847) — Подобрать параметры для `srcSize` и `dictSize`, ограничив их допустимыми диапазонами; неизвестный размер — `ZSTD_CONTENTSIZE_UNKNOWN`, отсутствие словаря — `dictSize = 0`.
- [`archive\cParam_getBounds`](../../docs/core_catalog/bindings/archive.lm2#L15092) — Получить нижнюю и верхнюю границы параметра; выход за них вызывает ошибку или автоматическое ограничение значения.
- [`archive\checkCParams`](../../docs/core_catalog/bindings/archive.lm2#L15162) — Проверить допустимость значений параметров сжатия.
- [`archive\createCCtxParams`](../../docs/core_catalog/bindings/archive.lm2#L15061)
- [`archive\dParam_getBounds`](../../docs/core_catalog/bindings/archive.lm2#L15152) — Получить нижнюю и верхнюю границы параметра; выход за них вызывает ошибку или автоматическое ограничение значения.
- [`archive\estimateCCtxSize_usingCCtxParams`](../../docs/core_catalog/bindings/archive.lm2#L15337)
- [`archive\estimateCCtxSize_usingCParams`](../../docs/core_catalog/bindings/archive.lm2#L15102)
- [`archive\estimateCStreamSize_usingCCtxParams`](../../docs/core_catalog/bindings/archive.lm2#L15342)
- [`archive\estimateCStreamSize_usingCParams`](../../docs/core_catalog/bindings/archive.lm2#L15107)
- [`archive\freeCCtxParams`](../../docs/core_catalog/bindings/archive.lm2#L15347)
- [`archive\getCParams`](../../docs/core_catalog/bindings/archive.lm2#L13829)
- [`archive\getParams`](../../docs/core_catalog/bindings/archive.lm2#L13834) — Получить полный `ZSTD_parameters` вместо отдельного `ZSTD_compressionParameters`.
- [`archive\gzsetparams`](../../docs/core_catalog/bindings/archive.lm2#L12225) — Изменить уровень и стратегию сжатия файла во время работы.

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)
