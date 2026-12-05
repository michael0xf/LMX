# Настройка и диагностика

Настройка и диагностика — библиотеки Apache APR-util, libsodium и Mbed TLS.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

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

`f` — APR crypto context для cleanup; `driver` — crypto `driver` для shutdown.

- [`crypto\apr_crypto_cleanup`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3854) — Очистить контекст шифрования и расшифрования.
- [`crypto\apr_crypto_shutdown`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L4039) — Завершить работу криптографической библиотеки.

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

- [`crypto\apr_crypto_clear`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3866) — Обнулить заданный буфер при очистке пула.
- [`crypto\apr_crypto_error`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3906) — Получить результат последней операции с контекстом.
- [`crypto\apr_crypto_make`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3988) — Создать контекст шифрования.
- [`crypto\mbedtls_error_add`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13586) — Объединить высокоуровневый и низкоуровневый коды ошибки.
- [`crypto\mbedtls_high_level_strerr`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13758) — Получить строковое описание высокоуровневой части кода ошибки Mbed TLS.
- [`crypto\mbedtls_low_level_strerr`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14253) — Получить строковое описание низкоуровневой части кода ошибки Mbed TLS.
- [`crypto\mbedtls_ms_time`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15365) — Получить время в миллисекундах.
- [`crypto\mbedtls_platform_gmtime_r`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16773) — Выполнить `gmtime_r()` средствами платформы.
- [`crypto\mbedtls_platform_std_nv_seed_read`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16908)
- [`crypto\mbedtls_platform_std_nv_seed_write`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16921)
- [`crypto\mbedtls_platform_teardown`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16934) — Выполнить завершающие действия платформы.
- [`crypto\mbedtls_platform_win32_snprintf`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16946)
- [`crypto\mbedtls_platform_win32_vsnprintf`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16961)
- [`crypto\mbedtls_strerror`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20269) — Получить строковое описание кода ошибки Mbed TLS.
- [`crypto\psa_register_se_driver`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L23146) — Зарегистрировать драйвер внешнего криптопроцессора — защищённого элемента.
- [`crypto\sodium_misuse`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5710)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `driver`, `name`, `params`, `result`, `pool` | `driver_name` читает драйвер. `get_driver` выбирает его по `name` и параметрам `params`, записывает адрес в `driver` и сведения об ошибке в `result`; память связана с `pool`. |
| `data`, `val`, `reset` | Состояние таймера: `get_timer` возвращает миллисекунды и при `reset` начинает отсчёт заново; `get_delay` возвращает статус −1/0/1/2, `get_final_delay` — заданную конечную задержку в миллисекундах. |
| `feature`, `string` | `feature` — имя проверяемой возможности. `string` получает версию: нужен буфер не менее 9 байт для краткой формы и 18 для полной. |

Методы `runtime_has_*`, `version_get_number` и `interruptible_get_max_ops` не принимают аргументов и возвращают соответствующее свойство среды.

- [`crypto\apr_crypto_driver_name`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3880) — Получить имя драйвера.
- [`crypto\apr_crypto_get_driver`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3945) — Получить структуру драйвера по имени.
- [`crypto\mbedtls_timing_get_delay`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20336) — Получить состояние таймера — число истёкших задержек.
- [`crypto\mbedtls_timing_get_final_delay`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20348) — Получить конечную задержку таймера.
- [`crypto\mbedtls_timing_get_timer`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20360)
- [`crypto\mbedtls_version_check_feature`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20387) — Проверить наличие поддержки функции в сборке Mbed TLS.
- [`crypto\mbedtls_version_get_number`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9428) — Получить номер версии.
- [`crypto\mbedtls_version_get_string`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20399) — Получить строку версии вида `x.y.z`.
- [`crypto\mbedtls_version_get_string_full`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20411) — Получить полную строку версии вида `Mbed TLS x.y.z`.
- [`crypto\psa_interruptible_get_max_ops`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22416) — Получить предел числа операций прерываемой функции за один вызов.
- [`crypto\sodium_runtime_has_armcrypto`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5721)
- [`crypto\sodium_runtime_has_avx`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5727)
- [`crypto\sodium_runtime_has_avx2`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5733)
- [`crypto\sodium_runtime_has_avx512f`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5739)
- [`crypto\sodium_runtime_has_neon`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5745)
- [`crypto\sodium_runtime_has_pclmul`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5751)
- [`crypto\sodium_runtime_has_rdrand`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5757)
- [`crypto\sodium_runtime_has_sse2`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5763)
- [`crypto\sodium_runtime_has_sse3`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5769)
- [`crypto\sodium_runtime_has_sse41`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5775)
- [`crypto\sodium_runtime_has_ssse3`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5781)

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

`pool` владеет состоянием APR crypto init. `psa_crypto_init` и `sodium_init` вызываются без аргументов.

- [`crypto\apr_crypto_init`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3961)
- [`crypto\psa_crypto_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22029)
- [`crypto\sodium_init`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5704)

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

- [`crypto\mbedtls_debug_set_threshold`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9202) — Задать общий порог уровня сообщений для отладочного вывода.
- [`crypto\mbedtls_platform_set_exit`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16799)
- [`crypto\mbedtls_platform_set_fprintf`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16811)
- [`crypto\mbedtls_platform_set_nv_seed`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16823) — Задать пользовательские функции чтения и записи файла начального значения генератора.
- [`crypto\mbedtls_platform_set_printf`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16836)
- [`crypto\mbedtls_platform_set_setbuf`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16848)
- [`crypto\mbedtls_platform_set_snprintf`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16860)
- [`crypto\mbedtls_platform_set_time`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16872)
- [`crypto\mbedtls_platform_set_vsnprintf`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16884)
- [`crypto\mbedtls_platform_setup`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L16896) — Выполнить начальную настройку платформы.
- [`crypto\mbedtls_threading_set_alt`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20321)
- [`crypto\mbedtls_timing_set_delay`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20373) — Задать пару отслеживаемых задержек для `mbedtls_timing_get_delay()`.
- [`crypto\psa_interruptible_set_max_ops`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L22427) — Задать максимальное число операций за один вызов прерываемой функции.
- [`crypto\sodium_set_misuse_handler`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11605)

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
