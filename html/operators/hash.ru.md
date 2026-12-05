# Хеширование

Хеширование — библиотеки Apache APR-util, gb, SDL 3 и xxHash.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `hash`.

Хеш удобно использовать как короткий ключ для поиска и сравнения данных. Однократная форма обрабатывает готовый массив; потоковая инициализирует состояние, принимает части через update и выдаёт итог через final или digest. Варианты с seed включают это начальное значение в вычисление.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/hash.lm2#L500) | Память, строки, контейнеры, файлы и системные службы. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/hash.lm2#L6) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/hash.lm2#L687) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |
| xxHash | [Справка](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/hash.lm2#L755) | Быстрые некриптографические контрольные суммы для воспроизводимого хеширования явных диапазонов байтов. |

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

- [`hash\XXH32_copyState`](../../docs/core_catalog/bindings/hash.lm2#L3298) — Скопировать состояние XXH32_state_t.
- [`hash\XXH32_createState`](../../docs/core_catalog/bindings/hash.lm2#L3299)
- [`hash\XXH32_freeState`](../../docs/core_catalog/bindings/hash.lm2#L3302)
- [`hash\XXH32_initAccs`](../../docs/core_catalog/bindings/hash.lm2#L3304) — Задать начальное состояние аккумулятора XXH32().
- [`hash\XXH32_reset`](../../docs/core_catalog/bindings/hash.lm2#L3306) — Сбросить XXH32_state_t для вычисления нового хеша.
- [`hash\XXH32_update`](../../docs/core_catalog/bindings/hash.lm2#L3307) — Добавить блок входных данных в вычисление с состоянием XXH32_state_t.

### XXH3: результаты 64 и 128 бит

Выберите размер результата и вариант seed или secret, затем используйте соответствующий интерфейс.

| Аргументы | Назначение и применение |
| --- | --- |
| `statePtr`, `state`, `dst_state`, `src_state` | Состояние потокового XXH3; reset начинает вычисление, update добавляет данные, copy читает источник и изменяет назначение. |
| `input`, `length`, `len` | Очередной входной диапазон и длина в байтах. |
| `seed`, `seed64`, `secret`, `secretSize` | 64-битный `seed` либо входной `secret` длиной не менее `XXH3_SECRET_SIZE_MIN` байт. После reset-with-`secret` его память сохраняют на всё время использования состояния. |
| `f_acc`, `f_scramble` | Функции накопления и перемешивания XXH3, выбирающие вычислительный вариант update. |

- [`hash\XXH3_128bits_reset`](../../docs/core_catalog/bindings/hash.lm2#L3311) — Сбросить XXH3_state_t для вычисления нового хеша.
- [`hash\XXH3_128bits_reset_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L3312) — Сбросить XXH3_state_t с секретными данными для вычисления нового хеша.
- [`hash\XXH3_128bits_reset_withSecretandSeed`](../../docs/core_catalog/bindings/hash.lm2#L3313) — Сбросить XXH3_state_t с секретными данными для вычисления нового хеша.
- [`hash\XXH3_128bits_reset_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L3314) — Сбросить XXH3_state_t с 64-битным начальным значением seed для вычисления нового хеша.
- [`hash\XXH3_128bits_update`](../../docs/core_catalog/bindings/hash.lm2#L3315) — Добавить блок входных данных в вычисление с состоянием XXH3_state_t.
- [`hash\XXH3_64bits_reset`](../../docs/core_catalog/bindings/hash.lm2#L3322) — Сбросить XXH3_state_t для вычисления нового хеша.
- [`hash\XXH3_64bits_reset_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L3323) — Сбросить XXH3_state_t с секретными данными для вычисления нового хеша.
- [`hash\XXH3_64bits_reset_withSecretandSeed`](../../docs/core_catalog/bindings/hash.lm2#L3324) — Сбросить XXH3_state_t с секретными данными для вычисления нового хеша.
- [`hash\XXH3_64bits_reset_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L3325) — Сбросить XXH3_state_t с 64-битным начальным значением seed для вычисления нового хеша.
- [`hash\XXH3_64bits_update`](../../docs/core_catalog/bindings/hash.lm2#L3326) — Добавить блок входных данных в вычисление с состоянием XXH3_state_t.
- [`hash\XXH3_copyState`](../../docs/core_catalog/bindings/hash.lm2#L3343) — Скопировать состояние XXH3_state_t.
- [`hash\XXH3_createState`](../../docs/core_catalog/bindings/hash.lm2#L3344)
- [`hash\XXH3_freeState`](../../docs/core_catalog/bindings/hash.lm2#L3346)
- [`hash\XXH3_update`](../../docs/core_catalog/bindings/hash.lm2#L3390)
- [`hash\XXH3_update_regular`](../../docs/core_catalog/bindings/hash.lm2#L3391)

### XXH64

Это 64-битный вариант xxHash; seed и последовательность байтов определяют результат.

| Аргументы | Назначение и применение |
| --- | --- |
| `statePtr`, `dst_state`, `src_state` | Состояние XXH64; копирование читает `src_state` и записывает `dst_state`, reset начинает новое вычисление. |
| `input`, `length` | Очередная порция входных байтов и её длина. |
| `seed`, `acc` | 64-битный `seed` и рабочие накопители, инициализируемые `initAccs`. |
| `hash`, `ptr`, `len`, `align` | В `finalize` — частичный хеш, хвост входа, его длина в байтах и признак выравнивания памяти. |

- [`hash\XXH64_copyState`](../../docs/core_catalog/bindings/hash.lm2#L3395) — Скопировать состояние XXH64_state_t.
- [`hash\XXH64_createState`](../../docs/core_catalog/bindings/hash.lm2#L3396)
- [`hash\XXH64_finalize`](../../docs/core_catalog/bindings/hash.lm2#L3399) — Обработать последние 0–31 байт по указателю ptr.
- [`hash\XXH64_freeState`](../../docs/core_catalog/bindings/hash.lm2#L3400)
- [`hash\XXH64_initAccs`](../../docs/core_catalog/bindings/hash.lm2#L3402) — Задать начальное состояние аккумулятора XXH64().
- [`hash\XXH64_reset`](../../docs/core_catalog/bindings/hash.lm2#L3404) — Сбросить XXH64_state_t для вычисления нового хеша.
- [`hash\XXH64_update`](../../docs/core_catalog/bindings/hash.lm2#L3405) — Добавить блок входных данных в вычисление с состоянием XXH64_state_t.

### Контрольные суммы и представление результата

Вспомогательные операции вычисляют контрольное значение или переводят готовый результат в нужное представление.

| Аргументы | Назначение и применение |
| --- | --- |
| `context` | Состояние MD4, MD5 или SHA-1: init подготавливает его, update добавляет очередную порцию, final завершает вычисление. |
| `input`, `inputLen` | Входные байты и их количество; SHA-1 `update_binary` читает их без преобразования кодировки. |
| `digest` | Выход хеша: 16 байт для MD4/MD5, 20 байт для SHA-1. |
| `xlate` | Подготовленное преобразование кодировки, связываемое с контекстом MD4. |

- [`hash\md4_final`](../../docs/core_catalog/bindings/hash.lm2#L3434)
- [`hash\md4_init`](../../docs/core_catalog/bindings/hash.lm2#L3435)
- [`hash\md4_update`](../../docs/core_catalog/bindings/hash.lm2#L3437) — Обновить состояние MD4 по блоку данных.
- [`hash\md5_final`](../../docs/core_catalog/bindings/hash.lm2#L3440)
- [`hash\md5_init`](../../docs/core_catalog/bindings/hash.lm2#L3441)
- [`hash\md5_update`](../../docs/core_catalog/bindings/hash.lm2#L3443) — Обновить состояние MD5 по блоку данных.
- [`hash\sha1_final`](../../docs/core_catalog/bindings/hash.lm2#L3451) — Завершить вычисление хеша SHA.
- [`hash\sha1_init`](../../docs/core_catalog/bindings/hash.lm2#L3452) — Инициализировать вычисление хеша SHA.
- [`hash\sha1_update`](../../docs/core_catalog/bindings/hash.lm2#L3453) — Обновить вычисляемый хеш SHA.
- [`hash\sha1_update_binary`](../../docs/core_catalog/bindings/hash.lm2#L3454) — Обновить вычисляемый хеш SHA двоичными данными.
- [`hash\md4_set_xlate`](../../docs/core_catalog/bindings/hash.lm2#L3436)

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

- [`hash\crc16`](../../docs/core_catalog/bindings/hash.lm2#L3426) — Вычислить CRC-16.
- [`hash\sdl\crc32`](../../docs/core_catalog/bindings/hash.lm2#L753) — Вычислить CRC-32.
- [`hash\murmur3_32`](../../docs/core_catalog/bindings/hash.lm2#L3446) — Вычислить 32-битный MurmurHash3 для блока данных.
- [`hash\XXH_vec_loadu`](../../docs/core_catalog/bindings/hash.lm2#L3414) — Загрузить невыровненный вектор и переставить байты на системах big-endian.
- [`hash\XXH_vec_mule`](../../docs/core_catalog/bindings/hash.lm2#L3415)
- [`hash\XXH_vec_mulo`](../../docs/core_catalog/bindings/hash.lm2#L3416)
- [`hash\XXH_vec_revb`](../../docs/core_catalog/bindings/hash.lm2#L3417) — Развернуть порядок байтов в каждом из двух 64-битных элементов вектора.
- [`hash\XXH_versionNumber`](../../docs/core_catalog/bindings/hash.lm2#L3418) — Получить версию xxHash.
- [`hash\XXH_vld1q_u64`](../../docs/core_catalog/bindings/hash.lm2#L3419)
- [`hash\XXH_vmlal_high_u32`](../../docs/core_catalog/bindings/hash.lm2#L3420)
- [`hash\XXH_vmlal_low_u32`](../../docs/core_catalog/bindings/hash.lm2#L3421)
- [`hash\XXH_xorshift64`](../../docs/core_catalog/bindings/hash.lm2#L3423) — Выполнить XOR 64-битного значения с его копией, сдвинутой вправо на shift битов; 0 ≤ shift < 64.
- [`hash\bcrypt_encode`](../../docs/core_catalog/bindings/hash.lm2#L3425) — Закодировать пароль алгоритмом bcrypt.
- [`hash\md5`](../../docs/core_catalog/bindings/hash.lm2#L3438) — Вычислить MD5 за один вызов.
- [`hash\md5_encode`](../../docs/core_catalog/bindings/hash.lm2#L3439) — Закодировать пароль алгоритмом MD5.
- [`hash\md5_set_xlate`](../../docs/core_catalog/bindings/hash.lm2#L3442)
- [`hash\password_validate`](../../docs/core_catalog/bindings/hash.lm2#L3449) — Проверить хеш пароля MD5, bcrypt или SHA-1. Хеши crypt поддерживаются только на платформах с crypt(3).
- [`hash\sha1_base64`](../../docs/core_catalog/bindings/hash.lm2#L3450) — Закодировать пароль алгоритмом SHA-1 в формате, совместимом с файлами паролей Netscape и LDAP.
- [`hash\siphash`](../../docs/core_catalog/bindings/hash.lm2#L3455) — Вычислить 64-битный SipHash-c-d сообщения со 128-битным секретным ключом.
- [`hash\siphash24`](../../docs/core_catalog/bindings/hash.lm2#L3456) — Вычислить 64-битный SipHash-2-4 сообщения со 128-битным секретным ключом.
- [`hash\siphash24_auth`](../../docs/core_catalog/bindings/hash.lm2#L3457) — Вычислить 64-битный SipHash-2-4 сообщения со 128-битным секретным ключом и записать в буфер с порядком байтов little-endian; выравнивание не требуется. Результат пригоден как MAC.
- [`hash\siphash48`](../../docs/core_catalog/bindings/hash.lm2#L3458) — Вычислить 64-битный SipHash-4-8 сообщения со 128-битным секретным ключом.
- [`hash\siphash48_auth`](../../docs/core_catalog/bindings/hash.lm2#L3459) — Вычислить 64-битный SipHash-4-8 сообщения со 128-битным секретным ключом и записать в буфер с порядком байтов little-endian; выравнивание не требуется. Результат пригоден как MAC.
- [`hash\siphash_auth`](../../docs/core_catalog/bindings/hash.lm2#L3460) — Вычислить 64-битный SipHash-c-d сообщения со 128-битным секретным ключом и записать в буфер с порядком байтов little-endian; выравнивание не требуется. Результат пригоден как MAC.
- [`hash\adler32`](../../docs/core_catalog/bindings/hash.lm2#L3424)
- [`hash\crc32`](../../docs/core_catalog/bindings/hash.lm2#L3427)
- [`hash\crc64`](../../docs/core_catalog/bindings/hash.lm2#L3428)
- [`hash\fnv32`](../../docs/core_catalog/bindings/hash.lm2#L3429)
- [`hash\fnv32a`](../../docs/core_catalog/bindings/hash.lm2#L3430)
- [`hash\fnv64`](../../docs/core_catalog/bindings/hash.lm2#L3431)
- [`hash\fnv64a`](../../docs/core_catalog/bindings/hash.lm2#L3432)
- [`hash\murmur32`](../../docs/core_catalog/bindings/hash.lm2#L3444)
- [`hash\murmur32_seed`](../../docs/core_catalog/bindings/hash.lm2#L3445)
- [`hash\murmur64`](../../docs/core_catalog/bindings/hash.lm2#L3447)
- [`hash\murmur64_seed`](../../docs/core_catalog/bindings/hash.lm2#L3448)
- [`hash\md4`](../../docs/core_catalog/bindings/hash.lm2#L3433)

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

- [`hash\XXH128`](../../docs/core_catalog/bindings/hash.lm2#L3289) — Вычислить 128-битный хеш данных алгоритмом XXH3.
- [`hash\XXH3_128bits`](../../docs/core_catalog/bindings/hash.lm2#L3308) — Вычислить 128-битный XXH3 без начального значения seed.
- [`hash\XXH3_128bits_digest`](../../docs/core_catalog/bindings/hash.lm2#L3309) — Получить вычисленный 128-битный XXH3 из состояния XXH3_state_t.
- [`hash\XXH3_128bits_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L3316) — Вычислить 128-битный XXH3 с пользовательским секретом.
- [`hash\XXH3_128bits_withSecretandSeed`](../../docs/core_catalog/bindings/hash.lm2#L3317) — Вычислить 128-битный XXH3 с начальным значением seed.
- [`hash\XXH3_128bits_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L3318) — Вычислить 128-битный XXH3 с начальным значением seed.
- [`hash\XXH3_64bits`](../../docs/core_catalog/bindings/hash.lm2#L3319) — Вычислить 64-битный XXH3 без начального значения seed.
- [`hash\XXH3_64bits_digest`](../../docs/core_catalog/bindings/hash.lm2#L3320) — Получить вычисленный 64-битный XXH3 из состояния XXH3_state_t.
- [`hash\XXH3_64bits_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L3327) — Вычислить 64-битный XXH3 с пользовательским секретом.
- [`hash\XXH3_64bits_withSecretandSeed`](../../docs/core_catalog/bindings/hash.lm2#L3328) — Вычислить 64- или 128-битный XXH3 с начальным значением seed.
- [`hash\XXH3_64bits_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L3329) — Вычислить 64-битный XXH3 с начальным значением seed.
- [`hash\XXH3_combine16`](../../docs/core_catalog/bindings/hash.lm2#L3341)
- [`hash\XXH3_digest_long`](../../docs/core_catalog/bindings/hash.lm2#L3345)
- [`hash\XXH3_generateSecret`](../../docs/core_catalog/bindings/hash.lm2#L3347) — Получить секрет с высокой энтропией из пользовательских данных customSeed.
- [`hash\XXH3_generateSecret_fromSeed`](../../docs/core_catalog/bindings/hash.lm2#L3348) — Получить такой же секрет, какой используют варианты _withSeed().
- [`hash\XXH3_scalarRound`](../../docs/core_catalog/bindings/hash.lm2#L3379)
- [`hash\XXH3_scalarScrambleRound`](../../docs/core_catalog/bindings/hash.lm2#L3380)
- [`hash\XXH3_initCustomSecret_rvv`](../../docs/core_catalog/bindings/hash.lm2#L3362)
- [`hash\XXH3_initCustomSecret_scalar`](../../docs/core_catalog/bindings/hash.lm2#L3363)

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

- [`hash\XXH128_mix32B`](../../docs/core_catalog/bindings/hash.lm2#L3294)
- [`hash\XXH3_128bits_internal`](../../docs/core_catalog/bindings/hash.lm2#L3310)
- [`hash\XXH3_64bits_internal`](../../docs/core_catalog/bindings/hash.lm2#L3321)
- [`hash\XXH3_accumulate_512_avx2`](../../docs/core_catalog/bindings/hash.lm2#L3330)
- [`hash\XXH3_accumulate_512_avx512`](../../docs/core_catalog/bindings/hash.lm2#L3331)
- [`hash\XXH3_accumulate_512_lasx`](../../docs/core_catalog/bindings/hash.lm2#L3332)
- [`hash\XXH3_accumulate_512_lsx`](../../docs/core_catalog/bindings/hash.lm2#L3333)
- [`hash\XXH3_accumulate_512_neon`](../../docs/core_catalog/bindings/hash.lm2#L3334) — Обработать блоки данных средствами NEON или WASM SIMD128.
- [`hash\XXH3_accumulate_512_rvv`](../../docs/core_catalog/bindings/hash.lm2#L3335)
- [`hash\XXH3_accumulate_512_scalar`](../../docs/core_catalog/bindings/hash.lm2#L3336) — Обработать 64-байтный блок скалярными операциями.
- [`hash\XXH3_accumulate_512_sse2`](../../docs/core_catalog/bindings/hash.lm2#L3337)
- [`hash\XXH3_accumulate_512_sve`](../../docs/core_catalog/bindings/hash.lm2#L3338)
- [`hash\XXH3_accumulate_512_vsx`](../../docs/core_catalog/bindings/hash.lm2#L3339)
- [`hash\XXH3_accumulate_sve`](../../docs/core_catalog/bindings/hash.lm2#L3340)
- [`hash\XXH3_consumeStripes`](../../docs/core_catalog/bindings/hash.lm2#L3342) — Обработать большой блок данных для XXH3_update() и XXH3_digest_long().
- [`hash\XXH3_hashLong_128b_default`](../../docs/core_catalog/bindings/hash.lm2#L3349)
- [`hash\XXH3_hashLong_128b_internal`](../../docs/core_catalog/bindings/hash.lm2#L3350)
- [`hash\XXH3_hashLong_128b_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L3351)
- [`hash\XXH3_hashLong_128b_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L3352)
- [`hash\XXH3_hashLong_128b_withSeed_internal`](../../docs/core_catalog/bindings/hash.lm2#L3353)
- [`hash\XXH3_hashLong_64b_default`](../../docs/core_catalog/bindings/hash.lm2#L3354)
- [`hash\XXH3_hashLong_64b_internal`](../../docs/core_catalog/bindings/hash.lm2#L3355)
- [`hash\XXH3_hashLong_64b_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L3356)
- [`hash\XXH3_hashLong_64b_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L3357)
- [`hash\XXH3_hashLong_64b_withSeed_internal`](../../docs/core_catalog/bindings/hash.lm2#L3358)
- [`hash\XXH3_hashLong_internal_loop`](../../docs/core_catalog/bindings/hash.lm2#L3359)
- [`hash\XXH3_len_0to16_128b`](../../docs/core_catalog/bindings/hash.lm2#L3365)
- [`hash\XXH3_len_0to16_64b`](../../docs/core_catalog/bindings/hash.lm2#L3366)
- [`hash\XXH3_len_129to240_128b`](../../docs/core_catalog/bindings/hash.lm2#L3367)
- [`hash\XXH3_len_129to240_64b`](../../docs/core_catalog/bindings/hash.lm2#L3368)
- [`hash\XXH3_len_17to128_128b`](../../docs/core_catalog/bindings/hash.lm2#L3369)
- [`hash\XXH3_len_17to128_64b`](../../docs/core_catalog/bindings/hash.lm2#L3370)
- [`hash\XXH3_len_1to3_128b`](../../docs/core_catalog/bindings/hash.lm2#L3371)
- [`hash\XXH3_len_1to3_64b`](../../docs/core_catalog/bindings/hash.lm2#L3372)
- [`hash\XXH3_len_4to8_128b`](../../docs/core_catalog/bindings/hash.lm2#L3373)
- [`hash\XXH3_len_4to8_64b`](../../docs/core_catalog/bindings/hash.lm2#L3374)
- [`hash\XXH3_len_9to16_128b`](../../docs/core_catalog/bindings/hash.lm2#L3375)
- [`hash\XXH3_len_9to16_64b`](../../docs/core_catalog/bindings/hash.lm2#L3376)
- [`hash\XXH3_mix16B`](../../docs/core_catalog/bindings/hash.lm2#L3377)
- [`hash\XXH3_mix2Accs`](../../docs/core_catalog/bindings/hash.lm2#L3378)
- [`hash\XXH3_scrambleAcc_avx2`](../../docs/core_catalog/bindings/hash.lm2#L3381)
- [`hash\XXH3_scrambleAcc_avx512`](../../docs/core_catalog/bindings/hash.lm2#L3382)
- [`hash\XXH3_scrambleAcc_lasx`](../../docs/core_catalog/bindings/hash.lm2#L3383)
- [`hash\XXH3_scrambleAcc_lsx`](../../docs/core_catalog/bindings/hash.lm2#L3384)
- [`hash\XXH3_scrambleAcc_neon`](../../docs/core_catalog/bindings/hash.lm2#L3385)
- [`hash\XXH3_scrambleAcc_rvv`](../../docs/core_catalog/bindings/hash.lm2#L3386)
- [`hash\XXH3_scrambleAcc_scalar`](../../docs/core_catalog/bindings/hash.lm2#L3387) — Перемешать аккумуляторы после чтения большого блока.
- [`hash\XXH3_scrambleAcc_sse2`](../../docs/core_catalog/bindings/hash.lm2#L3388)
- [`hash\XXH3_scrambleAcc_vsx`](../../docs/core_catalog/bindings/hash.lm2#L3389)
- [`hash\XXH_mult32to64`](../../docs/core_catalog/bindings/hash.lm2#L3406) — Умножить 32-битные значения с получением 64-битного результата.
- [`hash\XXH_mult32to64_add64`](../../docs/core_catalog/bindings/hash.lm2#L3407)
- [`hash\XXH_readBE32`](../../docs/core_catalog/bindings/hash.lm2#L3408)
- [`hash\XXH_readBE64`](../../docs/core_catalog/bindings/hash.lm2#L3409)
- [`hash\XXH_readLE32`](../../docs/core_catalog/bindings/hash.lm2#L3410)
- [`hash\XXH_readLE32_align`](../../docs/core_catalog/bindings/hash.lm2#L3411)
- [`hash\XXH_readLE64`](../../docs/core_catalog/bindings/hash.lm2#L3412)
- [`hash\XXH_readLE64_align`](../../docs/core_catalog/bindings/hash.lm2#L3413)
- [`hash\XXH_writeLE64`](../../docs/core_catalog/bindings/hash.lm2#L3422)
- [`hash\XXH3_initCustomSecret_avx2`](../../docs/core_catalog/bindings/hash.lm2#L3360)
- [`hash\XXH3_initCustomSecret_avx512`](../../docs/core_catalog/bindings/hash.lm2#L3361)
- [`hash\XXH3_initCustomSecret_sse2`](../../docs/core_catalog/bindings/hash.lm2#L3364)

### XXH32

Это 32-битный вариант xxHash с однократным и потоковым интерфейсами.

| Аргументы | Назначение и применение |
| --- | --- |
| `input`, `length`, `len` | Входные байты и длина диапазона. |
| `seed` | Начальное 32-битное значение хеша. |
| `statePtr` | Готовое потоковое состояние, из которого digest получает итоговый хеш. |
| `acc`, `align` | Четыре 32-битных накопителя и режим выравнивания входа. `consumeLong` обновляет накопители, `mergeAccs` объединяет их. |

- [`hash\XXH32`](../../docs/core_catalog/bindings/hash.lm2#L3295) — Вычислить 32-битный хеш данных алгоритмом xxHash32.
- [`hash\XXH32_consumeLong`](../../docs/core_catalog/bindings/hash.lm2#L3297) — Обработать блок данных алгоритмом XXH32().
- [`hash\XXH32_digest`](../../docs/core_catalog/bindings/hash.lm2#L3300) — Получить вычисленный хеш из состояния XXH32_state_t.
- [`hash\XXH32_endian_align`](../../docs/core_catalog/bindings/hash.lm2#L3301)
- [`hash\XXH32_mergeAccs`](../../docs/core_catalog/bindings/hash.lm2#L3305) — Объединить части аккумулятора XXH32().

<a id="example-capi_327485432ae5d732"></a>
#### Пример: `hash\XXH32`

Хеширование трёх ASCII-байтов abc через XXH32 с seed 0.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: hash\xxhash_modern\prepared\XXH32(request := activeRequest)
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

[Пример на LMX](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.help.lmx#L59) · [Тест на LMX](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.help.lmx#L80)


### XXH64

Это 64-битный вариант xxHash; seed и последовательность байтов определяют результат.

| Аргументы | Назначение и применение |
| --- | --- |
| `input`, `length`, `len` | Входные байты и длина диапазона. |
| `seed` | Начальное 64-битное значение хеша. |
| `statePtr` | Готовое потоковое состояние, из которого digest получает итоговый хеш. |
| `acc`, `align` | Четыре 64-битных накопителя и режим выравнивания входа. `consumeLong` обновляет накопители, `mergeAccs` объединяет их. |

- [`hash\XXH64`](../../docs/core_catalog/bindings/hash.lm2#L3392) — Вычислить 64-битный хеш данных алгоритмом xxHash64.
- [`hash\XXH64_consumeLong`](../../docs/core_catalog/bindings/hash.lm2#L3394) — Обработать блок данных алгоритмом XXH64().
- [`hash\XXH64_digest`](../../docs/core_catalog/bindings/hash.lm2#L3397) — Получить вычисленный хеш из состояния XXH64_state_t.
- [`hash\XXH64_endian_align`](../../docs/core_catalog/bindings/hash.lm2#L3398) — Вычислить XXH64().
- [`hash\XXH64_mergeAccs`](../../docs/core_catalog/bindings/hash.lm2#L3403) — Объединить части аккумулятора XXH64().

<a id="purpose-representation"></a>
## Представление и сравнение

Готовый хеш преобразуется в устойчивую байтовую запись или сравнивается с другим результатом того же формата.

| Аргументы | Назначение и применение |
| --- | --- |
| `hash`, `dst`, `src` | Числовой хеш и каноническое big-endian представление размером 4/8/16 байт для XXH32/64/128. `canonicalFromHash` записывает `dst`, `hashFromCanonical` читает `src`. |
| `h128_1`, `h128_2`, `h1`, `h2` | Два 128-битных хеша: `cmp` получает адреса и возвращает порядок, `isEqual` получает значения и проверяет равенство. |

- [`hash\XXH128_canonicalFromHash`](../../docs/core_catalog/bindings/hash.lm2#L3290) — Преобразовать XXH128_hash_t в XXH128_canonical_t с порядком байтов big-endian.
- [`hash\XXH128_cmp`](../../docs/core_catalog/bindings/hash.lm2#L3291)
- [`hash\XXH128_hashFromCanonical`](../../docs/core_catalog/bindings/hash.lm2#L3292) — Преобразовать XXH128_canonical_t в машинное представление XXH128_hash_t.
- [`hash\XXH128_isEqual`](../../docs/core_catalog/bindings/hash.lm2#L3293) — Проверить равенство двух значений XXH128_hash_t.
- [`hash\XXH32_canonicalFromHash`](../../docs/core_catalog/bindings/hash.lm2#L3296) — Преобразовать XXH32_hash_t в XXH32_canonical_t с порядком байтов big-endian.
- [`hash\XXH32_hashFromCanonical`](../../docs/core_catalog/bindings/hash.lm2#L3303) — Преобразовать XXH32_canonical_t в машинное представление XXH32_hash_t.
- [`hash\XXH64_canonicalFromHash`](../../docs/core_catalog/bindings/hash.lm2#L3393) — Преобразовать XXH64_hash_t в XXH64_canonical_t с порядком байтов big-endian.
- [`hash\XXH64_hashFromCanonical`](../../docs/core_catalog/bindings/hash.lm2#L3401) — Преобразовать XXH64_canonical_t в машинное представление XXH64_hash_t.


[Все группы операторов](../operators.ru.md)
