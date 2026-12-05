# Память и очистка секретов

Память и очистка секретов — библиотеки Apache APR-util, libsodium, Mbed TLS и Monocypher.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `crypto`.

Секретные данные требуют управляемого времени жизни: выделения памяти, ограничения доступа и очистки перед освобождением. Отдельные функции сравнивают байтовые последовательности и выполняют вспомогательные операции над ними.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L2027) | Аутентифицированное шифрование, хеширование и защищённая память. |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L9314) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L102) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| Monocypher | [Справка](../../docs/core_catalog/bindings/systems_monocypher.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L23176) | Шифрование, хеширование, обмен ключами и цифровые подписи. |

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

- [`crypto\crypto_equals`](../../docs/core_catalog/bindings/crypto.lm2#L122) — Сравнить буферы с защитой от атак по времени: длительность зависит только от числа байтов, а не от их значений.
- [`crypto\crypto_verify16`](../../docs/core_catalog/bindings/crypto.lm2#L23603)
- [`crypto\crypto_verify32`](../../docs/core_catalog/bindings/crypto.lm2#L23608)
- [`crypto\crypto_verify64`](../../docs/core_catalog/bindings/crypto.lm2#L23613)
- [`crypto\crypto_verify_16`](../../docs/core_catalog/bindings/crypto.lm2#L4894)
- [`crypto\crypto_verify_16_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L5641)
- [`crypto\crypto_verify_32`](../../docs/core_catalog/bindings/crypto.lm2#L4899)
- [`crypto\crypto_verify_32_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L5643)
- [`crypto\crypto_verify_64`](../../docs/core_catalog/bindings/crypto.lm2#L4904)
- [`crypto\crypto_verify_64_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L5645)
- [`crypto\crypto_wipe`](../../docs/core_catalog/bindings/crypto.lm2#L23499)
- [`crypto\mbedtls_calloc`](../../docs/core_catalog/bindings/crypto.lm2#L16468)
- [`crypto\mbedtls_ct_memcmp`](../../docs/core_catalog/bindings/crypto.lm2#L11552) — Сравнить буферы за постоянное время без ветвлений.
- [`crypto\mbedtls_memory_buffer_alloc_count_get`](../../docs/core_catalog/bindings/crypto.lm2#L14702) — Получить число выполненных выделений и освобождений памяти.
- [`crypto\mbedtls_memory_buffer_alloc_cur_get`](../../docs/core_catalog/bindings/crypto.lm2#L15586) — Получить текущее использование динамической памяти.
- [`crypto\mbedtls_memory_buffer_alloc_init`](../../docs/core_catalog/bindings/crypto.lm2#L12970) — Инициализировать распределитель памяти, использующий стековый буфер.
- [`crypto\mbedtls_memory_buffer_alloc_max_get`](../../docs/core_catalog/bindings/crypto.lm2#L15904) — Получить максимальное достигнутое использование динамической памяти.
- [`crypto\mbedtls_memory_buffer_alloc_max_reset`](../../docs/core_catalog/bindings/crypto.lm2#L16668)
- [`crypto\mbedtls_memory_buffer_alloc_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L16620)
- [`crypto\mbedtls_memory_buffer_alloc_status`](../../docs/core_catalog/bindings/crypto.lm2#L16670) — Вывести сведения о выделенной памяти и список неосвобождённых блоков; при `MBEDTLS_MEMORY_BACKTRACE` добавить трассировки стека.
- [`crypto\mbedtls_memory_buffer_alloc_verify`](../../docs/core_catalog/bindings/crypto.lm2#L16657) — Проверить корректность всех заголовков буфера памяти и содержащихся в них значений.
- [`crypto\mbedtls_memory_buffer_set_verify`](../../docs/core_catalog/bindings/crypto.lm2#L16649) — Задать условия автоматической проверки всей цепочки метаданных распределителем памяти; по умолчанию `MBEDTLS_MEMORY_VERIFY_NONE`.
- [`crypto\mbedtls_platform_zeroize`](../../docs/core_catalog/bindings/crypto.lm2#L12975) — Надёжно обнулить буфер.
- [`crypto\add`](../../docs/core_catalog/bindings/crypto.lm2#L2607)
- [`crypto\compare`](../../docs/core_catalog/bindings/crypto.lm2#L2624) — Сравнить буферы: `-1` при `b1_ < b2_`, `1` при `b1_ > b2_`, `0` при равенстве; подходит для лексикографического сравнения, nonce и счётчиков в little-endian.
- [`crypto\increment`](../../docs/core_catalog/bindings/crypto.lm2#L3384)
- [`crypto\is_zero`](../../docs/core_catalog/bindings/crypto.lm2#L3389)
- [`crypto\memcmp`](../../docs/core_catalog/bindings/crypto.lm2#L2629)
- [`crypto\pad`](../../docs/core_catalog/bindings/crypto.lm2#L2803)
- [`crypto\sub`](../../docs/core_catalog/bindings/crypto.lm2#L2612)
- [`crypto\unpad`](../../docs/core_catalog/bindings/crypto.lm2#L2788)

<a id="example-capi_4413cc7f1b85b981"></a>
#### Пример: `crypto\crypto_verify16`

Сравнение двух 16-байтовых значений с различием в одном байте и проверка результата -1.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: crypto\monocypher\prepared\crypto_verify16(request := activeRequest)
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

[Пример на LMX](../../docs/core_catalog/bindings/systems_monocypher.help.lmx#L50) · [Тест на LMX](../../docs/core_catalog/bindings/systems_monocypher.help.lmx#L66)


### Очистка секретов

Очистка удаляет значение из указанного буфера перед его повторным использованием или освобождением.

`buffer`/`pnt` — адрес очищаемого участка, `size`/`len` — его длина в байтах. `sodium_stackzero` получает только число очищаемых байтов стека.

- [`crypto\crypto_memzero`](../../docs/core_catalog/bindings/crypto.lm2#L109) — Обнулить буфер так, чтобы компилятор не удалил эту операцию оптимизацией.
- [`crypto\memzero`](../../docs/core_catalog/bindings/crypto.lm2#L3400)
- [`crypto\stackzero`](../../docs/core_catalog/bindings/crypto.lm2#L8454)

### Память с контролем доступа

Операции выделяют, блокируют и защищают память; освобождение выполняют после завершения работы с данными.

| Аргументы | Назначение и применение |
| --- | --- |
| `ptr`, `addr`, `len` | Адрес выделенного блока или защищаемого диапазона; `len` — длина диапазона в байтах для lock/unlock. `mprotect_*` меняет права на блок, полученный выделителем sodium. |
| `size`, `count` | `malloc` получает число байт; `allocarray` — `count` элементов по `size` байт. |
| `calloc_func`, `free_func` | Пара функций выделения обнулённой памяти и освобождения для Mbed TLS. |

- [`crypto\mbedtls_free`](../../docs/core_catalog/bindings/crypto.lm2#L16378)
- [`crypto\mbedtls_memory_buffer_alloc_free`](../../docs/core_catalog/bindings/crypto.lm2#L16666) — Освободить mutex потокобезопасного доступа и очистить оставшуюся память.
- [`crypto\mbedtls_platform_set_calloc_free`](../../docs/core_catalog/bindings/crypto.lm2#L14294)
- [`crypto\mbedtls_psa_crypto_free`](../../docs/core_catalog/bindings/crypto.lm2#L16672)
- [`crypto\mbedtls_threading_free_alt`](../../docs/core_catalog/bindings/crypto.lm2#L16674)
- [`crypto\allocarray`](../../docs/core_catalog/bindings/crypto.lm2#L4953)
- [`crypto\free`](../../docs/core_catalog/bindings/crypto.lm2#L4531)
- [`crypto\malloc`](../../docs/core_catalog/bindings/crypto.lm2#L4963)
- [`crypto\mlock`](../../docs/core_catalog/bindings/crypto.lm2#L3368)
- [`crypto\mprotect_noaccess`](../../docs/core_catalog/bindings/crypto.lm2#L4536)
- [`crypto\mprotect_readonly`](../../docs/core_catalog/bindings/crypto.lm2#L4541)
- [`crypto\mprotect_readwrite`](../../docs/core_catalog/bindings/crypto.lm2#L4546)
- [`crypto\munlock`](../../docs/core_catalog/bindings/crypto.lm2#L3373)

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
