# Память и очистка секретов

Память и очистка секретов — библиотеки Apache APR-util, libsodium, Mbed TLS и Monocypher.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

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

- `crypto\apr_crypto_equals` — Сравнить буферы с защитой от атак по времени: длительность зависит только от числа байтов, а не от их значений.
- `crypto\crypto_verify16`
- `crypto\crypto_verify32`
- `crypto\crypto_verify64`
- `crypto\crypto_verify_16`
- `crypto\crypto_verify_16_bytes`
- `crypto\crypto_verify_32`
- `crypto\crypto_verify_32_bytes`
- `crypto\crypto_verify_64`
- `crypto\crypto_verify_64_bytes`
- `crypto\crypto_wipe`
- `crypto\mbedtls_calloc`
- `crypto\mbedtls_ct_memcmp` — Сравнить буферы за постоянное время без ветвлений.
- `crypto\mbedtls_memory_buffer_alloc_count_get` — Получить число выполненных выделений и освобождений памяти.
- `crypto\mbedtls_memory_buffer_alloc_cur_get` — Получить текущее использование динамической памяти.
- `crypto\mbedtls_memory_buffer_alloc_init` — Инициализировать распределитель памяти, использующий стековый буфер.
- `crypto\mbedtls_memory_buffer_alloc_max_get` — Получить максимальное достигнутое использование динамической памяти.
- `crypto\mbedtls_memory_buffer_alloc_max_reset`
- `crypto\mbedtls_memory_buffer_alloc_self_test`
- `crypto\mbedtls_memory_buffer_alloc_status` — Вывести сведения о выделенной памяти и список неосвобождённых блоков; при `MBEDTLS_MEMORY_BACKTRACE` добавить трассировки стека.
- `crypto\mbedtls_memory_buffer_alloc_verify` — Проверить корректность всех заголовков буфера памяти и содержащихся в них значений.
- `crypto\mbedtls_memory_buffer_set_verify` — Задать условия автоматической проверки всей цепочки метаданных распределителем памяти; по умолчанию `MBEDTLS_MEMORY_VERIFY_NONE`.
- `crypto\mbedtls_platform_zeroize` — Надёжно обнулить буфер.
- `crypto\sodium_add`
- `crypto\sodium_compare` — Сравнить буферы: `-1` при `b1_ < b2_`, `1` при `b1_ > b2_`, `0` при равенстве; подходит для лексикографического сравнения, nonce и счётчиков в little-endian.
- `crypto\sodium_increment`
- `crypto\sodium_is_zero`
- `crypto\sodium_memcmp`
- `crypto\sodium_pad`
- `crypto\sodium_sub`
- `crypto\sodium_unpad`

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

- `crypto\apr_crypto_memzero` — Обнулить буфер так, чтобы компилятор не удалил эту операцию оптимизацией.
- `crypto\sodium_memzero`
- `crypto\sodium_stackzero`

### Память с контролем доступа

Операции выделяют, блокируют и защищают память; освобождение выполняют после завершения работы с данными.

- `crypto\mbedtls_free`
- `crypto\mbedtls_memory_buffer_alloc_free` — Освободить mutex потокобезопасного доступа и очистить оставшуюся память.
- `crypto\mbedtls_platform_set_calloc_free`
- `crypto\mbedtls_psa_crypto_free`
- `crypto\mbedtls_threading_free_alt`
- `crypto\sodium_allocarray`
- `crypto\sodium_free`
- `crypto\sodium_malloc`
- `crypto\sodium_mlock`
- `crypto\sodium_mprotect_noaccess`
- `crypto\sodium_mprotect_readonly`
- `crypto\sodium_mprotect_readwrite`
- `crypto\sodium_munlock`

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
