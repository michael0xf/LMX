# Случайные числа

Случайные числа — библиотеки Apache APR, Apache APR-util, Embedded Artistry libc, gb, libsodium, Mbed TLS, PCG, SDL 3, Sobol и xoshiro / xoroshiro.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `random`.

Для воспроизводимой последовательности подготовьте состояние генератора и начальное значение. Каждый шаг изменяет состояние; операции jump переводят его вперёд на заданный большой интервал. Криптографические байты и последовательности Sobol имеют отдельные интерфейсы.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/random.lm2#L493) | Аутентифицированное шифрование, хеширование и защищённая память. |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/random.lm2#L672) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |
| Sobol | [Справка](../../docs/core_catalog/bindings/base_sobol.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/random.lm2#L5102) | Последовательности Соболя и целочисленные операции в пространстве имён коллекции. |
| xoshiro / xoroshiro | [Справка](../../docs/core_catalog/bindings/base_xoshiro.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/random.lm2#L5412) | Псевдослучайный генератор с состоянием вызывающего, детерминированным шагом и переходами jump. |
| Embedded Artistry libc | [Справка](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/random.lm2#L289) | Строки, память и переносимые операции стандартной библиотеки. |
| gb | [Справка](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/random.lm2#L334) | Память, строки, контейнеры, файлы и системные службы. |
| PCG | [Справка](../../docs/core_catalog/bindings/numeric_extra_pcg_c.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/random.lm2#L868) | Воспроизводимые генераторы с явным состоянием и преобразованиями выходных значений. |
| Apache APR | [Справка](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/random.lm2#L11) | Apache Portable Runtime предоставляет пулы, коллекции и абстракции операционной системы. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/random.lm2#L218) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/random.lm2#L4964) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="adapter-examples"></a>
## Примеры адаптеров на LMX

- [Вызов `lmx_sobol_i4_bit_hi1` через именованную сигнатуру](../../docs/core_catalog/signatures/examples/usage.lm2#L6)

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

- [`random\srand`](../../docs/core_catalog/bindings/random.lm2#L5893) — Задать начальное состояние генератора псевдослучайных чисел.
- [`random\gb\random_init`](../../docs/core_catalog/bindings/random.lm2#L489)
- [`random\lmx_ea_srand`](../../docs/core_catalog/bindings/random.lm2#L5573)
- [`random\lmx_rng_seed`](../../docs/core_catalog/bindings/random.lm2#L5579)
- [`random\pcg32_srandom`](../../docs/core_catalog/bindings/random.lm2#L5613)
- [`random\pcg64_srandom`](../../docs/core_catalog/bindings/random.lm2#L5617)
- [`random\pcg_mcg_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L5626)
- [`random\pcg_mcg_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L5637)
- [`random\pcg_mcg_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L5646)
- [`random\pcg_mcg_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L5655)
- [`random\pcg_mcg_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L5664)
- [`random\pcg_oneseq_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L5671)
- [`random\pcg_oneseq_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L5686)
- [`random\pcg_oneseq_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L5697)
- [`random\pcg_oneseq_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L5708)
- [`random\pcg_oneseq_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L5721)
- [`random\pcg_setseq_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L5754)
- [`random\pcg_setseq_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L5769)
- [`random\pcg_setseq_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L5780)
- [`random\pcg_setseq_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L5791)
- [`random\pcg_setseq_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L5804)
- [`random\pcg_unique_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L5811)
- [`random\pcg_unique_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L5826)
- [`random\pcg_unique_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L5837)
- [`random\pcg_unique_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L5848)
- [`random\pcg_unique_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L5859)

<a id="purpose-generation"></a>
## Генерация значений


<a id="family-random-common"></a>
### Генерация чисел и идентификаторов

| Аргументы | Назначение и использование |
| --- | --- |
| `state`, `r`, `rng` | Изменяемое состояние генератора; каждый вызов продолжает его последовательность. |
| `n` | В `SDL_rand`/`SDL_rand_r` верхняя исключённая граница: результат от 0 до n−1. |
| `uuid`, `buffer`, `uuid_str` | UUID для генерации/разбора, выходной текстовый буфер или исходная строка UUID. |

- [`random\rand`](../../docs/core_catalog/bindings/random.lm2#L5861) — Сгенерировать псевдослучайное число меньше `n` при положительном `n`.
- [`random\rand_bits`](../../docs/core_catalog/bindings/random.lm2#L5862) — Сгенерировать 32 псевдослучайных бита.
- [`random\rand_bits_r`](../../docs/core_catalog/bindings/random.lm2#L5863) — Сгенерировать 32 псевдослучайных бита.
- [`random\rand_r`](../../docs/core_catalog/bindings/random.lm2#L5864) — Сгенерировать псевдослучайное число меньше `n` при положительном `n`.
- [`random\uuid_format`](../../docs/core_catalog/bindings/random.lm2#L5894) — Преобразовать UUID в строку стандартного формата.
- [`random\uuid_get`](../../docs/core_catalog/bindings/random.lm2#L5895) — Сгенерировать и вернуть новый UUID.
- [`random\uuid_parse`](../../docs/core_catalog/bindings/random.lm2#L5896) — Прочитать UUID из строки стандартного формата.
- [`random\random_gen_isize`](../../docs/core_catalog/bindings/random.lm2#L5870)
- [`random\random_gen_u32`](../../docs/core_catalog/bindings/random.lm2#L5871)
- [`random\random_gen_u32_unique`](../../docs/core_catalog/bindings/random.lm2#L5872)
- [`random\random_gen_u64`](../../docs/core_catalog/bindings/random.lm2#L5873)
- [`random\lmx_ea_rand`](../../docs/core_catalog/bindings/random.lm2#L5571)
- [`random\lmx_ea_rand_r`](../../docs/core_catalog/bindings/random.lm2#L5572)
- [`random\lmx_rng_next`](../../docs/core_catalog/bindings/random.lm2#L5578)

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

- [`random\pcg32_random`](../../docs/core_catalog/bindings/random.lm2#L5612)
- [`random\pcg64_random`](../../docs/core_catalog/bindings/random.lm2#L5616)


<a id="family-pcg-mcg"></a>
### PCG: мультипликативный генератор

**Аргументы:** `rng` — Состояние выбранного варианта PCG; вызов возвращает очередное число и обновляет состояние. Разрядности состояния/результата указаны в имени метода.

- [`random\pcg_mcg_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L5625)
- [`random\pcg_mcg_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L5629)
- [`random\pcg_mcg_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L5631)
- [`random\pcg_mcg_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L5633)
- [`random\pcg_mcg_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L5636)
- [`random\pcg_mcg_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L5640)
- [`random\pcg_mcg_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L5642)
- [`random\pcg_mcg_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L5645)
- [`random\pcg_mcg_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L5649)
- [`random\pcg_mcg_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L5651)
- [`random\pcg_mcg_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L5654)
- [`random\pcg_mcg_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L5658)
- [`random\pcg_mcg_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L5660)
- [`random\pcg_mcg_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L5662)


<a id="family-pcg-single"></a>
### PCG: общий параметр потока

**Аргументы:** `rng` — Состояние выбранного варианта PCG; вызов возвращает очередное число и обновляет состояние. Разрядности состояния/результата указаны в имени метода.

- [`random\pcg_oneseq_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L5668)
- [`random\pcg_oneseq_128_rxs_m_xs_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L5670)
- [`random\pcg_oneseq_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L5674)
- [`random\pcg_oneseq_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L5676)
- [`random\pcg_oneseq_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L5678)
- [`random\pcg_oneseq_128_xsl_rr_rr_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L5680)
- [`random\pcg_oneseq_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L5683)
- [`random\pcg_oneseq_16_rxs_m_xs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L5685)
- [`random\pcg_oneseq_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L5689)
- [`random\pcg_oneseq_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L5691)
- [`random\pcg_oneseq_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L5694)
- [`random\pcg_oneseq_32_rxs_m_xs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L5696)
- [`random\pcg_oneseq_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L5700)
- [`random\pcg_oneseq_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L5702)
- [`random\pcg_oneseq_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L5705)
- [`random\pcg_oneseq_64_rxs_m_xs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L5707)
- [`random\pcg_oneseq_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L5711)
- [`random\pcg_oneseq_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L5713)
- [`random\pcg_oneseq_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L5715)
- [`random\pcg_oneseq_64_xsl_rr_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L5717)
- [`random\pcg_oneseq_8_rxs_m_xs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L5720)


<a id="family-pcg-selected"></a>
### PCG: выбор потока

**Аргументы:** `rng` — Состояние выбранного варианта PCG; вызов возвращает очередное число и обновляет состояние. Разрядности состояния/результата указаны в имени метода.

- [`random\pcg_setseq_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L5751)
- [`random\pcg_setseq_128_rxs_m_xs_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L5753)
- [`random\pcg_setseq_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L5757)
- [`random\pcg_setseq_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L5759)
- [`random\pcg_setseq_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L5761)
- [`random\pcg_setseq_128_xsl_rr_rr_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L5763)
- [`random\pcg_setseq_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L5766)
- [`random\pcg_setseq_16_rxs_m_xs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L5768)
- [`random\pcg_setseq_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L5772)
- [`random\pcg_setseq_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L5774)
- [`random\pcg_setseq_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L5777)
- [`random\pcg_setseq_32_rxs_m_xs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L5779)
- [`random\pcg_setseq_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L5783)
- [`random\pcg_setseq_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L5785)
- [`random\pcg_setseq_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L5788)
- [`random\pcg_setseq_64_rxs_m_xs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L5790)
- [`random\pcg_setseq_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L5794)
- [`random\pcg_setseq_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L5796)
- [`random\pcg_setseq_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L5798)
- [`random\pcg_setseq_64_xsl_rr_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L5800)
- [`random\pcg_setseq_8_rxs_m_xs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L5803)


<a id="family-pcg-unique"></a>
### PCG: поток экземпляра

**Аргументы:** `rng` — Состояние выбранного варианта PCG; вызов возвращает очередное число и обновляет состояние. Разрядности состояния/результата указаны в имени метода.

- [`random\pcg_unique_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L5808)
- [`random\pcg_unique_128_rxs_m_xs_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L5810)
- [`random\pcg_unique_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L5814)
- [`random\pcg_unique_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L5816)
- [`random\pcg_unique_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L5818)
- [`random\pcg_unique_128_xsl_rr_rr_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L5820)
- [`random\pcg_unique_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L5823)
- [`random\pcg_unique_16_rxs_m_xs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L5825)
- [`random\pcg_unique_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L5829)
- [`random\pcg_unique_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L5831)
- [`random\pcg_unique_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L5834)
- [`random\pcg_unique_32_rxs_m_xs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L5836)
- [`random\pcg_unique_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L5840)
- [`random\pcg_unique_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L5842)
- [`random\pcg_unique_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L5845)
- [`random\pcg_unique_64_rxs_m_xs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L5847)
- [`random\pcg_unique_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L5851)
- [`random\pcg_unique_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L5853)
- [`random\pcg_unique_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L5855)
- [`random\pcg_unique_64_xsl_rr_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L5857)


<a id="purpose-bounded"></a>
## Ограниченный диапазон и распределения

Генератор ограниченного диапазона принимает его границу или параметры распределения. Выберите этот интерфейс, когда результат должен удовлетворять заданному диапазону.


<a id="family-random-bounded"></a>
### Значения в заданном диапазоне

| Аргументы | Назначение и использование |
| --- | --- |
| `r`, `rng`, `state` | Изменяемое состояние генератора; формы без аргумента используют общее состояние. |
| `lower_inc`, `higher_inc` | Нижняя и верхняя границы `gb_random_range_*`. Формы uniform/SDL_randf возвращают число в [0, 1). |

- [`random\randf`](../../docs/core_catalog/bindings/random.lm2#L5865) — Сгенерировать равномерно распределённое псевдослучайное число с плавающей точкой меньше 1.0.
- [`random\randf_r`](../../docs/core_catalog/bindings/random.lm2#L5866) — Сгенерировать равномерно распределённое псевдослучайное число с плавающей точкой меньше 1.0.
- [`random\c99_gsl_rng_uniform`](../../docs/core_catalog/bindings/random.lm2#L5569)
- [`random\random_range_f64`](../../docs/core_catalog/bindings/random.lm2#L5877)
- [`random\random_range_i64`](../../docs/core_catalog/bindings/random.lm2#L5878)
- [`random\random_range_isize`](../../docs/core_catalog/bindings/random.lm2#L5879)
- [`random\lmx_rng_uniform`](../../docs/core_catalog/bindings/random.lm2#L5580)


<a id="family-pcg-common-2"></a>
### PCG: общие преобразования

**Аргументы:** `bound` — Положительная верхняя граница: результат принадлежит [0, bound). Используется общее состояние PCG.

- [`random\pcg32_boundedrand`](../../docs/core_catalog/bindings/random.lm2#L5611)
- [`random\pcg64_boundedrand`](../../docs/core_catalog/bindings/random.lm2#L5615)


<a id="family-pcg-mcg-2"></a>
### PCG: мультипликативный генератор

| Аргументы | Назначение и использование |
| --- | --- |
| `rng` | Изменяемое состояние выбранного генератора PCG. |
| `bound` | Положительная верхняя исключённая граница результата [0, bound). |

- [`random\pcg_mcg_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5624)
- [`random\pcg_mcg_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5628)
- [`random\pcg_mcg_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5630)
- [`random\pcg_mcg_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5632)
- [`random\pcg_mcg_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5635)
- [`random\pcg_mcg_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5639)
- [`random\pcg_mcg_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5641)
- [`random\pcg_mcg_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5644)
- [`random\pcg_mcg_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5648)
- [`random\pcg_mcg_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5650)
- [`random\pcg_mcg_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5653)
- [`random\pcg_mcg_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5657)
- [`random\pcg_mcg_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5659)
- [`random\pcg_mcg_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5661)


<a id="family-pcg-single-2"></a>
### PCG: общий параметр потока

| Аргументы | Назначение и использование |
| --- | --- |
| `rng` | Изменяемое состояние выбранного генератора PCG. |
| `bound` | Положительная верхняя исключённая граница результата [0, bound). |

- [`random\pcg_oneseq_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5667)
- [`random\pcg_oneseq_128_rxs_m_xs_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5669)
- [`random\pcg_oneseq_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5673)
- [`random\pcg_oneseq_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5675)
- [`random\pcg_oneseq_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5677)
- [`random\pcg_oneseq_128_xsl_rr_rr_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5679)
- [`random\pcg_oneseq_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5682)
- [`random\pcg_oneseq_16_rxs_m_xs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5684)
- [`random\pcg_oneseq_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5688)
- [`random\pcg_oneseq_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5690)
- [`random\pcg_oneseq_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5693)
- [`random\pcg_oneseq_32_rxs_m_xs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5695)
- [`random\pcg_oneseq_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5699)
- [`random\pcg_oneseq_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5701)
- [`random\pcg_oneseq_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5704)
- [`random\pcg_oneseq_64_rxs_m_xs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5706)
- [`random\pcg_oneseq_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5710)
- [`random\pcg_oneseq_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5712)
- [`random\pcg_oneseq_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5714)
- [`random\pcg_oneseq_64_xsl_rr_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5716)
- [`random\pcg_oneseq_8_rxs_m_xs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5719)


<a id="family-pcg-selected-2"></a>
### PCG: выбор потока

| Аргументы | Назначение и использование |
| --- | --- |
| `rng` | Изменяемое состояние выбранного генератора PCG. |
| `bound` | Положительная верхняя исключённая граница результата [0, bound). |

- [`random\pcg_setseq_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5750)
- [`random\pcg_setseq_128_rxs_m_xs_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5752)
- [`random\pcg_setseq_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5756)
- [`random\pcg_setseq_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5758)
- [`random\pcg_setseq_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5760)
- [`random\pcg_setseq_128_xsl_rr_rr_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5762)
- [`random\pcg_setseq_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5765)
- [`random\pcg_setseq_16_rxs_m_xs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5767)
- [`random\pcg_setseq_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5771)
- [`random\pcg_setseq_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5773)
- [`random\pcg_setseq_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5776)
- [`random\pcg_setseq_32_rxs_m_xs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5778)
- [`random\pcg_setseq_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5782)
- [`random\pcg_setseq_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5784)
- [`random\pcg_setseq_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5787)
- [`random\pcg_setseq_64_rxs_m_xs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5789)
- [`random\pcg_setseq_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5793)
- [`random\pcg_setseq_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5795)
- [`random\pcg_setseq_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5797)
- [`random\pcg_setseq_64_xsl_rr_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5799)
- [`random\pcg_setseq_8_rxs_m_xs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5802)


<a id="family-pcg-unique-2"></a>
### PCG: поток экземпляра

| Аргументы | Назначение и использование |
| --- | --- |
| `rng` | Изменяемое состояние выбранного генератора PCG. |
| `bound` | Положительная верхняя исключённая граница результата [0, bound). |

- [`random\pcg_unique_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5807)
- [`random\pcg_unique_128_rxs_m_xs_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5809)
- [`random\pcg_unique_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5813)
- [`random\pcg_unique_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5815)
- [`random\pcg_unique_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5817)
- [`random\pcg_unique_128_xsl_rr_rr_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5819)
- [`random\pcg_unique_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5822)
- [`random\pcg_unique_16_rxs_m_xs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5824)
- [`random\pcg_unique_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5828)
- [`random\pcg_unique_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5830)
- [`random\pcg_unique_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5833)
- [`random\pcg_unique_32_rxs_m_xs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5835)
- [`random\pcg_unique_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5839)
- [`random\pcg_unique_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5841)
- [`random\pcg_unique_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5844)
- [`random\pcg_unique_64_rxs_m_xs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5846)
- [`random\pcg_unique_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5850)
- [`random\pcg_unique_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5852)
- [`random\pcg_unique_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5854)
- [`random\pcg_unique_64_xsl_rr_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5856)


<a id="purpose-jump"></a>
## Переходы и независимые потоки

| Аргументы | Назначение и использование |
| --- | --- |
| `rng`, `state` | Состояние, которое переносится вперёд по последовательности; xoshiro хранит четыре 64-битных слова. |
| `delta` | Число шагов перехода PCG. |
| `cur_mult`, `cur_plus` | Множитель и прибавляемая константа линейного перехода состояния. |
| `jump` | Полином перехода xoshiro для выбора далёкого участка последовательности. |

- [`random\lmx_rng_jump`](../../docs/core_catalog/bindings/random.lm2#L5574)
- [`random\lmx_rng_jump_ce`](../../docs/core_catalog/bindings/random.lm2#L5575)
- [`random\lmx_rng_jump_n`](../../docs/core_catalog/bindings/random.lm2#L5576)
- [`random\lmx_rng_long_jump`](../../docs/core_catalog/bindings/random.lm2#L5577)
- [`random\pcg32_advance`](../../docs/core_catalog/bindings/random.lm2#L5610)
- [`random\pcg64_advance`](../../docs/core_catalog/bindings/random.lm2#L5614)
- [`random\pcg_advance_lcg_128`](../../docs/core_catalog/bindings/random.lm2#L5618)
- [`random\pcg_advance_lcg_16`](../../docs/core_catalog/bindings/random.lm2#L5619)
- [`random\pcg_advance_lcg_32`](../../docs/core_catalog/bindings/random.lm2#L5620)
- [`random\pcg_advance_lcg_64`](../../docs/core_catalog/bindings/random.lm2#L5621)
- [`random\pcg_advance_lcg_8`](../../docs/core_catalog/bindings/random.lm2#L5622)
- [`random\pcg_mcg_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L5623)
- [`random\pcg_mcg_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L5634)
- [`random\pcg_mcg_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L5643)
- [`random\pcg_mcg_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L5652)
- [`random\pcg_mcg_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L5663)
- [`random\pcg_oneseq_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L5666)
- [`random\pcg_oneseq_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L5681)
- [`random\pcg_oneseq_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L5692)
- [`random\pcg_oneseq_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L5703)
- [`random\pcg_oneseq_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L5718)
- [`random\pcg_setseq_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L5749)
- [`random\pcg_setseq_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L5764)
- [`random\pcg_setseq_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L5775)
- [`random\pcg_setseq_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L5786)
- [`random\pcg_setseq_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L5801)
- [`random\pcg_unique_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L5806)
- [`random\pcg_unique_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L5821)
- [`random\pcg_unique_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L5832)
- [`random\pcg_unique_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L5843)
- [`random\pcg_unique_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L5858)

<a id="purpose-low-discrepancy"></a>
## Последовательности низкой дисперсии

Последовательность Sobol используется для равномерного покрытия многомерной области. Размерность и состояние последовательности задаются явно; целочисленные вспомогательные операции описаны рядом.

| Аргументы | Назначение и использование |
| --- | --- |
| `dim_num`, `m`, `quasi` | Размерность последовательности и выходной вектор с одной координатой на измерение. |
| `seed`, `skip` | Изменяемый номер точки либо число пропускаемых начальных точек. |
| `n`, `table` | Число точек и таблица результата размерности dim×n. |
| `i1`, `i2`, `b`, `c` | Целые аргументы вспомогательных битовых/арифметических операций. |

- [`random\lmx_sobol_i4_bit_hi1`](../../docs/core_catalog/bindings/random.lm2#L5581)
- [`random\lmx_sobol_i4_bit_lo0`](../../docs/core_catalog/bindings/random.lm2#L5582)
- [`random\lmx_sobol_i4_sobol`](../../docs/core_catalog/bindings/random.lm2#L5583)
- [`random\lmx_sobol_i4_sobol_generate`](../../docs/core_catalog/bindings/random.lm2#L5584)
- [`random\lmx_sobol_i4_uniform`](../../docs/core_catalog/bindings/random.lm2#L5585)
- [`random\lmx_sobol_i8_bit_hi1`](../../docs/core_catalog/bindings/random.lm2#L5586)
- [`random\lmx_sobol_i8_bit_lo0`](../../docs/core_catalog/bindings/random.lm2#L5587)
- [`random\lmx_sobol_i8_max`](../../docs/core_catalog/bindings/random.lm2#L5588)
- [`random\lmx_sobol_i8_min`](../../docs/core_catalog/bindings/random.lm2#L5589)
- [`random\lmx_sobol_i8_sobol`](../../docs/core_catalog/bindings/random.lm2#L5590)
- [`random\lmx_sobol_i8_sobol_generate`](../../docs/core_catalog/bindings/random.lm2#L5591)
- [`random\lmx_sobol_i8_uniform`](../../docs/core_catalog/bindings/random.lm2#L5592)
- [`random\lmx_sobol_r4_nint`](../../docs/core_catalog/bindings/random.lm2#L5593)
- [`random\lmx_sobol_r4_uniform_01`](../../docs/core_catalog/bindings/random.lm2#L5594)
- [`random\lmx_sobol_r8_nint`](../../docs/core_catalog/bindings/random.lm2#L5595)
- [`random\lmx_sobol_r8_uniform_01`](../../docs/core_catalog/bindings/random.lm2#L5596)
- [`random\lmx_sobol_r8mat_write`](../../docs/core_catalog/bindings/random.lm2#L5597)
- [`random\lmx_sobol_tau_sobol`](../../docs/core_catalog/bindings/random.lm2#L5598)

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

- [`random\crypto_sha256_new`](../../docs/core_catalog/bindings/random.lm2#L5570) — Выделить и инициализировать контекст SHA-256.
- [`random\random_add_entropy`](../../docs/core_catalog/bindings/random.lm2#L5867) — Перемешать пулы случайных данных.
- [`random\random_after_fork`](../../docs/core_catalog/bindings/random.lm2#L5868) — Перемешать пулы случайных данных после `fork`.
- [`random\random_barrier`](../../docs/core_catalog/bindings/random.lm2#L5869) — Обеспечить примешивание `E` бит условной энтропии в PRNG перед дальнейшим получением случайных данных.
- [`random\random_init`](../../docs/core_catalog/bindings/random.lm2#L5874) — Инициализировать состояние PRNG.
- [`random\random_insecure_bytes`](../../docs/core_catalog/bindings/random.lm2#L5875) — Сгенерировать случайные байты без криптографических гарантий.
- [`random\random_insecure_ready`](../../docs/core_catalog/bindings/random.lm2#L5876)
- [`random\random_secure_bytes`](../../docs/core_catalog/bindings/random.lm2#L5880) — Сгенерировать криптографически стойкие случайные байты.
- [`random\random_secure_ready`](../../docs/core_catalog/bindings/random.lm2#L5881)
- [`random\random_standard_new`](../../docs/core_catalog/bindings/random.lm2#L5882) — Выделить и инициализировать новое состояние PRNG через `apr_crypto_sha256_new`.
- [`random\mbedtls_entropy_add_source`](../../docs/core_catalog/bindings/random.lm2#L5599) — Добавить источник энтропии для опроса; потокобезопасность обеспечивается при `MBEDTLS_THREADING_C`.
- [`random\mbedtls_entropy_free`](../../docs/core_catalog/bindings/random.lm2#L5600) — Освободить данные контекста.
- [`random\mbedtls_entropy_func`](../../docs/core_catalog/bindings/random.lm2#L5601) — Получить энтропию из накопителя, не более `MBEDTLS_ENTROPY_BLOCK_SIZE`; потокобезопасность обеспечивается при `MBEDTLS_THREADING_C`.
- [`random\mbedtls_entropy_gather`](../../docs/core_catalog/bindings/random.lm2#L5602) — Дополнительно опросить источники энтропии для накопителя; потокобезопасность обеспечивается при `MBEDTLS_THREADING_C`.
- [`random\mbedtls_entropy_init`](../../docs/core_catalog/bindings/random.lm2#L5603)
- [`random\mbedtls_entropy_self_test`](../../docs/core_catalog/bindings/random.lm2#L5604)
- [`random\mbedtls_entropy_source_self_test`](../../docs/core_catalog/bindings/random.lm2#L5605)
- [`random\mbedtls_entropy_update_manual`](../../docs/core_catalog/bindings/random.lm2#L5606) — Вручную добавить данные в накопитель энтропии; потокобезопасность обеспечивается при `MBEDTLS_THREADING_C`.
- [`random\mbedtls_entropy_update_nv_seed`](../../docs/core_catalog/bindings/random.lm2#L5607) — Обновить файл начального состояния в энергонезависимой памяти NV из текущего пула энтропии.
- [`random\mbedtls_entropy_update_seed_file`](../../docs/core_catalog/bindings/random.lm2#L5608) — Прочитать и обновить файл начального состояния генератора.
- [`random\mbedtls_entropy_write_seed_file`](../../docs/core_catalog/bindings/random.lm2#L5609) — Записать файл начального состояния генератора.
- [`random\randombytes`](../../docs/core_catalog/bindings/random.lm2#L5883)
- [`random\randombytes_buf`](../../docs/core_catalog/bindings/random.lm2#L5884)
- [`random\randombytes_buf_deterministic`](../../docs/core_catalog/bindings/random.lm2#L5885)
- [`random\randombytes_close`](../../docs/core_catalog/bindings/random.lm2#L5886)
- [`random\randombytes_implementation_name`](../../docs/core_catalog/bindings/random.lm2#L5887)
- [`random\randombytes_random`](../../docs/core_catalog/bindings/random.lm2#L5888)
- [`random\randombytes_seedbytes`](../../docs/core_catalog/bindings/random.lm2#L5889)
- [`random\randombytes_set_implementation`](../../docs/core_catalog/bindings/random.lm2#L5890)
- [`random\randombytes_stir`](../../docs/core_catalog/bindings/random.lm2#L5891)
- [`random\randombytes_uniform`](../../docs/core_catalog/bindings/random.lm2#L5892)

<a id="purpose-state"></a>
## Преобразования состояния

Здесь преобразуется код состояния или выходное слово генератора. Чистое выходное преобразование принимает значение состояния и возвращает число; продвижение генератора выполняют отдельные методы шага.


<a id="family-pcg-mcg-3"></a>
### PCG: мультипликативный генератор

**Аргументы:** `rng` — Состояние PCG; `_step_r` выполняет один переход состояния без выдачи случайного результата.

- [`random\pcg_mcg_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L5627)
- [`random\pcg_mcg_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L5638)
- [`random\pcg_mcg_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L5647)
- [`random\pcg_mcg_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L5656)
- [`random\pcg_mcg_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L5665)


<a id="family-pcg-single-3"></a>
### PCG: общий параметр потока

**Аргументы:** `rng` — Состояние PCG; `_step_r` выполняет один переход состояния без выдачи случайного результата.

- [`random\pcg_oneseq_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L5672)
- [`random\pcg_oneseq_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L5687)
- [`random\pcg_oneseq_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L5698)
- [`random\pcg_oneseq_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L5709)
- [`random\pcg_oneseq_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L5722)


<a id="family-pcg-common-3"></a>
### PCG: общие преобразования

| Аргументы | Назначение и использование |
| --- | --- |
| `state` | Числовое состояние, преобразуемое output-функцией PCG; оно передаётся значением. |
| `value`, `rot` | Битовое слово и число позиций циклического вращения. |

- [`random\pcg_output_rxs_m_128_64`](../../docs/core_catalog/bindings/random.lm2#L5723)
- [`random\pcg_output_rxs_m_16_8`](../../docs/core_catalog/bindings/random.lm2#L5724)
- [`random\pcg_output_rxs_m_32_16`](../../docs/core_catalog/bindings/random.lm2#L5725)
- [`random\pcg_output_rxs_m_64_32`](../../docs/core_catalog/bindings/random.lm2#L5726)
- [`random\pcg_output_rxs_m_xs_128_128`](../../docs/core_catalog/bindings/random.lm2#L5727)
- [`random\pcg_output_rxs_m_xs_16_16`](../../docs/core_catalog/bindings/random.lm2#L5728)
- [`random\pcg_output_rxs_m_xs_32_32`](../../docs/core_catalog/bindings/random.lm2#L5729)
- [`random\pcg_output_rxs_m_xs_64_64`](../../docs/core_catalog/bindings/random.lm2#L5730)
- [`random\pcg_output_rxs_m_xs_8_8`](../../docs/core_catalog/bindings/random.lm2#L5731)
- [`random\pcg_output_xsh_rr_128_64`](../../docs/core_catalog/bindings/random.lm2#L5732)
- [`random\pcg_output_xsh_rr_16_8`](../../docs/core_catalog/bindings/random.lm2#L5733)
- [`random\pcg_output_xsh_rr_32_16`](../../docs/core_catalog/bindings/random.lm2#L5734)
- [`random\pcg_output_xsh_rr_64_32`](../../docs/core_catalog/bindings/random.lm2#L5735)
- [`random\pcg_output_xsh_rs_128_64`](../../docs/core_catalog/bindings/random.lm2#L5736)
- [`random\pcg_output_xsh_rs_16_8`](../../docs/core_catalog/bindings/random.lm2#L5737)
- [`random\pcg_output_xsh_rs_32_16`](../../docs/core_catalog/bindings/random.lm2#L5738)
- [`random\pcg_output_xsh_rs_64_32`](../../docs/core_catalog/bindings/random.lm2#L5739)
- [`random\pcg_output_xsl_rr_128_64`](../../docs/core_catalog/bindings/random.lm2#L5740)
- [`random\pcg_output_xsl_rr_64_32`](../../docs/core_catalog/bindings/random.lm2#L5741)
- [`random\pcg_output_xsl_rr_rr_128_128`](../../docs/core_catalog/bindings/random.lm2#L5742)
- [`random\pcg_output_xsl_rr_rr_64_64`](../../docs/core_catalog/bindings/random.lm2#L5743)
- [`random\pcg_rotr_128`](../../docs/core_catalog/bindings/random.lm2#L5744)
- [`random\pcg_rotr_16`](../../docs/core_catalog/bindings/random.lm2#L5745)
- [`random\pcg_rotr_32`](../../docs/core_catalog/bindings/random.lm2#L5746)
- [`random\pcg_rotr_64`](../../docs/core_catalog/bindings/random.lm2#L5747)
- [`random\pcg_rotr_8`](../../docs/core_catalog/bindings/random.lm2#L5748)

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

- [`random\pcg_setseq_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L5755)
- [`random\pcg_setseq_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L5770)
- [`random\pcg_setseq_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L5781)
- [`random\pcg_setseq_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L5792)
- [`random\pcg_setseq_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L5805)


<a id="family-pcg-unique-3"></a>
### PCG: поток экземпляра

**Аргументы:** `rng` — Состояние PCG; `_step_r` выполняет один переход состояния без выдачи случайного результата.

- [`random\pcg_unique_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L5812)
- [`random\pcg_unique_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L5827)
- [`random\pcg_unique_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L5838)
- [`random\pcg_unique_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L5849)
- [`random\pcg_unique_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L5860)


[Все группы операторов](../operators.ru.md)
