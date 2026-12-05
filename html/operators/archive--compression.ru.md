# Сжатие

Сжатие — библиотеки heatshrink, LZ4, LZMA SDK, miniz, zlib и Zstandard.

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)

Группа: `archive`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| LZMA SDK | [Справка](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3) | [Каталог](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx) |
| Zstandard | [Справка](../../docs/core_catalog/bindings/archives_zstd.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archives_zstd.lm3) | [Каталог](../../docs/core_catalog/catalog/archives_zstd.lmx) |
| zlib | [Справка](../../docs/core_catalog/bindings/base_zlib.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_zlib.lm3) | [Каталог](../../docs/core_catalog/catalog/base_zlib.lmx) |
| heatshrink | [Справка](../../docs/core_catalog/bindings/storage_extra_heatshrink.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/storage_extra_heatshrink.lm3) | [Каталог](../../docs/core_catalog/catalog/storage_extra_heatshrink.lmx) |
| LZ4 | [Справка](../../docs/core_catalog/bindings/systems_lz4.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/systems_lz4.lm3) | [Каталог](../../docs/core_catalog/catalog/systems_lz4.lmx) |
| miniz | [Справка](../../docs/core_catalog/bindings/systems_miniz.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/systems_miniz.lm3) | [Каталог](../../docs/core_catalog/catalog/systems_miniz.lmx) |

<a id="purpose-compression"></a>
## Сжатие

- [`archive\AesCbc_Encode`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L95)
- [`archive\AesCbc_Encode_HW`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L96)
- [`archive\Aes_SetKey_Enc`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L103)
- [`archive\Bcj2Enc_Encode`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L116) — Кодировать BCJ2; итоговое `State` указывает на нехватку выходного буфера, входных данных или завершение потока.
- [`archive\Bcj2Enc_Init`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L118)
- [`archive\Delta_Encode`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L173)
- [`archive\LZ4F_compressBegin`](../../docs/core_catalog/catalog/systems_lz4.lmx#L66) — Записать заголовок кадра в `dstBuffer`.
- [`archive\LZ4F_compressBegin_usingCDict`](../../docs/core_catalog/catalog/systems_lz4.lmx#L67)
- [`archive\LZ4F_compressBegin_usingDict`](../../docs/core_catalog/catalog/systems_lz4.lmx#L68)
- [`archive\LZ4F_compressBound`](../../docs/core_catalog/catalog/systems_lz4.lmx#L69)
- [`archive\LZ4F_compressEnd`](../../docs/core_catalog/catalog/systems_lz4.lmx#L70) — Завершить кадр LZ4.
- [`archive\LZ4F_compressFrame`](../../docs/core_catalog/catalog/systems_lz4.lmx#L71) — Сжать содержимое `srcBuffer` в кадр LZ4.
- [`archive\LZ4F_compressFrameBound`](../../docs/core_catalog/catalog/systems_lz4.lmx#L72) — Получить максимальный размер кадра для `srcSize` и необязательных параметров `preferencesPtr`.
- [`archive\LZ4F_compressFrame_usingCDict`](../../docs/core_catalog/catalog/systems_lz4.lmx#L73)
- [`archive\LZ4F_compressUpdate`](../../docs/core_catalog/catalog/systems_lz4.lmx#L74) — Сжимать очередную порцию данных; метод допускает повторные вызовы.
- [`archive\LZ4F_compressionLevel_max`](../../docs/core_catalog/catalog/systems_lz4.lmx#L75)
- [`archive\LZ4F_createCompressionContext`](../../docs/core_catalog/catalog/systems_lz4.lmx#L78) — Создать контекст, хранящий состояние потокового сжатия.
- [`archive\LZ4F_createCompressionContext_advanced`](../../docs/core_catalog/catalog/systems_lz4.lmx#L79)
- [`archive\LZ4F_freeCompressionContext`](../../docs/core_catalog/catalog/systems_lz4.lmx#L87)
- [`archive\LZ4F_uncompressedUpdate`](../../docs/core_catalog/catalog/systems_lz4.lmx#L105)
- [`archive\LZ4_compressBound`](../../docs/core_catalog/catalog/systems_lz4.lmx#L120) — Получить максимальный размер результата LZ4 для несжимаемых данных, чтобы выделить выходной буфер.
- [`archive\LZ4_compress_HC`](../../docs/core_catalog/catalog/systems_lz4.lmx#L121) — Сжать `src` алгоритмом HC с более высокой степенью сжатия в заранее выделенный `dst`.
- [`archive\LZ4_compress_HC_continue`](../../docs/core_catalog/catalog/systems_lz4.lmx#L122)
- [`archive\LZ4_compress_HC_continue_destSize`](../../docs/core_catalog/catalog/systems_lz4.lmx#L123) — Сжать максимально возможную часть `src` в пределах `targetDstSize`, продолжая поток HC.
- [`archive\LZ4_compress_HC_destSize`](../../docs/core_catalog/catalog/systems_lz4.lmx#L124) — Сжать максимально возможную часть `src` в пределах `targetDstSize`.
- [`archive\LZ4_compress_HC_extStateHC`](../../docs/core_catalog/catalog/systems_lz4.lmx#L125)
- [`archive\LZ4_compress_HC_extStateHC_fastReset`](../../docs/core_catalog/catalog/systems_lz4.lmx#L126) — Вариант `LZ4_compress_HC_extStateHC()`.
- [`archive\LZ4_compress_default`](../../docs/core_catalog/catalog/systems_lz4.lmx#L127) — Сжать `srcSize` байтов из `src` в заранее выделенный `dst` ёмкостью `dstCapacity`.
- [`archive\LZ4_compress_destSize`](../../docs/core_catalog/catalog/systems_lz4.lmx#L128) — Сжать максимально возможную часть `src` в готовый буфер `dst` ёмкостью не менее `dstCapacity`.
- [`archive\LZ4_compress_destSize_extState`](../../docs/core_catalog/catalog/systems_lz4.lmx#L129) — Сжать данные как `LZ4_compress_destSize()`, используя внешнее состояние.
- [`archive\LZ4_compress_fast`](../../docs/core_catalog/catalog/systems_lz4.lmx#L130) — Сжать данные как `LZ4_compress_default()`, задав коэффициент ускорения.
- [`archive\LZ4_compress_fast_continue`](../../docs/core_catalog/catalog/systems_lz4.lmx#L131) — Сжать `src` с использованием предыдущих блоков для улучшения сжатия; буфер `dst` должен быть выделен заранее.
- [`archive\LZ4_compress_fast_extState`](../../docs/core_catalog/catalog/systems_lz4.lmx#L132)
- [`archive\LZ4_compress_fast_extState_fastReset`](../../docs/core_catalog/catalog/systems_lz4.lmx#L133) — Вариант `LZ4_compress_fast_extState()`.
- [`archive\LZ4_setCompressionLevel`](../../docs/core_catalog/catalog/systems_lz4.lmx#L161) — Изменить уровень сжатия между последовательными вызовами `LZ4_compress_HC_continue*()`.
- [`archive\Lzma2EncProps_Init`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L268)
- [`archive\Lzma2EncProps_Normalize`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L269)
- [`archive\Lzma2Enc_Create`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L270)
- [`archive\Lzma2Enc_Destroy`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L271)
- [`archive\Lzma2Enc_Encode2`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L272)
- [`archive\Lzma2Enc_SetDataSize`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L273)
- [`archive\Lzma2Enc_SetProps`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L274)
- [`archive\Lzma2Enc_WriteProperties`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L275)
- [`archive\Lzma86_Encode`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L277)
- [`archive\LzmaCompress`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L279)
- [`archive\LzmaEncProps_GetDictSize`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L290)
- [`archive\LzmaEncProps_Init`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L291)
- [`archive\LzmaEncProps_Normalize`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L292)
- [`archive\LzmaEnc_Create`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L293)
- [`archive\LzmaEnc_Destroy`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L294)
- [`archive\LzmaEnc_Encode`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L295)
- [`archive\LzmaEnc_IsWriteEndMark`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L296)
- [`archive\LzmaEnc_MemEncode`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L297)
- [`archive\LzmaEnc_SetDataSize`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L298)
- [`archive\LzmaEnc_SetProps`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L299)
- [`archive\LzmaEnc_WriteProperties`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L300)
- [`archive\LzmaEncode`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L301)
- [`archive\LzmaUncompress`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L303)
- [`archive\XzEnc_Create`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L496)
- [`archive\XzEnc_Destroy`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L497)
- [`archive\XzEnc_Encode`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L498)
- [`archive\XzEnc_SetDataSize`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L499)
- [`archive\XzEnc_SetProps`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L500)
- [`archive\XzFilterProps_Init`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L501)
- [`archive\XzProps_Init`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L506)
- [`archive\Xz_Encode`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L521)
- [`archive\Xz_EncodeEmpty`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L522)
- [`archive\Xz_GetPackSize`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L525)
- [`archive\ZSTD_CCtxParams_registerSequenceProducer`](../../docs/core_catalog/catalog/archives_zstd.lmx#L72) — Зарегистрировать формирователь последовательностей в `ZSTD_CCtx_params`.
- [`archive\ZSTD_CCtx_loadDictionary_byReference`](../../docs/core_catalog/catalog/archives_zstd.lmx#L78) — Загрузить словарь в `CCtx` по ссылке вместо копирования.
- [`archive\ZSTD_DCtx_loadDictionary_byReference`](../../docs/core_catalog/catalog/archives_zstd.lmx#L96) — Загрузить словарь в `dctx` по ссылке вместо копирования.
- [`archive\ZSTD_compress`](../../docs/core_catalog/catalog/archives_zstd.lmx#L116) — Сжать `src` в один кадр zstd в заранее выделенный `dst`.
- [`archive\ZSTD_compress2`](../../docs/core_catalog/catalog/archives_zstd.lmx#L117) — Выполнить сжатие как `ZSTD_compressCCtx()`, используя параметры расширенного API.
- [`archive\ZSTD_compressBegin`](../../docs/core_catalog/catalog/archives_zstd.lmx#L118)
- [`archive\ZSTD_compressBegin_advanced`](../../docs/core_catalog/catalog/archives_zstd.lmx#L119)
- [`archive\ZSTD_compressBegin_usingCDict`](../../docs/core_catalog/catalog/archives_zstd.lmx#L120)
- [`archive\ZSTD_compressBegin_usingCDict_advanced`](../../docs/core_catalog/catalog/archives_zstd.lmx#L121)
- [`archive\ZSTD_compressBegin_usingDict`](../../docs/core_catalog/catalog/archives_zstd.lmx#L122)
- [`archive\ZSTD_compressBlock`](../../docs/core_catalog/catalog/archives_zstd.lmx#L123)
- [`archive\ZSTD_compressBound`](../../docs/core_catalog/catalog/archives_zstd.lmx#L124)
- [`archive\ZSTD_compressCCtx`](../../docs/core_catalog/catalog/archives_zstd.lmx#L125) — Выполнить сжатие как `ZSTD_compress()`, используя явно переданный `ZSTD_CCtx`.
- [`archive\ZSTD_compressContinue`](../../docs/core_catalog/catalog/archives_zstd.lmx#L126)
- [`archive\ZSTD_compressEnd`](../../docs/core_catalog/catalog/archives_zstd.lmx#L127)
- [`archive\ZSTD_compressSequences`](../../docs/core_catalog/catalog/archives_zstd.lmx#L128) — Сжать массив `ZSTD_Sequence` и связанные полные входные данные `src` в `dst`.
- [`archive\ZSTD_compressSequencesAndLiterals`](../../docs/core_catalog/catalog/archives_zstd.lmx#L129) — Сжать последовательности с уже извлечёнными литералами в одном непрерывном буфере `literals` размера `litSize`.
- [`archive\ZSTD_compressStream`](../../docs/core_catalog/catalog/archives_zstd.lmx#L130) — Вариант `ZSTD_compressStream2(zcs, output, input, ZSTD_e_continue)`.
- [`archive\ZSTD_compressStream2`](../../docs/core_catalog/catalog/archives_zstd.lmx#L131)
- [`archive\ZSTD_compressStream2_simpleArgs`](../../docs/core_catalog/catalog/archives_zstd.lmx#L132) — Вариант `ZSTD_compressStream2()` только с целочисленными аргументами.
- [`archive\ZSTD_compress_advanced`](../../docs/core_catalog/catalog/archives_zstd.lmx#L133)
- [`archive\ZSTD_compress_usingCDict`](../../docs/core_catalog/catalog/archives_zstd.lmx#L134) — Сжать данные с предварительно обработанным словарём.
- [`archive\ZSTD_compress_usingCDict_advanced`](../../docs/core_catalog/catalog/archives_zstd.lmx#L135)
- [`archive\ZSTD_compress_usingDict`](../../docs/core_catalog/catalog/archives_zstd.lmx#L136) — Сжать данные со словарём и явно заданным уровнем сжатия.
- [`archive\ZSTD_createCDict_byReference`](../../docs/core_catalog/catalog/archives_zstd.lmx#L143) — Создать подготовленный словарь сжатия, ссылающийся на исходные данные без их копирования.
- [`archive\ZSTD_createDDict_byReference`](../../docs/core_catalog/catalog/archives_zstd.lmx#L150)
- [`archive\ZSTD_findFrameCompressedSize`](../../docs/core_catalog/catalog/archives_zstd.lmx#L184)
- [`archive\ZSTD_generateSequences`](../../docs/core_catalog/catalog/archives_zstd.lmx#L196)
- [`archive\ZSTD_registerSequenceProducer`](../../docs/core_catalog/catalog/archives_zstd.lmx#L238) — Задать внешнюю функцию формирования последовательностей на уровне блоков zstd.
- [`archive\ZSTD_sequenceBound`](../../docs/core_catalog/catalog/archives_zstd.lmx#L241) — Оценить границу числа последовательностей по размеру входного буфера `srcSize`.
- [`archive\compress2_z`](../../docs/core_catalog/catalog/base_zlib.lmx#L59) — Сжать исходный буфер в буфер назначения.
- [`archive\compressBound_z`](../../docs/core_catalog/catalog/base_zlib.lmx#L61) — Получить верхнюю границу размера результата сжатия `sourceLen` байтов.
- [`archive\compress_z`](../../docs/core_catalog/catalog/base_zlib.lmx#L62) — Сжать `sourceLen` байтов исходного буфера в буфер назначения.
- [`archive\deflateBound_z`](../../docs/core_catalog/catalog/base_zlib.lmx#L74) — Получить верхнюю границу размера результата deflate для `sourceLen` байтов.
- [`archive\deflateCopy`](../../docs/core_catalog/catalog/base_zlib.lmx#L75) — Полностью скопировать исходный поток в поток назначения.
- [`archive\deflateGetDictionary`](../../docs/core_catalog/catalog/base_zlib.lmx#L77)
- [`archive\deflateInit`](../../docs/core_catalog/catalog/systems_miniz.lmx#L74)
- [`archive\deflateInit2`](../../docs/core_catalog/catalog/systems_miniz.lmx#L75)
- [`archive\deflateInit2_`](../../docs/core_catalog/catalog/base_zlib.lmx#L80)
- [`archive\deflateInit_`](../../docs/core_catalog/catalog/base_zlib.lmx#L81)
- [`archive\deflateParams`](../../docs/core_catalog/catalog/base_zlib.lmx#L82) — Изменить уровень и стратегию сжатия во время работы.
- [`archive\deflatePending`](../../docs/core_catalog/catalog/base_zlib.lmx#L83) — Получить число сформированных выходных байтов и битов, ещё не переданных в выходной буфер.
- [`archive\deflatePrime`](../../docs/core_catalog/catalog/base_zlib.lmx#L84) — Вставить биты в выходной поток deflate.
- [`archive\deflateResetKeep`](../../docs/core_catalog/catalog/base_zlib.lmx#L86)
- [`archive\deflateSetDictionary`](../../docs/core_catalog/catalog/base_zlib.lmx#L87) — Инициализировать словарь сжатия заданной последовательностью байтов без выдачи сжатых данных.
- [`archive\deflateSetHeader`](../../docs/core_catalog/catalog/base_zlib.lmx#L88) — Задать заголовок gzip после `deflateInit2()` или `deflateReset()` и до первого `deflate()`.
- [`archive\deflateTune`](../../docs/core_catalog/catalog/base_zlib.lmx#L89) — Точно настроить внутренние параметры сжатия deflate.
- [`archive\deflateUsed`](../../docs/core_catalog/catalog/base_zlib.lmx#L90) — Получить через `bits` число использованных битов последнего байта при последнем выравнивании потока на границу байта.
- [`archive\heatshrink_encoder_alloc`](../../docs/core_catalog/catalog/storage_extra_heatshrink.lmx#L54)
- [`archive\heatshrink_encoder_finish`](../../docs/core_catalog/catalog/storage_extra_heatshrink.lmx#L55)
- [`archive\heatshrink_encoder_free`](../../docs/core_catalog/catalog/storage_extra_heatshrink.lmx#L56)
- [`archive\heatshrink_encoder_poll`](../../docs/core_catalog/catalog/storage_extra_heatshrink.lmx#L57)
- [`archive\heatshrink_encoder_reset`](../../docs/core_catalog/catalog/storage_extra_heatshrink.lmx#L58)
- [`archive\heatshrink_encoder_sink`](../../docs/core_catalog/catalog/storage_extra_heatshrink.lmx#L59)
- [`archive\miniz__compress`](../../docs/core_catalog/catalog/systems_miniz.lmx#L67)
- [`archive\miniz__compress2`](../../docs/core_catalog/catalog/systems_miniz.lmx#L68)
- [`archive\miniz__compressBound`](../../docs/core_catalog/catalog/systems_miniz.lmx#L69)
- [`archive\miniz__deflate`](../../docs/core_catalog/catalog/systems_miniz.lmx#L71)
- [`archive\miniz__deflateBound`](../../docs/core_catalog/catalog/systems_miniz.lmx#L72)
- [`archive\miniz__deflateEnd`](../../docs/core_catalog/catalog/systems_miniz.lmx#L73)
- [`archive\miniz__deflateReset`](../../docs/core_catalog/catalog/systems_miniz.lmx#L76)
- [`archive\miniz__uncompress`](../../docs/core_catalog/catalog/systems_miniz.lmx#L214)
- [`archive\miniz__uncompress2`](../../docs/core_catalog/catalog/systems_miniz.lmx#L215)
- [`archive\mz_compress`](../../docs/core_catalog/catalog/systems_miniz.lmx#L88)
- [`archive\mz_compress2`](../../docs/core_catalog/catalog/systems_miniz.lmx#L89)
- [`archive\mz_compressBound`](../../docs/core_catalog/catalog/systems_miniz.lmx#L90) — Получить консервативную верхнюю границу размера результата `mz_compress()`.
- [`archive\mz_deflate`](../../docs/core_catalog/catalog/systems_miniz.lmx#L92)
- [`archive\mz_deflateBound`](../../docs/core_catalog/catalog/systems_miniz.lmx#L93) — Получить консервативную верхнюю границу результата deflate при `MZ_NO_FLUSH` или `MZ_FINISH`.
- [`archive\mz_deflateEnd`](../../docs/core_catalog/catalog/systems_miniz.lmx#L94)
- [`archive\mz_deflateInit`](../../docs/core_catalog/catalog/systems_miniz.lmx#L95)
- [`archive\mz_deflateInit2`](../../docs/core_catalog/catalog/systems_miniz.lmx#L96)
- [`archive\mz_deflateReset`](../../docs/core_catalog/catalog/systems_miniz.lmx#L97)
- [`archive\mz_uncompress`](../../docs/core_catalog/catalog/systems_miniz.lmx#L110)
- [`archive\mz_uncompress2`](../../docs/core_catalog/catalog/systems_miniz.lmx#L111)
- [`archive\tdefl_compress`](../../docs/core_catalog/catalog/systems_miniz.lmx#L191)
- [`archive\tdefl_compress_buffer`](../../docs/core_catalog/catalog/systems_miniz.lmx#L192) — Сжать входной буфер целиком.
- [`archive\tdefl_compress_mem_to_heap`](../../docs/core_catalog/catalog/systems_miniz.lmx#L193)
- [`archive\tdefl_compress_mem_to_mem`](../../docs/core_catalog/catalog/systems_miniz.lmx#L194)
- [`archive\tdefl_compress_mem_to_output`](../../docs/core_catalog/catalog/systems_miniz.lmx#L195)
- [`archive\tdefl_compressor_alloc`](../../docs/core_catalog/catalog/systems_miniz.lmx#L196)
- [`archive\tdefl_compressor_free`](../../docs/core_catalog/catalog/systems_miniz.lmx#L197)
- [`archive\tdefl_get_prev_return_status`](../../docs/core_catalog/catalog/systems_miniz.lmx#L200)
- [`archive\tdefl_init`](../../docs/core_catalog/catalog/systems_miniz.lmx#L201)
- [`archive\uncompress2_z`](../../docs/core_catalog/catalog/base_zlib.lmx#L159) — Распаковать данные как `uncompress`, передав длину источника через указатель `sourceLen`.
- [`archive\uncompress_z`](../../docs/core_catalog/catalog/base_zlib.lmx#L160) — Распаковать `sourceLen` байтов исходного буфера в буфер назначения.
- [`archive\z7_BranchConvSt_X86_Enc`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L585)
- [`archive\z7_BranchConv_ARM64_Enc`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L587)
- [`archive\z7_BranchConv_ARMT_Enc`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L589)
- [`archive\z7_BranchConv_ARM_Enc`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L591)
- [`archive\z7_BranchConv_IA64_Enc`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L593)
- [`archive\z7_BranchConv_PPC_Enc`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L595)
- [`archive\z7_BranchConv_RISCV_Enc`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L597)
- [`archive\z7_BranchConv_SPARC_Enc`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L599)
- [`archive\zlib__compress`](../../docs/core_catalog/catalog/base_zlib.lmx#L57)
- [`archive\zlib__compress2`](../../docs/core_catalog/catalog/base_zlib.lmx#L58)
- [`archive\zlib__compressBound`](../../docs/core_catalog/catalog/base_zlib.lmx#L60)
- [`archive\zlib__deflate`](../../docs/core_catalog/catalog/base_zlib.lmx#L72) — Сжать максимально возможный объём до опустошения входного или заполнения выходного буфера.
- [`archive\zlib__deflateBound`](../../docs/core_catalog/catalog/base_zlib.lmx#L73)
- [`archive\zlib__deflateEnd`](../../docs/core_catalog/catalog/base_zlib.lmx#L76) — Освободить все динамически выделенные структуры данных потока.
- [`archive\zlib__deflateReset`](../../docs/core_catalog/catalog/base_zlib.lmx#L85) — Сбросить состояние сжатия как `deflateEnd` и `deflateInit`, сохранив выделенную внутреннюю память.
- [`archive\zlib__uncompress`](../../docs/core_catalog/catalog/base_zlib.lmx#L157)
- [`archive\zlib__uncompress2`](../../docs/core_catalog/catalog/base_zlib.lmx#L158)

<a id="example-capi_c96172ff21b7735e"></a>
### Пример: `archive\zlib__compressBound`

Вычисление гарантированно достаточной выходной ёмкости для 100 исходных байтов.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_base_zlib\capi_c96172ff21b7735e(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `sourceLen` | `100` — Длина источника в байтах. |

В проверке примера ожидается: `113`.

[Пример и проверка результата](../../docs/core_catalog/bindings/base_zlib.help.lmx)

<a id="example-capi_0ee85d15bc2c0093"></a>
### Пример: `archive\LZ4_compressBound`

Расчёт выходного буфера перед сжатием блока из десяти байтов.

```lmx
Examples:
    usage:
        int: inputSize 10
        return: int
        run:
            return: C99Direct_capi_0ee85d15bc2c0093\invoke(inputSize := inputSize)
```

Условия примера:

- Положительный результат `compressBound` задаёт безопасную ёмкость назначения для API сырых блоков. Это не число сжатых байтов и не размер кадра LZ4.

В проверке примера ожидается: `26`.

[Пример и проверка результата](../../docs/core_catalog/bindings/systems_lz4.help.lmx)

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)
