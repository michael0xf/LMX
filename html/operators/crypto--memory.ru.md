# Память и очистка секретов

Память и очистка секретов — библиотеки Apache APR-util, libsodium, Mbed TLS и Monocypher.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `crypto`.

Секретные данные требуют управляемого времени жизни: выделения памяти, ограничения доступа и очистки перед освобождением. Отдельные функции сравнивают байтовые последовательности и выполняют вспомогательные операции над ними.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_libsodium.lm3) | Аутентифицированное шифрование, хеширование и защищённая память. |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_mbedtls.lm3) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| Monocypher | [Справка](../../docs/core_catalog/bindings/systems_monocypher.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/systems_monocypher.lm3) | Шифрование, хеширование, обмен ключами и цифровые подписи. |

<a id="purpose-memory"></a>
## Память и очистка секретов

### Сравнение и операции над байтами

Функции получают длину входа или фиксируют её своим контрактом; сравнение относится к переданным байтам.

| Аргументы | Назначение и применение |
| --- | --- |
| `a`, `b`, `x`, `y`, `b1_`, `b2_`, `buf1`, `buf2` | Два входных диапазона для сравнения. В `sodium_add/sub` число `a` изменяется на месте, `b` читается; числа записаны байтами от младшего к старшему. |
| `n`, `nlen`, `size`, `len` | Длины в байтах; у `calloc` `n` — число элементов по `size` байт. У `increment/is_zero` `n` — буфер числа, `nlen` — его длина. Варианты verify16/32/64 читают ровно 16/32/64 байта. |
| `secret`, `buf` | Изменяемая память для стирания или padding; `memory_buffer_alloc_init` использует `buf` как рабочую область выделителя. `unpad` только читает буфер. |
| `blocksize`, `max_buflen`, `unpadded_buflen`, `padded_buflen`, `padded_buflen_p`, `unpadded_buflen_p` | Размер блока и ёмкость буфера в байтах; `pad` получает исходную длину и записывает дополненную, `unpad` получает дополненную и записывает исходную. |
| `alloc_count`, `free_count`, `cur_blocks`, `max_blocks`, `cur_used`, `max_used` | Выходная статистика: числа выделений/освобождений и блоков, текущий и максимальный объёмы занятой памяти в байтах. |
| `verify`, `verbose` | `verify` задаёт режим проверки выделителя; `verbose` включает вывод результатов самопроверки. |

- [`crypto\apr_crypto_equals`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3892) — Сравнить буферы с защитой от атак по времени: длительность зависит только от числа байтов, а не от их значений.
- [`crypto\crypto_verify16`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L1264)
- [`crypto\crypto_verify32`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L1277)
- [`crypto\crypto_verify64`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L1290)
- [`crypto\crypto_verify_16`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10872)
- [`crypto\crypto_verify_16_bytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5612)
- [`crypto\crypto_verify_32`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10885)
- [`crypto\crypto_verify_32_bytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5618)
- [`crypto\crypto_verify_64`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10898)
- [`crypto\crypto_verify_64_bytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5624)
- [`crypto\crypto_wipe`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L1303)
- [`crypto\mbedtls_calloc`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10370)
- [`crypto\mbedtls_ct_memcmp`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11468) — Сравнить буферы за постоянное время без ветвлений.
- [`crypto\mbedtls_memory_buffer_alloc_count_get`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14663) — Получить число выполненных выделений и освобождений памяти.
- [`crypto\mbedtls_memory_buffer_alloc_cur_get`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14676) — Получить текущее использование динамической памяти.
- [`crypto\mbedtls_memory_buffer_alloc_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14689) — Инициализировать распределитель памяти, использующий стековый буфер.
- [`crypto\mbedtls_memory_buffer_alloc_max_get`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14702) — Получить максимальное достигнутое использование динамической памяти.
- [`crypto\mbedtls_memory_buffer_alloc_max_reset`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9291)
- [`crypto\mbedtls_memory_buffer_alloc_self_test`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9296)
- [`crypto\mbedtls_memory_buffer_alloc_status`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9304) — Вывести сведения о выделенной памяти и список неосвобождённых блоков; при `MBEDTLS_MEMORY_BACKTRACE` добавить трассировки стека.
- [`crypto\mbedtls_memory_buffer_alloc_verify`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9309) — Проверить корректность всех заголовков буфера памяти и содержащихся в них значений.
- [`crypto\mbedtls_memory_buffer_set_verify`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9315) — Задать условия автоматической проверки всей цепочки метаданных распределителем памяти; по умолчанию `MBEDTLS_MEMORY_VERIFY_NONE`.
- [`crypto\mbedtls_platform_zeroize`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16976) — Надёжно обнулить буфер.
- [`crypto\sodium_add`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11313)
- [`crypto\sodium_compare`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11404) — Сравнить буферы: `-1` при `b1_ < b2_`, `1` при `b1_ > b2_`, `0` при равенстве; подходит для лексикографического сравнения, nonce и счётчиков в little-endian.
- [`crypto\sodium_increment`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11448)
- [`crypto\sodium_is_zero`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11475)
- [`crypto\sodium_memcmp`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11500)
- [`crypto\sodium_pad`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11589)
- [`crypto\sodium_sub`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11617)
- [`crypto\sodium_unpad`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11631)

<a id="example-capi_4413cc7f1b85b981"></a>
#### Пример: `crypto\crypto_verify16`

Сравнение двух 16-байтовых значений с различием в одном байте и проверка результата -1.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_systems_monocypher\capi_4413cc7f1b85b981(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_a` | Доступный для чтения 16-байтовый массив из нулей. |
| `arg_b` | Доступный для чтения 16-байтовый массив с первым байтом 1 и остальными нулевыми байтами. |

Условия примера:

- Обе области содержат не менее 16 доступных для чтения байтов; правила строк с завершающим нулём здесь не применяются.
- Оба входа заимствуются только для чтения; сравнение не сохраняет указатели.

В проверке примера ожидается: `-1`.

[Пример на LMX](../../docs/core_catalog/bindings/systems_monocypher.help.lmx#L48) · [Тест на LMX](../../docs/core_catalog/bindings/systems_monocypher.help.lmx#L65)


### Очистка секретов

Очистка удаляет значение из указанного буфера перед его повторным использованием или освобождением.

`buffer`/`pnt` — адрес очищаемого участка, `size`/`len` — его длина в байтах. `sodium_stackzero` получает только число очищаемых байтов стека.

- [`crypto\apr_crypto_memzero`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4003) — Обнулить буфер так, чтобы компилятор не удалил эту операцию оптимизацией.
- [`crypto\sodium_memzero`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11514)
- [`crypto\sodium_stackzero`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5787)

### Память с контролем доступа

Операции выделяют, блокируют и защищают память; освобождение выполняют после завершения работы с данными.

| Аргументы | Назначение и применение |
| --- | --- |
| `ptr`, `addr`, `len` | Адрес выделенного блока или защищаемого диапазона; `len` — длина диапазона в байтах для lock/unlock. `mprotect_*` меняет права на блок, полученный выделителем sodium. |
| `size`, `count` | `malloc` получает число байт; `allocarray` — `count` элементов по `size` байт. |
| `calloc_func`, `free_func` | Пара функций выделения обнулённой памяти и освобождения для Mbed TLS. |

- [`crypto\mbedtls_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13601)
- [`crypto\mbedtls_memory_buffer_alloc_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9286) — Освободить mutex потокобезопасного доступа и очистить оставшуюся память.
- [`crypto\mbedtls_platform_set_calloc_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16786)
- [`crypto\mbedtls_psa_crypto_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9354)
- [`crypto\mbedtls_threading_free_alt`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9423)
- [`crypto\sodium_allocarray`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11327)
- [`crypto\sodium_free`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11418)
- [`crypto\sodium_malloc`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11488)
- [`crypto\sodium_mlock`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11527)
- [`crypto\sodium_mprotect_noaccess`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11540)
- [`crypto\sodium_mprotect_readonly`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11552)
- [`crypto\sodium_mprotect_readwrite`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11564)
- [`crypto\sodium_munlock`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11576)

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
