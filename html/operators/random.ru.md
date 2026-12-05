# Случайные числа

Случайные числа — библиотеки Apache APR, Apache APR-util, Embedded Artistry libc, gb, libsodium, Mbed TLS, PCG, SDL 3, Sobol и xoshiro / xoroshiro.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `random`.

Для воспроизводимой последовательности подготовьте состояние генератора и начальное значение. Каждый шаг изменяет состояние; операции jump переводят его вперёд на заданный большой интервал. Криптографические байты и последовательности Sobol имеют отдельные интерфейсы.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_libsodium.lm3) | Аутентифицированное шифрование, хеширование и защищённая память. |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_mbedtls.lm3) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |
| Sobol | [Справка](../../docs/core_catalog/bindings/base_sobol.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_sobol.lm3) | Последовательности Соболя и целочисленные операции в пространстве имён коллекции. |
| xoshiro / xoroshiro | [Справка](../../docs/core_catalog/bindings/base_xoshiro.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_xoshiro.lm3) | Псевдослучайный генератор с состоянием вызывающего, детерминированным шагом и переходами jump. |
| Embedded Artistry libc | [Справка](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3) | Строки, память и переносимые операции стандартной библиотеки. |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_gb.lm3) | Память, строки, контейнеры, файлы и системные службы. |
| PCG | [Справка](../../docs/core_catalog/bindings/numeric_extra_pcg_c.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3) | Воспроизводимые генераторы с явным состоянием и преобразованиями выходных значений. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr.lm3) | Apache Portable Runtime предоставляет пулы, коллекции и абстракции операционной системы. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="adapter-examples"></a>
## Примеры адаптеров на LMX

- [Вызов `lmx_sobol_i4_bit_hi1` через именованную сигнатуру](../../docs/core_catalog/signatures/examples/usage.lm3#L6)

### Именованная сигнатура скалярного вызова

`highest` — указатель на метод адаптера с именованной сигнатурой `lmx_sobol_i4_bit_hi1`. Для `n = 7` старший установленный бит имеет позицию `3`, считая с единицы.

```lmx
DirectSignatureExample:
    return: int
    run:
        @C99Signatures_base_sobol\Facades\lmx_sobol_i4_bit_hi1: highest @C99Direct_capi_e2f2b23ce8df5e52\invoke
        return: highest(n := 7)
```

## Содержание

- [Начальное состояние и seed](#purpose-seed)
- [Генерация значений](#purpose-generation)
- [Ограниченный диапазон и распределения](#purpose-bounded)
- [Переходы и независимые потоки](#purpose-jump)
- [Последовательности низкой дисперсии](#purpose-low-discrepancy)
- [Энтропия и защищённые случайные байты](#purpose-entropy)
- [Преобразования состояния](#purpose-state)

<a id="purpose-seed"></a>
## Начальное состояние и seed

| Аргументы | Назначение и использование |
| --- | --- |
| `rng`, `r` | Изменяемое состояние генератора, которое инициализируется перед получением последовательности. |
| `initstate`, `seed` | Начальные данные состояния; одинаковые seed и параметры потока воспроизводят последовательность. |
| `initseq`, `seq` | Идентификатор потока PCG для форм с выбором потока. |

- [`random\SDL_srand`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58144) — Задать начальное состояние генератора псевдослучайных чисел.
- [`random\gb_random_init`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5149)
- [`random\lmx_ea_srand`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L674)
- [`random\lmx_rng_seed`](../../docs/core_catalog/bindings/base_xoshiro.lm3#L156)
- [`random\pcg32_srandom`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2303)
- [`random\pcg64_srandom`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2351)
- [`random\pcg_mcg_128_srandom_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2477)
- [`random\pcg_mcg_16_srandom_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2615)
- [`random\pcg_mcg_32_srandom_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2728)
- [`random\pcg_mcg_64_srandom_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2841)
- [`random\pcg_mcg_8_srandom_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2954)
- [`random\pcg_oneseq_128_srandom_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3042)
- [`random\pcg_oneseq_16_srandom_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3230)
- [`random\pcg_oneseq_32_srandom_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3368)
- [`random\pcg_oneseq_64_srandom_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3506)
- [`random\pcg_oneseq_8_srandom_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3669)
- [`random\pcg_setseq_128_srandom_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4074)
- [`random\pcg_setseq_16_srandom_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4263)
- [`random\pcg_setseq_32_srandom_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4402)
- [`random\pcg_setseq_64_srandom_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4541)
- [`random\pcg_setseq_8_srandom_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4705)
- [`random\pcg_unique_128_srandom_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4794)
- [`random\pcg_unique_16_srandom_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4982)
- [`random\pcg_unique_32_srandom_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5120)
- [`random\pcg_unique_64_srandom_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5258)
- [`random\pcg_unique_8_srandom_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5396)

<a id="purpose-generation"></a>
## Генерация значений


<a id="family-random-common"></a>
### Генерация чисел и идентификаторов

| Аргументы | Назначение и использование |
| --- | --- |
| `state`, `r`, `rng` | Изменяемое состояние генератора; каждый вызов продолжает его последовательность. |
| `n` | В `SDL_rand`/`SDL_rand_r` верхняя исключённая граница: результат от 0 до n−1. |
| `uuid`, `buffer`, `uuid_str` | UUID для генерации/разбора, выходной текстовый буфер или исходная строка UUID. |

- [`random\SDL_rand`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57986) — Сгенерировать псевдослучайное число меньше `n` при положительном `n`.
- [`random\SDL_rand_bits`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57998) — Сгенерировать 32 псевдослучайных бита.
- [`random\SDL_rand_bits_r`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58009) — Сгенерировать 32 псевдослучайных бита.
- [`random\SDL_rand_r`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58021) — Сгенерировать псевдослучайное число меньше `n` при положительном `n`.
- [`random\apr_uuid_format`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6923) — Преобразовать UUID в строку стандартного формата.
- [`random\apr_uuid_get`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6936) — Сгенерировать и вернуть новый UUID.
- [`random\apr_uuid_parse`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6948) — Прочитать UUID из строки стандартного формата.
- [`random\gb_random_gen_isize`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5101)
- [`random\gb_random_gen_u32`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5113)
- [`random\gb_random_gen_u32_unique`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5125)
- [`random\gb_random_gen_u64`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5137)
- [`random\lmx_ea_rand`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L668)
- [`random\lmx_ea_rand_r`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1153)
- [`random\lmx_rng_next`](../../docs/core_catalog/bindings/base_xoshiro.lm3#L144)

<a id="example-capi_7976a554554eb93e"></a>
#### Пример: `random\lmx_rng_next`

Один шаг из состояния [1, 2, 3, 4] и проверка первого результата.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_base_xoshiro\capi_7976a554554eb93e(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `rng` | Доступный для записи `lmx_rng` с четырьмя словами состояния `uint64_t`, равными `[1, 2, 3, 4]`. Перед каждым примером или проверкой состояние сбрасывается. |

Условия примера:

- Используйте изолированное детерминированное состояние. Вызов меняет его, поэтому перед повторной проверкой ожидаемого значения состояние нужно сбросить.

В проверке примера ожидается: `11520`.

[Пример на LMX](../../docs/core_catalog/bindings/base_xoshiro.help.lmx#L44) · [Тест на LMX](../../docs/core_catalog/bindings/base_xoshiro.help.lmx#L61)


<a id="family-pcg-common"></a>
### PCG: общие преобразования

Аргументов нет: `pcg32_random` и `pcg64_random` возвращают следующее 32- или 64-битное число общего генератора и продвигают его состояние.

- [`random\pcg32_random`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2292)
- [`random\pcg64_random`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2340)


<a id="family-pcg-mcg"></a>
### PCG: мультипликативный генератор

**Аргументы:** `rng` — Состояние выбранного варианта PCG; вызов возвращает очередное число и обновляет состояние. Разрядности состояния/результата указаны в имени метода.

- [`random\pcg_mcg_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2465)
- [`random\pcg_mcg_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2515)
- [`random\pcg_mcg_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2540)
- [`random\pcg_mcg_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2565)
- [`random\pcg_mcg_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2603)
- [`random\pcg_mcg_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2653)
- [`random\pcg_mcg_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2678)
- [`random\pcg_mcg_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2716)
- [`random\pcg_mcg_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2766)
- [`random\pcg_mcg_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2791)
- [`random\pcg_mcg_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2829)
- [`random\pcg_mcg_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2879)
- [`random\pcg_mcg_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2904)
- [`random\pcg_mcg_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2929)


<a id="family-pcg-single"></a>
### PCG: общий параметр потока

**Аргументы:** `rng` — Состояние выбранного варианта PCG; вызов возвращает очередное число и обновляет состояние. Разрядности состояния/результата указаны в имени метода.

- [`random\pcg_oneseq_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3005)
- [`random\pcg_oneseq_128_rxs_m_xs_128_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3030)
- [`random\pcg_oneseq_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3080)
- [`random\pcg_oneseq_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3105)
- [`random\pcg_oneseq_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3130)
- [`random\pcg_oneseq_128_xsl_rr_rr_128_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3155)
- [`random\pcg_oneseq_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3193)
- [`random\pcg_oneseq_16_rxs_m_xs_16_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3218)
- [`random\pcg_oneseq_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3268)
- [`random\pcg_oneseq_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3293)
- [`random\pcg_oneseq_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3331)
- [`random\pcg_oneseq_32_rxs_m_xs_32_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3356)
- [`random\pcg_oneseq_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3406)
- [`random\pcg_oneseq_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3431)
- [`random\pcg_oneseq_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3469)
- [`random\pcg_oneseq_64_rxs_m_xs_64_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3494)
- [`random\pcg_oneseq_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3544)
- [`random\pcg_oneseq_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3569)
- [`random\pcg_oneseq_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3594)
- [`random\pcg_oneseq_64_xsl_rr_rr_64_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3619)
- [`random\pcg_oneseq_8_rxs_m_xs_8_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3657)


<a id="family-pcg-selected"></a>
### PCG: выбор потока

**Аргументы:** `rng` — Состояние выбранного варианта PCG; вызов возвращает очередное число и обновляет состояние. Разрядности состояния/результата указаны в имени метода.

- [`random\pcg_setseq_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4037)
- [`random\pcg_setseq_128_rxs_m_xs_128_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4062)
- [`random\pcg_setseq_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4113)
- [`random\pcg_setseq_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4138)
- [`random\pcg_setseq_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4163)
- [`random\pcg_setseq_128_xsl_rr_rr_128_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4188)
- [`random\pcg_setseq_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4226)
- [`random\pcg_setseq_16_rxs_m_xs_16_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4251)
- [`random\pcg_setseq_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4302)
- [`random\pcg_setseq_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4327)
- [`random\pcg_setseq_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4365)
- [`random\pcg_setseq_32_rxs_m_xs_32_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4390)
- [`random\pcg_setseq_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4441)
- [`random\pcg_setseq_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4466)
- [`random\pcg_setseq_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4504)
- [`random\pcg_setseq_64_rxs_m_xs_64_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4529)
- [`random\pcg_setseq_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4580)
- [`random\pcg_setseq_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4605)
- [`random\pcg_setseq_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4630)
- [`random\pcg_setseq_64_xsl_rr_rr_64_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4655)
- [`random\pcg_setseq_8_rxs_m_xs_8_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4693)


<a id="family-pcg-unique"></a>
### PCG: поток экземпляра

**Аргументы:** `rng` — Состояние выбранного варианта PCG; вызов возвращает очередное число и обновляет состояние. Разрядности состояния/результата указаны в имени метода.

- [`random\pcg_unique_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4757)
- [`random\pcg_unique_128_rxs_m_xs_128_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4782)
- [`random\pcg_unique_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4832)
- [`random\pcg_unique_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4857)
- [`random\pcg_unique_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4882)
- [`random\pcg_unique_128_xsl_rr_rr_128_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4907)
- [`random\pcg_unique_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4945)
- [`random\pcg_unique_16_rxs_m_xs_16_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4970)
- [`random\pcg_unique_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5020)
- [`random\pcg_unique_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5045)
- [`random\pcg_unique_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5083)
- [`random\pcg_unique_32_rxs_m_xs_32_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5108)
- [`random\pcg_unique_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5158)
- [`random\pcg_unique_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5183)
- [`random\pcg_unique_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5221)
- [`random\pcg_unique_64_rxs_m_xs_64_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5246)
- [`random\pcg_unique_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5296)
- [`random\pcg_unique_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5321)
- [`random\pcg_unique_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5346)
- [`random\pcg_unique_64_xsl_rr_rr_64_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5371)


<a id="purpose-bounded"></a>
## Ограниченный диапазон и распределения

Генератор ограниченного диапазона принимает его границу или параметры распределения. Выберите этот интерфейс, когда результат должен удовлетворять заданному диапазону.


<a id="family-random-bounded"></a>
### Значения в заданном диапазоне

| Аргументы | Назначение и использование |
| --- | --- |
| `r`, `rng`, `state` | Изменяемое состояние генератора; формы без аргумента используют общее состояние. |
| `lower_inc`, `higher_inc` | Нижняя и верхняя границы `gb_random_range_*`. Формы uniform/SDL_randf возвращают число в [0, 1). |

- [`random\SDL_randf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42274) — Сгенерировать равномерно распределённое псевдослучайное число с плавающей точкой меньше 1.0.
- [`random\SDL_randf_r`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58034) — Сгенерировать равномерно распределённое псевдослучайное число с плавающей точкой меньше 1.0.
- [`random\c99_gsl_rng_uniform`](../../docs/core_catalog/bindings/base_xoshiro.lm3#L81)
- [`random\gb_random_range_f64`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5161)
- [`random\gb_random_range_i64`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5175)
- [`random\gb_random_range_isize`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5189)
- [`random\lmx_rng_uniform`](../../docs/core_catalog/bindings/base_xoshiro.lm3#L169)


<a id="family-pcg-common-2"></a>
### PCG: общие преобразования

**Аргументы:** `bound` — Положительная верхняя граница: результат принадлежит [0, bound). Используется общее состояние PCG.

- [`random\pcg32_boundedrand`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2280)
- [`random\pcg64_boundedrand`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2328)


<a id="family-pcg-mcg-2"></a>
### PCG: мультипликативный генератор

| Аргументы | Назначение и использование |
| --- | --- |
| `rng` | Изменяемое состояние выбранного генератора PCG. |
| `bound` | Положительная верхняя исключённая граница результата [0, bound). |

- [`random\pcg_mcg_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2452)
- [`random\pcg_mcg_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2502)
- [`random\pcg_mcg_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2527)
- [`random\pcg_mcg_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2552)
- [`random\pcg_mcg_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2590)
- [`random\pcg_mcg_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2640)
- [`random\pcg_mcg_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2665)
- [`random\pcg_mcg_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2703)
- [`random\pcg_mcg_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2753)
- [`random\pcg_mcg_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2778)
- [`random\pcg_mcg_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2816)
- [`random\pcg_mcg_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2866)
- [`random\pcg_mcg_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2891)
- [`random\pcg_mcg_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2916)


<a id="family-pcg-single-2"></a>
### PCG: общий параметр потока

| Аргументы | Назначение и использование |
| --- | --- |
| `rng` | Изменяемое состояние выбранного генератора PCG. |
| `bound` | Положительная верхняя исключённая граница результата [0, bound). |

- [`random\pcg_oneseq_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2992)
- [`random\pcg_oneseq_128_rxs_m_xs_128_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3017)
- [`random\pcg_oneseq_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3067)
- [`random\pcg_oneseq_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3092)
- [`random\pcg_oneseq_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3117)
- [`random\pcg_oneseq_128_xsl_rr_rr_128_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3142)
- [`random\pcg_oneseq_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3180)
- [`random\pcg_oneseq_16_rxs_m_xs_16_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3205)
- [`random\pcg_oneseq_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3255)
- [`random\pcg_oneseq_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3280)
- [`random\pcg_oneseq_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3318)
- [`random\pcg_oneseq_32_rxs_m_xs_32_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3343)
- [`random\pcg_oneseq_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3393)
- [`random\pcg_oneseq_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3418)
- [`random\pcg_oneseq_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3456)
- [`random\pcg_oneseq_64_rxs_m_xs_64_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3481)
- [`random\pcg_oneseq_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3531)
- [`random\pcg_oneseq_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3556)
- [`random\pcg_oneseq_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3581)
- [`random\pcg_oneseq_64_xsl_rr_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3606)
- [`random\pcg_oneseq_8_rxs_m_xs_8_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3644)


<a id="family-pcg-selected-2"></a>
### PCG: выбор потока

| Аргументы | Назначение и использование |
| --- | --- |
| `rng` | Изменяемое состояние выбранного генератора PCG. |
| `bound` | Положительная верхняя исключённая граница результата [0, bound). |

- [`random\pcg_setseq_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4024)
- [`random\pcg_setseq_128_rxs_m_xs_128_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4049)
- [`random\pcg_setseq_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4100)
- [`random\pcg_setseq_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4125)
- [`random\pcg_setseq_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4150)
- [`random\pcg_setseq_128_xsl_rr_rr_128_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4175)
- [`random\pcg_setseq_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4213)
- [`random\pcg_setseq_16_rxs_m_xs_16_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4238)
- [`random\pcg_setseq_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4289)
- [`random\pcg_setseq_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4314)
- [`random\pcg_setseq_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4352)
- [`random\pcg_setseq_32_rxs_m_xs_32_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4377)
- [`random\pcg_setseq_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4428)
- [`random\pcg_setseq_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4453)
- [`random\pcg_setseq_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4491)
- [`random\pcg_setseq_64_rxs_m_xs_64_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4516)
- [`random\pcg_setseq_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4567)
- [`random\pcg_setseq_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4592)
- [`random\pcg_setseq_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4617)
- [`random\pcg_setseq_64_xsl_rr_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4642)
- [`random\pcg_setseq_8_rxs_m_xs_8_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4680)


<a id="family-pcg-unique-2"></a>
### PCG: поток экземпляра

| Аргументы | Назначение и использование |
| --- | --- |
| `rng` | Изменяемое состояние выбранного генератора PCG. |
| `bound` | Положительная верхняя исключённая граница результата [0, bound). |

- [`random\pcg_unique_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4744)
- [`random\pcg_unique_128_rxs_m_xs_128_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4769)
- [`random\pcg_unique_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4819)
- [`random\pcg_unique_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4844)
- [`random\pcg_unique_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4869)
- [`random\pcg_unique_128_xsl_rr_rr_128_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4894)
- [`random\pcg_unique_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4932)
- [`random\pcg_unique_16_rxs_m_xs_16_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4957)
- [`random\pcg_unique_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5007)
- [`random\pcg_unique_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5032)
- [`random\pcg_unique_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5070)
- [`random\pcg_unique_32_rxs_m_xs_32_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5095)
- [`random\pcg_unique_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5145)
- [`random\pcg_unique_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5170)
- [`random\pcg_unique_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5208)
- [`random\pcg_unique_64_rxs_m_xs_64_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5233)
- [`random\pcg_unique_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5283)
- [`random\pcg_unique_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5308)
- [`random\pcg_unique_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5333)
- [`random\pcg_unique_64_xsl_rr_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5358)


<a id="purpose-jump"></a>
## Переходы и независимые потоки

| Аргументы | Назначение и использование |
| --- | --- |
| `rng`, `state` | Состояние, которое переносится вперёд по последовательности; xoshiro хранит четыре 64-битных слова. |
| `delta` | Число шагов перехода PCG. |
| `cur_mult`, `cur_plus` | Множитель и прибавляемая константа линейного перехода состояния. |
| `jump` | Полином перехода xoshiro для выбора далёкого участка последовательности. |

- [`random\lmx_rng_jump`](../../docs/core_catalog/bindings/base_xoshiro.lm3#L93)
- [`random\lmx_rng_jump_ce`](../../docs/core_catalog/bindings/base_xoshiro.lm3#L105)
- [`random\lmx_rng_jump_n`](../../docs/core_catalog/bindings/base_xoshiro.lm3#L119)
- [`random\lmx_rng_long_jump`](../../docs/core_catalog/bindings/base_xoshiro.lm3#L132)
- [`random\pcg32_advance`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2268)
- [`random\pcg64_advance`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2316)
- [`random\pcg_advance_lcg_128`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2364)
- [`random\pcg_advance_lcg_16`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2379)
- [`random\pcg_advance_lcg_32`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2394)
- [`random\pcg_advance_lcg_64`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2409)
- [`random\pcg_advance_lcg_8`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2424)
- [`random\pcg_mcg_128_advance_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2439)
- [`random\pcg_mcg_16_advance_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2577)
- [`random\pcg_mcg_32_advance_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2690)
- [`random\pcg_mcg_64_advance_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2803)
- [`random\pcg_mcg_8_advance_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2941)
- [`random\pcg_oneseq_128_advance_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2979)
- [`random\pcg_oneseq_16_advance_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3167)
- [`random\pcg_oneseq_32_advance_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3305)
- [`random\pcg_oneseq_64_advance_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3443)
- [`random\pcg_oneseq_8_advance_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3631)
- [`random\pcg_setseq_128_advance_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4011)
- [`random\pcg_setseq_16_advance_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4200)
- [`random\pcg_setseq_32_advance_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4339)
- [`random\pcg_setseq_64_advance_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4478)
- [`random\pcg_setseq_8_advance_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4667)
- [`random\pcg_unique_128_advance_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4731)
- [`random\pcg_unique_16_advance_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4919)
- [`random\pcg_unique_32_advance_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5057)
- [`random\pcg_unique_64_advance_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5195)
- [`random\pcg_unique_8_advance_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5383)

<a id="purpose-low-discrepancy"></a>
## Последовательности низкой дисперсии

Последовательность Sobol используется для равномерного покрытия многомерной области. Размерность и состояние последовательности задаются явно; целочисленные вспомогательные операции описаны рядом.

| Аргументы | Назначение и использование |
| --- | --- |
| `dim_num`, `m`, `quasi` | Размерность последовательности и выходной вектор с одной координатой на измерение. |
| `seed`, `skip` | Изменяемый номер точки либо число пропускаемых начальных точек. |
| `n`, `table` | Число точек и таблица результата размерности dim×n. |
| `i1`, `i2`, `b`, `c` | Целые аргументы вспомогательных битовых/арифметических операций. |

- [`random\lmx_sobol_i4_bit_hi1`](../../docs/core_catalog/bindings/base_sobol.lm3#L127)
- [`random\lmx_sobol_i4_bit_lo0`](../../docs/core_catalog/bindings/base_sobol.lm3#L135)
- [`random\lmx_sobol_i4_sobol`](../../docs/core_catalog/bindings/base_sobol.lm3#L169)
- [`random\lmx_sobol_i4_sobol_generate`](../../docs/core_catalog/bindings/base_sobol.lm3#L183)
- [`random\lmx_sobol_i4_uniform`](../../docs/core_catalog/bindings/base_sobol.lm3#L197)
- [`random\lmx_sobol_i8_bit_hi1`](../../docs/core_catalog/bindings/base_sobol.lm3#L211)
- [`random\lmx_sobol_i8_bit_lo0`](../../docs/core_catalog/bindings/base_sobol.lm3#L223)
- [`random\lmx_sobol_i8_max`](../../docs/core_catalog/bindings/base_sobol.lm3#L235)
- [`random\lmx_sobol_i8_min`](../../docs/core_catalog/bindings/base_sobol.lm3#L248)
- [`random\lmx_sobol_i8_sobol`](../../docs/core_catalog/bindings/base_sobol.lm3#L261)
- [`random\lmx_sobol_i8_sobol_generate`](../../docs/core_catalog/bindings/base_sobol.lm3#L275)
- [`random\lmx_sobol_i8_uniform`](../../docs/core_catalog/bindings/base_sobol.lm3#L289)
- [`random\lmx_sobol_r4_nint`](../../docs/core_catalog/bindings/base_sobol.lm3#L143)
- [`random\lmx_sobol_r4_uniform_01`](../../docs/core_catalog/bindings/base_sobol.lm3#L303)
- [`random\lmx_sobol_r8_nint`](../../docs/core_catalog/bindings/base_sobol.lm3#L151)
- [`random\lmx_sobol_r8_uniform_01`](../../docs/core_catalog/bindings/base_sobol.lm3#L315)
- [`random\lmx_sobol_r8mat_write`](../../docs/core_catalog/bindings/base_sobol.lm3#L327)
- [`random\lmx_sobol_tau_sobol`](../../docs/core_catalog/bindings/base_sobol.lm3#L159)

<a id="example-capi_e2f2b23ce8df5e52"></a>
### Пример: `random\lmx_sobol_i4_bit_hi1`

Поиск позиции старшего установленного бита с нумерацией от единицы.

```lmx
Examples:
    usage:
        int: n 1024
        return: int
        run:
            return: C99Direct_capi_e2f2b23ce8df5e52\invoke(n := n)
```

В CODE этот пример можно вызвать с конкретными аргументами:

```lmx
C99Help_base_sobol\Examples\usage\run(1024)
C99Help_base_sobol\Examples\usage\run(0)
```

Результаты по порядку: `11`, `0`.


В проверке примера ожидается: `11`.

[Пример на LMX](../../docs/core_catalog/bindings/base_sobol.help.lmx#L39) · [Тест на LMX](../../docs/core_catalog/bindings/base_sobol.help.lmx#L53)


<a id="purpose-entropy"></a>
## Энтропия и защищённые случайные байты

| Аргументы | Назначение и использование |
| --- | --- |
| `ctx`, `g`, `r` | Состояние сборщика энтропии или криптографического генератора. |
| `buf`, `bytes`, `random`, `data`, `len`, `size` | Выходные случайные байты либо добавляемые данные энтропии; длины задаются в байтах. |
| `f_source`, `p_source`, `threshold` | Callback источника энтропии, его данные и минимальное требуемое число байтов. |
| `path` | Файл для сохранения/обновления seed генератора. |

- [`random\apr_crypto_sha256_new`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5570) — Выделить и инициализировать контекст SHA-256.
- [`random\apr_random_add_entropy`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10072) — Перемешать пулы случайных данных.
- [`random\apr_random_after_fork`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10086) — Перемешать пулы случайных данных после `fork`.
- [`random\apr_random_barrier`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10098) — Обеспечить примешивание `E` бит условной энтропии в PRNG перед дальнейшим получением случайных данных.
- [`random\apr_random_init`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10110) — Инициализировать состояние PRNG.
- [`random\apr_random_insecure_bytes`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10126) — Сгенерировать случайные байты без криптографических гарантий.
- [`random\apr_random_insecure_ready`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10140)
- [`random\apr_random_secure_bytes`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10152) — Сгенерировать криптографически стойкие случайные байты.
- [`random\apr_random_secure_ready`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10166)
- [`random\apr_random_standard_new`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10178) — Выделить и инициализировать новое состояние PRNG через `apr_crypto_sha256_new`.
- [`random\mbedtls_entropy_add_source`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13468) — Добавить источник энтропии для опроса; потокобезопасность обеспечивается при `MBEDTLS_THREADING_C`.
- [`random\mbedtls_entropy_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13484) — Освободить данные контекста.
- [`random\mbedtls_entropy_func`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13496) — Получить энтропию из накопителя, не более `MBEDTLS_ENTROPY_BLOCK_SIZE`; потокобезопасность обеспечивается при `MBEDTLS_THREADING_C`.
- [`random\mbedtls_entropy_gather`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13510) — Дополнительно опросить источники энтропии для накопителя; потокобезопасность обеспечивается при `MBEDTLS_THREADING_C`.
- [`random\mbedtls_entropy_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13522)
- [`random\mbedtls_entropy_self_test`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9246)
- [`random\mbedtls_entropy_source_self_test`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9254)
- [`random\mbedtls_entropy_update_manual`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13534) — Вручную добавить данные в накопитель энтропии; потокобезопасность обеспечивается при `MBEDTLS_THREADING_C`.
- [`random\mbedtls_entropy_update_nv_seed`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13548) — Обновить файл начального состояния в энергонезависимой памяти NV из текущего пула энтропии.
- [`random\mbedtls_entropy_update_seed_file`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13560) — Прочитать и обновить файл начального состояния генератора.
- [`random\mbedtls_entropy_write_seed_file`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13573) — Записать файл начального состояния генератора.
- [`random\randombytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11227)
- [`random\randombytes_buf`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11240)
- [`random\randombytes_buf_deterministic`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11253)
- [`random\randombytes_close`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5678)
- [`random\randombytes_implementation_name`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11267)
- [`random\randombytes_random`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11278)
- [`random\randombytes_seedbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5684)
- [`random\randombytes_set_implementation`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11289)
- [`random\randombytes_stir`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5690)
- [`random\randombytes_uniform`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11301)

<a id="purpose-state"></a>
## Преобразования состояния

Здесь преобразуется код состояния или выходное слово генератора. Чистое выходное преобразование принимает значение состояния и возвращает число; продвижение генератора выполняют отдельные методы шага.


<a id="family-pcg-mcg-3"></a>
### PCG: мультипликативный генератор

**Аргументы:** `rng` — Состояние PCG; `_step_r` выполняет один переход состояния без выдачи случайного результата.

- [`random\pcg_mcg_128_step_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2490)
- [`random\pcg_mcg_16_step_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2628)
- [`random\pcg_mcg_32_step_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2741)
- [`random\pcg_mcg_64_step_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2854)
- [`random\pcg_mcg_8_step_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2967)


<a id="family-pcg-single-3"></a>
### PCG: общий параметр потока

**Аргументы:** `rng` — Состояние PCG; `_step_r` выполняет один переход состояния без выдачи случайного результата.

- [`random\pcg_oneseq_128_step_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3055)
- [`random\pcg_oneseq_16_step_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3243)
- [`random\pcg_oneseq_32_step_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3381)
- [`random\pcg_oneseq_64_step_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3519)
- [`random\pcg_oneseq_8_step_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3682)


<a id="family-pcg-common-3"></a>
### PCG: общие преобразования

| Аргументы | Назначение и использование |
| --- | --- |
| `state` | Числовое состояние, преобразуемое output-функцией PCG; оно передаётся значением. |
| `value`, `rot` | Битовое слово и число позиций циклического вращения. |

- [`random\pcg_output_rxs_m_128_64`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3694)
- [`random\pcg_output_rxs_m_16_8`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3706)
- [`random\pcg_output_rxs_m_32_16`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3718)
- [`random\pcg_output_rxs_m_64_32`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3730)
- [`random\pcg_output_rxs_m_xs_128_128`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3742)
- [`random\pcg_output_rxs_m_xs_16_16`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3754)
- [`random\pcg_output_rxs_m_xs_32_32`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3766)
- [`random\pcg_output_rxs_m_xs_64_64`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3778)
- [`random\pcg_output_rxs_m_xs_8_8`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3790)
- [`random\pcg_output_xsh_rr_128_64`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3802)
- [`random\pcg_output_xsh_rr_16_8`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3814)
- [`random\pcg_output_xsh_rr_32_16`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3826)
- [`random\pcg_output_xsh_rr_64_32`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3838)
- [`random\pcg_output_xsh_rs_128_64`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3850)
- [`random\pcg_output_xsh_rs_16_8`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3862)
- [`random\pcg_output_xsh_rs_32_16`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3874)
- [`random\pcg_output_xsh_rs_64_32`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3886)
- [`random\pcg_output_xsl_rr_128_64`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3898)
- [`random\pcg_output_xsl_rr_64_32`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3910)
- [`random\pcg_output_xsl_rr_rr_128_128`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3922)
- [`random\pcg_output_xsl_rr_rr_64_64`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3934)
- [`random\pcg_rotr_128`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3946)
- [`random\pcg_rotr_16`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3959)
- [`random\pcg_rotr_32`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3972)
- [`random\pcg_rotr_64`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3985)
- [`random\pcg_rotr_8`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3998)

<a id="example-capi_29228789d5154372"></a>
#### Пример: `random\pcg_output_rxs_m_xs_32_32`

Применение 32-битного выходного преобразования RXS-M-XS к состоянию 42.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_numeric_extra_pcg_c\capi_29228789d5154372(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_state` | `42` — Входное состояние `uint32_t` для выходной перестановки. Эта функция не меняет генератор. |

В проверке примера ожидается: `2522215345`.

[Пример на LMX](../../docs/core_catalog/bindings/numeric_extra_pcg_c.help.lmx#L44) · [Тест на LMX](../../docs/core_catalog/bindings/numeric_extra_pcg_c.help.lmx#L61)


<a id="family-pcg-selected-3"></a>
### PCG: выбор потока

**Аргументы:** `rng` — Состояние PCG; `_step_r` выполняет один переход состояния без выдачи случайного результата.

- [`random\pcg_setseq_128_step_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4088)
- [`random\pcg_setseq_16_step_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4277)
- [`random\pcg_setseq_32_step_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4416)
- [`random\pcg_setseq_64_step_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4555)
- [`random\pcg_setseq_8_step_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4719)


<a id="family-pcg-unique-3"></a>
### PCG: поток экземпляра

**Аргументы:** `rng` — Состояние PCG; `_step_r` выполняет один переход состояния без выдачи случайного результата.

- [`random\pcg_unique_128_step_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4807)
- [`random\pcg_unique_16_step_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4995)
- [`random\pcg_unique_32_step_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5133)
- [`random\pcg_unique_64_step_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5271)
- [`random\pcg_unique_8_step_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5409)


[Все группы операторов](../operators.ru.md)
