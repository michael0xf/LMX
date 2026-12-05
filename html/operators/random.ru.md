# Случайные числа

Случайные числа — библиотеки Apache APR, Apache APR-util, Embedded Artistry libc, gb, libsodium, Mbed TLS, PCG, SDL 3, Sobol и xoshiro / xoroshiro.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `random`.

Для воспроизводимой последовательности подготовьте состояние генератора и начальное значение. Каждый шаг изменяет состояние; операции jump переводят его вперёд на заданный большой интервал. Криптографические байты и последовательности Sobol имеют отдельные интерфейсы.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/random.lm2#L444) | Аутентифицированное шифрование, хеширование и защищённая память. |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/random.lm2#L606) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |
| Sobol | [Справка](../../docs/core_catalog/bindings/base_sobol.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/random.lm2#L4501) | Последовательности Соболя и целочисленные операции в пространстве имён коллекции. |
| xoshiro / xoroshiro | [Справка](../../docs/core_catalog/bindings/base_xoshiro.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/random.lm2#L4780) | Псевдослучайный генератор с состоянием вызывающего, детерминированным шагом и переходами jump. |
| Embedded Artistry libc | [Справка](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/random.lm2#L260) | Строки, память и переносимые операции стандартной библиотеки. |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/random.lm2#L301) | Память, строки, контейнеры, файлы и системные службы. |
| PCG | [Справка](../../docs/core_catalog/bindings/numeric_extra_pcg_c.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/random.lm2#L782) | Воспроизводимые генераторы с явным состоянием и преобразованиями выходных значений. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/random.lm2#L8) | Apache Portable Runtime предоставляет пулы, коллекции и абстракции операционной системы. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/random.lm2#L195) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/random.lm2#L4376) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="adapter-examples"></a>
## Примеры адаптеров на LMX

- [Вызов `lmx_sobol_i4_bit_hi1` через именованную сигнатуру](../../docs/core_catalog/signatures/examples/usage.lm2#L5)

### Именованная сигнатура скалярного вызова

`highest` — указатель на метод адаптера с именованной сигнатурой `lmx_sobol_i4_bit_hi1`. Для `n = 7` старший установленный бит имеет позицию `3`, считая с единицы.

```lmx
DirectSignatureExample:
    return: int
    run:
        @C99Signatures_base_sobol\Facades\lmx_sobol_i4_bit_hi1: highest @random\lmx_sobol_i4_bit_hi1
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

- [`random\srand`](../../docs/core_catalog/bindings/random.lm2#L4414) — Задать начальное состояние генератора псевдослучайных чисел.
- [`random\gb\random_init`](../../docs/core_catalog/bindings/random.lm2#L366)
- [`random\lmx_ea_srand`](../../docs/core_catalog/bindings/random.lm2#L292)
- [`random\lmx_rng_seed`](../../docs/core_catalog/bindings/random.lm2#L4799)
- [`random\pcg32_srandom`](../../docs/core_catalog/bindings/random.lm2#L2243)
- [`random\pcg64_srandom`](../../docs/core_catalog/bindings/random.lm2#L1589)
- [`random\pcg_mcg_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L863)
- [`random\pcg_mcg_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1005)
- [`random\pcg_mcg_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1167)
- [`random\pcg_mcg_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1344)
- [`random\pcg_mcg_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1481)
- [`random\pcg_oneseq_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L868)
- [`random\pcg_oneseq_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1010)
- [`random\pcg_oneseq_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1172)
- [`random\pcg_oneseq_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1349)
- [`random\pcg_oneseq_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1486)
- [`random\pcg_setseq_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L886)
- [`random\pcg_setseq_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1028)
- [`random\pcg_setseq_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1190)
- [`random\pcg_setseq_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1367)
- [`random\pcg_setseq_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1504)
- [`random\pcg_unique_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L873)
- [`random\pcg_unique_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1015)
- [`random\pcg_unique_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1177)
- [`random\pcg_unique_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1354)
- [`random\pcg_unique_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1491)

<a id="purpose-generation"></a>
## Генерация значений


<a id="family-random-common"></a>
### Генерация чисел и идентификаторов

| Аргументы | Назначение и использование |
| --- | --- |
| `state`, `r`, `rng` | Изменяемое состояние генератора; каждый вызов продолжает его последовательность. |
| `n` | В `SDL_rand`/`SDL_rand_r` верхняя исключённая граница: результат от 0 до n−1. |
| `uuid`, `buffer`, `uuid_str` | UUID для генерации/разбора, выходной текстовый буфер или исходная строка UUID. |

- [`random\rand`](../../docs/core_catalog/bindings/random.lm2#L4404) — Сгенерировать псевдослучайное число меньше `n` при положительном `n`.
- [`random\rand_bits`](../../docs/core_catalog/bindings/random.lm2#L4393) — Сгенерировать 32 псевдослучайных бита.
- [`random\rand_bits_r`](../../docs/core_catalog/bindings/random.lm2#L4425) — Сгенерировать 32 псевдослучайных бита.
- [`random\rand_r`](../../docs/core_catalog/bindings/random.lm2#L4383) — Сгенерировать псевдослучайное число меньше `n` при положительном `n`.
- [`random\uuid_format`](../../docs/core_catalog/bindings/random.lm2#L202) — Преобразовать UUID в строку стандартного формата.
- [`random\uuid_get`](../../docs/core_catalog/bindings/random.lm2#L212) — Сгенерировать и вернуть новый UUID.
- [`random\uuid_parse`](../../docs/core_catalog/bindings/random.lm2#L223) — Прочитать UUID из строки стандартного формата.
- [`random\random_gen_isize`](../../docs/core_catalog/bindings/random.lm2#L346)
- [`random\random_gen_u32`](../../docs/core_catalog/bindings/random.lm2#L351)
- [`random\random_gen_u32_unique`](../../docs/core_catalog/bindings/random.lm2#L356)
- [`random\random_gen_u64`](../../docs/core_catalog/bindings/random.lm2#L361)
- [`random\lmx_ea_rand`](../../docs/core_catalog/bindings/random.lm2#L275)
- [`random\lmx_ea_rand_r`](../../docs/core_catalog/bindings/random.lm2#L266)
- [`random\lmx_rng_next`](../../docs/core_catalog/bindings/random.lm2#L4838)

<a id="example-capi_7976a554554eb93e"></a>
#### Пример: `random\lmx_rng_next`

Один шаг из состояния [1, 2, 3, 4] и проверка первого результата.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: random\xoshiro\prepared\lmx_rng_next(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `rng` | Доступный для записи `lmx_rng` с четырьмя словами состояния `uint64_t`, равными `[1, 2, 3, 4]`. Перед каждым примером или проверкой состояние сбрасывается. |

Условия примера:

- Используйте изолированное детерминированное состояние. Вызов меняет его, поэтому перед повторной проверкой ожидаемого значения состояние нужно сбросить.

В проверке примера ожидается: `11520`.

[Пример на LMX](../../docs/core_catalog/bindings/base_xoshiro.help.lmx#L46) · [Тест на LMX](../../docs/core_catalog/bindings/base_xoshiro.help.lmx#L62)


<a id="family-pcg-common"></a>
### PCG: общие преобразования

Аргументов нет: `pcg32_random` и `pcg64_random` возвращают следующее 32- или 64-битное число общего генератора и продвигают его состояние.

- [`random\pcg32_random`](../../docs/core_catalog/bindings/random.lm2#L1562)
- [`random\pcg64_random`](../../docs/core_catalog/bindings/random.lm2#L1567)


<a id="family-pcg-mcg"></a>
### PCG: мультипликативный генератор

**Аргументы:** `rng` — Состояние выбранного варианта PCG; вызов возвращает очередное число и обновляет состояние. Разрядности состояния/результата указаны в имени метода.

- [`random\pcg_mcg_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1648)
- [`random\pcg_mcg_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1658)
- [`random\pcg_mcg_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1663)
- [`random\pcg_mcg_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1668)
- [`random\pcg_mcg_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1673)
- [`random\pcg_mcg_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1683)
- [`random\pcg_mcg_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1688)
- [`random\pcg_mcg_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L1693)
- [`random\pcg_mcg_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L1703)
- [`random\pcg_mcg_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L1708)
- [`random\pcg_mcg_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L1713)
- [`random\pcg_mcg_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L1723)
- [`random\pcg_mcg_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L1728)
- [`random\pcg_mcg_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L1733)


<a id="family-pcg-single"></a>
### PCG: общий параметр потока

**Аргументы:** `rng` — Состояние выбранного варианта PCG; вызов возвращает очередное число и обновляет состояние. Разрядности состояния/результата указаны в имени метода.

- [`random\pcg_oneseq_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1743)
- [`random\pcg_oneseq_128_rxs_m_xs_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L1748)
- [`random\pcg_oneseq_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1758)
- [`random\pcg_oneseq_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1763)
- [`random\pcg_oneseq_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1768)
- [`random\pcg_oneseq_128_xsl_rr_rr_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L1773)
- [`random\pcg_oneseq_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1778)
- [`random\pcg_oneseq_16_rxs_m_xs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L1783)
- [`random\pcg_oneseq_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1793)
- [`random\pcg_oneseq_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1798)
- [`random\pcg_oneseq_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L1803)
- [`random\pcg_oneseq_32_rxs_m_xs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L1808)
- [`random\pcg_oneseq_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L1818)
- [`random\pcg_oneseq_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L1823)
- [`random\pcg_oneseq_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L1828)
- [`random\pcg_oneseq_64_rxs_m_xs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1833)
- [`random\pcg_oneseq_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L1843)
- [`random\pcg_oneseq_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L1848)
- [`random\pcg_oneseq_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L1853)
- [`random\pcg_oneseq_64_xsl_rr_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1858)
- [`random\pcg_oneseq_8_rxs_m_xs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1863)


<a id="family-pcg-selected"></a>
### PCG: выбор потока

**Аргументы:** `rng` — Состояние выбранного варианта PCG; вызов возвращает очередное число и обновляет состояние. Разрядности состояния/результата указаны в имени метода.

- [`random\pcg_setseq_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1873)
- [`random\pcg_setseq_128_rxs_m_xs_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L1878)
- [`random\pcg_setseq_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1888)
- [`random\pcg_setseq_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1893)
- [`random\pcg_setseq_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1898)
- [`random\pcg_setseq_128_xsl_rr_rr_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L1903)
- [`random\pcg_setseq_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1908)
- [`random\pcg_setseq_16_rxs_m_xs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L1913)
- [`random\pcg_setseq_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1923)
- [`random\pcg_setseq_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1928)
- [`random\pcg_setseq_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L1933)
- [`random\pcg_setseq_32_rxs_m_xs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L1938)
- [`random\pcg_setseq_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L1948)
- [`random\pcg_setseq_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L1953)
- [`random\pcg_setseq_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L1958)
- [`random\pcg_setseq_64_rxs_m_xs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1963)
- [`random\pcg_setseq_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L1973)
- [`random\pcg_setseq_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L1978)
- [`random\pcg_setseq_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L1983)
- [`random\pcg_setseq_64_xsl_rr_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1988)
- [`random\pcg_setseq_8_rxs_m_xs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1993)


<a id="family-pcg-unique"></a>
### PCG: поток экземпляра

**Аргументы:** `rng` — Состояние выбранного варианта PCG; вызов возвращает очередное число и обновляет состояние. Разрядности состояния/результата указаны в имени метода.

- [`random\pcg_unique_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2003)
- [`random\pcg_unique_128_rxs_m_xs_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L2008)
- [`random\pcg_unique_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2018)
- [`random\pcg_unique_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2023)
- [`random\pcg_unique_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2028)
- [`random\pcg_unique_128_xsl_rr_rr_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L2033)
- [`random\pcg_unique_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2038)
- [`random\pcg_unique_16_rxs_m_xs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2043)
- [`random\pcg_unique_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2053)
- [`random\pcg_unique_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2058)
- [`random\pcg_unique_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2063)
- [`random\pcg_unique_32_rxs_m_xs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2068)
- [`random\pcg_unique_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2078)
- [`random\pcg_unique_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2083)
- [`random\pcg_unique_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2088)
- [`random\pcg_unique_64_rxs_m_xs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2093)
- [`random\pcg_unique_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2103)
- [`random\pcg_unique_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2108)
- [`random\pcg_unique_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2113)
- [`random\pcg_unique_64_xsl_rr_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2118)


<a id="purpose-bounded"></a>
## Ограниченный диапазон и распределения

Генератор ограниченного диапазона принимает его границу или параметры распределения. Выберите этот интерфейс, когда результат должен удовлетворять заданному диапазону.


<a id="family-random-bounded"></a>
### Значения в заданном диапазоне

| Аргументы | Назначение и использование |
| --- | --- |
| `r`, `rng`, `state` | Изменяемое состояние генератора; формы без аргумента используют общее состояние. |
| `lower_inc`, `higher_inc` | Нижняя и верхняя границы `gb_random_range_*`. Формы uniform/SDL_randf возвращают число в [0, 1). |

- [`random\randf`](../../docs/core_catalog/bindings/random.lm2#L4439) — Сгенерировать равномерно распределённое псевдослучайное число с плавающей точкой меньше 1.0.
- [`random\randf_r`](../../docs/core_catalog/bindings/random.lm2#L4430) — Сгенерировать равномерно распределённое псевдослучайное число с плавающей точкой меньше 1.0.
- [`random\c99_gsl_rng_uniform`](../../docs/core_catalog/bindings/random.lm2#L4823)
- [`random\random_range_f64`](../../docs/core_catalog/bindings/random.lm2#L309)
- [`random\random_range_i64`](../../docs/core_catalog/bindings/random.lm2#L335)
- [`random\random_range_isize`](../../docs/core_catalog/bindings/random.lm2#L322)
- [`random\lmx_rng_uniform`](../../docs/core_catalog/bindings/random.lm2#L4843)


<a id="family-pcg-common-2"></a>
### PCG: общие преобразования

**Аргументы:** `bound` — Положительная верхняя граница: результат принадлежит [0, bound). Используется общее состояние PCG.

- [`random\pcg32_boundedrand`](../../docs/core_catalog/bindings/random.lm2#L2173)
- [`random\pcg64_boundedrand`](../../docs/core_catalog/bindings/random.lm2#L2222)


<a id="family-pcg-mcg-2"></a>
### PCG: мультипликативный генератор

| Аргументы | Назначение и использование |
| --- | --- |
| `rng` | Изменяемое состояние выбранного генератора PCG. |
| `bound` | Положительная верхняя исключённая граница результата [0, bound). |

- [`random\pcg_mcg_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1202)
- [`random\pcg_mcg_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1207)
- [`random\pcg_mcg_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1212)
- [`random\pcg_mcg_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1217)
- [`random\pcg_mcg_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1379)
- [`random\pcg_mcg_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1384)
- [`random\pcg_mcg_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1389)
- [`random\pcg_mcg_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L898)
- [`random\pcg_mcg_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L903)
- [`random\pcg_mcg_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L908)
- [`random\pcg_mcg_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1040)
- [`random\pcg_mcg_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1045)
- [`random\pcg_mcg_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1050)
- [`random\pcg_mcg_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1055)


<a id="family-pcg-single-2"></a>
### PCG: общий параметр потока

| Аргументы | Назначение и использование |
| --- | --- |
| `rng` | Изменяемое состояние выбранного генератора PCG. |
| `bound` | Положительная верхняя исключённая граница результата [0, bound). |

- [`random\pcg_oneseq_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1222)
- [`random\pcg_oneseq_128_rxs_m_xs_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L801)
- [`random\pcg_oneseq_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1227)
- [`random\pcg_oneseq_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1232)
- [`random\pcg_oneseq_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1237)
- [`random\pcg_oneseq_128_xsl_rr_rr_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L806)
- [`random\pcg_oneseq_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1394)
- [`random\pcg_oneseq_16_rxs_m_xs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L913)
- [`random\pcg_oneseq_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1399)
- [`random\pcg_oneseq_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1404)
- [`random\pcg_oneseq_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L918)
- [`random\pcg_oneseq_32_rxs_m_xs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1060)
- [`random\pcg_oneseq_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L923)
- [`random\pcg_oneseq_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L928)
- [`random\pcg_oneseq_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1065)
- [`random\pcg_oneseq_64_rxs_m_xs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1242)
- [`random\pcg_oneseq_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1070)
- [`random\pcg_oneseq_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1075)
- [`random\pcg_oneseq_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1080)
- [`random\pcg_oneseq_64_xsl_rr_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1247)
- [`random\pcg_oneseq_8_rxs_m_xs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1409)


<a id="family-pcg-selected-2"></a>
### PCG: выбор потока

| Аргументы | Назначение и использование |
| --- | --- |
| `rng` | Изменяемое состояние выбранного генератора PCG. |
| `bound` | Положительная верхняя исключённая граница результата [0, bound). |

- [`random\pcg_setseq_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1252)
- [`random\pcg_setseq_128_rxs_m_xs_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L811)
- [`random\pcg_setseq_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1257)
- [`random\pcg_setseq_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1262)
- [`random\pcg_setseq_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1267)
- [`random\pcg_setseq_128_xsl_rr_rr_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L816)
- [`random\pcg_setseq_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1414)
- [`random\pcg_setseq_16_rxs_m_xs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L933)
- [`random\pcg_setseq_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1419)
- [`random\pcg_setseq_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1424)
- [`random\pcg_setseq_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L938)
- [`random\pcg_setseq_32_rxs_m_xs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1085)
- [`random\pcg_setseq_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L943)
- [`random\pcg_setseq_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L948)
- [`random\pcg_setseq_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1090)
- [`random\pcg_setseq_64_rxs_m_xs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1272)
- [`random\pcg_setseq_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1095)
- [`random\pcg_setseq_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1100)
- [`random\pcg_setseq_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1105)
- [`random\pcg_setseq_64_xsl_rr_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1277)
- [`random\pcg_setseq_8_rxs_m_xs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1429)


<a id="family-pcg-unique-2"></a>
### PCG: поток экземпляра

| Аргументы | Назначение и использование |
| --- | --- |
| `rng` | Изменяемое состояние выбранного генератора PCG. |
| `bound` | Положительная верхняя исключённая граница результата [0, bound). |

- [`random\pcg_unique_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1282)
- [`random\pcg_unique_128_rxs_m_xs_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L821)
- [`random\pcg_unique_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1287)
- [`random\pcg_unique_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1292)
- [`random\pcg_unique_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1297)
- [`random\pcg_unique_128_xsl_rr_rr_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L826)
- [`random\pcg_unique_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1434)
- [`random\pcg_unique_16_rxs_m_xs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L953)
- [`random\pcg_unique_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1439)
- [`random\pcg_unique_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1444)
- [`random\pcg_unique_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L958)
- [`random\pcg_unique_32_rxs_m_xs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1110)
- [`random\pcg_unique_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L963)
- [`random\pcg_unique_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L968)
- [`random\pcg_unique_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1115)
- [`random\pcg_unique_64_rxs_m_xs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1302)
- [`random\pcg_unique_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1120)
- [`random\pcg_unique_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1125)
- [`random\pcg_unique_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1130)
- [`random\pcg_unique_64_xsl_rr_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1307)


<a id="purpose-jump"></a>
## Переходы и независимые потоки

| Аргументы | Назначение и использование |
| --- | --- |
| `rng`, `state` | Состояние, которое переносится вперёд по последовательности; xoshiro хранит четыре 64-битных слова. |
| `delta` | Число шагов перехода PCG. |
| `cur_mult`, `cur_plus` | Множитель и прибавляемая константа линейного перехода состояния. |
| `jump` | Полином перехода xoshiro для выбора далёкого участка последовательности. |

- [`random\lmx_rng_jump`](../../docs/core_catalog/bindings/random.lm2#L4828)
- [`random\lmx_rng_jump_ce`](../../docs/core_catalog/bindings/random.lm2#L4812)
- [`random\lmx_rng_jump_n`](../../docs/core_catalog/bindings/random.lm2#L4787)
- [`random\lmx_rng_long_jump`](../../docs/core_catalog/bindings/random.lm2#L4833)
- [`random\pcg32_advance`](../../docs/core_catalog/bindings/random.lm2#L2232)
- [`random\pcg64_advance`](../../docs/core_catalog/bindings/random.lm2#L1578)
- [`random\pcg_advance_lcg_128`](../../docs/core_catalog/bindings/random.lm2#L1637)
- [`random\pcg_advance_lcg_16`](../../docs/core_catalog/bindings/random.lm2#L2162)
- [`random\pcg_advance_lcg_32`](../../docs/core_catalog/bindings/random.lm2#L2211)
- [`random\pcg_advance_lcg_64`](../../docs/core_catalog/bindings/random.lm2#L2291)
- [`random\pcg_advance_lcg_8`](../../docs/core_catalog/bindings/random.lm2#L2315)
- [`random\pcg_mcg_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L837)
- [`random\pcg_mcg_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L979)
- [`random\pcg_mcg_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1141)
- [`random\pcg_mcg_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1318)
- [`random\pcg_mcg_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1455)
- [`random\pcg_oneseq_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L842)
- [`random\pcg_oneseq_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L984)
- [`random\pcg_oneseq_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1146)
- [`random\pcg_oneseq_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1323)
- [`random\pcg_oneseq_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1460)
- [`random\pcg_setseq_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L847)
- [`random\pcg_setseq_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L989)
- [`random\pcg_setseq_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1151)
- [`random\pcg_setseq_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1328)
- [`random\pcg_setseq_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1465)
- [`random\pcg_unique_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L852)
- [`random\pcg_unique_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L994)
- [`random\pcg_unique_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1156)
- [`random\pcg_unique_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1333)
- [`random\pcg_unique_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1470)

<a id="purpose-low-discrepancy"></a>
## Последовательности низкой дисперсии

Последовательность Sobol используется для равномерного покрытия многомерной области. Размерность и состояние последовательности задаются явно; целочисленные вспомогательные операции описаны рядом.

| Аргументы | Назначение и использование |
| --- | --- |
| `dim_num`, `m`, `quasi` | Размерность последовательности и выходной вектор с одной координатой на измерение. |
| `seed`, `skip` | Изменяемый номер точки либо число пропускаемых начальных точек. |
| `n`, `table` | Число точек и таблица результата размерности dim×n. |
| `i1`, `i2`, `b`, `c` | Целые аргументы вспомогательных битовых/арифметических операций. |

- [`random\lmx_sobol_i4_bit_hi1`](../../docs/core_catalog/bindings/random.lm2#L4650)
- [`random\lmx_sobol_i4_bit_lo0`](../../docs/core_catalog/bindings/random.lm2#L4652)
- [`random\lmx_sobol_i4_sobol`](../../docs/core_catalog/bindings/random.lm2#L4572)
- [`random\lmx_sobol_i4_sobol_generate`](../../docs/core_catalog/bindings/random.lm2#L4509)
- [`random\lmx_sobol_i4_uniform`](../../docs/core_catalog/bindings/random.lm2#L4559)
- [`random\lmx_sobol_i8_bit_hi1`](../../docs/core_catalog/bindings/random.lm2#L4541)
- [`random\lmx_sobol_i8_bit_lo0`](../../docs/core_catalog/bindings/random.lm2#L4546)
- [`random\lmx_sobol_i8_max`](../../docs/core_catalog/bindings/random.lm2#L4526)
- [`random\lmx_sobol_i8_min`](../../docs/core_catalog/bindings/random.lm2#L4531)
- [`random\lmx_sobol_i8_sobol`](../../docs/core_catalog/bindings/random.lm2#L4577)
- [`random\lmx_sobol_i8_sobol_generate`](../../docs/core_catalog/bindings/random.lm2#L4514)
- [`random\lmx_sobol_i8_uniform`](../../docs/core_catalog/bindings/random.lm2#L4590)
- [`random\lmx_sobol_r4_nint`](../../docs/core_catalog/bindings/random.lm2#L4637)
- [`random\lmx_sobol_r4_uniform_01`](../../docs/core_catalog/bindings/random.lm2#L4615)
- [`random\lmx_sobol_r8_nint`](../../docs/core_catalog/bindings/random.lm2#L4630)
- [`random\lmx_sobol_r8_uniform_01`](../../docs/core_catalog/bindings/random.lm2#L4620)
- [`random\lmx_sobol_r8mat_write`](../../docs/core_catalog/bindings/random.lm2#L4604)
- [`random\lmx_sobol_tau_sobol`](../../docs/core_catalog/bindings/random.lm2#L4644)

<a id="example-capi_e2f2b23ce8df5e52"></a>
### Пример: `random\lmx_sobol_i4_bit_hi1`

Поиск позиции старшего установленного бита с нумерацией от единицы.

```lmx
Examples:
    usage:
        int: n 1024
        return: int
        run:
            return: random\lmx_sobol_i4_bit_hi1(n := n)
```

В CODE этот пример можно вызвать с конкретными аргументами:

```lmx
C99Help_base_sobol\Examples\usage\run(1024)
C99Help_base_sobol\Examples\usage\run(0)
```

Результаты по порядку: `11`, `0`.


В проверке примера ожидается: `11`.

[Пример на LMX](../../docs/core_catalog/bindings/base_sobol.help.lmx#L41) · [Тест на LMX](../../docs/core_catalog/bindings/base_sobol.help.lmx#L55)


<a id="purpose-entropy"></a>
## Энтропия и защищённые случайные байты

| Аргументы | Назначение и использование |
| --- | --- |
| `ctx`, `g`, `r` | Состояние сборщика энтропии или криптографического генератора. |
| `buf`, `bytes`, `random`, `data`, `len`, `size` | Выходные случайные байты либо добавляемые данные энтропии; длины задаются в байтах. |
| `f_source`, `p_source`, `threshold` | Callback источника энтропии, его данные и минимальное требуемое число байтов. |
| `path` | Файл для сохранения/обновления seed генератора. |

- [`random\crypto_sha256_new`](../../docs/core_catalog/bindings/random.lm2#L68) — Выделить и инициализировать контекст SHA-256.
- [`random\random_add_entropy`](../../docs/core_catalog/bindings/random.lm2#L16) — Перемешать пулы случайных данных.
- [`random\random_after_fork`](../../docs/core_catalog/bindings/random.lm2#L83) — Перемешать пулы случайных данных после `fork`.
- [`random\random_barrier`](../../docs/core_catalog/bindings/random.lm2#L44) — Обеспечить примешивание `E` бит условной энтропии в PRNG перед дальнейшим получением случайных данных.
- [`random\random_init`](../../docs/core_catalog/bindings/random.lm2#L58) — Инициализировать состояние PRNG.
- [`random\random_insecure_bytes`](../../docs/core_catalog/bindings/random.lm2#L28) — Сгенерировать случайные байты без криптографических гарантий.
- [`random\random_insecure_ready`](../../docs/core_catalog/bindings/random.lm2#L93)
- [`random\random_secure_bytes`](../../docs/core_catalog/bindings/random.lm2#L33) — Сгенерировать криптографически стойкие случайные байты.
- [`random\random_secure_ready`](../../docs/core_catalog/bindings/random.lm2#L98)
- [`random\random_standard_new`](../../docs/core_catalog/bindings/random.lm2#L73) — Выделить и инициализировать новое состояние PRNG через `apr_crypto_sha256_new`.
- [`random\mbedtls_entropy_add_source`](../../docs/core_catalog/bindings/random.lm2#L616) — Добавить источник энтропии для опроса; потокобезопасность обеспечивается при `MBEDTLS_THREADING_C`.
- [`random\mbedtls_entropy_free`](../../docs/core_catalog/bindings/random.lm2#L652) — Освободить данные контекста.
- [`random\mbedtls_entropy_func`](../../docs/core_catalog/bindings/random.lm2#L641) — Получить энтропию из накопителя, не более `MBEDTLS_ENTROPY_BLOCK_SIZE`; потокобезопасность обеспечивается при `MBEDTLS_THREADING_C`.
- [`random\mbedtls_entropy_gather`](../../docs/core_catalog/bindings/random.lm2#L657) — Дополнительно опросить источники энтропии для накопителя; потокобезопасность обеспечивается при `MBEDTLS_THREADING_C`.
- [`random\mbedtls_entropy_init`](../../docs/core_catalog/bindings/random.lm2#L662)
- [`random\mbedtls_entropy_self_test`](../../docs/core_catalog/bindings/random.lm2#L693)
- [`random\mbedtls_entropy_source_self_test`](../../docs/core_catalog/bindings/random.lm2#L695)
- [`random\mbedtls_entropy_update_manual`](../../docs/core_catalog/bindings/random.lm2#L629) — Вручную добавить данные в накопитель энтропии; потокобезопасность обеспечивается при `MBEDTLS_THREADING_C`.
- [`random\mbedtls_entropy_update_nv_seed`](../../docs/core_catalog/bindings/random.lm2#L667) — Обновить файл начального состояния в энергонезависимой памяти NV из текущего пула энтропии.
- [`random\mbedtls_entropy_update_seed_file`](../../docs/core_catalog/bindings/random.lm2#L678) — Прочитать и обновить файл начального состояния генератора.
- [`random\mbedtls_entropy_write_seed_file`](../../docs/core_catalog/bindings/random.lm2#L683) — Записать файл начального состояния генератора.
- [`random\randombytes`](../../docs/core_catalog/bindings/random.lm2#L476)
- [`random\randombytes_buf`](../../docs/core_catalog/bindings/random.lm2#L451)
- [`random\randombytes_buf_deterministic`](../../docs/core_catalog/bindings/random.lm2#L464)
- [`random\randombytes_close`](../../docs/core_catalog/bindings/random.lm2#L522)
- [`random\randombytes_implementation_name`](../../docs/core_catalog/bindings/random.lm2#L486)
- [`random\randombytes_random`](../../docs/core_catalog/bindings/random.lm2#L491)
- [`random\randombytes_seedbytes`](../../docs/core_catalog/bindings/random.lm2#L527)
- [`random\randombytes_set_implementation`](../../docs/core_catalog/bindings/random.lm2#L502)
- [`random\randombytes_stir`](../../docs/core_catalog/bindings/random.lm2#L531)
- [`random\randombytes_uniform`](../../docs/core_catalog/bindings/random.lm2#L513)

<a id="purpose-state"></a>
## Преобразования состояния

Здесь преобразуется код состояния или выходное слово генератора. Чистое выходное преобразование принимает значение состояния и возвращает число; продвижение генератора выполняют отдельные методы шага.


<a id="family-pcg-mcg-3"></a>
### PCG: мультипликативный генератор

**Аргументы:** `rng` — Состояние PCG; `_step_r` выполняет один переход состояния без выдачи случайного результата.

- [`random\pcg_mcg_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L1653)
- [`random\pcg_mcg_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L1678)
- [`random\pcg_mcg_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L1698)
- [`random\pcg_mcg_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L1718)
- [`random\pcg_mcg_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L1738)


<a id="family-pcg-single-3"></a>
### PCG: общий параметр потока

**Аргументы:** `rng` — Состояние PCG; `_step_r` выполняет один переход состояния без выдачи случайного результата.

- [`random\pcg_oneseq_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L1753)
- [`random\pcg_oneseq_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L1788)
- [`random\pcg_oneseq_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L1813)
- [`random\pcg_oneseq_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L1838)
- [`random\pcg_oneseq_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L1868)


<a id="family-pcg-common-3"></a>
### PCG: общие преобразования

| Аргументы | Назначение и использование |
| --- | --- |
| `state` | Числовое состояние, преобразуемое output-функцией PCG; оно передаётся значением. |
| `value`, `rot` | Битовое слово и число позиций циклического вращения. |

- [`random\pcg_output_rxs_m_128_64`](../../docs/core_catalog/bindings/random.lm2#L1599)
- [`random\pcg_output_rxs_m_16_8`](../../docs/core_catalog/bindings/random.lm2#L2134)
- [`random\pcg_output_rxs_m_32_16`](../../docs/core_catalog/bindings/random.lm2#L2183)
- [`random\pcg_output_rxs_m_64_32`](../../docs/core_catalog/bindings/random.lm2#L2253)
- [`random\pcg_output_rxs_m_xs_128_128`](../../docs/core_catalog/bindings/random.lm2#L1604)
- [`random\pcg_output_rxs_m_xs_16_16`](../../docs/core_catalog/bindings/random.lm2#L2139)
- [`random\pcg_output_rxs_m_xs_32_32`](../../docs/core_catalog/bindings/random.lm2#L2188)
- [`random\pcg_output_rxs_m_xs_64_64`](../../docs/core_catalog/bindings/random.lm2#L2258)
- [`random\pcg_output_rxs_m_xs_8_8`](../../docs/core_catalog/bindings/random.lm2#L2302)
- [`random\pcg_output_xsh_rr_128_64`](../../docs/core_catalog/bindings/random.lm2#L1609)
- [`random\pcg_output_xsh_rr_16_8`](../../docs/core_catalog/bindings/random.lm2#L2144)
- [`random\pcg_output_xsh_rr_32_16`](../../docs/core_catalog/bindings/random.lm2#L2193)
- [`random\pcg_output_xsh_rr_64_32`](../../docs/core_catalog/bindings/random.lm2#L2263)
- [`random\pcg_output_xsh_rs_128_64`](../../docs/core_catalog/bindings/random.lm2#L1614)
- [`random\pcg_output_xsh_rs_16_8`](../../docs/core_catalog/bindings/random.lm2#L2149)
- [`random\pcg_output_xsh_rs_32_16`](../../docs/core_catalog/bindings/random.lm2#L2198)
- [`random\pcg_output_xsh_rs_64_32`](../../docs/core_catalog/bindings/random.lm2#L2268)
- [`random\pcg_output_xsl_rr_128_64`](../../docs/core_catalog/bindings/random.lm2#L1619)
- [`random\pcg_output_xsl_rr_64_32`](../../docs/core_catalog/bindings/random.lm2#L2273)
- [`random\pcg_output_xsl_rr_rr_128_128`](../../docs/core_catalog/bindings/random.lm2#L1624)
- [`random\pcg_output_xsl_rr_rr_64_64`](../../docs/core_catalog/bindings/random.lm2#L2278)
- [`random\pcg_rotr_128`](../../docs/core_catalog/bindings/random.lm2#L789)
- [`random\pcg_rotr_16`](../../docs/core_catalog/bindings/random.lm2#L1516)
- [`random\pcg_rotr_32`](../../docs/core_catalog/bindings/random.lm2#L1528)
- [`random\pcg_rotr_64`](../../docs/core_catalog/bindings/random.lm2#L1540)
- [`random\pcg_rotr_8`](../../docs/core_catalog/bindings/random.lm2#L1552)

<a id="example-capi_29228789d5154372"></a>
#### Пример: `random\pcg_output_rxs_m_xs_32_32`

Применение 32-битного выходного преобразования RXS-M-XS к состоянию 42.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: random\pcg_c\prepared\pcg_output_rxs_m_xs_32_32(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_state` | `42` — Входное состояние `uint32_t` для выходной перестановки. Эта функция не меняет генератор. |

В проверке примера ожидается: `2522215345`.

[Пример на LMX](../../docs/core_catalog/bindings/numeric_extra_pcg_c.help.lmx#L46) · [Тест на LMX](../../docs/core_catalog/bindings/numeric_extra_pcg_c.help.lmx#L62)


<a id="family-pcg-selected-3"></a>
### PCG: выбор потока

**Аргументы:** `rng` — Состояние PCG; `_step_r` выполняет один переход состояния без выдачи случайного результата.

- [`random\pcg_setseq_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L1883)
- [`random\pcg_setseq_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L1918)
- [`random\pcg_setseq_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L1943)
- [`random\pcg_setseq_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L1968)
- [`random\pcg_setseq_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L1998)


<a id="family-pcg-unique-3"></a>
### PCG: поток экземпляра

**Аргументы:** `rng` — Состояние PCG; `_step_r` выполняет один переход состояния без выдачи случайного результата.

- [`random\pcg_unique_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L2013)
- [`random\pcg_unique_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L2048)
- [`random\pcg_unique_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L2073)
- [`random\pcg_unique_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L2098)
- [`random\pcg_unique_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L2123)


[Все группы операторов](../operators.ru.md)
