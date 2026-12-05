# Словари и параметры потока

Словари и параметры потока — библиотеки LZ4, LZMA SDK, zlib и Zstandard.

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)

Группа: `archive`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| LZMA SDK | [Справка](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3) | [Каталог](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx) |
| Zstandard | [Справка](../../docs/core_catalog/bindings/archives_zstd.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archives_zstd.lm3) | [Каталог](../../docs/core_catalog/catalog/archives_zstd.lmx) |
| zlib | [Справка](../../docs/core_catalog/bindings/base_zlib.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_zlib.lm3) | [Каталог](../../docs/core_catalog/catalog/base_zlib.lmx) |
| LZ4 | [Справка](../../docs/core_catalog/bindings/systems_lz4.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/systems_lz4.lm3) | [Каталог](../../docs/core_catalog/catalog/systems_lz4.lmx) |

<a id="purpose-dictionaries"></a>
## Словари и параметры потока

- [`archive\LZ4F_cctx_size`](../../docs/core_catalog/catalog/systems_lz4.lmx#L65) — Получить полный объём памяти, занимаемый контекстом.
- [`archive\LZ4F_createCDict`](../../docs/core_catalog/catalog/systems_lz4.lmx#L76)
- [`archive\LZ4F_createCDict_advanced`](../../docs/core_catalog/catalog/systems_lz4.lmx#L77)
- [`archive\LZ4F_dctx_size`](../../docs/core_catalog/catalog/systems_lz4.lmx#L82)
- [`archive\LZ4F_flush`](../../docs/core_catalog/catalog/systems_lz4.lmx#L85) — Немедленно выдать накопленные данные, не дожидаясь заполнения блока.
- [`archive\LZ4F_freeCDict`](../../docs/core_catalog/catalog/systems_lz4.lmx#L86)
- [`archive\LZ4F_getBlockSize`](../../docs/core_catalog/catalog/systems_lz4.lmx#L89)
- [`archive\LZ4F_getErrorCode`](../../docs/core_catalog/catalog/systems_lz4.lmx#L90)
- [`archive\LZ4F_getErrorName`](../../docs/core_catalog/catalog/systems_lz4.lmx#L91)
- [`archive\LZ4F_getFrameInfo`](../../docs/core_catalog/catalog/systems_lz4.lmx#L92) — Извлечь параметры кадра, включая максимальный размер блока и `dictID`.
- [`archive\LZ4F_getMaxNbWorkers`](../../docs/core_catalog/catalog/systems_lz4.lmx#L93)
- [`archive\LZ4F_getVersion`](../../docs/core_catalog/catalog/systems_lz4.lmx#L94)
- [`archive\LZ4F_headerSize`](../../docs/core_catalog/catalog/systems_lz4.lmx#L95) — Получить размер заголовка кадра по `src`; требуется не менее `LZ4F_MIN_SIZE_TO_KNOW_HEADER_LENGTH` байтов.
- [`archive\LZ4F_isError`](../../docs/core_catalog/catalog/systems_lz4.lmx#L96)
- [`archive\LZ4F_resumeFrame`](../../docs/core_catalog/catalog/systems_lz4.lmx#L102)
- [`archive\LZ4_attach_HC_dictionary`](../../docs/core_catalog/catalog/systems_lz4.lmx#L118)
- [`archive\LZ4_attach_dictionary`](../../docs/core_catalog/catalog/systems_lz4.lmx#L119)
- [`archive\LZ4_loadDict`](../../docs/core_catalog/catalog/systems_lz4.lmx#L152) — Связать `LZ4_stream_t` со статическим словарём.
- [`archive\LZ4_loadDictHC`](../../docs/core_catalog/catalog/systems_lz4.lmx#L153)
- [`archive\LZ4_loadDictSlow`](../../docs/core_catalog/catalog/systems_lz4.lmx#L154) — Загрузить словарь с более тщательной подготовкой ссылок за счёт дополнительных вычислений.
- [`archive\LZ4_saveDict`](../../docs/core_catalog/catalog/systems_lz4.lmx#L159) — Сохранить последние 64 КБ данных в `safeBuffer`, если их прежнее размещение больше не гарантировано.
- [`archive\LZ4_saveDictHC`](../../docs/core_catalog/catalog/systems_lz4.lmx#L160) — Сохранить до 64 КБ истории в предоставленный `safeBuffer`.
- [`archive\MatchFinder_MoveBlock`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L326)
- [`archive\XzBlock_Parse`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L487)
- [`archive\XzBlock_ReadHeader`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L488)
- [`archive\Xzs_GetNumBlocks`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L535)
- [`archive\ZDICT_addEntropyTablesFromBuffer`](../../docs/core_catalog/catalog/archives_zstd.lmx#L57)
- [`archive\ZDICT_finalizeDictionary`](../../docs/core_catalog/catalog/archives_zstd.lmx#L58) — Завершить словарь zstd из заданной основы и образцов, добавив заголовки и статистику.
- [`archive\ZDICT_getDictHeaderSize`](../../docs/core_catalog/catalog/archives_zstd.lmx#L59)
- [`archive\ZDICT_getDictID`](../../docs/core_catalog/catalog/archives_zstd.lmx#L60)
- [`archive\ZDICT_getErrorName`](../../docs/core_catalog/catalog/archives_zstd.lmx#L61)
- [`archive\ZDICT_isError`](../../docs/core_catalog/catalog/archives_zstd.lmx#L62)
- [`archive\ZDICT_optimizeTrainFromBuffer_cover`](../../docs/core_catalog/catalog/archives_zstd.lmx#L63)
- [`archive\ZDICT_optimizeTrainFromBuffer_fastCover`](../../docs/core_catalog/catalog/archives_zstd.lmx#L64)
- [`archive\ZDICT_trainFromBuffer`](../../docs/core_catalog/catalog/archives_zstd.lmx#L65) — Обучить словарь на массиве образцов.
- [`archive\ZDICT_trainFromBuffer_cover`](../../docs/core_catalog/catalog/archives_zstd.lmx#L66) — Обучить словарь на массиве образцов алгоритмом COVER.
- [`archive\ZDICT_trainFromBuffer_fastCover`](../../docs/core_catalog/catalog/archives_zstd.lmx#L67) — Обучить словарь на массиве образцов модифицированным алгоритмом COVER.
- [`archive\ZDICT_trainFromBuffer_legacy`](../../docs/core_catalog/catalog/archives_zstd.lmx#L68) — Обучить словарь на массиве образцов.
- [`archive\ZSTD_CCtxParams_getParameter`](../../docs/core_catalog/catalog/archives_zstd.lmx#L69)
- [`archive\ZSTD_CCtxParams_init`](../../docs/core_catalog/catalog/archives_zstd.lmx#L70) — Инициализировать параметры `cctxParams` по уровню сжатия.
- [`archive\ZSTD_CCtxParams_init_advanced`](../../docs/core_catalog/catalog/archives_zstd.lmx#L71) — Инициализировать параметры сжатия и кадра `cctxParams` из `params`.
- [`archive\ZSTD_CCtxParams_reset`](../../docs/core_catalog/catalog/archives_zstd.lmx#L73) — Сбросить параметры к значениям по умолчанию.
- [`archive\ZSTD_CCtxParams_setParameter`](../../docs/core_catalog/catalog/archives_zstd.lmx#L74)
- [`archive\ZSTD_CCtx_getParameter`](../../docs/core_catalog/catalog/archives_zstd.lmx#L75) — Получить параметр сжатия, выбранный через `ZSTD_cParameter`, в `value`.
- [`archive\ZSTD_CCtx_loadDictionary`](../../docs/core_catalog/catalog/archives_zstd.lmx#L76)
- [`archive\ZSTD_CCtx_loadDictionary_advanced`](../../docs/core_catalog/catalog/archives_zstd.lmx#L77)
- [`archive\ZSTD_CCtx_refCDict`](../../docs/core_catalog/catalog/archives_zstd.lmx#L79)
- [`archive\ZSTD_CCtx_refPrefix`](../../docs/core_catalog/catalog/archives_zstd.lmx#L80)
- [`archive\ZSTD_CCtx_refPrefix_advanced`](../../docs/core_catalog/catalog/archives_zstd.lmx#L81) — Задать префикс с явным выбором интерпретации: автоматической, сырой или полной.
- [`archive\ZSTD_CCtx_setCParams`](../../docs/core_catalog/catalog/archives_zstd.lmx#L84) — Применить все параметры `cparams` к рабочему контексту `cctx`.
- [`archive\ZSTD_CCtx_setFParams`](../../docs/core_catalog/catalog/archives_zstd.lmx#L85) — Применить все параметры `fparams` к рабочему контексту `cctx`.
- [`archive\ZSTD_CCtx_setParameter`](../../docs/core_catalog/catalog/archives_zstd.lmx#L86) — Задать параметр сжатия, выбранный через `ZSTD_cParameter`.
- [`archive\ZSTD_CCtx_setParametersUsingCCtxParams`](../../docs/core_catalog/catalog/archives_zstd.lmx#L87) — Применить набор `ZSTD_CCtx_params` к контексту сжатия.
- [`archive\ZSTD_CCtx_setParams`](../../docs/core_catalog/catalog/archives_zstd.lmx#L88) — Применить все параметры `params` к рабочему контексту `cctx`.
- [`archive\ZSTD_DCtx_getParameter`](../../docs/core_catalog/catalog/archives_zstd.lmx#L93) — Получить параметр распаковки, выбранный через `ZSTD_dParameter`, в `value`.
- [`archive\ZSTD_DCtx_loadDictionary`](../../docs/core_catalog/catalog/archives_zstd.lmx#L94)
- [`archive\ZSTD_DCtx_loadDictionary_advanced`](../../docs/core_catalog/catalog/archives_zstd.lmx#L95)
- [`archive\ZSTD_DCtx_refDDict`](../../docs/core_catalog/catalog/archives_zstd.lmx#L97)
- [`archive\ZSTD_DCtx_refPrefix`](../../docs/core_catalog/catalog/archives_zstd.lmx#L98)
- [`archive\ZSTD_DCtx_refPrefix_advanced`](../../docs/core_catalog/catalog/archives_zstd.lmx#L99) — Задать префикс распаковки с явным выбором интерпретации: автоматической, сырой или полной.
- [`archive\ZSTD_DCtx_setFormat`](../../docs/core_catalog/catalog/archives_zstd.lmx#L101)
- [`archive\ZSTD_DCtx_setMaxWindowSize`](../../docs/core_catalog/catalog/archives_zstd.lmx#L102) — Ограничить размер окна распаковки, запретив внутренние буферы для кадров с большим окном.
- [`archive\ZSTD_DCtx_setParameter`](../../docs/core_catalog/catalog/archives_zstd.lmx#L103) — Задать параметр распаковки, выбранный через `ZSTD_dParameter`.
- [`archive\ZSTD_adjustCParams`](../../docs/core_catalog/catalog/archives_zstd.lmx#L112) — Подобрать параметры для `srcSize` и `dictSize`, ограничив их допустимыми диапазонами; неизвестный размер — `ZSTD_CONTENTSIZE_UNKNOWN`, отсутствие словаря — `dictSize = 0`.
- [`archive\ZSTD_cParam_getBounds`](../../docs/core_catalog/catalog/archives_zstd.lmx#L114) — Получить нижнюю и верхнюю границы параметра; выход за них вызывает ошибку или автоматическое ограничение значения.
- [`archive\ZSTD_checkCParams`](../../docs/core_catalog/catalog/archives_zstd.lmx#L115) — Проверить допустимость значений параметров сжатия.
- [`archive\ZSTD_createCCtxParams`](../../docs/core_catalog/catalog/archives_zstd.lmx#L138)
- [`archive\ZSTD_createCDict`](../../docs/core_catalog/catalog/archives_zstd.lmx#L140) — Подготовить словарь для повторного использования при сжатии нескольких сообщений или блоков.
- [`archive\ZSTD_createCDict_advanced`](../../docs/core_catalog/catalog/archives_zstd.lmx#L141)
- [`archive\ZSTD_createCDict_advanced2`](../../docs/core_catalog/catalog/archives_zstd.lmx#L142)
- [`archive\ZSTD_createDDict`](../../docs/core_catalog/catalog/archives_zstd.lmx#L148) — Создать подготовленный словарь распаковки; его данные копируются, поэтому исходный буфер можно освободить.
- [`archive\ZSTD_createDDict_advanced`](../../docs/core_catalog/catalog/archives_zstd.lmx#L149)
- [`archive\ZSTD_dParam_getBounds`](../../docs/core_catalog/catalog/archives_zstd.lmx#L154) — Получить нижнюю и верхнюю границы параметра; выход за них вызывает ошибку или автоматическое ограничение значения.
- [`archive\ZSTD_estimateCCtxSize_usingCCtxParams`](../../docs/core_catalog/catalog/archives_zstd.lmx#L172)
- [`archive\ZSTD_estimateCCtxSize_usingCParams`](../../docs/core_catalog/catalog/archives_zstd.lmx#L173)
- [`archive\ZSTD_estimateCDictSize`](../../docs/core_catalog/catalog/archives_zstd.lmx#L174) — Оценить размер подготовленного словаря сжатия, предполагая небольшой исходный размер и копирование содержимого.
- [`archive\ZSTD_estimateCDictSize_advanced`](../../docs/core_catalog/catalog/archives_zstd.lmx#L175)
- [`archive\ZSTD_estimateCStreamSize_usingCCtxParams`](../../docs/core_catalog/catalog/archives_zstd.lmx#L177)
- [`archive\ZSTD_estimateCStreamSize_usingCParams`](../../docs/core_catalog/catalog/archives_zstd.lmx#L178)
- [`archive\ZSTD_estimateDDictSize`](../../docs/core_catalog/catalog/archives_zstd.lmx#L180)
- [`archive\ZSTD_estimateDStreamSize_fromFrame`](../../docs/core_catalog/catalog/archives_zstd.lmx#L182)
- [`archive\ZSTD_frameHeaderSize`](../../docs/core_catalog/catalog/archives_zstd.lmx#L186) — Получить размер заголовка кадра; `srcSize` должен быть не меньше `ZSTD_FRAMEHEADERSIZE_PREFIX`.
- [`archive\ZSTD_freeCCtxParams`](../../docs/core_catalog/catalog/archives_zstd.lmx#L188)
- [`archive\ZSTD_freeCDict`](../../docs/core_catalog/catalog/archives_zstd.lmx#L189) — Освободить память, выделенную `ZSTD_createCDict()`.
- [`archive\ZSTD_freeDDict`](../../docs/core_catalog/catalog/archives_zstd.lmx#L192) — Освободить память словаря `ZSTD_createDDict()`; при `NULL` ничего не делать.
- [`archive\ZSTD_getBlockSize`](../../docs/core_catalog/catalog/archives_zstd.lmx#L197)
- [`archive\ZSTD_getCParams`](../../docs/core_catalog/catalog/archives_zstd.lmx#L198)
- [`archive\ZSTD_getDictID_fromCDict`](../../docs/core_catalog/catalog/archives_zstd.lmx#L200)
- [`archive\ZSTD_getDictID_fromDDict`](../../docs/core_catalog/catalog/archives_zstd.lmx#L201)
- [`archive\ZSTD_getDictID_fromDict`](../../docs/core_catalog/catalog/archives_zstd.lmx#L202)
- [`archive\ZSTD_getDictID_fromFrame`](../../docs/core_catalog/catalog/archives_zstd.lmx#L203)
- [`archive\ZSTD_getFrameContentSize`](../../docs/core_catalog/catalog/archives_zstd.lmx#L207)
- [`archive\ZSTD_getFrameHeader`](../../docs/core_catalog/catalog/archives_zstd.lmx#L208)
- [`archive\ZSTD_getFrameHeader_advanced`](../../docs/core_catalog/catalog/archives_zstd.lmx#L209) — Прочитать заголовок кадра с явным выбором формата, например `ZSTD_f_zstd1_magicless`.
- [`archive\ZSTD_getFrameProgression`](../../docs/core_catalog/catalog/archives_zstd.lmx#L210) — Получить объёмы прочитанных, фактически сжатых и выданных данных текущего кадра.
- [`archive\ZSTD_getParams`](../../docs/core_catalog/catalog/archives_zstd.lmx#L211) — Получить полный `ZSTD_parameters` вместо отдельного `ZSTD_compressionParameters`.
- [`archive\ZSTD_initCStream_usingCDict`](../../docs/core_catalog/catalog/archives_zstd.lmx#L215)
- [`archive\ZSTD_initCStream_usingCDict_advanced`](../../docs/core_catalog/catalog/archives_zstd.lmx#L216)
- [`archive\ZSTD_initCStream_usingDict`](../../docs/core_catalog/catalog/archives_zstd.lmx#L217)
- [`archive\ZSTD_initDStream_usingDDict`](../../docs/core_catalog/catalog/archives_zstd.lmx#L219)
- [`archive\ZSTD_initDStream_usingDict`](../../docs/core_catalog/catalog/archives_zstd.lmx#L220)
- [`archive\ZSTD_initStaticCDict`](../../docs/core_catalog/catalog/archives_zstd.lmx#L222)
- [`archive\ZSTD_initStaticDDict`](../../docs/core_catalog/catalog/archives_zstd.lmx#L225)
- [`archive\ZSTD_insertBlock`](../../docs/core_catalog/catalog/archives_zstd.lmx#L227)
- [`archive\ZSTD_isFrame`](../../docs/core_catalog/catalog/archives_zstd.lmx#L230) — Проверить, начинается ли `buffer` с допустимого идентификатора кадра.
- [`archive\ZSTD_isSkippableFrame`](../../docs/core_catalog/catalog/archives_zstd.lmx#L231) — Проверить, начинается ли `buffer` с допустимого идентификатора пропускаемого кадра.
- [`archive\ZSTD_mergeBlockDelimiters`](../../docs/core_catalog/catalog/archives_zstd.lmx#L233) — Удалить разделители блоков и завершающие литералы из массива `ZSTD_Sequence`, присоединив их к литералам следующей последовательности.
- [`archive\ZSTD_readSkippableFrame`](../../docs/core_catalog/catalog/archives_zstd.lmx#L237) — Извлечь содержимое пропускаемого кадра zstd из `src` в `dst`.
- [`archive\ZSTD_sizeof_CDict`](../../docs/core_catalog/catalog/archives_zstd.lmx#L244)
- [`archive\ZSTD_sizeof_DDict`](../../docs/core_catalog/catalog/archives_zstd.lmx#L247)
- [`archive\ZSTD_writeSkippableFrame`](../../docs/core_catalog/catalog/archives_zstd.lmx#L252) — Записать данные `src` в `dst` как пропускаемый кадр zstd.
- [`archive\gzsetparams`](../../docs/core_catalog/catalog/base_zlib.lmx#L124) — Изменить уровень и стратегию сжатия файла во время работы.

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)
