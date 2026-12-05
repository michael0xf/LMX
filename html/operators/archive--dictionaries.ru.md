# Словари и параметры потока

Словари и параметры потока — библиотеки LZ4, LZMA SDK, zlib и Zstandard.

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)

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

- `archive\ZDICT_addEntropyTablesFromBuffer`
- `archive\ZDICT_finalizeDictionary` — Завершить словарь zstd из заданной основы и образцов, добавив заголовки и статистику.
- `archive\ZDICT_getDictHeaderSize`
- `archive\ZDICT_getDictID`
- `archive\ZDICT_getErrorName`
- `archive\ZDICT_isError`
- `archive\ZDICT_optimizeTrainFromBuffer_cover`
- `archive\ZDICT_optimizeTrainFromBuffer_fastCover`
- `archive\ZDICT_trainFromBuffer` — Обучить словарь на массиве образцов.
- `archive\ZDICT_trainFromBuffer_cover` — Обучить словарь на массиве образцов алгоритмом COVER.
- `archive\ZDICT_trainFromBuffer_fastCover` — Обучить словарь на массиве образцов модифицированным алгоритмом COVER.
- `archive\ZDICT_trainFromBuffer_legacy` — Обучить словарь на массиве образцов.
- `archive\ZSTD_getDictID_fromCDict`
- `archive\ZSTD_getDictID_fromDDict`
- `archive\ZSTD_getDictID_fromDict`
- `archive\ZSTD_getDictID_fromFrame`

### Подготовка и подключение словаря

- `archive\LZ4F_createCDict`
- `archive\LZ4F_createCDict_advanced`
- `archive\LZ4F_freeCDict`
- `archive\LZ4_attach_HC_dictionary`
- `archive\LZ4_attach_dictionary`
- `archive\LZ4_loadDict` — Связать `LZ4_stream_t` со статическим словарём.
- `archive\LZ4_loadDictHC`
- `archive\LZ4_loadDictSlow` — Загрузить словарь с более тщательной подготовкой ссылок за счёт дополнительных вычислений.
- `archive\LZ4_saveDict` — Сохранить последние 64 КБ данных в `safeBuffer`, если их прежнее размещение больше не гарантировано.
- `archive\LZ4_saveDictHC` — Сохранить до 64 КБ истории в предоставленный `safeBuffer`.
- `archive\ZSTD_CCtx_loadDictionary`
- `archive\ZSTD_CCtx_loadDictionary_advanced`
- `archive\ZSTD_CCtx_refCDict`
- `archive\ZSTD_DCtx_loadDictionary`
- `archive\ZSTD_DCtx_loadDictionary_advanced`
- `archive\ZSTD_DCtx_refDDict`
- `archive\ZSTD_createCDict` — Подготовить словарь для повторного использования при сжатии нескольких сообщений или блоков.
- `archive\ZSTD_createCDict_advanced`
- `archive\ZSTD_createCDict_advanced2`
- `archive\ZSTD_createDDict` — Создать подготовленный словарь распаковки; его данные копируются, поэтому исходный буфер можно освободить.
- `archive\ZSTD_createDDict_advanced`
- `archive\ZSTD_estimateCDictSize` — Оценить размер подготовленного словаря сжатия, предполагая небольшой исходный размер и копирование содержимого.
- `archive\ZSTD_estimateCDictSize_advanced`
- `archive\ZSTD_estimateDDictSize`
- `archive\ZSTD_freeCDict` — Освободить память, выделенную `ZSTD_createCDict()`.
- `archive\ZSTD_freeDDict` — Освободить память словаря `ZSTD_createDDict()`; при `NULL` ничего не делать.
- `archive\ZSTD_initCStream_usingCDict`
- `archive\ZSTD_initCStream_usingCDict_advanced`
- `archive\ZSTD_initCStream_usingDict`
- `archive\ZSTD_initDStream_usingDDict`
- `archive\ZSTD_initDStream_usingDict`
- `archive\ZSTD_initStaticCDict`
- `archive\ZSTD_initStaticDDict`
- `archive\ZSTD_sizeof_CDict`
- `archive\ZSTD_sizeof_DDict`
- `archive\ZSTD_CCtx_loadDictionary_byReference` — Загрузить словарь в `CCtx` по ссылке вместо копирования.
- `archive\ZSTD_DCtx_loadDictionary_byReference` — Загрузить словарь в `dctx` по ссылке вместо копирования.
- `archive\ZSTD_createCDict_byReference` — Создать подготовленный словарь сжатия, ссылающийся на исходные данные без их копирования.
- `archive\ZSTD_createDDict_byReference`

### Описание кадра и блоков

- `archive\LZ4F_flush` — Немедленно выдать накопленные данные, не дожидаясь заполнения блока.
- `archive\LZ4F_getBlockSize`
- `archive\LZ4F_getFrameInfo` — Извлечь параметры кадра, включая максимальный размер блока и `dictID`.
- `archive\LZ4F_headerSize` — Получить размер заголовка кадра по `src`; требуется не менее `LZ4F_MIN_SIZE_TO_KNOW_HEADER_LENGTH` байтов.
- `archive\LZ4F_resumeFrame`
- `archive\MatchFinder_MoveBlock`
- `archive\XzBlock_Parse`
- `archive\XzBlock_ReadHeader`
- `archive\Xzs_GetNumBlocks`
- `archive\ZSTD_estimateDStreamSize_fromFrame`
- `archive\ZSTD_frameHeaderSize` — Получить размер заголовка кадра; `srcSize` должен быть не меньше `ZSTD_FRAMEHEADERSIZE_PREFIX`.
- `archive\ZSTD_getBlockSize`
- `archive\ZSTD_getFrameContentSize`
- `archive\ZSTD_getFrameHeader`
- `archive\ZSTD_getFrameHeader_advanced` — Прочитать заголовок кадра с явным выбором формата, например `ZSTD_f_zstd1_magicless`.
- `archive\ZSTD_getFrameProgression` — Получить объёмы прочитанных, фактически сжатых и выданных данных текущего кадра.
- `archive\ZSTD_insertBlock`
- `archive\ZSTD_isFrame` — Проверить, начинается ли `buffer` с допустимого идентификатора кадра.
- `archive\ZSTD_isSkippableFrame` — Проверить, начинается ли `buffer` с допустимого идентификатора пропускаемого кадра.
- `archive\ZSTD_mergeBlockDelimiters` — Удалить разделители блоков и завершающие литералы из массива `ZSTD_Sequence`, присоединив их к литералам следующей последовательности.
- `archive\ZSTD_readSkippableFrame` — Извлечь содержимое пропускаемого кадра zstd из `src` в `dst`.
- `archive\ZSTD_writeSkippableFrame` — Записать данные `src` в `dst` как пропускаемый кадр zstd.

### Коды и сообщения ошибок

- `archive\LZ4F_getErrorCode`
- `archive\LZ4F_getErrorName`
- `archive\LZ4F_isError`

### Параметры, память и версии

- `archive\LZ4F_cctx_size` — Получить полный объём памяти, занимаемый контекстом.
- `archive\LZ4F_dctx_size`
- `archive\LZ4F_getMaxNbWorkers`
- `archive\LZ4F_getVersion`
- `archive\ZSTD_CCtxParams_getParameter`
- `archive\ZSTD_CCtxParams_init` — Инициализировать параметры `cctxParams` по уровню сжатия.
- `archive\ZSTD_CCtxParams_init_advanced` — Инициализировать параметры сжатия и кадра `cctxParams` из `params`.
- `archive\ZSTD_CCtxParams_reset` — Сбросить параметры к значениям по умолчанию.
- `archive\ZSTD_CCtxParams_setParameter`
- `archive\ZSTD_CCtx_getParameter` — Получить параметр сжатия, выбранный через `ZSTD_cParameter`, в `value`.
- `archive\ZSTD_CCtx_refPrefix`
- `archive\ZSTD_CCtx_refPrefix_advanced` — Задать префикс с явным выбором интерпретации: автоматической, сырой или полной.
- `archive\ZSTD_CCtx_setCParams` — Применить все параметры `cparams` к рабочему контексту `cctx`.
- `archive\ZSTD_CCtx_setFParams` — Применить все параметры `fparams` к рабочему контексту `cctx`.
- `archive\ZSTD_CCtx_setParameter` — Задать параметр сжатия, выбранный через `ZSTD_cParameter`.
- `archive\ZSTD_CCtx_setParametersUsingCCtxParams` — Применить набор `ZSTD_CCtx_params` к контексту сжатия.
- `archive\ZSTD_CCtx_setParams` — Применить все параметры `params` к рабочему контексту `cctx`.
- `archive\ZSTD_DCtx_getParameter` — Получить параметр распаковки, выбранный через `ZSTD_dParameter`, в `value`.
- `archive\ZSTD_DCtx_refPrefix`
- `archive\ZSTD_DCtx_refPrefix_advanced` — Задать префикс распаковки с явным выбором интерпретации: автоматической, сырой или полной.
- `archive\ZSTD_DCtx_setFormat`
- `archive\ZSTD_DCtx_setMaxWindowSize` — Ограничить размер окна распаковки, запретив внутренние буферы для кадров с большим окном.
- `archive\ZSTD_DCtx_setParameter` — Задать параметр распаковки, выбранный через `ZSTD_dParameter`.
- `archive\ZSTD_adjustCParams` — Подобрать параметры для `srcSize` и `dictSize`, ограничив их допустимыми диапазонами; неизвестный размер — `ZSTD_CONTENTSIZE_UNKNOWN`, отсутствие словаря — `dictSize = 0`.
- `archive\ZSTD_cParam_getBounds` — Получить нижнюю и верхнюю границы параметра; выход за них вызывает ошибку или автоматическое ограничение значения.
- `archive\ZSTD_checkCParams` — Проверить допустимость значений параметров сжатия.
- `archive\ZSTD_createCCtxParams`
- `archive\ZSTD_dParam_getBounds` — Получить нижнюю и верхнюю границы параметра; выход за них вызывает ошибку или автоматическое ограничение значения.
- `archive\ZSTD_estimateCCtxSize_usingCCtxParams`
- `archive\ZSTD_estimateCCtxSize_usingCParams`
- `archive\ZSTD_estimateCStreamSize_usingCCtxParams`
- `archive\ZSTD_estimateCStreamSize_usingCParams`
- `archive\ZSTD_freeCCtxParams`
- `archive\ZSTD_getCParams`
- `archive\ZSTD_getParams` — Получить полный `ZSTD_parameters` вместо отдельного `ZSTD_compressionParameters`.
- `archive\gzsetparams` — Изменить уровень и стратегию сжатия файла во время работы.

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)
