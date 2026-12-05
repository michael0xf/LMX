# Память и очистка секретов

Память и очистка секретов — библиотеки Apache APR-util, libsodium, Mbed TLS и Monocypher.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Группа: `crypto`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_libsodium.lm3) | [Каталог](../../docs/core_catalog/catalog/base_libsodium.lmx) |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_mbedtls.lm3) | [Каталог](../../docs/core_catalog/catalog/base_mbedtls.lmx) |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx) |
| Monocypher | [Справка](../../docs/core_catalog/bindings/systems_monocypher.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/systems_monocypher.lm3) | [Каталог](../../docs/core_catalog/catalog/systems_monocypher.lmx) |

<a id="purpose-memory"></a>
## Память и очистка секретов

- [`crypto\apr_crypto_block_cleanup`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L218) — Очистить контекст шифрования и расшифрования.
- [`crypto\apr_crypto_block_decrypt`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L219) — Расшифровать данные из `in` и записать в `out`.
- [`crypto\apr_crypto_block_decrypt_finish`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L220) — Расшифровать последний блок и записать в `out`.
- [`crypto\apr_crypto_block_decrypt_init`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L221) — Инициализировать контекст расшифрования произвольных данных заданным ключом.
- [`crypto\apr_crypto_block_encrypt`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L222) — Зашифровать данные из `in` и записать в `out`.
- [`crypto\apr_crypto_block_encrypt_finish`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L223) — Зашифровать последний блок и записать в `out`.
- [`crypto\apr_crypto_block_encrypt_init`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L224) — Инициализировать контекст шифрования произвольных данных заданным ключом.
- [`crypto\apr_crypto_equals`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L228) — Сравнить буферы с защитой от атак по времени: длительность зависит только от числа байтов, а не от их значений.
- [`crypto\apr_crypto_memzero`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L236) — Обнулить буфер так, чтобы компилятор не удалил эту операцию оптимизацией.
- [`crypto\crypto_verify16`](../../docs/core_catalog/catalog/systems_monocypher.lmx#L95)
- [`crypto\crypto_verify32`](../../docs/core_catalog/catalog/systems_monocypher.lmx#L96)
- [`crypto\crypto_verify64`](../../docs/core_catalog/catalog/systems_monocypher.lmx#L97)
- [`crypto\crypto_verify_16`](../../docs/core_catalog/catalog/base_libsodium.lmx#L765)
- [`crypto\crypto_verify_16_bytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L766)
- [`crypto\crypto_verify_32`](../../docs/core_catalog/catalog/base_libsodium.lmx#L767)
- [`crypto\crypto_verify_32_bytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L768)
- [`crypto\crypto_verify_64`](../../docs/core_catalog/catalog/base_libsodium.lmx#L769)
- [`crypto\crypto_verify_64_bytes`](../../docs/core_catalog/catalog/base_libsodium.lmx#L770)
- [`crypto\crypto_wipe`](../../docs/core_catalog/catalog/systems_monocypher.lmx#L98)
- [`crypto\mbedtls_calloc`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L434)
- [`crypto\mbedtls_ct_memcmp`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L516) — Сравнить буферы за постоянное время без ветвлений.
- [`crypto\mbedtls_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L681)
- [`crypto\mbedtls_memory_buffer_alloc_count_get`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L766) — Получить число выполненных выделений и освобождений памяти.
- [`crypto\mbedtls_memory_buffer_alloc_cur_get`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L767) — Получить текущее использование динамической памяти.
- [`crypto\mbedtls_memory_buffer_alloc_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L768) — Освободить mutex потокобезопасного доступа и очистить оставшуюся память.
- [`crypto\mbedtls_memory_buffer_alloc_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L769) — Инициализировать распределитель памяти, использующий стековый буфер.
- [`crypto\mbedtls_memory_buffer_alloc_max_get`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L770) — Получить максимальное достигнутое использование динамической памяти.
- [`crypto\mbedtls_memory_buffer_alloc_max_reset`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L771)
- [`crypto\mbedtls_memory_buffer_alloc_self_test`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L772)
- [`crypto\mbedtls_memory_buffer_alloc_status`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L773) — Вывести сведения о выделенной памяти и список неосвобождённых блоков; при `MBEDTLS_MEMORY_BACKTRACE` добавить трассировки стека.
- [`crypto\mbedtls_memory_buffer_alloc_verify`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L774) — Проверить корректность всех заголовков буфера памяти и содержащихся в них значений.
- [`crypto\mbedtls_memory_buffer_set_verify`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L775) — Задать условия автоматической проверки всей цепочки метаданных распределителем памяти; по умолчанию `MBEDTLS_MEMORY_VERIFY_NONE`.
- [`crypto\mbedtls_platform_set_calloc_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L935)
- [`crypto\mbedtls_platform_zeroize`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L950) — Надёжно обнулить буфер.
- [`crypto\mbedtls_psa_crypto_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L959)
- [`crypto\mbedtls_threading_free_alt`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1244)
- [`crypto\sodium_add`](../../docs/core_catalog/catalog/base_libsodium.lmx#L815)
- [`crypto\sodium_allocarray`](../../docs/core_catalog/catalog/base_libsodium.lmx#L816)
- [`crypto\sodium_compare`](../../docs/core_catalog/catalog/base_libsodium.lmx#L823) — Сравнить буферы: `-1` при `b1_ < b2_`, `1` при `b1_ > b2_`, `0` при равенстве; подходит для лексикографического сравнения, nonce и счётчиков в little-endian.
- [`crypto\sodium_free`](../../docs/core_catalog/catalog/base_libsodium.lmx#L824)
- [`crypto\sodium_increment`](../../docs/core_catalog/catalog/base_libsodium.lmx#L826)
- [`crypto\sodium_is_zero`](../../docs/core_catalog/catalog/base_libsodium.lmx#L829)
- [`crypto\sodium_malloc`](../../docs/core_catalog/catalog/base_libsodium.lmx#L830)
- [`crypto\sodium_memcmp`](../../docs/core_catalog/catalog/base_libsodium.lmx#L831)
- [`crypto\sodium_memzero`](../../docs/core_catalog/catalog/base_libsodium.lmx#L832)
- [`crypto\sodium_mlock`](../../docs/core_catalog/catalog/base_libsodium.lmx#L834)
- [`crypto\sodium_mprotect_noaccess`](../../docs/core_catalog/catalog/base_libsodium.lmx#L835)
- [`crypto\sodium_mprotect_readonly`](../../docs/core_catalog/catalog/base_libsodium.lmx#L836)
- [`crypto\sodium_mprotect_readwrite`](../../docs/core_catalog/catalog/base_libsodium.lmx#L837)
- [`crypto\sodium_munlock`](../../docs/core_catalog/catalog/base_libsodium.lmx#L838)
- [`crypto\sodium_pad`](../../docs/core_catalog/catalog/base_libsodium.lmx#L839)
- [`crypto\sodium_stackzero`](../../docs/core_catalog/catalog/base_libsodium.lmx#L853)
- [`crypto\sodium_sub`](../../docs/core_catalog/catalog/base_libsodium.lmx#L854)
- [`crypto\sodium_unpad`](../../docs/core_catalog/catalog/base_libsodium.lmx#L855)

<a id="example-capi_4413cc7f1b85b981"></a>
### Пример: `crypto\crypto_verify16`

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

[Пример и проверка результата](../../docs/core_catalog/bindings/systems_monocypher.help.lmx)

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
