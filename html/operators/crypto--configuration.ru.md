# Настройка и диагностика

Настройка и диагностика — библиотеки Apache APR-util, libsodium и Mbed TLS.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Группа: `crypto`.

Подготовьте криптографическую библиотеку и её источники случайности, затем запрашивайте версию, возможности и сообщения об ошибках. Проверки возможностей помогают выбрать доступный вариант алгоритма.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_libsodium.lm3) | Аутентифицированное шифрование, хеширование и защищённая память. |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_mbedtls.lm3) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |

<a id="purpose-configuration"></a>
## Настройка и диагностика

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

- `crypto\apr_crypto_cleanup` — Очистить контекст шифрования и расшифрования.
- `crypto\apr_crypto_shutdown` — Завершить работу криптографической библиотеки.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

- `crypto\apr_crypto_clear` — Обнулить заданный буфер при очистке пула.
- `crypto\apr_crypto_error` — Получить результат последней операции с контекстом.
- `crypto\apr_crypto_make` — Создать контекст шифрования.
- `crypto\mbedtls_error_add` — Объединить высокоуровневый и низкоуровневый коды ошибки.
- `crypto\mbedtls_high_level_strerr` — Получить строковое описание высокоуровневой части кода ошибки Mbed TLS.
- `crypto\mbedtls_low_level_strerr` — Получить строковое описание низкоуровневой части кода ошибки Mbed TLS.
- `crypto\mbedtls_ms_time` — Получить время в миллисекундах.
- `crypto\mbedtls_platform_gmtime_r` — Выполнить `gmtime_r()` средствами платформы.
- `crypto\mbedtls_platform_std_nv_seed_read`
- `crypto\mbedtls_platform_std_nv_seed_write`
- `crypto\mbedtls_platform_teardown` — Выполнить завершающие действия платформы.
- `crypto\mbedtls_platform_win32_snprintf`
- `crypto\mbedtls_platform_win32_vsnprintf`
- `crypto\mbedtls_strerror` — Получить строковое описание кода ошибки Mbed TLS.
- `crypto\psa_register_se_driver` — Зарегистрировать драйвер внешнего криптопроцессора — защищённого элемента.
- `crypto\sodium_misuse`

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

- `crypto\apr_crypto_driver_name` — Получить имя драйвера.
- `crypto\apr_crypto_get_driver` — Получить структуру драйвера по имени.
- `crypto\mbedtls_timing_get_delay` — Получить состояние таймера — число истёкших задержек.
- `crypto\mbedtls_timing_get_final_delay` — Получить конечную задержку таймера.
- `crypto\mbedtls_timing_get_timer`
- `crypto\mbedtls_version_check_feature` — Проверить наличие поддержки функции в сборке Mbed TLS.
- `crypto\mbedtls_version_get_number` — Получить номер версии.
- `crypto\mbedtls_version_get_string` — Получить строку версии вида `x.y.z`.
- `crypto\mbedtls_version_get_string_full` — Получить полную строку версии вида `Mbed TLS x.y.z`.
- `crypto\psa_interruptible_get_max_ops` — Получить предел числа операций прерываемой функции за один вызов.
- `crypto\sodium_runtime_has_armcrypto`
- `crypto\sodium_runtime_has_avx`
- `crypto\sodium_runtime_has_avx2`
- `crypto\sodium_runtime_has_avx512f`
- `crypto\sodium_runtime_has_neon`
- `crypto\sodium_runtime_has_pclmul`
- `crypto\sodium_runtime_has_rdrand`
- `crypto\sodium_runtime_has_sse2`
- `crypto\sodium_runtime_has_sse3`
- `crypto\sodium_runtime_has_sse41`
- `crypto\sodium_runtime_has_ssse3`

<a id="example-capi_b30b8cb798a1ae9c"></a>
#### Пример: `crypto\mbedtls_version_get_number`

Чтение номера версии Mbed TLS в числовом формате.

**Проверяемые значения**

| Входы | Результат |
| --- | --- |
| Без аргументов | `50726656` |

```lmx
Examples:
    usage:
        return: unsigned
        run:
            return: C99Direct_capi_b30b8cb798a1ae9c\invoke()
```

В проверке примера ожидается: `50726656`.

[Пример на LMX](../../docs/core_catalog/bindings/base_mbedtls.help.lmx#L43) · [Тест на LMX](../../docs/core_catalog/bindings/base_mbedtls.help.lmx#L56)


### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

- `crypto\apr_crypto_init`
- `crypto\psa_crypto_init`
- `crypto\sodium_init`

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

- `crypto\mbedtls_debug_set_threshold` — Задать общий порог уровня сообщений для отладочного вывода.
- `crypto\mbedtls_platform_set_exit`
- `crypto\mbedtls_platform_set_fprintf`
- `crypto\mbedtls_platform_set_nv_seed` — Задать пользовательские функции чтения и записи файла начального значения генератора.
- `crypto\mbedtls_platform_set_printf`
- `crypto\mbedtls_platform_set_setbuf`
- `crypto\mbedtls_platform_set_snprintf`
- `crypto\mbedtls_platform_set_time`
- `crypto\mbedtls_platform_set_vsnprintf`
- `crypto\mbedtls_platform_setup` — Выполнить начальную настройку платформы.
- `crypto\mbedtls_threading_set_alt`
- `crypto\mbedtls_timing_set_delay` — Задать пару отслеживаемых задержек для `mbedtls_timing_get_delay()`.
- `crypto\psa_interruptible_set_max_ops` — Задать максимальное число операций за один вызов прерываемой функции.
- `crypto\sodium_set_misuse_handler`

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
