# Настройка и диагностика

Настройка и диагностика — библиотеки Apache APR-util, libsodium и Mbed TLS.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `crypto`.

Подготовьте криптографическую библиотеку и её источники случайности, затем запрашивайте версию, возможности и сообщения об ошибках. Проверки возможностей помогают выбрать доступный вариант алгоритма.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L1744) | Аутентифицированное шифрование, хеширование и защищённая память. |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L8992) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L7) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |

<a id="purpose-configuration"></a>
## Настройка и диагностика

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

`f` — APR crypto context для cleanup; `driver` — crypto `driver` для shutdown.

- [`crypto\crypto_cleanup`](../../docs/core_catalog/bindings/crypto.lm2#L350)

  Clean encryption / decryption context.

  **Результат:** Returns APR_ENOTIMPL if not supported.

  **Форма вызова:**

  ```lm2
  crypto\apr_util\crypto_cleanup(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_crypto.h:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L483) · [apr_crypto.h:489](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L489)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_d6bb21ee3e862880).

- [`crypto\crypto_shutdown`](../../docs/core_catalog/bindings/crypto.lm2#L17)

  Shutdown the crypto library.

  **Результат:** Returns APR_ENOTIMPL if not supported.

  **Форма вызова:**

  ```lm2
  crypto\apr_util\crypto_shutdown(driver := input_driver)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_crypto.h:491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L491) · [apr_crypto.h:497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L497)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_c43a0e80529fa71f).

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `f`, `driver`, `params`, `pool`, `result` | Криптографический драйвер, его параметры и APR `pool`. `make` создаёт `f`; `error` читает готовый `f` и возвращает сведения об ошибке через `result`. |
| `buffer`, `size`, `buflen`, `errnum`, `error_code`, `high`, `low`, `file`, `line` | `crypto_clear` регистрирует стирание `size` байт `buffer` при очистке `pool`; `strerror` записывает описание `errnum` в буфер ёмкостью `buflen`. `high/low` — части кода ошибки, `file/line` — место её формирования. |
| `buf`, `buf_len` | Буфер seed и его длина в байтах: read заполняет буфер, write читает его. |
| `tt`, `tm_buf` | Время в секундах от эпохи и выходной календарный разбор UTC. |
| `s`, `n`, `fmt`, `arg`, `varargs` | Выходная строка, ёмкость в байтах, формат и подставляемые значения. |
| `location`, `methods`, `ctx` | Местоположение защищённого ключа и таблица методов его драйвера; `ctx` — платформенное состояние для завершения работы. |

- [`crypto\crypto_clear`](../../docs/core_catalog/bindings/crypto.lm2#L168)

  Zero out the buffer provided when the pool is cleaned up.

  **Форма вызова:**

  ```lm2
  crypto\apr_util\crypto_clear(pool := input_pool; buffer := input_buffer; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_crypto.h:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L180) · [apr_crypto.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L187)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_db9a131f5676ec67).

- [`crypto\crypto_error`](../../docs/core_catalog/bindings/crypto.lm2#L63)

  Get the result of the last operation on a context. If the result is NULL, the operation was successful.

  **Результат:** APR_SUCCESS for success

  **Форма вызова:**

  ```lm2
  crypto\apr_util\crypto_error(result := input_result; f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_crypto.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L243) · [apr_crypto.h:250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L250)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_bc1bd54834744ca8).

- [`crypto\crypto_make`](../../docs/core_catalog/bindings/crypto.lm2#L297)

  Create a context for supporting encryption. Keys, certificates, algorithms and other parameters will be set per context. More than one context can be created at one time. A cleanup will be automatically registered with the given pool to guarantee a graceful shutdown. NSS: currently no params are supported. OpenSSL: the params can have "engine" as a key, followed by an equal sign and a value.

  **Результат:** APR_EINVAL if f, driver or pool is NULL. APR_ENOENGINE when the
  engine specified does not exist. APR_EINITENGINE if the engine cannot be
  initialised.

  **Форма вызова:**

  ```lm2
  crypto\apr_util\crypto_make(f := input_f; driver := input_driver; params := input_params; pool := input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_crypto.h:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L253) · [apr_crypto.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L269)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_b7d698f2f353e928).

- [`crypto\mbedtls_error_add`](../../docs/core_catalog/bindings/crypto.lm2#L13829)

  Combines a high-level and low-level error code together.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_error_add(high := input_high; low := input_low; file := input_file; line := input_line)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [error.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/error.h#L124) · [error.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/error.h#L142)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6dd8a6254ce9d6bd).

- [`crypto\mbedtls_high_level_strerr`](../../docs/core_catalog/bindings/crypto.lm2#L10083)

  Translate the high-level part of an Mbed TLS error code into a string representation.

  **Результат:** The string representation of the error code, or `NULL` if the error
  code is unknown.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_high_level_strerr(error_code := input_error_code)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [error.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/error.h#L167) · [error.h:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/error.h#L180)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_dbe9e1602f60d8f6).

- [`crypto\mbedtls_low_level_strerr`](../../docs/core_catalog/bindings/crypto.lm2#L10090)

  Translate the low-level part of an Mbed TLS error code into a string representation.

  **Результат:** The string representation of the error code, or `NULL` if the error
  code is unknown.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_low_level_strerr(error_code := input_error_code)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [error.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/error.h#L182) · [error.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/error.h#L195)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_55436e5495f22bfd).

- [`crypto\mbedtls_ms_time`](../../docs/core_catalog/bindings/crypto.lm2#L20674)

  Get time in milliseconds.

  **Результат:** Monotonically-increasing current time in milliseconds.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_ms_time()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [platform_time.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/platform_time.h#L38) · [platform_time.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/platform_time.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0e70ef07f124a0ce).

- [`crypto\mbedtls_platform_gmtime_r`](../../docs/core_catalog/bindings/crypto.lm2#L11503)

  Platform-specific implementation of gmtime_r()

  **Результат:** Pointer to an object of type struct tm on success, otherwise
  NULL

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_platform_gmtime_r(tt := input_tt; tm_buf := input_tm_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [platform_util.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/platform_util.h#L213) · [platform_util.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/platform_util.h#L239)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6b2f5763e8b73b7a).

- [`crypto\mbedtls_platform_std_nv_seed_read`](../../docs/core_catalog/bindings/crypto.lm2#L12158)

  Internal standard platform definitions

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_platform_std_nv_seed_read(buf := input_buf; buf_len := input_buf_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [platform.c:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/platform.c#L290) · [platform.h:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/platform.h#L427)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d367c1386a4f995b).

- [`crypto\mbedtls_platform_std_nv_seed_write`](../../docs/core_catalog/bindings/crypto.lm2#L12164)

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_platform_std_nv_seed_write(buf := input_buf; buf_len := input_buf_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [platform.h:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/platform.h#L429)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_4b933ec2da146217).

- [`crypto\mbedtls_platform_teardown`](../../docs/core_catalog/bindings/crypto.lm2#L21551)

  This function performs any platform teardown operations.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_platform_teardown(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [platform.c:393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/platform.c#L393) · [platform.h:496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/platform.h#L496)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_52430c5a0c28e91e).

- [`crypto\mbedtls_platform_win32_snprintf`](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a95517ada293c9ca)

  For Windows (inc. MSYS2), we provide our own fixed implementation

  **Форма вызова:** variadic arguments require a finite typed specialization

  Источник: [platform.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/platform.h#L233) · [platform.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/platform.h#L234)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a95517ada293c9ca).

- [`crypto\mbedtls_platform_win32_vsnprintf`](../../docs/core_catalog/bindings/crypto.lm2#L20494)

  For Older Windows (inc. MSYS2), we provide our own fixed implementation

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_platform_win32_vsnprintf(s := input_s; n := input_n; fmt := input_fmt; arg := input_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [platform.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/platform.h#L270) · [platform.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/platform.h#L271)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_fb241eb1ecd9a86c).

- [`crypto\mbedtls_strerror`](../../docs/core_catalog/bindings/crypto.lm2#L13844)

  Translate an Mbed TLS error code into a string representation. The result is truncated if necessary and always includes a terminating null byte.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_strerror(errnum := input_errnum; buffer := input_buffer; buflen := input_buflen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [error.c:864](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/error.c#L864) · [error.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/error.h#L156)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5d04f376721826ff).

- [`crypto\psa_register_se_driver`](../../docs/core_catalog/bindings/crypto.lm2#L13798)

  Register an external cryptoprocessor (secure element) driver.

  **Результат:** #PSA_SUCCESS
  The driver was successfully registered. Applications can now
  use `location` to access keys through the methods passed to
  this function.
  #PSA_ERROR_BAD_STATE
  This function was called after the initialization of the
  cryptography module, and this implementation does not support
  driver registration at this stage.
  #PSA_ERROR_ALREADY_EXISTS
  There is already a registered driver for this value of `location.`
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_NOT_SUPPORTED
  `methods->hal_version` is not supported by this implementation.
  #PSA_ERROR_INSUFFICIENT_MEMORY
  #PSA_ERROR_NOT_PERMITTED
  #PSA_ERROR_STORAGE_FAILURE
  #PSA_ERROR_DATA_CORRUPT

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_register_se_driver(location := input_location; methods := input_methods)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_se_driver.h:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_se_driver.h#L1321) · [crypto_se_driver.h:1373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_se_driver.h#L1373)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_196ab36abff0c89d).

- [`crypto\misuse`](../../docs/core_catalog/bindings/crypto.lm2#L7853)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\misuse()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [core.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/core.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b6e9e06b2fbae2d6).

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `driver`, `name`, `params`, `result`, `pool` | `driver_name` читает драйвер. `get_driver` выбирает его по `name` и параметрам `params`, записывает адрес в `driver` и сведения об ошибке в `result`; память связана с `pool`. |
| `data`, `val`, `reset` | Состояние таймера: `get_timer` возвращает миллисекунды и при `reset` начинает отсчёт заново; `get_delay` возвращает статус −1/0/1/2, `get_final_delay` — заданную конечную задержку в миллисекундах. |
| `feature`, `string` | `feature` — имя проверяемой возможности. `string` получает версию: нужен буфер не менее 9 байт для краткой формы и 18 для полной. |

Методы `runtime_has_*`, `version_get_number` и `interruptible_get_max_ops` не принимают аргументов и возвращают соответствующее свойство среды.

- [`crypto\crypto_driver_name`](../../docs/core_catalog/bindings/crypto.lm2#L28)

  Return the name of the driver.

  **Результат:** The name of the driver.

  **Форма вызова:**

  ```lm2
  crypto\apr_util\crypto_driver_name(driver := input_driver)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_crypto.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L234) · [apr_crypto.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L240)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_a58740df68124be2).

- [`crypto\crypto_get_driver`](../../docs/core_catalog/bindings/crypto.lm2#L49)

  Get the driver struct for a name

  **Результат:** APR_SUCCESS for success
  APR_ENOTIMPL for no driver (when DSO not enabled)
  APR_EDSOOPEN if DSO driver file can't be opened
  APR_ESYMNOTFOUND if the driver file doesn't contain a driver

  **Форма вызова:**

  ```lm2
  crypto\apr_util\crypto_get_driver(driver := input_driver; name := input_name; params := input_params; result := input_result; pool := input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_crypto.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L211) · [apr_crypto.h:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L229)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_4f6df5af38a9d3e8).

- [`crypto\mbedtls_timing_get_delay`](../../docs/core_catalog/bindings/crypto.lm2#L20856)

  Get the status of delays (Memory helper: number of delays passed.)

  **Результат:** -1 if cancelled (fin_ms = 0),
  0 if none of the delays are passed,
  1 if only the intermediate delay is passed,
  2 if the final delay is passed.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_timing_get_delay(data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [timing.c:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/timing.c#L118) · [timing.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/timing.h#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_924d8cd39fcbc1f8).

- [`crypto\mbedtls_timing_get_final_delay`](../../docs/core_catalog/bindings/crypto.lm2#L9604)

  Get the final timing delay

  **Результат:** Final timing delay in milliseconds.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_timing_get_final_delay(data := input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [timing.c:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/timing.c#L143) · [timing.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/timing.h#L79)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ad1a3cd7971e56f9).

- [`crypto\mbedtls_timing_get_timer`](../../docs/core_catalog/bindings/crypto.lm2#L12133)

  Internal use

  **Результат:** Elapsed time since the previous reset in ms. When
  restarting, this is always 0.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_timing_get_timer(val := input_val; reset := input_reset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [timing.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/timing.c#L43) · [timing.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/timing.h#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6e12ae3b14864aeb).

- [`crypto\mbedtls_version_check_feature`](../../docs/core_catalog/bindings/crypto.lm2#L9096)

  Check if support for a feature was compiled into this Mbed TLS binary. This allows you to see at runtime if the library was for instance compiled with or without Multi-threading support.

  **Результат:** 0 if the feature is present,
  -1 if the feature is not present and
  -2 if support for feature checking as a whole was not
  compiled in.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_version_check_feature(feature := input_feature)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [version.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/version.h#L53) · [version.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/version.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_13985606d745bab4).

- [`crypto\mbedtls_version_get_number`](../../docs/core_catalog/bindings/crypto.lm2#L20809)

  Get the version number.

  **Результат:** The constructed version number in the format
  MMNNPP00 (Major, Minor, Patch).

  **Пример LMX:**

  ```lm2
  crypto\mbedtls\mbedtls_version_get_number()
  ```

  Source-grounded example from the component help. Expected result: 50726656. Execution: NOT_RUN.

  Источник: [version.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/version.h#L26) · [version.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/version.h#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b30b8cb798a1ae9c).

- [`crypto\mbedtls_version_get_string`](../../docs/core_catalog/bindings/crypto.lm2#L21885)

  Get the version string ("x.y.z").

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_version_get_string(string := input_string)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [version.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/version.h#L34) · [version.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/version.h#L40)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ad1d7639d668cf5d).

- [`crypto\mbedtls_version_get_string_full`](../../docs/core_catalog/bindings/crypto.lm2#L21892)

  Get the full version string ("Mbed TLS x.y.z").

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_version_get_string_full(string := input_string)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [version.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/version.h#L42) · [version.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/version.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e39261eb26b6e862).

- [`crypto\psa_interruptible_get_max_ops`](../../docs/core_catalog/bindings/crypto.lm2#L20781)

  Get the maximum number of ops allowed to be executed by an interruptible function in a single call. This will return the last value set by psa_interruptible_set_max_ops() or #PSA_INTERRUPTIBLE_MAX_OPS_UNLIMITED if that function has never been called.

  **Результат:** Maximum number of ops allowed to be
  executed by an interruptible function in a
  single call.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_interruptible_get_max_ops()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto.h:4509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4509) · [crypto.h:4526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4526)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2806cd90cb49d90f).

- [`crypto\runtime_has_armcrypto`](../../docs/core_catalog/bindings/crypto.lm2#L6002)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\runtime_has_armcrypto()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [runtime.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/runtime.h#L15)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b86173be463e3863).

- [`crypto\runtime_has_avx`](../../docs/core_catalog/bindings/crypto.lm2#L6007)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\runtime_has_avx()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [runtime.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/runtime.h#L30)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_0acb62567b9b5e24).

- [`crypto\runtime_has_avx2`](../../docs/core_catalog/bindings/crypto.lm2#L6012)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\runtime_has_avx2()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [runtime.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/runtime.h#L33)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_3319ddff1a1b6cd7).

- [`crypto\runtime_has_avx512f`](../../docs/core_catalog/bindings/crypto.lm2#L6017)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\runtime_has_avx512f()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [runtime.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/runtime.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_23f4c5c1d34583dc).

- [`crypto\runtime_has_neon`](../../docs/core_catalog/bindings/crypto.lm2#L6022)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\runtime_has_neon()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [runtime.h:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/runtime.h#L12)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_2d11267ce918bf82).

- [`crypto\runtime_has_pclmul`](../../docs/core_catalog/bindings/crypto.lm2#L6027)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\runtime_has_pclmul()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [runtime.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/runtime.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_4270b6461070611c).

- [`crypto\runtime_has_rdrand`](../../docs/core_catalog/bindings/crypto.lm2#L6032)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\runtime_has_rdrand()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [runtime.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/runtime.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_2df2816a3a1b38a0).

- [`crypto\runtime_has_sse2`](../../docs/core_catalog/bindings/crypto.lm2#L6037)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\runtime_has_sse2()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [runtime.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/runtime.h#L18)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_8a1c33c4928cdcb4).

- [`crypto\runtime_has_sse3`](../../docs/core_catalog/bindings/crypto.lm2#L6042)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\runtime_has_sse3()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [runtime.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/runtime.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ad4b527602306498).

- [`crypto\runtime_has_sse41`](../../docs/core_catalog/bindings/crypto.lm2#L6047)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\runtime_has_sse41()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [runtime.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/runtime.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_4dbae95d4824451f).

- [`crypto\runtime_has_ssse3`](../../docs/core_catalog/bindings/crypto.lm2#L6052)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\runtime_has_ssse3()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [runtime.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/runtime.h#L24)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_cf18d33646c49e2c).

<a id="example-capi_b30b8cb798a1ae9c"></a>
#### Пример: `crypto\mbedtls_version_get_number`

Чтение номера версии Mbed TLS в числовом формате.

```lm2
Examples:
    usage:
        return: unsigned
        run:
            return: crypto\mbedtls_version_get_number()
```

С этими начальными значениями вызов в CODE:

```lm2
C99Help_base_mbedtls\Examples\usage\run()
```

Проверка ожидает нативный результат: `50726656`.

[Пример LMX](../../docs/core_catalog/bindings/base_mbedtls.help.lm2#L44) · [Проверка LMX](../../docs/core_catalog/bindings/base_mbedtls.help.lm2#L56)

Статус исполнения проверок: `NOT_RUN`.

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

`pool` владеет состоянием APR crypto init. `psa_crypto_init` и `sodium_init` вызываются без аргументов.

- [`crypto\crypto_init`](../../docs/core_catalog/bindings/crypto.lm2#L362)

  Perform once-only initialisation. Call once only.

  **Результат:** APR_NOTIMPL in case of no crypto support.

  **Форма вызова:**

  ```lm2
  crypto\apr_util\crypto_init(pool := input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_crypto.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L172) · [apr_crypto.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L178)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_9fc638f157ca79a3).

- [`crypto\psa_crypto_init`](../../docs/core_catalog/bindings/crypto.lm2#L20760)

  Library initialization.

  **Результат:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_INSUFFICIENT_STORAGE \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_INSUFFICIENT_ENTROPY \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_DATA_INVALID \emptydescription
  #PSA_ERROR_DATA_CORRUPT \emptydescription

  **Фрагмент исходного примера:**

  ```c
  int main(void)
  {
      psa_status_t status = PSA_SUCCESS;

      /* Initialize the PSA crypto library. */
      PSA_CHECK(psa_crypto_init());

      /* Run the demo */
      PSA_CHECK(hmac_demo());

      /* Deinitialize the PSA crypto library. */
      mbedtls_psa_crypto_free();

  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  Источник: [crypto.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L78) · [crypto.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L106)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7fe679f8d7ddb9d9).

- [`crypto\init`](../../docs/core_catalog/bindings/crypto.lm2#L6226)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\init()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [core.h:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/core.h#L12)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_868b576cb986a044).

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `exit_func`, `fprintf_func`, `printf_func`, `setbuf_func`, `snprintf_func`, `vsnprintf_func`, `time_func` | Функции завершения, форматированного вывода, настройки буферизации и получения времени, используемые Mbed TLS. |
| `nv_seed_read_func`, `nv_seed_write_func` | Функции чтения и записи seed в постоянное хранилище. |
| `mutex_init`, `mutex_free`, `mutex_lock`, `mutex_unlock` | Согласованный набор функций создания, освобождения, блокировки и разблокировки mutex. |
| `data`, `int_ms`, `fin_ms` | Состояние таймера и промежуточная/конечная задержки в миллисекундах. `fin_ms = 0` отменяет таймер. |
| `threshold`, `max_ops` | Порог диагностических сообщений; `max_ops` ограничивает объём работы между возобновлениями прерываемой операции PSA. |
| `ctx`, `handler` | Платформенное состояние для инициализации и callback sodium для критической ошибки использования API. |

- [`crypto\mbedtls_debug_set_threshold`](../../docs/core_catalog/bindings/crypto.lm2#L10101)

  Set the threshold error level to handle globally all debug output. Debug messages that have a level over the threshold value are discarded. (Default value: 0 = No debug )

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_debug_set_threshold(threshold := input_threshold)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [debug.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/debug.h#L135) · [debug.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/debug.h#L150)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3fde5b7a89e82022).

- [`crypto\mbedtls_platform_set_exit`](../../docs/core_catalog/bindings/crypto.lm2#L9840)

  This function dynamically configures the exit function that is called when the mbedtls_exit() function is invoked by the library.

  **Результат:** `0` on success.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_platform_set_exit(exit_func := input_exit_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [platform.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/platform.h#L355) · [platform.h:364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/platform.h#L364)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0e5afdb261fc146b).

- [`crypto\mbedtls_platform_set_fprintf`](../../docs/core_catalog/bindings/crypto.lm2#L9003)

  This function dynamically configures the fprintf function that is called when the mbedtls_fprintf() function is invoked by the library.

  **Результат:** `0.`

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_platform_set_fprintf(fprintf_func := input_fprintf_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [platform.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/platform.h#L178) · [platform.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/platform.h#L187)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5e4a53a88ba89427).

- [`crypto\mbedtls_platform_set_nv_seed`](../../docs/core_catalog/bindings/crypto.lm2#L9058)

  This function allows configuring custom seed file writing and reading functions.

  **Результат:** `0` on success.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_platform_set_nv_seed(nv_seed_read_func := input_nv_seed_read_func; nv_seed_write_func := input_nv_seed_write_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [platform.h:436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/platform.h#L436) · [platform.h:445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/platform.h#L445)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_859d35ed1eed726b).

- [`crypto\mbedtls_platform_set_printf`](../../docs/core_catalog/bindings/crypto.lm2#L9042)

  This function dynamically configures the snprintf function that is called when the mbedtls_snprintf() function is invoked by the library.

  **Результат:** `0` on success.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_platform_set_printf(printf_func := input_printf_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [platform.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/platform.h#L204) · [platform.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/platform.h#L213)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_75eb93e0d3ae6e79).

- [`crypto\mbedtls_platform_set_setbuf`](../../docs/core_catalog/bindings/crypto.lm2#L9827)

  Dynamically configure the function that is called when the mbedtls_setbuf() function is called by the library.

  **Результат:** `0`

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_platform_set_setbuf(setbuf_func := input_setbuf_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [platform.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/platform.h#L319) · [platform.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/platform.h#L328)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2c925460bbab5ae3).

- [`crypto\mbedtls_platform_set_snprintf`](../../docs/core_catalog/bindings/crypto.lm2#L9016)

  This function allows configuring a custom snprintf function pointer.

  **Результат:** `0` on success.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_platform_set_snprintf(snprintf_func := input_snprintf_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [platform.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/platform.h#L240) · [platform.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/platform.h#L248)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_4699a9ae92cc9962).

- [`crypto\mbedtls_platform_set_time`](../../docs/core_catalog/bindings/crypto.lm2#L9070)

  Set your own time function pointer

  **Результат:** 0

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_platform_set_time(time_func := input_time_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [platform_time.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/platform_time.h#L59) · [platform_time.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/platform_time.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2cb42b4617126a04).

- [`crypto\mbedtls_platform_set_vsnprintf`](../../docs/core_catalog/bindings/crypto.lm2#L9029)

  Set your own snprintf function pointer

  **Результат:** `0`

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_platform_set_vsnprintf(vsnprintf_func := input_vsnprintf_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [platform.h:278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/platform.h#L278) · [platform.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/platform.h#L285)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_1dc5969637af2b5b).

- [`crypto\mbedtls_platform_setup`](../../docs/core_catalog/bindings/crypto.lm2#L21542)

  This function performs any platform-specific initialization operations.

  **Результат:** `0` on success.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_platform_setup(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [platform.c:383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/platform.c#L383) · [platform.h:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/platform.h#L480)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8271615f3b979f53).

- [`crypto\mbedtls_threading_set_alt`](../../docs/core_catalog/bindings/crypto.lm2#L12822)

  Set your alternate threading implementation function pointers and initialize global mutexes. If used, this function must be called once in the main thread before any other Mbed TLS function is called, and mbedtls_threading_free_alt() must be called once in the main thread after all other Mbed TLS functions.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_threading_set_alt(mutex_init := input_mutex_init; mutex_free := input_mutex_free; mutex_lock := input_mutex_lock; mutex_unlock := input_mutex_unlock)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [threading.c:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/threading.c#L130) · [threading.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/threading.h#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9f91e297c0d45dc6).

- [`crypto\mbedtls_timing_set_delay`](../../docs/core_catalog/bindings/crypto.lm2#L13963)

  Set a pair of delays to watch (See `mbedtls_timing_get_delay`().)

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_timing_set_delay(data := input_data; int_ms := input_int_ms; fin_ms := input_fin_ms)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [timing.c:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/timing.c#L103) · [timing.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/timing.h#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3ea520e1c65e48fa).

- [`crypto\psa_interruptible_set_max_ops`](../../docs/core_catalog/bindings/crypto.lm2#L10071)

  Set the maximum number of ops allowed to be executed by an interruptible function in a single call.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_interruptible_set_max_ops(max_ops := input_max_ops)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto.h:4435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4435) · [crypto.h:4507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4507)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_923d8f7dba1abf88).

- [`crypto\set_misuse_handler`](../../docs/core_catalog/bindings/crypto.lm2#L2183)

  LCOV_EXCL_STOP

  **Форма вызова:**

  ```lm2
  crypto\libsodium\set_misuse_handler(handler := input_handler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [core.c:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/sodium/core.c#L206) · [core.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/core.h#L18)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_39977212e73887f4).

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
