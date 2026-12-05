# Хеширование

Хеширование — библиотеки Apache APR-util, gb, SDL 3 и xxHash.

[Все группы операторов](../operators.ru.md)

Группа: `hash`.

Хеш удобно использовать как короткий ключ для поиска и сравнения данных. Однократная форма обрабатывает готовый массив; потоковая инициализирует состояние, принимает части через update и выдаёт итог через final или digest. Варианты с seed включают это начальное значение в вычисление.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_gb.lm3) | Память, строки, контейнеры, файлы и системные службы. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |
| xxHash | [Справка](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3) | Быстрые некриптографические контрольные суммы для воспроизводимого хеширования явных диапазонов байтов. |

## Содержание

- [Потоковое вычисление хеша](#purpose-incremental)
- [Вычисление хеша](#purpose-hashes)
- [Представление и сравнение](#purpose-representation)

<a id="purpose-incremental"></a>
## Потоковое вычисление хеша

Инициализируйте состояние выбранного алгоритма, передавайте части через update и получите итог через final или digest.

### XXH32

Это 32-битный вариант xxHash с однократным и потоковым интерфейсами.

- `hash\XXH32_copyState` — Скопировать состояние XXH32_state_t.
- `hash\XXH32_createState`
- `hash\XXH32_freeState`
- `hash\XXH32_initAccs` — Задать начальное состояние аккумулятора XXH32().
- `hash\XXH32_reset` — Сбросить XXH32_state_t для вычисления нового хеша.
- `hash\XXH32_update` — Добавить блок входных данных в вычисление с состоянием XXH32_state_t.

### XXH3: результаты 64 и 128 бит

Выберите размер результата и вариант seed или secret, затем используйте соответствующий интерфейс.

- `hash\XXH3_128bits_reset` — Сбросить XXH3_state_t для вычисления нового хеша.
- `hash\XXH3_128bits_reset_withSecret` — Сбросить XXH3_state_t с секретными данными для вычисления нового хеша.
- `hash\XXH3_128bits_reset_withSecretandSeed` — Сбросить XXH3_state_t с секретными данными для вычисления нового хеша.
- `hash\XXH3_128bits_reset_withSeed` — Сбросить XXH3_state_t с 64-битным начальным значением seed для вычисления нового хеша.
- `hash\XXH3_128bits_update` — Добавить блок входных данных в вычисление с состоянием XXH3_state_t.
- `hash\XXH3_64bits_reset` — Сбросить XXH3_state_t для вычисления нового хеша.
- `hash\XXH3_64bits_reset_withSecret` — Сбросить XXH3_state_t с секретными данными для вычисления нового хеша.
- `hash\XXH3_64bits_reset_withSecretandSeed` — Сбросить XXH3_state_t с секретными данными для вычисления нового хеша.
- `hash\XXH3_64bits_reset_withSeed` — Сбросить XXH3_state_t с 64-битным начальным значением seed для вычисления нового хеша.
- `hash\XXH3_64bits_update` — Добавить блок входных данных в вычисление с состоянием XXH3_state_t.
- `hash\XXH3_copyState` — Скопировать состояние XXH3_state_t.
- `hash\XXH3_createState`
- `hash\XXH3_freeState`
- `hash\XXH3_update`
- `hash\XXH3_update_regular`

### XXH64

Это 64-битный вариант xxHash; seed и последовательность байтов определяют результат.

- `hash\XXH64_copyState` — Скопировать состояние XXH64_state_t.
- `hash\XXH64_createState`
- `hash\XXH64_finalize` — Обработать последние 0–31 байт по указателю ptr.
- `hash\XXH64_freeState`
- `hash\XXH64_initAccs` — Задать начальное состояние аккумулятора XXH64().
- `hash\XXH64_reset` — Сбросить XXH64_state_t для вычисления нового хеша.
- `hash\XXH64_update` — Добавить блок входных данных в вычисление с состоянием XXH64_state_t.

### Контрольные суммы и представление результата

Вспомогательные операции вычисляют контрольное значение или переводят готовый результат в нужное представление.

- `hash\apr_md4_final`
- `hash\apr_md4_init`
- `hash\apr_md4_update` — Обновить состояние MD4 по блоку данных.
- `hash\apr_md5_final`
- `hash\apr_md5_init`
- `hash\apr_md5_update` — Обновить состояние MD5 по блоку данных.
- `hash\apr_sha1_final` — Завершить вычисление хеша SHA.
- `hash\apr_sha1_init` — Инициализировать вычисление хеша SHA.
- `hash\apr_sha1_update` — Обновить вычисляемый хеш SHA.
- `hash\apr_sha1_update_binary` — Обновить вычисляемый хеш SHA двоичными данными.
- `hash\apr_md4_set_xlate`

<a id="purpose-hashes"></a>
## Вычисление хеша

Однократные функции принимают весь вход. Вспомогательные шаги и варианты под наборы инструкций сгруппированы отдельно.

### Контрольные суммы и представление результата

Вспомогательные операции вычисляют контрольное значение или переводят готовый результат в нужное представление.

- `hash\SDL_crc16` — Вычислить CRC-16.
- `hash\SDL_crc32` — Вычислить CRC-32.
- `hash\SDL_murmur3_32` — Вычислить 32-битный MurmurHash3 для блока данных.
- `hash\XXH_vec_loadu` — Загрузить невыровненный вектор и переставить байты на системах big-endian.
- `hash\XXH_vec_mule`
- `hash\XXH_vec_mulo`
- `hash\XXH_vec_revb` — Развернуть порядок байтов в каждом из двух 64-битных элементов вектора.
- `hash\XXH_versionNumber` — Получить версию xxHash.
- `hash\XXH_vld1q_u64`
- `hash\XXH_vmlal_high_u32`
- `hash\XXH_vmlal_low_u32`
- `hash\XXH_xorshift64` — Выполнить XOR 64-битного значения с его копией, сдвинутой вправо на shift битов; 0 ≤ shift < 64.
- `hash\apr_bcrypt_encode` — Закодировать пароль алгоритмом bcrypt.
- `hash\apr_md5` — Вычислить MD5 за один вызов.
- `hash\apr_md5_encode` — Закодировать пароль алгоритмом MD5.
- `hash\apr_md5_set_xlate`
- `hash\apr_password_validate` — Проверить хеш пароля MD5, bcrypt или SHA-1. Хеши crypt поддерживаются только на платформах с crypt(3).
- `hash\apr_sha1_base64` — Закодировать пароль алгоритмом SHA-1 в формате, совместимом с файлами паролей Netscape и LDAP.
- `hash\apr_siphash` — Вычислить 64-битный SipHash-c-d сообщения со 128-битным секретным ключом.
- `hash\apr_siphash24` — Вычислить 64-битный SipHash-2-4 сообщения со 128-битным секретным ключом.
- `hash\apr_siphash24_auth` — Вычислить 64-битный SipHash-2-4 сообщения со 128-битным секретным ключом и записать в буфер с порядком байтов little-endian; выравнивание не требуется. Результат пригоден как MAC.
- `hash\apr_siphash48` — Вычислить 64-битный SipHash-4-8 сообщения со 128-битным секретным ключом.
- `hash\apr_siphash48_auth` — Вычислить 64-битный SipHash-4-8 сообщения со 128-битным секретным ключом и записать в буфер с порядком байтов little-endian; выравнивание не требуется. Результат пригоден как MAC.
- `hash\apr_siphash_auth` — Вычислить 64-битный SipHash-c-d сообщения со 128-битным секретным ключом и записать в буфер с порядком байтов little-endian; выравнивание не требуется. Результат пригоден как MAC.
- `hash\gb_adler32`
- `hash\gb_crc32`
- `hash\gb_crc64`
- `hash\gb_fnv32`
- `hash\gb_fnv32a`
- `hash\gb_fnv64`
- `hash\gb_fnv64a`
- `hash\gb_murmur32`
- `hash\gb_murmur32_seed`
- `hash\gb_murmur64`
- `hash\gb_murmur64_seed`
- `hash\apr_md4`

### XXH3: результаты 64 и 128 бит

Выберите размер результата и вариант seed или secret, затем используйте соответствующий интерфейс.

- `hash\XXH128` — Вычислить 128-битный хеш данных алгоритмом XXH3.
- `hash\XXH3_128bits` — Вычислить 128-битный XXH3 без начального значения seed.
- `hash\XXH3_128bits_digest` — Получить вычисленный 128-битный XXH3 из состояния XXH3_state_t.
- `hash\XXH3_128bits_withSecret` — Вычислить 128-битный XXH3 с пользовательским секретом.
- `hash\XXH3_128bits_withSecretandSeed` — Вычислить 128-битный XXH3 с начальным значением seed.
- `hash\XXH3_128bits_withSeed` — Вычислить 128-битный XXH3 с начальным значением seed.
- `hash\XXH3_64bits` — Вычислить 64-битный XXH3 без начального значения seed.
- `hash\XXH3_64bits_digest` — Получить вычисленный 64-битный XXH3 из состояния XXH3_state_t.
- `hash\XXH3_64bits_withSecret` — Вычислить 64-битный XXH3 с пользовательским секретом.
- `hash\XXH3_64bits_withSecretandSeed` — Вычислить 64- или 128-битный XXH3 с начальным значением seed.
- `hash\XXH3_64bits_withSeed` — Вычислить 64-битный XXH3 с начальным значением seed.
- `hash\XXH3_combine16`
- `hash\XXH3_digest_long`
- `hash\XXH3_generateSecret` — Получить секрет с высокой энтропией из пользовательских данных customSeed.
- `hash\XXH3_generateSecret_fromSeed` — Получить такой же секрет, какой используют варианты _withSeed().
- `hash\XXH3_scalarRound`
- `hash\XXH3_scalarScrambleRound`
- `hash\XXH3_initCustomSecret_rvv`
- `hash\XXH3_initCustomSecret_scalar`

### Обработка блоков и вычислительные варианты

Семейство содержит шаги алгоритма для разных длин входа и наборов машинных инструкций.

- `hash\XXH128_mix32B`
- `hash\XXH3_128bits_internal`
- `hash\XXH3_64bits_internal`
- `hash\XXH3_accumulate_512_avx2`
- `hash\XXH3_accumulate_512_avx512`
- `hash\XXH3_accumulate_512_lasx`
- `hash\XXH3_accumulate_512_lsx`
- `hash\XXH3_accumulate_512_neon` — Обработать блоки данных средствами NEON или WASM SIMD128.
- `hash\XXH3_accumulate_512_rvv`
- `hash\XXH3_accumulate_512_scalar` — Обработать 64-байтный блок скалярными операциями.
- `hash\XXH3_accumulate_512_sse2`
- `hash\XXH3_accumulate_512_sve`
- `hash\XXH3_accumulate_512_vsx`
- `hash\XXH3_accumulate_sve`
- `hash\XXH3_consumeStripes` — Обработать большой блок данных для XXH3_update() и XXH3_digest_long().
- `hash\XXH3_hashLong_128b_default`
- `hash\XXH3_hashLong_128b_internal`
- `hash\XXH3_hashLong_128b_withSecret`
- `hash\XXH3_hashLong_128b_withSeed`
- `hash\XXH3_hashLong_128b_withSeed_internal`
- `hash\XXH3_hashLong_64b_default`
- `hash\XXH3_hashLong_64b_internal`
- `hash\XXH3_hashLong_64b_withSecret`
- `hash\XXH3_hashLong_64b_withSeed`
- `hash\XXH3_hashLong_64b_withSeed_internal`
- `hash\XXH3_hashLong_internal_loop`
- `hash\XXH3_len_0to16_128b`
- `hash\XXH3_len_0to16_64b`
- `hash\XXH3_len_129to240_128b`
- `hash\XXH3_len_129to240_64b`
- `hash\XXH3_len_17to128_128b`
- `hash\XXH3_len_17to128_64b`
- `hash\XXH3_len_1to3_128b`
- `hash\XXH3_len_1to3_64b`
- `hash\XXH3_len_4to8_128b`
- `hash\XXH3_len_4to8_64b`
- `hash\XXH3_len_9to16_128b`
- `hash\XXH3_len_9to16_64b`
- `hash\XXH3_mix16B`
- `hash\XXH3_mix2Accs`
- `hash\XXH3_scrambleAcc_avx2`
- `hash\XXH3_scrambleAcc_avx512`
- `hash\XXH3_scrambleAcc_lasx`
- `hash\XXH3_scrambleAcc_lsx`
- `hash\XXH3_scrambleAcc_neon`
- `hash\XXH3_scrambleAcc_rvv`
- `hash\XXH3_scrambleAcc_scalar` — Перемешать аккумуляторы после чтения большого блока.
- `hash\XXH3_scrambleAcc_sse2`
- `hash\XXH3_scrambleAcc_vsx`
- `hash\XXH_mult32to64` — Умножить 32-битные значения с получением 64-битного результата.
- `hash\XXH_mult32to64_add64`
- `hash\XXH_readBE32`
- `hash\XXH_readBE64`
- `hash\XXH_readLE32`
- `hash\XXH_readLE32_align`
- `hash\XXH_readLE64`
- `hash\XXH_readLE64_align`
- `hash\XXH_writeLE64`
- `hash\XXH3_initCustomSecret_avx2`
- `hash\XXH3_initCustomSecret_avx512`
- `hash\XXH3_initCustomSecret_sse2`

### XXH32

Это 32-битный вариант xxHash с однократным и потоковым интерфейсами.

- `hash\XXH32` — Вычислить 32-битный хеш данных алгоритмом xxHash32.
- `hash\XXH32_consumeLong` — Обработать блок данных алгоритмом XXH32().
- `hash\XXH32_digest` — Получить вычисленный хеш из состояния XXH32_state_t.
- `hash\XXH32_endian_align`
- `hash\XXH32_mergeAccs` — Объединить части аккумулятора XXH32().

<a id="example-capi_327485432ae5d732"></a>
#### Пример: `hash\XXH32`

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

[Пример на LMX](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.help.lmx#L57) · [Тест на LMX](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.help.lmx#L79)


### XXH64

Это 64-битный вариант xxHash; seed и последовательность байтов определяют результат.

- `hash\XXH64` — Вычислить 64-битный хеш данных алгоритмом xxHash64.
- `hash\XXH64_consumeLong` — Обработать блок данных алгоритмом XXH64().
- `hash\XXH64_digest` — Получить вычисленный хеш из состояния XXH64_state_t.
- `hash\XXH64_endian_align` — Вычислить XXH64().
- `hash\XXH64_mergeAccs` — Объединить части аккумулятора XXH64().

<a id="purpose-representation"></a>
## Представление и сравнение

Готовый хеш преобразуется в устойчивую байтовую запись или сравнивается с другим результатом того же формата.

- `hash\XXH128_canonicalFromHash` — Преобразовать XXH128_hash_t в XXH128_canonical_t с порядком байтов big-endian.
- `hash\XXH128_cmp`
- `hash\XXH128_hashFromCanonical` — Преобразовать XXH128_canonical_t в машинное представление XXH128_hash_t.
- `hash\XXH128_isEqual` — Проверить равенство двух значений XXH128_hash_t.
- `hash\XXH32_canonicalFromHash` — Преобразовать XXH32_hash_t в XXH32_canonical_t с порядком байтов big-endian.
- `hash\XXH32_hashFromCanonical` — Преобразовать XXH32_canonical_t в машинное представление XXH32_hash_t.
- `hash\XXH64_canonicalFromHash` — Преобразовать XXH64_hash_t в XXH64_canonical_t с порядком байтов big-endian.
- `hash\XXH64_hashFromCanonical` — Преобразовать XXH64_canonical_t в машинное представление XXH64_hash_t.


[Все группы операторов](../operators.ru.md)
