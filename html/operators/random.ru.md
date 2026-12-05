# Случайные числа

Случайные числа — библиотеки Apache APR, Apache APR-util, Embedded Artistry libc, gb, libsodium, Mbed TLS, PCG, SDL 3, Sobol и xoshiro / xoroshiro.

[Все группы операторов](../operators.ru.md)

Группа: `random`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_libsodium.lm3) | [Каталог](../../docs/core_catalog/catalog/base_libsodium.lmx) |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_mbedtls.lm3) | [Каталог](../../docs/core_catalog/catalog/base_mbedtls.lmx) |
| Sobol | [Справка](../../docs/core_catalog/bindings/base_sobol.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_sobol.lm3) | [Каталог](../../docs/core_catalog/catalog/base_sobol.lmx) |
| xoshiro / xoroshiro | [Справка](../../docs/core_catalog/bindings/base_xoshiro.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_xoshiro.lm3) | [Каталог](../../docs/core_catalog/catalog/base_xoshiro.lmx) |
| Embedded Artistry libc | [Справка](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3) | [Каталог](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx) |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/bundles_extra_gb.lm3) | [Каталог](../../docs/core_catalog/catalog/bundles_extra_gb.lmx) |
| PCG | [Справка](../../docs/core_catalog/bindings/numeric_extra_pcg_c.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3) | [Каталог](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx) |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_apr.lmx) |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx) |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx) |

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

- [`random\SDL_srand`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6342) — Задать начальное состояние генератора псевдослучайных чисел.
- [`random\gb_random_init`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L591)
- [`random\lmx_ea_srand`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L97)
- [`random\lmx_rng_seed`](../../docs/core_catalog/catalog/base_xoshiro.lmx#L47)
- [`random\pcg32_srandom`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L88)
- [`random\pcg64_srandom`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L116)
- [`random\pcg_mcg_128_srandom_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L154)
- [`random\pcg_mcg_16_srandom_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L165)
- [`random\pcg_mcg_32_srandom_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L174)
- [`random\pcg_mcg_64_srandom_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L183)
- [`random\pcg_mcg_8_srandom_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L192)
- [`random\pcg_oneseq_128_srandom_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L199)
- [`random\pcg_oneseq_16_srandom_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L214)
- [`random\pcg_oneseq_32_srandom_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L225)
- [`random\pcg_oneseq_64_srandom_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L236)
- [`random\pcg_oneseq_8_srandom_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L249)
- [`random\pcg_setseq_128_srandom_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L282)
- [`random\pcg_setseq_16_srandom_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L297)
- [`random\pcg_setseq_32_srandom_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L308)
- [`random\pcg_setseq_64_srandom_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L319)
- [`random\pcg_setseq_8_srandom_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L332)
- [`random\pcg_unique_128_srandom_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L339)
- [`random\pcg_unique_16_srandom_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L354)
- [`random\pcg_unique_32_srandom_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L365)
- [`random\pcg_unique_64_srandom_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L376)
- [`random\pcg_unique_8_srandom_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L387)

<a id="purpose-generation"></a>
## Генерация значений

- [`random\SDL_rand`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6315) — Сгенерировать псевдослучайное число меньше `n` при положительном `n`.
- [`random\SDL_rand_bits`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6316) — Сгенерировать 32 псевдослучайных бита.
- [`random\SDL_rand_bits_r`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6317) — Сгенерировать 32 псевдослучайных бита.
- [`random\SDL_rand_r`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6318) — Сгенерировать псевдослучайное число меньше `n` при положительном `n`.
- [`random\apr_uuid_format`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L454) — Преобразовать UUID в строку стандартного формата.
- [`random\apr_uuid_get`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L455) — Сгенерировать и вернуть новый UUID.
- [`random\apr_uuid_parse`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L456) — Прочитать UUID из строки стандартного формата.
- [`random\gb_random_gen_isize`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L587)
- [`random\gb_random_gen_u32`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L588)
- [`random\gb_random_gen_u32_unique`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L589)
- [`random\gb_random_gen_u64`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L590)
- [`random\lmx_ea_rand`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L95)
- [`random\lmx_ea_rand_r`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L96)
- [`random\lmx_rng_next`](../../docs/core_catalog/catalog/base_xoshiro.lmx#L46)
- [`random\pcg32_random`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L86)
- [`random\pcg64_random`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L114)
- [`random\pcg_mcg_128_rxs_m_64_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L153)
- [`random\pcg_mcg_128_xsh_rr_64_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L157)
- [`random\pcg_mcg_128_xsh_rs_64_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L159)
- [`random\pcg_mcg_128_xsl_rr_64_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L161)
- [`random\pcg_mcg_16_rxs_m_8_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L164)
- [`random\pcg_mcg_16_xsh_rr_8_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L168)
- [`random\pcg_mcg_16_xsh_rs_8_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L170)
- [`random\pcg_mcg_32_rxs_m_16_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L173)
- [`random\pcg_mcg_32_xsh_rr_16_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L177)
- [`random\pcg_mcg_32_xsh_rs_16_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L179)
- [`random\pcg_mcg_64_rxs_m_32_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L182)
- [`random\pcg_mcg_64_xsh_rr_32_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L186)
- [`random\pcg_mcg_64_xsh_rs_32_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L188)
- [`random\pcg_mcg_64_xsl_rr_32_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L190)
- [`random\pcg_oneseq_128_rxs_m_64_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L196)
- [`random\pcg_oneseq_128_rxs_m_xs_128_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L198)
- [`random\pcg_oneseq_128_xsh_rr_64_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L202)
- [`random\pcg_oneseq_128_xsh_rs_64_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L204)
- [`random\pcg_oneseq_128_xsl_rr_64_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L206)
- [`random\pcg_oneseq_128_xsl_rr_rr_128_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L208)
- [`random\pcg_oneseq_16_rxs_m_8_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L211)
- [`random\pcg_oneseq_16_rxs_m_xs_16_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L213)
- [`random\pcg_oneseq_16_xsh_rr_8_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L217)
- [`random\pcg_oneseq_16_xsh_rs_8_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L219)
- [`random\pcg_oneseq_32_rxs_m_16_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L222)
- [`random\pcg_oneseq_32_rxs_m_xs_32_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L224)
- [`random\pcg_oneseq_32_xsh_rr_16_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L228)
- [`random\pcg_oneseq_32_xsh_rs_16_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L230)
- [`random\pcg_oneseq_64_rxs_m_32_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L233)
- [`random\pcg_oneseq_64_rxs_m_xs_64_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L235)
- [`random\pcg_oneseq_64_xsh_rr_32_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L239)
- [`random\pcg_oneseq_64_xsh_rs_32_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L241)
- [`random\pcg_oneseq_64_xsl_rr_32_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L243)
- [`random\pcg_oneseq_64_xsl_rr_rr_64_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L245)
- [`random\pcg_oneseq_8_rxs_m_xs_8_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L248)
- [`random\pcg_setseq_128_rxs_m_64_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L279)
- [`random\pcg_setseq_128_rxs_m_xs_128_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L281)
- [`random\pcg_setseq_128_xsh_rr_64_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L285)
- [`random\pcg_setseq_128_xsh_rs_64_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L287)
- [`random\pcg_setseq_128_xsl_rr_64_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L289)
- [`random\pcg_setseq_128_xsl_rr_rr_128_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L291)
- [`random\pcg_setseq_16_rxs_m_8_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L294)
- [`random\pcg_setseq_16_rxs_m_xs_16_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L296)
- [`random\pcg_setseq_16_xsh_rr_8_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L300)
- [`random\pcg_setseq_16_xsh_rs_8_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L302)
- [`random\pcg_setseq_32_rxs_m_16_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L305)
- [`random\pcg_setseq_32_rxs_m_xs_32_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L307)
- [`random\pcg_setseq_32_xsh_rr_16_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L311)
- [`random\pcg_setseq_32_xsh_rs_16_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L313)
- [`random\pcg_setseq_64_rxs_m_32_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L316)
- [`random\pcg_setseq_64_rxs_m_xs_64_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L318)
- [`random\pcg_setseq_64_xsh_rr_32_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L322)
- [`random\pcg_setseq_64_xsh_rs_32_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L324)
- [`random\pcg_setseq_64_xsl_rr_32_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L326)
- [`random\pcg_setseq_64_xsl_rr_rr_64_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L328)
- [`random\pcg_setseq_8_rxs_m_xs_8_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L331)
- [`random\pcg_unique_128_rxs_m_64_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L336)
- [`random\pcg_unique_128_rxs_m_xs_128_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L338)
- [`random\pcg_unique_128_xsh_rr_64_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L342)
- [`random\pcg_unique_128_xsh_rs_64_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L344)
- [`random\pcg_unique_128_xsl_rr_64_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L346)
- [`random\pcg_unique_128_xsl_rr_rr_128_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L348)
- [`random\pcg_unique_16_rxs_m_8_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L351)
- [`random\pcg_unique_16_rxs_m_xs_16_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L353)
- [`random\pcg_unique_16_xsh_rr_8_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L357)
- [`random\pcg_unique_16_xsh_rs_8_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L359)
- [`random\pcg_unique_32_rxs_m_16_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L362)
- [`random\pcg_unique_32_rxs_m_xs_32_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L364)
- [`random\pcg_unique_32_xsh_rr_16_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L368)
- [`random\pcg_unique_32_xsh_rs_16_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L370)
- [`random\pcg_unique_64_rxs_m_32_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L373)
- [`random\pcg_unique_64_rxs_m_xs_64_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L375)
- [`random\pcg_unique_64_xsh_rr_32_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L379)
- [`random\pcg_unique_64_xsh_rs_32_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L381)
- [`random\pcg_unique_64_xsl_rr_32_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L383)
- [`random\pcg_unique_64_xsl_rr_rr_64_random_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L385)

<a id="example-capi_7976a554554eb93e"></a>
### Пример: `random\lmx_rng_next`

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

[Пример и проверка результата](../../docs/core_catalog/bindings/base_xoshiro.help.lmx)

<a id="purpose-bounded"></a>
## Ограниченный диапазон и распределения

- [`random\SDL_randf`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6319) — Сгенерировать равномерно распределённое псевдослучайное число с плавающей точкой меньше 1.0.
- [`random\SDL_randf_r`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6320) — Сгенерировать равномерно распределённое псевдослучайное число с плавающей точкой меньше 1.0.
- [`random\c99_gsl_rng_uniform`](../../docs/core_catalog/catalog/base_xoshiro.lmx#L41)
- [`random\gb_random_range_f64`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L592)
- [`random\gb_random_range_i64`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L593)
- [`random\gb_random_range_isize`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L594)
- [`random\lmx_rng_uniform`](../../docs/core_catalog/catalog/base_xoshiro.lmx#L48)
- [`random\pcg32_boundedrand`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L84)
- [`random\pcg64_boundedrand`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L112)
- [`random\pcg_mcg_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L152)
- [`random\pcg_mcg_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L156)
- [`random\pcg_mcg_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L158)
- [`random\pcg_mcg_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L160)
- [`random\pcg_mcg_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L163)
- [`random\pcg_mcg_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L167)
- [`random\pcg_mcg_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L169)
- [`random\pcg_mcg_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L172)
- [`random\pcg_mcg_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L176)
- [`random\pcg_mcg_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L178)
- [`random\pcg_mcg_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L181)
- [`random\pcg_mcg_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L185)
- [`random\pcg_mcg_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L187)
- [`random\pcg_mcg_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L189)
- [`random\pcg_oneseq_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L195)
- [`random\pcg_oneseq_128_rxs_m_xs_128_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L197)
- [`random\pcg_oneseq_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L201)
- [`random\pcg_oneseq_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L203)
- [`random\pcg_oneseq_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L205)
- [`random\pcg_oneseq_128_xsl_rr_rr_128_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L207)
- [`random\pcg_oneseq_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L210)
- [`random\pcg_oneseq_16_rxs_m_xs_16_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L212)
- [`random\pcg_oneseq_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L216)
- [`random\pcg_oneseq_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L218)
- [`random\pcg_oneseq_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L221)
- [`random\pcg_oneseq_32_rxs_m_xs_32_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L223)
- [`random\pcg_oneseq_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L227)
- [`random\pcg_oneseq_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L229)
- [`random\pcg_oneseq_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L232)
- [`random\pcg_oneseq_64_rxs_m_xs_64_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L234)
- [`random\pcg_oneseq_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L238)
- [`random\pcg_oneseq_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L240)
- [`random\pcg_oneseq_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L242)
- [`random\pcg_oneseq_64_xsl_rr_rr_64_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L244)
- [`random\pcg_oneseq_8_rxs_m_xs_8_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L247)
- [`random\pcg_setseq_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L278)
- [`random\pcg_setseq_128_rxs_m_xs_128_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L280)
- [`random\pcg_setseq_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L284)
- [`random\pcg_setseq_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L286)
- [`random\pcg_setseq_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L288)
- [`random\pcg_setseq_128_xsl_rr_rr_128_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L290)
- [`random\pcg_setseq_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L293)
- [`random\pcg_setseq_16_rxs_m_xs_16_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L295)
- [`random\pcg_setseq_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L299)
- [`random\pcg_setseq_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L301)
- [`random\pcg_setseq_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L304)
- [`random\pcg_setseq_32_rxs_m_xs_32_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L306)
- [`random\pcg_setseq_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L310)
- [`random\pcg_setseq_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L312)
- [`random\pcg_setseq_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L315)
- [`random\pcg_setseq_64_rxs_m_xs_64_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L317)
- [`random\pcg_setseq_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L321)
- [`random\pcg_setseq_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L323)
- [`random\pcg_setseq_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L325)
- [`random\pcg_setseq_64_xsl_rr_rr_64_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L327)
- [`random\pcg_setseq_8_rxs_m_xs_8_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L330)
- [`random\pcg_unique_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L335)
- [`random\pcg_unique_128_rxs_m_xs_128_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L337)
- [`random\pcg_unique_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L341)
- [`random\pcg_unique_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L343)
- [`random\pcg_unique_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L345)
- [`random\pcg_unique_128_xsl_rr_rr_128_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L347)
- [`random\pcg_unique_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L350)
- [`random\pcg_unique_16_rxs_m_xs_16_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L352)
- [`random\pcg_unique_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L356)
- [`random\pcg_unique_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L358)
- [`random\pcg_unique_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L361)
- [`random\pcg_unique_32_rxs_m_xs_32_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L363)
- [`random\pcg_unique_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L367)
- [`random\pcg_unique_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L369)
- [`random\pcg_unique_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L372)
- [`random\pcg_unique_64_rxs_m_xs_64_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L374)
- [`random\pcg_unique_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L378)
- [`random\pcg_unique_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L380)
- [`random\pcg_unique_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L382)
- [`random\pcg_unique_64_xsl_rr_rr_64_boundedrand_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L384)

<a id="purpose-jump"></a>
## Переходы и независимые потоки

- [`random\lmx_rng_jump`](../../docs/core_catalog/catalog/base_xoshiro.lmx#L42)
- [`random\lmx_rng_jump_ce`](../../docs/core_catalog/catalog/base_xoshiro.lmx#L43)
- [`random\lmx_rng_jump_n`](../../docs/core_catalog/catalog/base_xoshiro.lmx#L44)
- [`random\lmx_rng_long_jump`](../../docs/core_catalog/catalog/base_xoshiro.lmx#L45)
- [`random\pcg32_advance`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L82)
- [`random\pcg64_advance`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L110)
- [`random\pcg_advance_lcg_128`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L146)
- [`random\pcg_advance_lcg_16`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L147)
- [`random\pcg_advance_lcg_32`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L148)
- [`random\pcg_advance_lcg_64`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L149)
- [`random\pcg_advance_lcg_8`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L150)
- [`random\pcg_mcg_128_advance_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L151)
- [`random\pcg_mcg_16_advance_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L162)
- [`random\pcg_mcg_32_advance_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L171)
- [`random\pcg_mcg_64_advance_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L180)
- [`random\pcg_mcg_8_advance_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L191)
- [`random\pcg_oneseq_128_advance_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L194)
- [`random\pcg_oneseq_16_advance_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L209)
- [`random\pcg_oneseq_32_advance_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L220)
- [`random\pcg_oneseq_64_advance_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L231)
- [`random\pcg_oneseq_8_advance_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L246)
- [`random\pcg_setseq_128_advance_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L277)
- [`random\pcg_setseq_16_advance_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L292)
- [`random\pcg_setseq_32_advance_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L303)
- [`random\pcg_setseq_64_advance_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L314)
- [`random\pcg_setseq_8_advance_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L329)
- [`random\pcg_unique_128_advance_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L334)
- [`random\pcg_unique_16_advance_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L349)
- [`random\pcg_unique_32_advance_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L360)
- [`random\pcg_unique_64_advance_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L371)
- [`random\pcg_unique_8_advance_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L386)

<a id="purpose-low-discrepancy"></a>
## Последовательности низкой дисперсии

- [`random\lmx_sobol_i4_bit_hi1`](../../docs/core_catalog/catalog/base_sobol.lmx#L41)
- [`random\lmx_sobol_i4_bit_lo0`](../../docs/core_catalog/catalog/base_sobol.lmx#L42)
- [`random\lmx_sobol_i4_sobol`](../../docs/core_catalog/catalog/base_sobol.lmx#L43)
- [`random\lmx_sobol_i4_sobol_generate`](../../docs/core_catalog/catalog/base_sobol.lmx#L44)
- [`random\lmx_sobol_i4_uniform`](../../docs/core_catalog/catalog/base_sobol.lmx#L45)
- [`random\lmx_sobol_i8_bit_hi1`](../../docs/core_catalog/catalog/base_sobol.lmx#L46)
- [`random\lmx_sobol_i8_bit_lo0`](../../docs/core_catalog/catalog/base_sobol.lmx#L47)
- [`random\lmx_sobol_i8_max`](../../docs/core_catalog/catalog/base_sobol.lmx#L48)
- [`random\lmx_sobol_i8_min`](../../docs/core_catalog/catalog/base_sobol.lmx#L49)
- [`random\lmx_sobol_i8_sobol`](../../docs/core_catalog/catalog/base_sobol.lmx#L50)
- [`random\lmx_sobol_i8_sobol_generate`](../../docs/core_catalog/catalog/base_sobol.lmx#L51)
- [`random\lmx_sobol_i8_uniform`](../../docs/core_catalog/catalog/base_sobol.lmx#L52)
- [`random\lmx_sobol_r4_nint`](../../docs/core_catalog/catalog/base_sobol.lmx#L53)
- [`random\lmx_sobol_r4_uniform_01`](../../docs/core_catalog/catalog/base_sobol.lmx#L54)
- [`random\lmx_sobol_r8_nint`](../../docs/core_catalog/catalog/base_sobol.lmx#L55)
- [`random\lmx_sobol_r8_uniform_01`](../../docs/core_catalog/catalog/base_sobol.lmx#L56)
- [`random\lmx_sobol_r8mat_write`](../../docs/core_catalog/catalog/base_sobol.lmx#L57)
- [`random\lmx_sobol_tau_sobol`](../../docs/core_catalog/catalog/base_sobol.lmx#L58)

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

В проверке примера ожидается: `11`.

[Пример и проверка результата](../../docs/core_catalog/bindings/base_sobol.help.lmx)

<a id="purpose-entropy"></a>
## Энтропия и защищённые случайные байты

- [`random\apr_crypto_sha256_new`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L290) — Выделить и инициализировать контекст SHA-256.
- [`random\apr_random_add_entropy`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L662) — Перемешать пулы случайных данных.
- [`random\apr_random_after_fork`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L663) — Перемешать пулы случайных данных после `fork`.
- [`random\apr_random_barrier`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L664) — Обеспечить примешивание `E` бит условной энтропии в PRNG перед дальнейшим получением случайных данных.
- [`random\apr_random_init`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L665) — Инициализировать состояние PRNG.
- [`random\apr_random_insecure_bytes`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L666) — Сгенерировать случайные байты без криптографических гарантий.
- [`random\apr_random_insecure_ready`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L667)
- [`random\apr_random_secure_bytes`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L668) — Сгенерировать криптографически стойкие случайные байты.
- [`random\apr_random_secure_ready`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L669)
- [`random\apr_random_standard_new`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L670) — Выделить и инициализировать новое состояние PRNG через `apr_crypto_sha256_new`.
- [`random\mbedtls_entropy_add_source`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L665) — Добавить источник энтропии для опроса; потокобезопасность обеспечивается при `MBEDTLS_THREADING_C`.
- [`random\mbedtls_entropy_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L667) — Освободить данные контекста.
- [`random\mbedtls_entropy_func`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L668) — Получить энтропию из накопителя, не более `MBEDTLS_ENTROPY_BLOCK_SIZE`; потокобезопасность обеспечивается при `MBEDTLS_THREADING_C`.
- [`random\mbedtls_entropy_gather`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L669) — Дополнительно опросить источники энтропии для накопителя; потокобезопасность обеспечивается при `MBEDTLS_THREADING_C`.
- [`random\mbedtls_entropy_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L670)
- [`random\mbedtls_entropy_self_test`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L671)
- [`random\mbedtls_entropy_source_self_test`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L672)
- [`random\mbedtls_entropy_update_manual`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L673) — Вручную добавить данные в накопитель энтропии; потокобезопасность обеспечивается при `MBEDTLS_THREADING_C`.
- [`random\mbedtls_entropy_update_nv_seed`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L674) — Обновить файл начального состояния в энергонезависимой памяти NV из текущего пула энтропии.
- [`random\mbedtls_entropy_update_seed_file`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L675) — Прочитать и обновить файл начального состояния генератора.
- [`random\mbedtls_entropy_write_seed_file`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L676) — Записать файл начального состояния генератора.
- [`random\randombytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L805)
- [`random\randombytes_buf`](../../docs/core_catalog/catalog/base_libsodium.lmx#L806)
- [`random\randombytes_buf_deterministic`](../../docs/core_catalog/catalog/base_libsodium.lmx#L807)
- [`random\randombytes_close`](../../docs/core_catalog/catalog/base_libsodium.lmx#L808)
- [`random\randombytes_implementation_name`](../../docs/core_catalog/catalog/base_libsodium.lmx#L809)
- [`random\randombytes_random`](../../docs/core_catalog/catalog/base_libsodium.lmx#L810)
- [`random\randombytes_seedbytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L811)
- [`random\randombytes_set_implementation`](../../docs/core_catalog/catalog/base_libsodium.lmx#L812)
- [`random\randombytes_stir`](../../docs/core_catalog/catalog/base_libsodium.lmx#L813)
- [`random\randombytes_uniform`](../../docs/core_catalog/catalog/base_libsodium.lmx#L814)

<a id="purpose-state"></a>
## Преобразования состояния

- [`random\pcg_mcg_128_step_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L155)
- [`random\pcg_mcg_16_step_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L166)
- [`random\pcg_mcg_32_step_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L175)
- [`random\pcg_mcg_64_step_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L184)
- [`random\pcg_mcg_8_step_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L193)
- [`random\pcg_oneseq_128_step_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L200)
- [`random\pcg_oneseq_16_step_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L215)
- [`random\pcg_oneseq_32_step_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L226)
- [`random\pcg_oneseq_64_step_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L237)
- [`random\pcg_oneseq_8_step_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L250)
- [`random\pcg_output_rxs_m_128_64`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L251)
- [`random\pcg_output_rxs_m_16_8`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L252)
- [`random\pcg_output_rxs_m_32_16`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L253)
- [`random\pcg_output_rxs_m_64_32`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L254)
- [`random\pcg_output_rxs_m_xs_128_128`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L255)
- [`random\pcg_output_rxs_m_xs_16_16`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L256)
- [`random\pcg_output_rxs_m_xs_32_32`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L257)
- [`random\pcg_output_rxs_m_xs_64_64`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L258)
- [`random\pcg_output_rxs_m_xs_8_8`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L259)
- [`random\pcg_output_xsh_rr_128_64`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L260)
- [`random\pcg_output_xsh_rr_16_8`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L261)
- [`random\pcg_output_xsh_rr_32_16`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L262)
- [`random\pcg_output_xsh_rr_64_32`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L263)
- [`random\pcg_output_xsh_rs_128_64`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L264)
- [`random\pcg_output_xsh_rs_16_8`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L265)
- [`random\pcg_output_xsh_rs_32_16`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L266)
- [`random\pcg_output_xsh_rs_64_32`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L267)
- [`random\pcg_output_xsl_rr_128_64`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L268)
- [`random\pcg_output_xsl_rr_64_32`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L269)
- [`random\pcg_output_xsl_rr_rr_128_128`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L270)
- [`random\pcg_output_xsl_rr_rr_64_64`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L271)
- [`random\pcg_rotr_128`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L272)
- [`random\pcg_rotr_16`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L273)
- [`random\pcg_rotr_32`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L274)
- [`random\pcg_rotr_64`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L275)
- [`random\pcg_rotr_8`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L276)
- [`random\pcg_setseq_128_step_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L283)
- [`random\pcg_setseq_16_step_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L298)
- [`random\pcg_setseq_32_step_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L309)
- [`random\pcg_setseq_64_step_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L320)
- [`random\pcg_setseq_8_step_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L333)
- [`random\pcg_unique_128_step_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L340)
- [`random\pcg_unique_16_step_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L355)
- [`random\pcg_unique_32_step_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L366)
- [`random\pcg_unique_64_step_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L377)
- [`random\pcg_unique_8_step_r`](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx#L388)

<a id="example-capi_29228789d5154372"></a>
### Пример: `random\pcg_output_rxs_m_xs_32_32`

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

[Пример и проверка результата](../../docs/core_catalog/bindings/numeric_extra_pcg_c.help.lmx)

[Все группы операторов](../operators.ru.md)
