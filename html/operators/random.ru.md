# Случайные числа

Случайные числа — библиотеки Apache APR, Apache APR-util, Embedded Artistry libc, gb, libsodium, Mbed TLS, PCG, SDL 3, Sobol и xoshiro / xoroshiro.

[Все группы операторов](../operators.ru.md)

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

- `random\SDL_srand` — Задать начальное состояние генератора псевдослучайных чисел.
- `random\gb_random_init`
- `random\lmx_ea_srand`
- `random\lmx_rng_seed`
- `random\pcg32_srandom`
- `random\pcg64_srandom`
- `random\pcg_mcg_128_srandom_r`
- `random\pcg_mcg_16_srandom_r`
- `random\pcg_mcg_32_srandom_r`
- `random\pcg_mcg_64_srandom_r`
- `random\pcg_mcg_8_srandom_r`
- `random\pcg_oneseq_128_srandom_r`
- `random\pcg_oneseq_16_srandom_r`
- `random\pcg_oneseq_32_srandom_r`
- `random\pcg_oneseq_64_srandom_r`
- `random\pcg_oneseq_8_srandom_r`
- `random\pcg_setseq_128_srandom_r`
- `random\pcg_setseq_16_srandom_r`
- `random\pcg_setseq_32_srandom_r`
- `random\pcg_setseq_64_srandom_r`
- `random\pcg_setseq_8_srandom_r`
- `random\pcg_unique_128_srandom_r`
- `random\pcg_unique_16_srandom_r`
- `random\pcg_unique_32_srandom_r`
- `random\pcg_unique_64_srandom_r`
- `random\pcg_unique_8_srandom_r`

<a id="purpose-generation"></a>
## Генерация значений


<a id="family-random-common"></a>
### Генерация чисел и идентификаторов

- `random\SDL_rand` — Сгенерировать псевдослучайное число меньше `n` при положительном `n`.
- `random\SDL_rand_bits` — Сгенерировать 32 псевдослучайных бита.
- `random\SDL_rand_bits_r` — Сгенерировать 32 псевдослучайных бита.
- `random\SDL_rand_r` — Сгенерировать псевдослучайное число меньше `n` при положительном `n`.
- `random\apr_uuid_format` — Преобразовать UUID в строку стандартного формата.
- `random\apr_uuid_get` — Сгенерировать и вернуть новый UUID.
- `random\apr_uuid_parse` — Прочитать UUID из строки стандартного формата.
- `random\gb_random_gen_isize`
- `random\gb_random_gen_u32`
- `random\gb_random_gen_u32_unique`
- `random\gb_random_gen_u64`
- `random\lmx_ea_rand`
- `random\lmx_ea_rand_r`
- `random\lmx_rng_next`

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

- `random\pcg32_random`
- `random\pcg64_random`


<a id="family-pcg-mcg"></a>
### PCG: мультипликативный генератор

- `random\pcg_mcg_128_rxs_m_64_random_r`
- `random\pcg_mcg_128_xsh_rr_64_random_r`
- `random\pcg_mcg_128_xsh_rs_64_random_r`
- `random\pcg_mcg_128_xsl_rr_64_random_r`
- `random\pcg_mcg_16_rxs_m_8_random_r`
- `random\pcg_mcg_16_xsh_rr_8_random_r`
- `random\pcg_mcg_16_xsh_rs_8_random_r`
- `random\pcg_mcg_32_rxs_m_16_random_r`
- `random\pcg_mcg_32_xsh_rr_16_random_r`
- `random\pcg_mcg_32_xsh_rs_16_random_r`
- `random\pcg_mcg_64_rxs_m_32_random_r`
- `random\pcg_mcg_64_xsh_rr_32_random_r`
- `random\pcg_mcg_64_xsh_rs_32_random_r`
- `random\pcg_mcg_64_xsl_rr_32_random_r`


<a id="family-pcg-single"></a>
### PCG: общий параметр потока

- `random\pcg_oneseq_128_rxs_m_64_random_r`
- `random\pcg_oneseq_128_rxs_m_xs_128_random_r`
- `random\pcg_oneseq_128_xsh_rr_64_random_r`
- `random\pcg_oneseq_128_xsh_rs_64_random_r`
- `random\pcg_oneseq_128_xsl_rr_64_random_r`
- `random\pcg_oneseq_128_xsl_rr_rr_128_random_r`
- `random\pcg_oneseq_16_rxs_m_8_random_r`
- `random\pcg_oneseq_16_rxs_m_xs_16_random_r`
- `random\pcg_oneseq_16_xsh_rr_8_random_r`
- `random\pcg_oneseq_16_xsh_rs_8_random_r`
- `random\pcg_oneseq_32_rxs_m_16_random_r`
- `random\pcg_oneseq_32_rxs_m_xs_32_random_r`
- `random\pcg_oneseq_32_xsh_rr_16_random_r`
- `random\pcg_oneseq_32_xsh_rs_16_random_r`
- `random\pcg_oneseq_64_rxs_m_32_random_r`
- `random\pcg_oneseq_64_rxs_m_xs_64_random_r`
- `random\pcg_oneseq_64_xsh_rr_32_random_r`
- `random\pcg_oneseq_64_xsh_rs_32_random_r`
- `random\pcg_oneseq_64_xsl_rr_32_random_r`
- `random\pcg_oneseq_64_xsl_rr_rr_64_random_r`
- `random\pcg_oneseq_8_rxs_m_xs_8_random_r`


<a id="family-pcg-selected"></a>
### PCG: выбор потока

- `random\pcg_setseq_128_rxs_m_64_random_r`
- `random\pcg_setseq_128_rxs_m_xs_128_random_r`
- `random\pcg_setseq_128_xsh_rr_64_random_r`
- `random\pcg_setseq_128_xsh_rs_64_random_r`
- `random\pcg_setseq_128_xsl_rr_64_random_r`
- `random\pcg_setseq_128_xsl_rr_rr_128_random_r`
- `random\pcg_setseq_16_rxs_m_8_random_r`
- `random\pcg_setseq_16_rxs_m_xs_16_random_r`
- `random\pcg_setseq_16_xsh_rr_8_random_r`
- `random\pcg_setseq_16_xsh_rs_8_random_r`
- `random\pcg_setseq_32_rxs_m_16_random_r`
- `random\pcg_setseq_32_rxs_m_xs_32_random_r`
- `random\pcg_setseq_32_xsh_rr_16_random_r`
- `random\pcg_setseq_32_xsh_rs_16_random_r`
- `random\pcg_setseq_64_rxs_m_32_random_r`
- `random\pcg_setseq_64_rxs_m_xs_64_random_r`
- `random\pcg_setseq_64_xsh_rr_32_random_r`
- `random\pcg_setseq_64_xsh_rs_32_random_r`
- `random\pcg_setseq_64_xsl_rr_32_random_r`
- `random\pcg_setseq_64_xsl_rr_rr_64_random_r`
- `random\pcg_setseq_8_rxs_m_xs_8_random_r`


<a id="family-pcg-unique"></a>
### PCG: поток экземпляра

- `random\pcg_unique_128_rxs_m_64_random_r`
- `random\pcg_unique_128_rxs_m_xs_128_random_r`
- `random\pcg_unique_128_xsh_rr_64_random_r`
- `random\pcg_unique_128_xsh_rs_64_random_r`
- `random\pcg_unique_128_xsl_rr_64_random_r`
- `random\pcg_unique_128_xsl_rr_rr_128_random_r`
- `random\pcg_unique_16_rxs_m_8_random_r`
- `random\pcg_unique_16_rxs_m_xs_16_random_r`
- `random\pcg_unique_16_xsh_rr_8_random_r`
- `random\pcg_unique_16_xsh_rs_8_random_r`
- `random\pcg_unique_32_rxs_m_16_random_r`
- `random\pcg_unique_32_rxs_m_xs_32_random_r`
- `random\pcg_unique_32_xsh_rr_16_random_r`
- `random\pcg_unique_32_xsh_rs_16_random_r`
- `random\pcg_unique_64_rxs_m_32_random_r`
- `random\pcg_unique_64_rxs_m_xs_64_random_r`
- `random\pcg_unique_64_xsh_rr_32_random_r`
- `random\pcg_unique_64_xsh_rs_32_random_r`
- `random\pcg_unique_64_xsl_rr_32_random_r`
- `random\pcg_unique_64_xsl_rr_rr_64_random_r`


<a id="purpose-bounded"></a>
## Ограниченный диапазон и распределения

Генератор ограниченного диапазона принимает его границу или параметры распределения. Выберите этот интерфейс, когда результат должен удовлетворять заданному диапазону.


<a id="family-random-bounded"></a>
### Значения в заданном диапазоне

- `random\SDL_randf` — Сгенерировать равномерно распределённое псевдослучайное число с плавающей точкой меньше 1.0.
- `random\SDL_randf_r` — Сгенерировать равномерно распределённое псевдослучайное число с плавающей точкой меньше 1.0.
- `random\c99_gsl_rng_uniform`
- `random\gb_random_range_f64`
- `random\gb_random_range_i64`
- `random\gb_random_range_isize`
- `random\lmx_rng_uniform`


<a id="family-pcg-common-2"></a>
### PCG: общие преобразования

- `random\pcg32_boundedrand`
- `random\pcg64_boundedrand`


<a id="family-pcg-mcg-2"></a>
### PCG: мультипликативный генератор

- `random\pcg_mcg_128_rxs_m_64_boundedrand_r`
- `random\pcg_mcg_128_xsh_rr_64_boundedrand_r`
- `random\pcg_mcg_128_xsh_rs_64_boundedrand_r`
- `random\pcg_mcg_128_xsl_rr_64_boundedrand_r`
- `random\pcg_mcg_16_rxs_m_8_boundedrand_r`
- `random\pcg_mcg_16_xsh_rr_8_boundedrand_r`
- `random\pcg_mcg_16_xsh_rs_8_boundedrand_r`
- `random\pcg_mcg_32_rxs_m_16_boundedrand_r`
- `random\pcg_mcg_32_xsh_rr_16_boundedrand_r`
- `random\pcg_mcg_32_xsh_rs_16_boundedrand_r`
- `random\pcg_mcg_64_rxs_m_32_boundedrand_r`
- `random\pcg_mcg_64_xsh_rr_32_boundedrand_r`
- `random\pcg_mcg_64_xsh_rs_32_boundedrand_r`
- `random\pcg_mcg_64_xsl_rr_32_boundedrand_r`


<a id="family-pcg-single-2"></a>
### PCG: общий параметр потока

- `random\pcg_oneseq_128_rxs_m_64_boundedrand_r`
- `random\pcg_oneseq_128_rxs_m_xs_128_boundedrand_r`
- `random\pcg_oneseq_128_xsh_rr_64_boundedrand_r`
- `random\pcg_oneseq_128_xsh_rs_64_boundedrand_r`
- `random\pcg_oneseq_128_xsl_rr_64_boundedrand_r`
- `random\pcg_oneseq_128_xsl_rr_rr_128_boundedrand_r`
- `random\pcg_oneseq_16_rxs_m_8_boundedrand_r`
- `random\pcg_oneseq_16_rxs_m_xs_16_boundedrand_r`
- `random\pcg_oneseq_16_xsh_rr_8_boundedrand_r`
- `random\pcg_oneseq_16_xsh_rs_8_boundedrand_r`
- `random\pcg_oneseq_32_rxs_m_16_boundedrand_r`
- `random\pcg_oneseq_32_rxs_m_xs_32_boundedrand_r`
- `random\pcg_oneseq_32_xsh_rr_16_boundedrand_r`
- `random\pcg_oneseq_32_xsh_rs_16_boundedrand_r`
- `random\pcg_oneseq_64_rxs_m_32_boundedrand_r`
- `random\pcg_oneseq_64_rxs_m_xs_64_boundedrand_r`
- `random\pcg_oneseq_64_xsh_rr_32_boundedrand_r`
- `random\pcg_oneseq_64_xsh_rs_32_boundedrand_r`
- `random\pcg_oneseq_64_xsl_rr_32_boundedrand_r`
- `random\pcg_oneseq_64_xsl_rr_rr_64_boundedrand_r`
- `random\pcg_oneseq_8_rxs_m_xs_8_boundedrand_r`


<a id="family-pcg-selected-2"></a>
### PCG: выбор потока

- `random\pcg_setseq_128_rxs_m_64_boundedrand_r`
- `random\pcg_setseq_128_rxs_m_xs_128_boundedrand_r`
- `random\pcg_setseq_128_xsh_rr_64_boundedrand_r`
- `random\pcg_setseq_128_xsh_rs_64_boundedrand_r`
- `random\pcg_setseq_128_xsl_rr_64_boundedrand_r`
- `random\pcg_setseq_128_xsl_rr_rr_128_boundedrand_r`
- `random\pcg_setseq_16_rxs_m_8_boundedrand_r`
- `random\pcg_setseq_16_rxs_m_xs_16_boundedrand_r`
- `random\pcg_setseq_16_xsh_rr_8_boundedrand_r`
- `random\pcg_setseq_16_xsh_rs_8_boundedrand_r`
- `random\pcg_setseq_32_rxs_m_16_boundedrand_r`
- `random\pcg_setseq_32_rxs_m_xs_32_boundedrand_r`
- `random\pcg_setseq_32_xsh_rr_16_boundedrand_r`
- `random\pcg_setseq_32_xsh_rs_16_boundedrand_r`
- `random\pcg_setseq_64_rxs_m_32_boundedrand_r`
- `random\pcg_setseq_64_rxs_m_xs_64_boundedrand_r`
- `random\pcg_setseq_64_xsh_rr_32_boundedrand_r`
- `random\pcg_setseq_64_xsh_rs_32_boundedrand_r`
- `random\pcg_setseq_64_xsl_rr_32_boundedrand_r`
- `random\pcg_setseq_64_xsl_rr_rr_64_boundedrand_r`
- `random\pcg_setseq_8_rxs_m_xs_8_boundedrand_r`


<a id="family-pcg-unique-2"></a>
### PCG: поток экземпляра

- `random\pcg_unique_128_rxs_m_64_boundedrand_r`
- `random\pcg_unique_128_rxs_m_xs_128_boundedrand_r`
- `random\pcg_unique_128_xsh_rr_64_boundedrand_r`
- `random\pcg_unique_128_xsh_rs_64_boundedrand_r`
- `random\pcg_unique_128_xsl_rr_64_boundedrand_r`
- `random\pcg_unique_128_xsl_rr_rr_128_boundedrand_r`
- `random\pcg_unique_16_rxs_m_8_boundedrand_r`
- `random\pcg_unique_16_rxs_m_xs_16_boundedrand_r`
- `random\pcg_unique_16_xsh_rr_8_boundedrand_r`
- `random\pcg_unique_16_xsh_rs_8_boundedrand_r`
- `random\pcg_unique_32_rxs_m_16_boundedrand_r`
- `random\pcg_unique_32_rxs_m_xs_32_boundedrand_r`
- `random\pcg_unique_32_xsh_rr_16_boundedrand_r`
- `random\pcg_unique_32_xsh_rs_16_boundedrand_r`
- `random\pcg_unique_64_rxs_m_32_boundedrand_r`
- `random\pcg_unique_64_rxs_m_xs_64_boundedrand_r`
- `random\pcg_unique_64_xsh_rr_32_boundedrand_r`
- `random\pcg_unique_64_xsh_rs_32_boundedrand_r`
- `random\pcg_unique_64_xsl_rr_32_boundedrand_r`
- `random\pcg_unique_64_xsl_rr_rr_64_boundedrand_r`


<a id="purpose-jump"></a>
## Переходы и независимые потоки

- `random\lmx_rng_jump`
- `random\lmx_rng_jump_ce`
- `random\lmx_rng_jump_n`
- `random\lmx_rng_long_jump`
- `random\pcg32_advance`
- `random\pcg64_advance`
- `random\pcg_advance_lcg_128`
- `random\pcg_advance_lcg_16`
- `random\pcg_advance_lcg_32`
- `random\pcg_advance_lcg_64`
- `random\pcg_advance_lcg_8`
- `random\pcg_mcg_128_advance_r`
- `random\pcg_mcg_16_advance_r`
- `random\pcg_mcg_32_advance_r`
- `random\pcg_mcg_64_advance_r`
- `random\pcg_mcg_8_advance_r`
- `random\pcg_oneseq_128_advance_r`
- `random\pcg_oneseq_16_advance_r`
- `random\pcg_oneseq_32_advance_r`
- `random\pcg_oneseq_64_advance_r`
- `random\pcg_oneseq_8_advance_r`
- `random\pcg_setseq_128_advance_r`
- `random\pcg_setseq_16_advance_r`
- `random\pcg_setseq_32_advance_r`
- `random\pcg_setseq_64_advance_r`
- `random\pcg_setseq_8_advance_r`
- `random\pcg_unique_128_advance_r`
- `random\pcg_unique_16_advance_r`
- `random\pcg_unique_32_advance_r`
- `random\pcg_unique_64_advance_r`
- `random\pcg_unique_8_advance_r`

<a id="purpose-low-discrepancy"></a>
## Последовательности низкой дисперсии

Последовательность Sobol используется для равномерного покрытия многомерной области. Размерность и состояние последовательности задаются явно; целочисленные вспомогательные операции описаны рядом.

- `random\lmx_sobol_i4_bit_hi1`
- `random\lmx_sobol_i4_bit_lo0`
- `random\lmx_sobol_i4_sobol`
- `random\lmx_sobol_i4_sobol_generate`
- `random\lmx_sobol_i4_uniform`
- `random\lmx_sobol_i8_bit_hi1`
- `random\lmx_sobol_i8_bit_lo0`
- `random\lmx_sobol_i8_max`
- `random\lmx_sobol_i8_min`
- `random\lmx_sobol_i8_sobol`
- `random\lmx_sobol_i8_sobol_generate`
- `random\lmx_sobol_i8_uniform`
- `random\lmx_sobol_r4_nint`
- `random\lmx_sobol_r4_uniform_01`
- `random\lmx_sobol_r8_nint`
- `random\lmx_sobol_r8_uniform_01`
- `random\lmx_sobol_r8mat_write`
- `random\lmx_sobol_tau_sobol`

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

- `random\apr_crypto_sha256_new` — Выделить и инициализировать контекст SHA-256.
- `random\apr_random_add_entropy` — Перемешать пулы случайных данных.
- `random\apr_random_after_fork` — Перемешать пулы случайных данных после `fork`.
- `random\apr_random_barrier` — Обеспечить примешивание `E` бит условной энтропии в PRNG перед дальнейшим получением случайных данных.
- `random\apr_random_init` — Инициализировать состояние PRNG.
- `random\apr_random_insecure_bytes` — Сгенерировать случайные байты без криптографических гарантий.
- `random\apr_random_insecure_ready`
- `random\apr_random_secure_bytes` — Сгенерировать криптографически стойкие случайные байты.
- `random\apr_random_secure_ready`
- `random\apr_random_standard_new` — Выделить и инициализировать новое состояние PRNG через `apr_crypto_sha256_new`.
- `random\mbedtls_entropy_add_source` — Добавить источник энтропии для опроса; потокобезопасность обеспечивается при `MBEDTLS_THREADING_C`.
- `random\mbedtls_entropy_free` — Освободить данные контекста.
- `random\mbedtls_entropy_func` — Получить энтропию из накопителя, не более `MBEDTLS_ENTROPY_BLOCK_SIZE`; потокобезопасность обеспечивается при `MBEDTLS_THREADING_C`.
- `random\mbedtls_entropy_gather` — Дополнительно опросить источники энтропии для накопителя; потокобезопасность обеспечивается при `MBEDTLS_THREADING_C`.
- `random\mbedtls_entropy_init`
- `random\mbedtls_entropy_self_test`
- `random\mbedtls_entropy_source_self_test`
- `random\mbedtls_entropy_update_manual` — Вручную добавить данные в накопитель энтропии; потокобезопасность обеспечивается при `MBEDTLS_THREADING_C`.
- `random\mbedtls_entropy_update_nv_seed` — Обновить файл начального состояния в энергонезависимой памяти NV из текущего пула энтропии.
- `random\mbedtls_entropy_update_seed_file` — Прочитать и обновить файл начального состояния генератора.
- `random\mbedtls_entropy_write_seed_file` — Записать файл начального состояния генератора.
- `random\randombytes`
- `random\randombytes_buf`
- `random\randombytes_buf_deterministic`
- `random\randombytes_close`
- `random\randombytes_implementation_name`
- `random\randombytes_random`
- `random\randombytes_seedbytes`
- `random\randombytes_set_implementation`
- `random\randombytes_stir`
- `random\randombytes_uniform`

<a id="purpose-state"></a>
## Преобразования состояния

Здесь преобразуется код состояния или выходное слово генератора. Чистое выходное преобразование принимает значение состояния и возвращает число; продвижение генератора выполняют отдельные методы шага.


<a id="family-pcg-mcg-3"></a>
### PCG: мультипликативный генератор

- `random\pcg_mcg_128_step_r`
- `random\pcg_mcg_16_step_r`
- `random\pcg_mcg_32_step_r`
- `random\pcg_mcg_64_step_r`
- `random\pcg_mcg_8_step_r`


<a id="family-pcg-single-3"></a>
### PCG: общий параметр потока

- `random\pcg_oneseq_128_step_r`
- `random\pcg_oneseq_16_step_r`
- `random\pcg_oneseq_32_step_r`
- `random\pcg_oneseq_64_step_r`
- `random\pcg_oneseq_8_step_r`


<a id="family-pcg-common-3"></a>
### PCG: общие преобразования

- `random\pcg_output_rxs_m_128_64`
- `random\pcg_output_rxs_m_16_8`
- `random\pcg_output_rxs_m_32_16`
- `random\pcg_output_rxs_m_64_32`
- `random\pcg_output_rxs_m_xs_128_128`
- `random\pcg_output_rxs_m_xs_16_16`
- `random\pcg_output_rxs_m_xs_32_32`
- `random\pcg_output_rxs_m_xs_64_64`
- `random\pcg_output_rxs_m_xs_8_8`
- `random\pcg_output_xsh_rr_128_64`
- `random\pcg_output_xsh_rr_16_8`
- `random\pcg_output_xsh_rr_32_16`
- `random\pcg_output_xsh_rr_64_32`
- `random\pcg_output_xsh_rs_128_64`
- `random\pcg_output_xsh_rs_16_8`
- `random\pcg_output_xsh_rs_32_16`
- `random\pcg_output_xsh_rs_64_32`
- `random\pcg_output_xsl_rr_128_64`
- `random\pcg_output_xsl_rr_64_32`
- `random\pcg_output_xsl_rr_rr_128_128`
- `random\pcg_output_xsl_rr_rr_64_64`
- `random\pcg_rotr_128`
- `random\pcg_rotr_16`
- `random\pcg_rotr_32`
- `random\pcg_rotr_64`
- `random\pcg_rotr_8`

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

- `random\pcg_setseq_128_step_r`
- `random\pcg_setseq_16_step_r`
- `random\pcg_setseq_32_step_r`
- `random\pcg_setseq_64_step_r`
- `random\pcg_setseq_8_step_r`


<a id="family-pcg-unique-3"></a>
### PCG: поток экземпляра

- `random\pcg_unique_128_step_r`
- `random\pcg_unique_16_step_r`
- `random\pcg_unique_32_step_r`
- `random\pcg_unique_64_step_r`
- `random\pcg_unique_8_step_r`


[Все группы операторов](../operators.ru.md)
