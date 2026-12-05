# Хеширование

Хеширование — библиотеки Apache APR-util, gb, SDL 3 и xxHash.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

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

| Аргументы | Назначение и применение |
| --- | --- |
| `statePtr`, `dst_state`, `src_state` | Состояние XXH32; копирование читает `src_state` и записывает `dst_state`, reset начинает новое вычисление. |
| `input`, `length` | Очередная порция входных байтов и её длина. |
| `seed`, `acc` | 32-битный `seed` и рабочие накопители, инициализируемые `initAccs`. |

- [`hash\XXH32_copyState`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1347) — Скопировать состояние XXH32_state_t.
- [`hash\XXH32_createState`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1360)
- [`hash\XXH32_freeState`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1398)
- [`hash\XXH32_initAccs`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1422) — Задать начальное состояние аккумулятора XXH32().
- [`hash\XXH32_reset`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1447) — Сбросить XXH32_state_t для вычисления нового хеша.
- [`hash\XXH32_update`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1460) — Добавить блок входных данных в вычисление с состоянием XXH32_state_t.

### XXH3: результаты 64 и 128 бит

Выберите размер результата и вариант seed или secret, затем используйте соответствующий интерфейс.

| Аргументы | Назначение и применение |
| --- | --- |
| `statePtr`, `state`, `dst_state`, `src_state` | Состояние потокового XXH3; reset начинает вычисление, update добавляет данные, copy читает источник и изменяет назначение. |
| `input`, `length`, `len` | Очередной входной диапазон и длина в байтах. |
| `seed`, `seed64`, `secret`, `secretSize` | 64-битный `seed` либо входной `secret` длиной не менее `XXH3_SECRET_SIZE_MIN` байт. После reset-with-`secret` его память сохраняют на всё время использования состояния. |
| `f_acc`, `f_scramble` | Функции накопления и перемешивания XXH3, выбирающие вычислительный вариант update. |

- [`hash\XXH3_128bits_reset`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1516) — Сбросить XXH3_state_t для вычисления нового хеша.
- [`hash\XXH3_128bits_reset_withSecret`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1528) — Сбросить XXH3_state_t с секретными данными для вычисления нового хеша.
- [`hash\XXH3_128bits_reset_withSecretandSeed`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1542) — Сбросить XXH3_state_t с секретными данными для вычисления нового хеша.
- [`hash\XXH3_128bits_reset_withSeed`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1557) — Сбросить XXH3_state_t с 64-битным начальным значением seed для вычисления нового хеша.
- [`hash\XXH3_128bits_update`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1570) — Добавить блок входных данных в вычисление с состоянием XXH3_state_t.
- [`hash\XXH3_64bits_reset`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1671) — Сбросить XXH3_state_t для вычисления нового хеша.
- [`hash\XXH3_64bits_reset_withSecret`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1683) — Сбросить XXH3_state_t с секретными данными для вычисления нового хеша.
- [`hash\XXH3_64bits_reset_withSecretandSeed`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1697) — Сбросить XXH3_state_t с секретными данными для вычисления нового хеша.
- [`hash\XXH3_64bits_reset_withSeed`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1712) — Сбросить XXH3_state_t с 64-битным начальным значением seed для вычисления нового хеша.
- [`hash\XXH3_64bits_update`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1725) — Добавить блок входных данных в вычисление с состоянием XXH3_state_t.
- [`hash\XXH3_copyState`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1972) — Скопировать состояние XXH3_state_t.
- [`hash\XXH3_createState`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1985)
- [`hash\XXH3_freeState`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2010)
- [`hash\XXH3_update`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2654)
- [`hash\XXH3_update_regular`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2670)

### XXH64

Это 64-битный вариант xxHash; seed и последовательность байтов определяют результат.

| Аргументы | Назначение и применение |
| --- | --- |
| `statePtr`, `dst_state`, `src_state` | Состояние XXH64; копирование читает `src_state` и записывает `dst_state`, reset начинает новое вычисление. |
| `input`, `length` | Очередная порция входных байтов и её длина. |
| `seed`, `acc` | 64-битный `seed` и рабочие накопители, инициализируемые `initAccs`. |
| `hash`, `ptr`, `len`, `align` | В `finalize` — частичный хеш, хвост входа, его длина в байтах и признак выравнивания памяти. |

- [`hash\XXH64_copyState`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2726) — Скопировать состояние XXH64_state_t.
- [`hash\XXH64_createState`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2739)
- [`hash\XXH64_finalize`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2777) — Обработать последние 0–31 байт по указателю ptr.
- [`hash\XXH64_freeState`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2792)
- [`hash\XXH64_initAccs`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2816) — Задать начальное состояние аккумулятора XXH64().
- [`hash\XXH64_reset`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2841) — Сбросить XXH64_state_t для вычисления нового хеша.
- [`hash\XXH64_update`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2854) — Добавить блок входных данных в вычисление с состоянием XXH64_state_t.

### Контрольные суммы и представление результата

Вспомогательные операции вычисляют контрольное значение или переводят готовый результат в нужное представление.

| Аргументы | Назначение и применение |
| --- | --- |
| `context` | Состояние MD4, MD5 или SHA-1: init подготавливает его, update добавляет очередную порцию, final завершает вычисление. |
| `input`, `inputLen` | Входные байты и их количество; SHA-1 `update_binary` читает их без преобразования кодировки. |
| `digest` | Выход хеша: 16 байт для MD4/MD5, 20 байт для SHA-1. |
| `xlate` | Подготовленное преобразование кодировки, связываемое с контекстом MD4. |

- [`hash\apr_md4_final`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5039)
- [`hash\apr_md4_init`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5052)
- [`hash\apr_md4_update`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5077) — Обновить состояние MD4 по блоку данных.
- [`hash\apr_md5_final`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5120)
- [`hash\apr_md5_init`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5133)
- [`hash\apr_md5_update`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5158) — Обновить состояние MD5 по блоку данных.
- [`hash\apr_sha1_final`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6374) — Завершить вычисление хеша SHA.
- [`hash\apr_sha1_init`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6387) — Инициализировать вычисление хеша SHA.
- [`hash\apr_sha1_update`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6399) — Обновить вычисляемый хеш SHA.
- [`hash\apr_sha1_update_binary`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6413) — Обновить вычисляемый хеш SHA двоичными данными.
- [`hash\apr_md4_set_xlate`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5064)

<a id="purpose-hashes"></a>
## Вычисление хеша

Однократные функции принимают весь вход. Вспомогательные шаги и варианты под наборы инструкций сгруппированы отдельно.

### Контрольные суммы и представление результата

Вспомогательные операции вычисляют контрольное значение или переводят готовый результат в нужное представление.

| Аргументы | Назначение и применение |
| --- | --- |
| `data`, `input`, `src`, `len`, `inputLen`, `crc`, `seed` | Входные данные и длина в байтах. `crc` — начальное/предыдущее значение `crc`; `seed` — начальное значение MurmurHash. |
| `digest`, `context`, `xlate` | `digest` получает 16 байт MD4/MD5; `context/xlate` связывают состояние MD5 с преобразованием кодировки. |
| `pw`, `password`, `passwd`, `clear`, `hash` | Входной пароль; `hash` в `password_validate` — сохранённое кодированное значение. `sha1_base64` читает `len` байт из `clear`. |
| `salt`, `salt_len`, `count`, `result`, `nbytes`, `out`, `out_len` | `salt` и выход кодированного пароля. Для bcrypt `count` — параметр стоимости 4…31, `salt_len ≥ 16`, `out_len ≥ 61` байт. `nbytes` — ёмкость результата MD5; SipHash-auth пишет в `out` 8 байт. |
| `key`, `c`, `d` | 16-байтовый ключ SipHash; числа раундов сжатия и финализации. Варианты 24/48 фиксируют эти числа. |
| `ptr`, `a`, `b`, `lhs`, `rhs`, `acc`, `val` | Исходный адрес и векторные значения для вспомогательных инструкций xxHash; multiply-accumulate прибавляет произведения к значению `acc`, `revb` переставляет байты вектора `val`. |
| `v64`, `shift` | 64-битное значение и число битов: `xorshift64` возвращает `v64 XOR (v64 >> shift)`. |

- [`hash\SDL_crc16`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57355) — Вычислить CRC-16.
- [`hash\SDL_crc32`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57369) — Вычислить CRC-32.
- [`hash\SDL_murmur3_32`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57941) — Вычислить 32-битный MurmurHash3 для блока данных.
- [`hash\XXH_vec_loadu`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2969) — Загрузить невыровненный вектор и переставить байты на системах big-endian.
- [`hash\XXH_vec_mule`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2981)
- [`hash\XXH_vec_mulo`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2994)
- [`hash\XXH_vec_revb`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L3007) — Развернуть порядок байтов в каждом из двух 64-битных элементов вектора.
- [`hash\XXH_versionNumber`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L3019) — Получить версию xxHash.
- [`hash\XXH_vld1q_u64`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L3030)
- [`hash\XXH_vmlal_high_u32`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L3042)
- [`hash\XXH_vmlal_low_u32`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L3056)
- [`hash\XXH_xorshift64`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L3083) — Выполнить XOR 64-битного значения с его копией, сдвинутой вправо на shift битов; 0 ≤ shift < 64.
- [`hash\apr_bcrypt_encode`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L2922) — Закодировать пароль алгоритмом bcrypt.
- [`hash\apr_md5`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5091) — Вычислить MD5 за один вызов.
- [`hash\apr_md5_encode`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5105) — Закодировать пароль алгоритмом MD5.
- [`hash\apr_md5_set_xlate`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5145)
- [`hash\apr_password_validate`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5525) — Проверить хеш пароля MD5, bcrypt или SHA-1. Хеши crypt поддерживаются только на платформах с crypt(3).
- [`hash\apr_sha1_base64`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6360) — Закодировать пароль алгоритмом SHA-1 в формате, совместимом с файлами паролей Netscape и LDAP.
- [`hash\apr_siphash`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6427) — Вычислить 64-битный SipHash-c-d сообщения со 128-битным секретным ключом.
- [`hash\apr_siphash24`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6443) — Вычислить 64-битный SipHash-2-4 сообщения со 128-битным секретным ключом.
- [`hash\apr_siphash24_auth`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6457) — Вычислить 64-битный SipHash-2-4 сообщения со 128-битным секретным ключом и записать в буфер с порядком байтов little-endian; выравнивание не требуется. Результат пригоден как MAC.
- [`hash\apr_siphash48`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6472) — Вычислить 64-битный SipHash-4-8 сообщения со 128-битным секретным ключом.
- [`hash\apr_siphash48_auth`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6486) — Вычислить 64-битный SipHash-4-8 сообщения со 128-битным секретным ключом и записать в буфер с порядком байтов little-endian; выравнивание не требуется. Результат пригоден как MAC.
- [`hash\apr_siphash_auth`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6501) — Вычислить 64-битный SipHash-c-d сообщения со 128-битным секретным ключом и записать в буфер с порядком байтов little-endian; выравнивание не требуется. Результат пригоден как MAC.
- [`hash\gb_adler32`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L2655)
- [`hash\gb_crc32`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3528)
- [`hash\gb_crc64`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3541)
- [`hash\gb_fnv32`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4024)
- [`hash\gb_fnv32a`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4037)
- [`hash\gb_fnv64`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4050)
- [`hash\gb_fnv64a`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4063)
- [`hash\gb_murmur32`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4427)
- [`hash\gb_murmur32_seed`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4440)
- [`hash\gb_murmur64`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4454)
- [`hash\gb_murmur64_seed`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4467)
- [`hash\apr_md4`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5025)

### XXH3: результаты 64 и 128 бит

Выберите размер результата и вариант seed или secret, затем используйте соответствующий интерфейс.

| Аргументы | Назначение и применение |
| --- | --- |
| `data`, `input`, `len`, `length` | Входные байты и их длина для однопроходного XXH3. |
| `state`, `statePtr`, `acc` | Готовое состояние для digest; `digest_long` записывает рабочие накопители в `acc`, не изменяя исходное состояние. |
| `seed`, `seed64`, `secret`, `secretSize` | 64-битный `seed`, входной `secret` и его размер в байтах. Для публичных with-`secret` нужен размер не менее `XXH3_SECRET_SIZE_MIN`. |
| `secretBuffer`, `customSeed`, `customSeedSize`, `customSecret` | Выходной `secret` и исходные байты для его получения. `generateSecret` пишет `secretSize` байт; варианты from-`seed`/init-custom-`secret` заполняют `XXH_SECRET_DEFAULT_SIZE` байт. |
| `dst`, `h128` | `combine16` изменяет 16 байт `dst`: XOR с двумя 64-битными половинами `h128` в little-endian представлении. |
| `lane` | Индекс изменяемого 64-битного накопителя для scalar-round/scramble; накопители и входной блок состоят из 8 элементов. |

- [`hash\XXH128`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1224) — Вычислить 128-битный хеш данных алгоритмом XXH3.
- [`hash\XXH3_128bits`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1474) — Вычислить 128-битный XXH3 без начального значения seed.
- [`hash\XXH3_128bits_digest`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1487) — Получить вычисленный 128-битный XXH3 из состояния XXH3_state_t.
- [`hash\XXH3_128bits_withSecret`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1584) — Вычислить 128-битный XXH3 с пользовательским секретом.
- [`hash\XXH3_128bits_withSecretandSeed`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1599) — Вычислить 128-битный XXH3 с начальным значением seed.
- [`hash\XXH3_128bits_withSeed`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1615) — Вычислить 128-битный XXH3 с начальным значением seed.
- [`hash\XXH3_64bits`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1629) — Вычислить 64-битный XXH3 без начального значения seed.
- [`hash\XXH3_64bits_digest`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1642) — Получить вычисленный 64-битный XXH3 из состояния XXH3_state_t.
- [`hash\XXH3_64bits_withSecret`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1739) — Вычислить 64-битный XXH3 с пользовательским секретом.
- [`hash\XXH3_64bits_withSecretandSeed`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1754) — Вычислить 64- или 128-битный XXH3 с начальным значением seed.
- [`hash\XXH3_64bits_withSeed`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1770) — Вычислить 64-битный XXH3 с начальным значением seed.
- [`hash\XXH3_combine16`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1939)
- [`hash\XXH3_digest_long`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1996)
- [`hash\XXH3_generateSecret`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2022) — Получить секрет с высокой энтропией из пользовательских данных customSeed.
- [`hash\XXH3_generateSecret_fromSeed`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2037) — Получить такой же секрет, какой используют варианты _withSeed().
- [`hash\XXH3_scalarRound`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2508)
- [`hash\XXH3_scalarScrambleRound`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2523)
- [`hash\XXH3_initCustomSecret_rvv`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2258)
- [`hash\XXH3_initCustomSecret_scalar`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2271)

### Обработка блоков и вычислительные варианты

Семейство содержит шаги алгоритма для разных длин входа и наборов машинных инструкций.

| Аргументы | Назначение и применение |
| --- | --- |
| `input`, `input_1`, `input_2`, `len` | Входные байты и длина. `mix16B` читает 16 байт, `mix32B` — по 16 байт из двух входов; accumulate-512 обрабатывает полосу 64 байта. |
| `acc` | Рабочие накопители: у XXH3 accumulate/scramble — 8 изменяемых 64-битных элементов; у числового `mult32to64_add64` — прибавляемое 64-битное значение. |
| `secret`, `secretLen`, `secretSize`, `secretLimit`, `seed`, `seed64`, `customSecret` | Входной `secret`, его длина и смещение последней полосы в нём; `seed` — 64 бита. `initCustomSecret` записывает `XXH_SECRET_DEFAULT_SIZE` байт в `customSecret`. |
| `nbStripes`, `nbStripesPerBlock`, `nbStripesSoFarPtr` | Число 64-байтовых полос, число полос в блоке и изменяемый счётчик полос текущего блока. |
| `f_acc`, `f_scramble`, `f_initSec`, `f_hashLong`, `f_hl128` | Выбранные функции накопления, перемешивания, построения `secret` и обработки длинного входа с результатом 64/128 бит. |
| `memPtr`, `ptr`, `align`, `dst`, `v64` | Адрес чтения 32/64-битного слова и режим выравнивания; `writeLE64` записывает `v64` в 8 байт по адресу `dst` в little-endian порядке. |
| `x`, `y`, `lhs`, `rhs` | Числовые множители для получения 64-битного произведения 32-битных значений. |

- [`hash\XXH128_mix32B`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1289)
- [`hash\XXH3_128bits_internal`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1499)
- [`hash\XXH3_64bits_internal`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1654)
- [`hash\XXH3_accumulate_512_avx2`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1784)
- [`hash\XXH3_accumulate_512_avx512`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1798)
- [`hash\XXH3_accumulate_512_lasx`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1812)
- [`hash\XXH3_accumulate_512_lsx`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1826)
- [`hash\XXH3_accumulate_512_neon`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1840) — Обработать блоки данных средствами NEON или WASM SIMD128.
- [`hash\XXH3_accumulate_512_rvv`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1854)
- [`hash\XXH3_accumulate_512_scalar`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1868) — Обработать 64-байтный блок скалярными операциями.
- [`hash\XXH3_accumulate_512_sse2`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1882)
- [`hash\XXH3_accumulate_512_sve`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1896)
- [`hash\XXH3_accumulate_512_vsx`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1910)
- [`hash\XXH3_accumulate_sve`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1924)
- [`hash\XXH3_consumeStripes`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1952) — Обработать большой блок данных для XXH3_update() и XXH3_digest_long().
- [`hash\XXH3_hashLong_128b_default`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2050)
- [`hash\XXH3_hashLong_128b_internal`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2066)
- [`hash\XXH3_hashLong_128b_withSecret`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2083)
- [`hash\XXH3_hashLong_128b_withSeed`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2099)
- [`hash\XXH3_hashLong_128b_withSeed_internal`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2115)
- [`hash\XXH3_hashLong_64b_default`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2132)
- [`hash\XXH3_hashLong_64b_internal`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2148)
- [`hash\XXH3_hashLong_64b_withSecret`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2165)
- [`hash\XXH3_hashLong_64b_withSeed`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2181)
- [`hash\XXH3_hashLong_64b_withSeed_internal`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2197)
- [`hash\XXH3_hashLong_internal_loop`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2214)
- [`hash\XXH3_len_0to16_128b`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2297)
- [`hash\XXH3_len_0to16_64b`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2312)
- [`hash\XXH3_len_129to240_128b`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2327)
- [`hash\XXH3_len_129to240_64b`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2343)
- [`hash\XXH3_len_17to128_128b`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2359)
- [`hash\XXH3_len_17to128_64b`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2375)
- [`hash\XXH3_len_1to3_128b`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2391)
- [`hash\XXH3_len_1to3_64b`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2406)
- [`hash\XXH3_len_4to8_128b`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2421)
- [`hash\XXH3_len_4to8_64b`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2436)
- [`hash\XXH3_len_9to16_128b`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2451)
- [`hash\XXH3_len_9to16_64b`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2466)
- [`hash\XXH3_mix16B`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2481)
- [`hash\XXH3_mix2Accs`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2495)
- [`hash\XXH3_scrambleAcc_avx2`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2537)
- [`hash\XXH3_scrambleAcc_avx512`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2550)
- [`hash\XXH3_scrambleAcc_lasx`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2563)
- [`hash\XXH3_scrambleAcc_lsx`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2576)
- [`hash\XXH3_scrambleAcc_neon`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2589)
- [`hash\XXH3_scrambleAcc_rvv`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2602)
- [`hash\XXH3_scrambleAcc_scalar`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2615) — Перемешать аккумуляторы после чтения большого блока.
- [`hash\XXH3_scrambleAcc_sse2`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2628)
- [`hash\XXH3_scrambleAcc_vsx`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2641)
- [`hash\XXH_mult32to64`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2868) — Умножить 32-битные значения с получением 64-битного результата.
- [`hash\XXH_mult32to64_add64`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2881)
- [`hash\XXH_readBE32`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2895)
- [`hash\XXH_readBE64`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2907)
- [`hash\XXH_readLE32`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2919)
- [`hash\XXH_readLE32_align`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2931)
- [`hash\XXH_readLE64`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2944)
- [`hash\XXH_readLE64_align`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2956)
- [`hash\XXH_writeLE64`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L3070)
- [`hash\XXH3_initCustomSecret_avx2`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2232)
- [`hash\XXH3_initCustomSecret_avx512`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2245)
- [`hash\XXH3_initCustomSecret_sse2`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2284)

### XXH32

Это 32-битный вариант xxHash с однократным и потоковым интерфейсами.

| Аргументы | Назначение и применение |
| --- | --- |
| `input`, `length`, `len` | Входные байты и длина диапазона. |
| `seed` | Начальное 32-битное значение хеша. |
| `statePtr` | Готовое потоковое состояние, из которого digest получает итоговый хеш. |
| `acc`, `align` | Четыре 32-битных накопителя и режим выравнивания входа. `consumeLong` обновляет накопители, `mergeAccs` объединяет их. |

- [`hash\XXH32`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1305) — Вычислить 32-битный хеш данных алгоритмом xxHash32.
- [`hash\XXH32_consumeLong`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1332) — Обработать блок данных алгоритмом XXH32().
- [`hash\XXH32_digest`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1371) — Получить вычисленный хеш из состояния XXH32_state_t.
- [`hash\XXH32_endian_align`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1383)
- [`hash\XXH32_mergeAccs`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1435) — Объединить части аккумулятора XXH32().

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

| Аргументы | Назначение и применение |
| --- | --- |
| `input`, `length`, `len` | Входные байты и длина диапазона. |
| `seed` | Начальное 64-битное значение хеша. |
| `statePtr` | Готовое потоковое состояние, из которого digest получает итоговый хеш. |
| `acc`, `align` | Четыре 64-битных накопителя и режим выравнивания входа. `consumeLong` обновляет накопители, `mergeAccs` объединяет их. |

- [`hash\XXH64`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2684) — Вычислить 64-битный хеш данных алгоритмом xxHash64.
- [`hash\XXH64_consumeLong`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2711) — Обработать блок данных алгоритмом XXH64().
- [`hash\XXH64_digest`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2750) — Получить вычисленный хеш из состояния XXH64_state_t.
- [`hash\XXH64_endian_align`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2762) — Вычислить XXH64().
- [`hash\XXH64_mergeAccs`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2829) — Объединить части аккумулятора XXH64().

<a id="purpose-representation"></a>
## Представление и сравнение

Готовый хеш преобразуется в устойчивую байтовую запись или сравнивается с другим результатом того же формата.

| Аргументы | Назначение и применение |
| --- | --- |
| `hash`, `dst`, `src` | Числовой хеш и каноническое big-endian представление размером 4/8/16 байт для XXH32/64/128. `canonicalFromHash` записывает `dst`, `hashFromCanonical` читает `src`. |
| `h128_1`, `h128_2`, `h1`, `h2` | Два 128-битных хеша: `cmp` получает адреса и возвращает порядок, `isEqual` получает значения и проверяет равенство. |

- [`hash\XXH128_canonicalFromHash`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1238) — Преобразовать XXH128_hash_t в XXH128_canonical_t с порядком байтов big-endian.
- [`hash\XXH128_cmp`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1251)
- [`hash\XXH128_hashFromCanonical`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1264) — Преобразовать XXH128_canonical_t в машинное представление XXH128_hash_t.
- [`hash\XXH128_isEqual`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1276) — Проверить равенство двух значений XXH128_hash_t.
- [`hash\XXH32_canonicalFromHash`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1319) — Преобразовать XXH32_hash_t в XXH32_canonical_t с порядком байтов big-endian.
- [`hash\XXH32_hashFromCanonical`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1410) — Преобразовать XXH32_canonical_t в машинное представление XXH32_hash_t.
- [`hash\XXH64_canonicalFromHash`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2698) — Преобразовать XXH64_hash_t в XXH64_canonical_t с порядком байтов big-endian.
- [`hash\XXH64_hashFromCanonical`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2804) — Преобразовать XXH64_canonical_t в машинное представление XXH64_hash_t.


[Все группы операторов](../operators.ru.md)
