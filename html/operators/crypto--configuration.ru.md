# Настройка и диагностика

Настройка и диагностика — библиотеки Apache APR-util, libsodium и Mbed TLS.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Группа: `crypto`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_libsodium.lm3) | [Каталог](../../docs/core_catalog/catalog/base_libsodium.lmx) |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_mbedtls.lm3) | [Каталог](../../docs/core_catalog/catalog/base_mbedtls.lmx) |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | [Каталог](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx) |

<a id="purpose-configuration"></a>
## Настройка и диагностика

- [`crypto\apr_crypto_cleanup`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L225) — Очистить контекст шифрования и расшифрования.
- [`crypto\apr_crypto_clear`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L226) — Обнулить заданный буфер при очистке пула.
- [`crypto\apr_crypto_driver_name`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L227) — Получить имя драйвера.
- [`crypto\apr_crypto_error`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L229) — Получить результат последней операции с контекстом.
- [`crypto\apr_crypto_get_driver`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L232) — Получить структуру драйвера по имени.
- [`crypto\apr_crypto_init`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L233)
- [`crypto\apr_crypto_make`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L235) — Создать контекст шифрования.
- [`crypto\apr_crypto_shutdown`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L238) — Завершить работу криптографической библиотеки.
- [`crypto\mbedtls_debug_set_threshold`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L532) — Задать общий порог уровня сообщений для отладочного вывода.
- [`crypto\mbedtls_error_add`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L677) — Объединить высокоуровневый и низкоуровневый коды ошибки.
- [`crypto\mbedtls_high_level_strerr`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L692) — Получить строковое описание высокоуровневой части кода ошибки Mbed TLS.
- [`crypto\mbedtls_low_level_strerr`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L729) — Получить строковое описание низкоуровневой части кода ошибки Mbed TLS.
- [`crypto\mbedtls_ms_time`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L824) — Получить время в миллисекундах.
- [`crypto\mbedtls_platform_gmtime_r`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L934) — Выполнить `gmtime_r()` средствами платформы.
- [`crypto\mbedtls_platform_set_exit`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L936)
- [`crypto\mbedtls_platform_set_fprintf`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L937)
- [`crypto\mbedtls_platform_set_nv_seed`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L938) — Задать пользовательские функции чтения и записи файла начального значения генератора.
- [`crypto\mbedtls_platform_set_printf`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L939)
- [`crypto\mbedtls_platform_set_setbuf`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L940)
- [`crypto\mbedtls_platform_set_snprintf`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L941)
- [`crypto\mbedtls_platform_set_time`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L942)
- [`crypto\mbedtls_platform_set_vsnprintf`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L943)
- [`crypto\mbedtls_platform_setup`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L944) — Выполнить начальную настройку платформы.
- [`crypto\mbedtls_platform_std_nv_seed_read`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L945)
- [`crypto\mbedtls_platform_std_nv_seed_write`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L946)
- [`crypto\mbedtls_platform_teardown`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L947) — Выполнить завершающие действия платформы.
- [`crypto\mbedtls_platform_win32_snprintf`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L948)
- [`crypto\mbedtls_platform_win32_vsnprintf`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L949)
- [`crypto\mbedtls_strerror`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1239) — Получить строковое описание кода ошибки Mbed TLS.
- [`crypto\mbedtls_threading_set_alt`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1245)
- [`crypto\mbedtls_timing_get_delay`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1247) — Получить состояние таймера — число истёкших задержек.
- [`crypto\mbedtls_timing_get_final_delay`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1248) — Получить конечную задержку таймера.
- [`crypto\mbedtls_timing_get_timer`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1249)
- [`crypto\mbedtls_timing_set_delay`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1250) — Задать пару отслеживаемых задержек для `mbedtls_timing_get_delay()`.
- [`crypto\mbedtls_version_check_feature`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1251) — Проверить наличие поддержки функции в сборке Mbed TLS.
- [`crypto\mbedtls_version_get_number`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1252) — Получить номер версии.
- [`crypto\mbedtls_version_get_string`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1253) — Получить строку версии вида `x.y.z`.
- [`crypto\mbedtls_version_get_string_full`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1254) — Получить полную строку версии вида `Mbed TLS x.y.z`.
- [`crypto\psa_crypto_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1373)
- [`crypto\psa_interruptible_get_max_ops`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1432) — Получить предел числа операций прерываемой функции за один вызов.
- [`crypto\psa_interruptible_set_max_ops`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1433) — Задать максимальное число операций за один вызов прерываемой функции.
- [`crypto\psa_register_se_driver`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1487) — Зарегистрировать драйвер внешнего криптопроцессора — защищённого элемента.
- [`crypto\sodium_init`](../../docs/core_catalog/catalog/base_libsodium.lmx#L827)
- [`crypto\sodium_misuse`](../../docs/core_catalog/catalog/base_libsodium.lmx#L833)
- [`crypto\sodium_runtime_has_armcrypto`](../../docs/core_catalog/catalog/base_libsodium.lmx#L841)
- [`crypto\sodium_runtime_has_avx`](../../docs/core_catalog/catalog/base_libsodium.lmx#L842)
- [`crypto\sodium_runtime_has_avx2`](../../docs/core_catalog/catalog/base_libsodium.lmx#L843)
- [`crypto\sodium_runtime_has_avx512f`](../../docs/core_catalog/catalog/base_libsodium.lmx#L844)
- [`crypto\sodium_runtime_has_neon`](../../docs/core_catalog/catalog/base_libsodium.lmx#L845)
- [`crypto\sodium_runtime_has_pclmul`](../../docs/core_catalog/catalog/base_libsodium.lmx#L846)
- [`crypto\sodium_runtime_has_rdrand`](../../docs/core_catalog/catalog/base_libsodium.lmx#L847)
- [`crypto\sodium_runtime_has_sse2`](../../docs/core_catalog/catalog/base_libsodium.lmx#L848)
- [`crypto\sodium_runtime_has_sse3`](../../docs/core_catalog/catalog/base_libsodium.lmx#L849)
- [`crypto\sodium_runtime_has_sse41`](../../docs/core_catalog/catalog/base_libsodium.lmx#L850)
- [`crypto\sodium_runtime_has_ssse3`](../../docs/core_catalog/catalog/base_libsodium.lmx#L851)
- [`crypto\sodium_set_misuse_handler`](../../docs/core_catalog/catalog/base_libsodium.lmx#L852)

<a id="example-capi_b30b8cb798a1ae9c"></a>
### Пример: `crypto\mbedtls_version_get_number`

Чтение номера версии Mbed TLS в числовом формате.

```lmx
Examples:
    usage:
        return: unsigned
        run:
            return: C99Direct_capi_b30b8cb798a1ae9c\invoke()
```

В проверке примера ожидается: `50726656`.

[Пример и проверка результата](../../docs/core_catalog/bindings/base_mbedtls.help.lmx)

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
