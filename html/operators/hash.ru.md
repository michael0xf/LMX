# Хеширование

Хеширование — библиотеки Apache APR-util, gb, SDL 3 и xxHash.

[Все группы операторов](../operators.ru.md)

Группа: `hash`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_gb.lm3) | [Каталог](../../docs/core_catalog/catalog/bundles_extra_gb.lmx) |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx) |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx) |
| xxHash | [Справка](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3) | [Каталог](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx) |

## Содержание

- [Потоковое вычисление хеша](#purpose-incremental)
- [Вычисление хеша](#purpose-hashes)
- [Представление и сравнение](#purpose-representation)

<a id="purpose-incremental"></a>
## Потоковое вычисление хеша

- [`hash\XXH32_copyState`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L107) — Скопировать состояние XXH32_state_t.
- [`hash\XXH32_createState`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L108)
- [`hash\XXH32_freeState`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L112)
- [`hash\XXH32_initAccs`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L114) — Задать начальное состояние аккумулятора XXH32().
- [`hash\XXH32_reset`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L116) — Сбросить XXH32_state_t для вычисления нового хеша.
- [`hash\XXH32_update`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L118) — Добавить блок входных данных в вычисление с состоянием XXH32_state_t.
- [`hash\XXH3_128bits_reset`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L122) — Сбросить XXH3_state_t для вычисления нового хеша.
- [`hash\XXH3_128bits_reset_withSecret`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L123) — Сбросить XXH3_state_t с секретными данными для вычисления нового хеша.
- [`hash\XXH3_128bits_reset_withSecretandSeed`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L124) — Сбросить XXH3_state_t с секретными данными для вычисления нового хеша.
- [`hash\XXH3_128bits_reset_withSeed`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L125) — Сбросить XXH3_state_t с 64-битным начальным значением seed для вычисления нового хеша.
- [`hash\XXH3_128bits_update`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L126) — Добавить блок входных данных в вычисление с состоянием XXH3_state_t.
- [`hash\XXH3_64bits_reset`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L133) — Сбросить XXH3_state_t для вычисления нового хеша.
- [`hash\XXH3_64bits_reset_withSecret`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L134) — Сбросить XXH3_state_t с секретными данными для вычисления нового хеша.
- [`hash\XXH3_64bits_reset_withSecretandSeed`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L135) — Сбросить XXH3_state_t с секретными данными для вычисления нового хеша.
- [`hash\XXH3_64bits_reset_withSeed`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L136) — Сбросить XXH3_state_t с 64-битным начальным значением seed для вычисления нового хеша.
- [`hash\XXH3_64bits_update`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L137) — Добавить блок входных данных в вычисление с состоянием XXH3_state_t.
- [`hash\XXH3_copyState`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L159) — Скопировать состояние XXH3_state_t.
- [`hash\XXH3_createState`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L160)
- [`hash\XXH3_freeState`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L167)
- [`hash\XXH3_initCustomSecret_avx2`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L184)
- [`hash\XXH3_initCustomSecret_avx512`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L185)
- [`hash\XXH3_initCustomSecret_rvv`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L186)
- [`hash\XXH3_initCustomSecret_scalar`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L187)
- [`hash\XXH3_initCustomSecret_sse2`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L188)
- [`hash\XXH3_update`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L219)
- [`hash\XXH3_update_regular`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L220)
- [`hash\XXH64_copyState`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L225) — Скопировать состояние XXH64_state_t.
- [`hash\XXH64_createState`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L226)
- [`hash\XXH64_finalize`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L229) — Обработать последние 0–31 байт по указателю ptr.
- [`hash\XXH64_freeState`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L230)
- [`hash\XXH64_initAccs`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L232) — Задать начальное состояние аккумулятора XXH64().
- [`hash\XXH64_reset`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L235) — Сбросить XXH64_state_t для вычисления нового хеша.
- [`hash\XXH64_update`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L237) — Добавить блок входных данных в вычисление с состоянием XXH64_state_t.
- [`hash\apr_md4_final`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L308)
- [`hash\apr_md4_init`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L309)
- [`hash\apr_md4_update`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L312) — Обновить состояние MD4 по блоку данных.
- [`hash\apr_md5_final`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L315)
- [`hash\apr_md5_init`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L316)
- [`hash\apr_md5_update`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L318) — Обновить состояние MD5 по блоку данных.
- [`hash\apr_sha1_final`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L412) — Завершить вычисление хеша SHA.
- [`hash\apr_sha1_init`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L413) — Инициализировать вычисление хеша SHA.
- [`hash\apr_sha1_update`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L414) — Обновить вычисляемый хеш SHA.
- [`hash\apr_sha1_update_binary`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L415) — Обновить вычисляемый хеш SHA двоичными данными.

<a id="purpose-hashes"></a>
## Вычисление хеша

- [`hash\SDL_crc16`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6220) — Вычислить CRC-16.
- [`hash\SDL_crc32`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6221) — Вычислить CRC-32.
- [`hash\SDL_murmur3_32`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6310) — Вычислить 32-битный MurmurHash3 для блока данных.
- [`hash\XXH128`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L97) — Вычислить 128-битный хеш данных алгоритмом XXH3.
- [`hash\XXH128_canonicalFromHash`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L98) — Преобразовать XXH128_hash_t в XXH128_canonical_t с порядком байтов big-endian.
- [`hash\XXH128_cmp`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L99)
- [`hash\XXH128_hashFromCanonical`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L100) — Преобразовать XXH128_canonical_t в машинное представление XXH128_hash_t.
- [`hash\XXH128_isEqual`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L101) — Проверить равенство двух значений XXH128_hash_t.
- [`hash\XXH128_mix32B`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L102)
- [`hash\XXH32`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L103) — Вычислить 32-битный хеш данных алгоритмом xxHash32.
- [`hash\XXH32_canonicalFromHash`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L105) — Преобразовать XXH32_hash_t в XXH32_canonical_t с порядком байтов big-endian.
- [`hash\XXH32_consumeLong`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L106) — Обработать блок данных алгоритмом XXH32().
- [`hash\XXH32_digest`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L109) — Получить вычисленный хеш из состояния XXH32_state_t.
- [`hash\XXH32_endian_align`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L110)
- [`hash\XXH32_hashFromCanonical`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L113) — Преобразовать XXH32_canonical_t в машинное представление XXH32_hash_t.
- [`hash\XXH32_mergeAccs`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L115) — Объединить части аккумулятора XXH32().
- [`hash\XXH3_128bits`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L119) — Вычислить 128-битный XXH3 без начального значения seed.
- [`hash\XXH3_128bits_digest`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L120) — Получить вычисленный 128-битный XXH3 из состояния XXH3_state_t.
- [`hash\XXH3_128bits_internal`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L121)
- [`hash\XXH3_128bits_withSecret`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L127) — Вычислить 128-битный XXH3 с пользовательским секретом.
- [`hash\XXH3_128bits_withSecretandSeed`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L128) — Вычислить 128-битный XXH3 с начальным значением seed.
- [`hash\XXH3_128bits_withSeed`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L129) — Вычислить 128-битный XXH3 с начальным значением seed.
- [`hash\XXH3_64bits`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L130) — Вычислить 64-битный XXH3 без начального значения seed.
- [`hash\XXH3_64bits_digest`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L131) — Получить вычисленный 64-битный XXH3 из состояния XXH3_state_t.
- [`hash\XXH3_64bits_internal`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L132)
- [`hash\XXH3_64bits_withSecret`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L138) — Вычислить 64-битный XXH3 с пользовательским секретом.
- [`hash\XXH3_64bits_withSecretandSeed`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L139) — Вычислить 64- или 128-битный XXH3 с начальным значением seed.
- [`hash\XXH3_64bits_withSeed`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L140) — Вычислить 64-битный XXH3 с начальным значением seed.
- [`hash\XXH3_accumulate_512_avx2`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L145)
- [`hash\XXH3_accumulate_512_avx512`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L146)
- [`hash\XXH3_accumulate_512_lasx`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L147)
- [`hash\XXH3_accumulate_512_lsx`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L148)
- [`hash\XXH3_accumulate_512_neon`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L149) — Обработать блоки данных средствами NEON или WASM SIMD128.
- [`hash\XXH3_accumulate_512_rvv`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L150)
- [`hash\XXH3_accumulate_512_scalar`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L151) — Обработать 64-байтный блок скалярными операциями.
- [`hash\XXH3_accumulate_512_sse2`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L152)
- [`hash\XXH3_accumulate_512_sve`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L153)
- [`hash\XXH3_accumulate_512_vsx`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L154)
- [`hash\XXH3_accumulate_sve`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L155)
- [`hash\XXH3_combine16`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L157)
- [`hash\XXH3_consumeStripes`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L158) — Обработать большой блок данных для XXH3_update() и XXH3_digest_long().
- [`hash\XXH3_digest_long`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L161)
- [`hash\XXH3_generateSecret`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L168) — Получить секрет с высокой энтропией из пользовательских данных customSeed.
- [`hash\XXH3_generateSecret_fromSeed`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L169) — Получить такой же секрет, какой используют варианты _withSeed().
- [`hash\XXH3_hashLong_128b_default`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L172)
- [`hash\XXH3_hashLong_128b_internal`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L173)
- [`hash\XXH3_hashLong_128b_withSecret`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L174)
- [`hash\XXH3_hashLong_128b_withSeed`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L175)
- [`hash\XXH3_hashLong_128b_withSeed_internal`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L176)
- [`hash\XXH3_hashLong_64b_default`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L177)
- [`hash\XXH3_hashLong_64b_internal`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L178)
- [`hash\XXH3_hashLong_64b_withSecret`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L179)
- [`hash\XXH3_hashLong_64b_withSeed`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L180)
- [`hash\XXH3_hashLong_64b_withSeed_internal`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L181)
- [`hash\XXH3_hashLong_internal_loop`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L182)
- [`hash\XXH3_len_0to16_128b`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L189)
- [`hash\XXH3_len_0to16_64b`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L190)
- [`hash\XXH3_len_129to240_128b`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L191)
- [`hash\XXH3_len_129to240_64b`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L192)
- [`hash\XXH3_len_17to128_128b`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L193)
- [`hash\XXH3_len_17to128_64b`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L194)
- [`hash\XXH3_len_1to3_128b`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L195)
- [`hash\XXH3_len_1to3_64b`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L196)
- [`hash\XXH3_len_4to8_128b`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L197)
- [`hash\XXH3_len_4to8_64b`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L198)
- [`hash\XXH3_len_9to16_128b`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L199)
- [`hash\XXH3_len_9to16_64b`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L200)
- [`hash\XXH3_mix16B`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L202)
- [`hash\XXH3_mix2Accs`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L203)
- [`hash\XXH3_scalarRound`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L207)
- [`hash\XXH3_scalarScrambleRound`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L208)
- [`hash\XXH3_scrambleAcc_avx2`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L210)
- [`hash\XXH3_scrambleAcc_avx512`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L211)
- [`hash\XXH3_scrambleAcc_lasx`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L212)
- [`hash\XXH3_scrambleAcc_lsx`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L213)
- [`hash\XXH3_scrambleAcc_neon`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L214)
- [`hash\XXH3_scrambleAcc_rvv`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L215)
- [`hash\XXH3_scrambleAcc_scalar`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L216) — Перемешать аккумуляторы после чтения большого блока.
- [`hash\XXH3_scrambleAcc_sse2`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L217)
- [`hash\XXH3_scrambleAcc_vsx`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L218)
- [`hash\XXH64`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L221) — Вычислить 64-битный хеш данных алгоритмом xxHash64.
- [`hash\XXH64_canonicalFromHash`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L223) — Преобразовать XXH64_hash_t в XXH64_canonical_t с порядком байтов big-endian.
- [`hash\XXH64_consumeLong`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L224) — Обработать блок данных алгоритмом XXH64().
- [`hash\XXH64_digest`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L227) — Получить вычисленный хеш из состояния XXH64_state_t.
- [`hash\XXH64_endian_align`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L228) — Вычислить XXH64().
- [`hash\XXH64_hashFromCanonical`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L231) — Преобразовать XXH64_canonical_t в машинное представление XXH64_hash_t.
- [`hash\XXH64_mergeAccs`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L233) — Объединить части аккумулятора XXH64().
- [`hash\XXH_mult32to64`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L270) — Умножить 32-битные значения с получением 64-битного результата.
- [`hash\XXH_mult32to64_add64`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L271)
- [`hash\XXH_readBE32`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L275)
- [`hash\XXH_readBE64`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L276)
- [`hash\XXH_readLE32`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L277)
- [`hash\XXH_readLE32_align`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L278)
- [`hash\XXH_readLE64`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L279)
- [`hash\XXH_readLE64_align`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L280)
- [`hash\XXH_vec_loadu`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L286) — Загрузить невыровненный вектор и переставить байты на системах big-endian.
- [`hash\XXH_vec_mule`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L287)
- [`hash\XXH_vec_mulo`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L288)
- [`hash\XXH_vec_revb`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L289) — Развернуть порядок байтов в каждом из двух 64-битных элементов вектора.
- [`hash\XXH_versionNumber`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L290) — Получить версию xxHash.
- [`hash\XXH_vld1q_u64`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L291)
- [`hash\XXH_vmlal_high_u32`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L292)
- [`hash\XXH_vmlal_low_u32`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L293)
- [`hash\XXH_writeLE64`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L294)
- [`hash\XXH_xorshift64`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L295) — Выполнить XOR 64-битного значения с его копией, сдвинутой вправо на shift битов; 0 ≤ shift < 64.
- [`hash\apr_bcrypt_encode`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L151) — Закодировать пароль алгоритмом bcrypt.
- [`hash\apr_md5`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L313) — Вычислить MD5 за один вызов.
- [`hash\apr_md5_encode`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L314) — Закодировать пароль алгоритмом MD5.
- [`hash\apr_md5_set_xlate`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L317)
- [`hash\apr_password_validate`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L346) — Проверить хеш пароля MD5, bcrypt или SHA-1. Хеши crypt поддерживаются только на платформах с crypt(3).
- [`hash\apr_sha1_base64`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L411) — Закодировать пароль алгоритмом SHA-1 в формате, совместимом с файлами паролей Netscape и LDAP.
- [`hash\apr_siphash`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L416) — Вычислить 64-битный SipHash-c-d сообщения со 128-битным секретным ключом.
- [`hash\apr_siphash24`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L417) — Вычислить 64-битный SipHash-2-4 сообщения со 128-битным секретным ключом.
- [`hash\apr_siphash24_auth`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L418) — Вычислить 64-битный SipHash-2-4 сообщения со 128-битным секретным ключом и записать в буфер с порядком байтов little-endian; выравнивание не требуется. Результат пригоден как MAC.
- [`hash\apr_siphash48`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L419) — Вычислить 64-битный SipHash-4-8 сообщения со 128-битным секретным ключом.
- [`hash\apr_siphash48_auth`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L420) — Вычислить 64-битный SipHash-4-8 сообщения со 128-битным секретным ключом и записать в буфер с порядком байтов little-endian; выравнивание не требуется. Результат пригоден как MAC.
- [`hash\apr_siphash_auth`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L421) — Вычислить 64-битный SipHash-c-d сообщения со 128-битным секретным ключом и записать в буфер с порядком байтов little-endian; выравнивание не требуется. Результат пригоден как MAC.
- [`hash\gb_adler32`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L351)
- [`hash\gb_crc32`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L448)
- [`hash\gb_crc64`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L449)
- [`hash\gb_fnv32`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L488)
- [`hash\gb_fnv32a`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L489)
- [`hash\gb_fnv64`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L490)
- [`hash\gb_fnv64a`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L491)
- [`hash\gb_murmur32`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L534)
- [`hash\gb_murmur32_seed`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L535)
- [`hash\gb_murmur64`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L536)
- [`hash\gb_murmur64_seed`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L537)

<a id="example-capi_327485432ae5d732"></a>
### Пример: `hash\XXH32`

Хеширование трёх ASCII-байтов abc через XXH32 с seed 0.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_text_hash_extra_xxhash_modern\capi_327485432ae5d732(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_input` | Допустимый доступный для чтения трёхбайтовый диапазон с ASCII `abc`. |
| `arg_length` | `3` — Число входных байтов. |
| `arg_seed` | `0` — Допустимое начальное значение `XXH32_hash_t`, численно равное нулю. |

Условия примера:

- Одноразовая функция заимствует вход и не сохраняет указатель или состояние хеширования.

В проверке примера ожидается: `852579327`.

[Пример и проверка результата](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.help.lmx)

<a id="purpose-representation"></a>
## Представление и сравнение

- [`hash\apr_md4`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L307)
- [`hash\apr_md4_set_xlate`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L310)

[Все группы операторов](../operators.ru.md)
