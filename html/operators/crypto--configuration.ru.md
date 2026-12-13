# Настройка и диагностика

Настройка и диагностика — библиотеки Apache APR-util, libsodium и Mbed TLS.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `crypto`.

Подготовьте криптографическую библиотеку и её источники случайности, затем запрашивайте версию, возможности и сообщения об ошибках. Проверки возможностей помогают выбрать доступный вариант алгоритма.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L2219) | Аутентифицированное шифрование, хеширование и защищённая память. |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L10101) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L7) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |

<a id="purpose-configuration"></a>
## Настройка и диагностика

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

`f` — APR crypto context для cleanup; `driver` — crypto `driver` для shutdown.

- [`crypto\crypto_cleanup`](../../docs/core_catalog/bindings/crypto.lm2#L468)

  Очистите context шифрования/дешифрования.

  **Результат:** Возвращает APR_ENOTIMPL, если не поддерживается.

  **Форма вызова [`apr_crypto_cleanup`](../../docs/core_catalog/bindings/crypto.lm2#L468):**

  ```lm2
  crypto\apr_util\crypto_cleanup(input_f)
  ```

  <a id="worked-capi_d6bb21ee3e862880"></a>
  **Пример на LMX · `apr_crypto_cleanup`**

  Вызовем `crypto_cleanup` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  crypto\apr_util\apr_status_t: observed := crypto\apr_util\crypto_cleanup(f)
  int: matched := observed = expectedStatus
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. После очистки context можно использовать повторно, если это необходимо.

  </details>

  **Реализация C:** [apr_crypto.c:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-646)

  Источник: [apr_crypto.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-483) · [Адаптер LMX: crypto.lm2:461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-461) · [apr_crypto.h:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-489) · [Адаптер LMX: crypto.lm2:461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-461)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_d6bb21ee3e862880).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`crypto\crypto_shutdown`](../../docs/core_catalog/bindings/crypto.lm2#L492)

  Завершите работу криптобиблиотеки.

  **Результат:** Возвращает APR_ENOTIMPL, если не поддерживается.

  **Форма вызова [`apr_crypto_shutdown`](../../docs/core_catalog/bindings/crypto.lm2#L492):**

  ```lm2
  crypto\apr_util\crypto_shutdown(input_driver)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Ожидается, что после завершения работы function инициализации можно будет вызвать снова.

  </details>

  **Реализация C:** [apr_crypto.c:657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-657)

  Источник: [apr_crypto.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-491) · [Адаптер LMX: crypto.lm2:485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-485) · [apr_crypto.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-497) · [Адаптер LMX: crypto.lm2:485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-485)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_c43a0e80529fa71f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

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

- [`crypto\crypto_clear`](../../docs/core_catalog/bindings/crypto.lm2#L193)

  Обнуление buffer, предоставляемого при очистке пула.

  **Форма вызова [`apr_crypto_clear`](../../docs/core_catalog/bindings/crypto.lm2#L193):**

  ```lm2
  crypto\apr_util\crypto_clear(input_pool input_buffer input_size)
  ```

  **Реализация C:** [apr_crypto.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-131)

  Источник: [apr_crypto.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-180) · [Адаптер LMX: crypto.lm2:183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-183) · [apr_crypto.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-187) · [Адаптер LMX: crypto.lm2:183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-183)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_db9a131f5676ec67).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`crypto\crypto_error`](../../docs/core_catalog/bindings/crypto.lm2#L384)

  Получите результат последней операции над context. Если результат NULL, операция прошла успешно.

  **Результат:** APR_SUCCESS для успеха

  **Форма вызова [`apr_crypto_error`](../../docs/core_catalog/bindings/crypto.lm2#L384):**

  ```lm2
  crypto\apr_util\crypto_error(input_result input_f)
  ```

  **Реализация C:** [apr_crypto.c:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-366)

  Источник: [apr_crypto.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-243) · [Адаптер LMX: crypto.lm2:375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-375) · [apr_crypto.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-250) · [Адаптер LMX: crypto.lm2:375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-375)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_bc1bd54834744ca8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`crypto\crypto_make`](../../docs/core_catalog/bindings/crypto.lm2#L321)

  Создайте context для поддержки шифрования. Ключи, сертификаты, алгоритмы и другие parameter будут установлены для каждого context. Одновременно можно создать более одного context. Очистка будет автоматически зарегистрирована в данном пуле, чтобы гарантировать корректное завершение работы. NSS: на данный момент parameter не поддерживаются. OpenSSL: parameter могут иметь ключ "engine", за которым следуют знак равенства и значение.

  **Результат:** APR_EINVAL, если f, driver или pool равен NULL. APR_ENOENGINE, если указанный криптографический механизм не существует. APR_EINITENGINE, если этот механизм невозможно инициализировать.

  **Форма вызова [`apr_crypto_make`](../../docs/core_catalog/bindings/crypto.lm2#L321):**

  ```lm2
  crypto\apr_util\crypto_make(input_f input_driver input_params input_pool)
  ```

  **Реализация C:** [apr_crypto.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-387)

  Источник: [apr_crypto.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-253) · [Адаптер LMX: crypto.lm2:304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-304) · [apr_crypto.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-269) · [Адаптер LMX: crypto.lm2:304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-304)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_b7d698f2f353e928).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`crypto\mbedtls_error_add`](../../docs/core_catalog/bindings/crypto.lm2#L12193)

  Объединяет error code высокого и низкого уровня.

  **Форма вызова [`mbedtls_error_add`](../../docs/core_catalog/bindings/crypto.lm2#L12193):**

  ```lm2
  crypto\mbedtls\mbedtls_error_add(input_high input_low input_file input_line)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эту function можно вызвать напрямую, однако обычно она вызывается через макрос #MBEDTLS_ERROR_ADD.

  Хотя нулевое значение не является отрицательным error code, оно по-прежнему является error code (что означает успех) и может сочетаться как с отрицательным error code, так и с другим нулевым значением.

  Примечание. Если инвазивное тестирование включено с помощью #MBEDTLS_TEST_HOOKS, попробуйте также вызвать \link mbedtls_test_hook_error_add \endlink.

  </details>

  **Реализация в заголовке:** [error.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Ferror.h&lang=ru#line-142) · [Адаптер LMX: crypto.lm2:12182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12182)

  Источник: [error.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Ferror.h&lang=ru#line-124) · [Адаптер LMX: crypto.lm2:12182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12182) · [error.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Ferror.h&lang=ru#line-142) · [Адаптер LMX: crypto.lm2:12182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12182)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6dd8a6254ce9d6bd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_high_level_strerr`](../../docs/core_catalog/bindings/crypto.lm2#L10241)

  Переведите высокоуровневую часть error code Mbed TLS в строковое представление.

  **Результат:** Строковое представление error code или `NULL`, если error code неизвестен.

  **Форма вызова [`mbedtls_high_level_strerr`](../../docs/core_catalog/bindings/crypto.lm2#L10241):**

  ```lm2
  crypto\mbedtls\mbedtls_high_level_strerr(input_error_code)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function возвращает константный pointer на неизменяемую string. Вызывающий не должен пытаться изменить string. Он предназначен для использования в основном для целей ведения журналов.

  </details>

  **Реализация C:** [error.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Ferror.c&lang=ru#line-174)

  Источник: [error.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Ferror.h&lang=ru#line-167) · [Адаптер LMX: crypto.lm2:10234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10234) · [error.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Ferror.h&lang=ru#line-180) · [Адаптер LMX: crypto.lm2:10234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10234)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_dbe9e1602f60d8f6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_low_level_strerr`](../../docs/core_catalog/bindings/crypto.lm2#L10248)

  Переведите низкоуровневую часть error code Mbed TLS в строковое представление.

  **Результат:** Строковое представление error code или `NULL`, если error code неизвестен.

  **Форма вызова [`mbedtls_low_level_strerr`](../../docs/core_catalog/bindings/crypto.lm2#L10248):**

  ```lm2
  crypto\mbedtls\mbedtls_low_level_strerr(input_error_code)
  ```

  <a id="worked-capi_55436e5495f22bfd"></a>
  **Пример на LMX · `mbedtls_low_level_strerr`**

  Сохраним адрес, возвращённый `mbedtls_low_level_strerr`, и проверим его перед обращением к данным.

  ```lm2
  const: @char: address := crypto\mbedtls\mbedtls_low_level_strerr(error_code)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function возвращает константный pointer на неизменяемую string. Вызывающий не должен пытаться изменить string. Он предназначен для использования в основном для целей ведения журналов.

  </details>

  **Реализация C:** [error.c:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Ferror.c&lang=ru#line-537)

  Источник: [error.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Ferror.h&lang=ru#line-182) · [Адаптер LMX: crypto.lm2:10234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10234) · [error.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Ferror.h&lang=ru#line-195) · [Адаптер LMX: crypto.lm2:10234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10234)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_55436e5495f22bfd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ms_time`](../../docs/core_catalog/bindings/crypto.lm2#L22198)

  Получите время в миллисекундах.

  **Результат:** Монотонно-растущее текущее время в миллисекундах.

  **Форма вызова [`mbedtls_ms_time`](../../docs/core_catalog/bindings/crypto.lm2#L22198):**

  ```lm2
  crypto\mbedtls\mbedtls_ms_time()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: Определите MBEDTLS_PLATFORM_MS_TIME_ALT, чтобы иметь возможность предоставить альтернативную реализацию.

  предупреждение: эта function возвращает монотонно возрастающее значение времени от времени запуска, которое будет отличаться от платформы к платформе и, возможно, от запуска к запуску процесса.

  </details>

  **Реализация C — варианты исходников:** [platform_util.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fplatform_util.c&lang=ru#line-223) · [platform_util.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fplatform_util.c&lang=ru#line-245)

  Источник: [platform_time.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform_time.h&lang=ru#line-38) · [Адаптер LMX: crypto.lm2:22191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22191) · [platform_time.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform_time.h&lang=ru#line-51) · [Адаптер LMX: crypto.lm2:22191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22191)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0e70ef07f124a0ce).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_platform_gmtime_r`](../../docs/core_catalog/bindings/crypto.lm2#L14513)

  Реализация gmtime_r() для конкретной платформы.

  **Результат:** pointer на object type struct tm в случае успеха, в противном случае NULL.

  **Форма вызова [`mbedtls_platform_gmtime_r`](../../docs/core_catalog/bindings/crypto.lm2#L14513):**

  ```lm2
  crypto\mbedtls\mbedtls_platform_gmtime_r(input_tt input_tm_buf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function представляет собой thread-safe абстракцию, которая ведет себя аналогично function gmtime_r() из Unix/POSIX.

  Mbed TLS попытается определить базовую платформу и использовать соответствующую базовую реализацию (например,
  gmtime_r() для POSIX и gmtime_s() для Windows). Если это невозможно, будет использоваться gmtime(). В этом случае вызовы библиотеки к gmtime() будут защищены mutex mbedtls_threading_gmtime_mutex, если MBEDTLS_THREADING_C включен. Рекомендуется, чтобы вызовы извне библиотеки также защищались этим mutex.

  Если MBEDTLS_PLATFORM_GMTIME_R_ALT определен, то Mbed TLS безоговорочно будет использовать альтернативную реализацию для mbedtls_platform_gmtime_r(), предоставленную пользователем во время компиляции.

  </details>

  **Реализация C:** [platform_util.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fplatform_util.c&lang=ru#line-173)

  Источник: [platform_util.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform_util.h&lang=ru#line-213) · [Адаптер LMX: crypto.lm2:14504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14504) · [platform_util.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform_util.h&lang=ru#line-239) · [Адаптер LMX: crypto.lm2:14504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14504)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6b2f5763e8b73b7a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_platform_std_nv_seed_read`](../../docs/core_catalog/bindings/crypto.lm2#L21968)

  Определения внутренних стандартов платформы

  **Форма вызова [`mbedtls_platform_std_nv_seed_read`](../../docs/core_catalog/bindings/crypto.lm2#L21968):**

  ```lm2
  crypto\mbedtls\mbedtls_platform_std_nv_seed_read(input_buf input_buf_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Реализации по умолчанию для независимых от платформы начальных function используют стандартные файловые function libc для чтения и записи в заранее определенное имя файла.

  </details>

  **Реализация C:** [platform.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fplatform.c&lang=ru#line-293)

  Источник: [platform.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fplatform.c&lang=ru#line-290) · [platform.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform.h&lang=ru#line-427) · [Адаптер LMX: crypto.lm2:21960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21960)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d367c1386a4f995b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_platform_std_nv_seed_write`](../../docs/core_catalog/bindings/crypto.lm2#L21974)

  **Форма вызова [`mbedtls_platform_std_nv_seed_write`](../../docs/core_catalog/bindings/crypto.lm2#L21974):**

  ```lm2
  crypto\mbedtls\mbedtls_platform_std_nv_seed_write(input_buf input_buf_len)
  ```

  **Реализация C:** [platform.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fplatform.c&lang=ru#line-315)

  Источник: [platform.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform.h&lang=ru#line-429) · [Адаптер LMX: crypto.lm2:21960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21960)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_4b933ec2da146217).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_platform_teardown`](../../docs/core_catalog/bindings/crypto.lm2#L24181)

  Эта function выполняет любые операции по демонтажу платформы.

  **Форма вызова [`mbedtls_platform_teardown`](../../docs/core_catalog/bindings/crypto.lm2#L24181):**

  ```lm2
  crypto\mbedtls\mbedtls_platform_teardown(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Демонтаж платформы-заполнителя, который по умолчанию ничего не делает

  Примечание. Эту function следует вызывать после того, как каждый второй модуль Mbed TLS был правильно освобожден с помощью соответствующей function освобождения.

  Его реализация зависит от платформы, и если не предоставлен код, специфичный для платформы, он ничего не делает.

  Примечание. Использование и необходимость этой function зависят от платформы.

  </details>

  **Реализация C:** [platform.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fplatform.c&lang=ru#line-396)

  Источник: [platform.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fplatform.c&lang=ru#line-393) · [platform.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform.h&lang=ru#line-496) · [Адаптер LMX: crypto.lm2:24176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-24176)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_52430c5a0c28e91e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_platform_win32_snprintf`](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a95517ada293c9ca)

  Для Windows (включая MSYS2) мы предоставляем собственную фиксированную реализацию.

  **Форма вызова `mbedtls_platform_win32_snprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [platform.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fplatform.c&lang=ru#line-70)

  Источник: [platform.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform.h&lang=ru#line-233) · [Описание LMX: base_mbedtls.lmx:948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_mbedtls.lmx&lang=ru#line-948) · [platform.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform.h&lang=ru#line-234) · [Описание LMX: base_mbedtls.lmx:948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_mbedtls.lmx&lang=ru#line-948)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_a95517ada293c9ca).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_platform_win32_vsnprintf`](../../docs/core_catalog/bindings/crypto.lm2#L13390)

  Для старых версий Windows (включая MSYS2) мы предоставляем собственную фиксированную реализацию.

  **Форма вызова [`mbedtls_platform_win32_vsnprintf`](../../docs/core_catalog/bindings/crypto.lm2#L13390):**

  ```lm2
  crypto\mbedtls\mbedtls_platform_win32_vsnprintf(input_s input_n input_fmt input_arg)
  ```

  **Реализация C:** [platform.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fplatform.c&lang=ru#line-115)

  Источник: [platform.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform.h&lang=ru#line-270) · [Адаптер LMX: crypto.lm2:13378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13378) · [platform.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform.h&lang=ru#line-271) · [Адаптер LMX: crypto.lm2:13378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13378)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_fb241eb1ecd9a86c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_strerror`](../../docs/core_catalog/bindings/crypto.lm2#L12208)

  Переведите error code Mbed TLS в строковое представление. Результат при необходимости усекается и всегда включает null terminator.

  **Форма вызова [`mbedtls_strerror`](../../docs/core_catalog/bindings/crypto.lm2#L12208):**

  ```lm2
  crypto\mbedtls\mbedtls_strerror(input_errnum input_buffer input_buflen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Предоставьте фиктивную реализацию, если MBEDTLS_ERROR_C не определен.

  </details>

  **Реализация C — варианты исходников:** [error.c:792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Ferror.c&lang=ru#line-792) · [error.c:867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Ferror.c&lang=ru#line-867)

  Источник: [error.c:864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Ferror.c&lang=ru#line-864) · [error.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Ferror.h&lang=ru#line-156) · [Адаптер LMX: crypto.lm2:12198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12198)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_5d04f376721826ff).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_register_se_driver`](../../docs/core_catalog/bindings/crypto.lm2#L13228)

  Зарегистрируйте драйвер внешнего криптопроцессора (элемента безопасности).

  **Результат:** #PSA_SUCCESS Драйвер успешно зарегистрирован. Приложения теперь могут использовать `location` для доступа к ключам с помощью method, передаваемых этой function.
  #PSA_ERROR_BAD_STATE Эта function была вызвана после инициализации модуля шифрования, и данная реализация не поддерживает регистрацию драйвера на данном этапе.
  #PSA_ERROR_ALREADY_EXISTS Уже существует зарегистрированный драйвер для этого значения `location.`.
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_NOT_SUPPORTED
  `methods->hal_version`  не поддерживается этой реализацией.
  #PSA_ERROR_INSUFFICIENT_MEMORY
  #PSA_ERROR_NOT_PERMITTED
  #PSA_ERROR_STORAGE_FAILURE
  #PSA_ERROR_DATA_CORRUPT

  **Форма вызова [`psa_register_se_driver`](../../docs/core_catalog/bindings/crypto.lm2#L13228):**

  ```lm2
  crypto\mbedtls\psa_register_se_driver(input_location input_methods)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function предназначена для использования только кодом драйвера, а не кодом приложения. В реализациях с разделением модуля шифрования PSA и приложений эта function должна быть доступна только вызывающим программам, которые работают в том же пространстве memory, что и модуль шифрования, и не должна быть доступна приложениям, работающим в другом пространстве memory.

  Эту function можно вызвать перед psa_crypto_init(). Реализация определяет, можно ли вызывать эту function после psa_crypto_init().

  location — зарезервированное значение.

  Примечание. Реализации хранят метаданные о ключах, включая значение срока службы, которое содержит индикатор местоположения драйвера. Таким образом, от одного экземпляра библиотеки криптографии PSA к следующему, если в storage есть ключ с определенным сроком действия, вы всегда должны регистрировать один и тот же драйвер (или обновленную версию, которая взаимодействует с тем же элементом безопасности) с тем же значением местоположения.

  </details>

  **Реализация C:** [psa_crypto_se.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto_se.c&lang=ru#line-291)

  Источник: [crypto_se_driver.h:1321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_se_driver.h&lang=ru#line-1321) · [Адаптер LMX: crypto.lm2:13209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13209) · [crypto_se_driver.h:1373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_se_driver.h&lang=ru#line-1373) · [Адаптер LMX: crypto.lm2:13209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13209)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_196ab36abff0c89d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\misuse`](../../docs/core_catalog/bindings/crypto.lm2#L8456)

  **Форма вызова [`sodium_misuse`](../../docs/core_catalog/bindings/crypto.lm2#L8456):**

  ```lm2
  crypto\libsodium\misuse()
  ```

  **Реализация C:** [core.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fcore.c&lang=ru#line-192)

  Источник: [core.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcore.h&lang=ru#line-21) · [Адаптер LMX: crypto.lm2:8452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8452)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b6e9e06b2fbae2d6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `driver`, `name`, `params`, `result`, `pool` | `driver_name` читает драйвер. `get_driver` выбирает его по `name` и параметрам `params`, записывает адрес в `driver` и сведения об ошибке в `result`; память связана с `pool`. |
| `data`, `val`, `reset` | Состояние таймера: `get_timer` возвращает миллисекунды и при `reset` начинает отсчёт заново; `get_delay` возвращает статус −1/0/1/2, `get_final_delay` — заданную конечную задержку в миллисекундах. |
| `feature`, `string` | `feature` — имя проверяемой возможности. `string` получает версию: нужен буфер не менее 9 байт для краткой формы и 18 для полной. |

Методы `runtime_has_*`, `version_get_number` и `interruptible_get_max_ops` не принимают аргументов и возвращают соответствующее свойство среды.

- [`crypto\crypto_driver_name`](../../docs/core_catalog/bindings/crypto.lm2#L503)

  Вернуть имя водителя.

  **Результат:** Имя водителя.

  **Форма вызова [`apr_crypto_driver_name`](../../docs/core_catalog/bindings/crypto.lm2#L503):**

  ```lm2
  crypto\apr_util\crypto_driver_name(input_driver)
  ```

  **Реализация C:** [apr_crypto.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-353)

  Источник: [apr_crypto.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-234) · [Адаптер LMX: crypto.lm2:496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-496) · [apr_crypto.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-240) · [Адаптер LMX: crypto.lm2:496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-496)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_a58740df68124be2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`crypto\crypto_get_driver`](../../docs/core_catalog/bindings/crypto.lm2#L370)

  Получить структуру драйвера для имени

  **Результат:** APR_SUCCESS для успеха APR_ENOTIMPL для отсутствия драйвера (когда DSO не включен) APR_EDSOOPEN, если файл драйвера DSO не открывается APR_ESYMNOTFOUND, если файл драйвера не содержит драйвера

  **Форма вызова [`apr_crypto_get_driver`](../../docs/core_catalog/bindings/crypto.lm2#L370):**

  ```lm2
  crypto\apr_util\crypto_get_driver(input_driver input_name input_params input_result input_pool)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  NSS: параметры могут иметь ключи "dir", "key3", "cert7"  и "secmod", за каждым из которых следует знак равенства и значение. Такие пары ключ/значение могут быть разделены пробелом или табуляцией. Если значение содержит пробел, заключите всю пару значений ключа в кавычки: "dir=My Directory".
  OpenSSL: в настоящее время параметры не поддерживаются.

  </details>

  **Реализация C:** [apr_crypto.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-241)

  Источник: [apr_crypto.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-211) · [Адаптер LMX: crypto.lm2:355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-355) · [apr_crypto.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-229) · [Адаптер LMX: crypto.lm2:355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-355)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_4f6df5af38a9d3e8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`crypto\mbedtls_timing_get_delay`](../../docs/core_catalog/bindings/crypto.lm2#L22840)

  Получить статус задержек (Помощник по memory: количество прошедших задержек.)

  **Результат:** -1 в случае отмены (fin_ms = 0),
  0 , если не пройдена ни одна из задержек, 1, если пройдена только промежуточная задержка, 2, если пройдена окончательная задержка.

  **Форма вызова [`mbedtls_timing_get_delay`](../../docs/core_catalog/bindings/crypto.lm2#L22840):**

  ```lm2
  crypto\mbedtls\mbedtls_timing_get_delay(input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получить количество истекших задержек

  </details>

  **Реализация C:** [timing.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Ftiming.c&lang=ru#line-121)

  Источник: [timing.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Ftiming.c&lang=ru#line-118) · [timing.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Ftiming.h&lang=ru#line-65) · [Адаптер LMX: crypto.lm2:22832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22832)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_924d8cd39fcbc1f8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_timing_get_final_delay`](../../docs/core_catalog/bindings/crypto.lm2#L23311)

  Получите окончательную задержку времени

  **Результат:** Конечная задержка времени в миллисекундах.

  **Форма вызова [`mbedtls_timing_get_final_delay`](../../docs/core_catalog/bindings/crypto.lm2#L23311):**

  ```lm2
  crypto\mbedtls\mbedtls_timing_get_final_delay(input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получите окончательную задержку.

  </details>

  **Реализация C:** [timing.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Ftiming.c&lang=ru#line-146)

  Источник: [timing.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Ftiming.c&lang=ru#line-143) · [timing.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Ftiming.h&lang=ru#line-79) · [Адаптер LMX: crypto.lm2:23303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23303)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ad1a3cd7971e56f9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_timing_get_timer`](../../docs/core_catalog/bindings/crypto.lm2#L21955)

  Внутреннее использование

  **Результат:** Прошедшее время с момента предыдущего сброса в мс. При перезапуске это всегда 0.

  **Форма вызова [`mbedtls_timing_get_timer`](../../docs/core_catalog/bindings/crypto.lm2#L21955):**

  ```lm2
  crypto\mbedtls\mbedtls_timing_get_timer(input_val input_reset)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает прошедшее время в миллисекундах

  предупреждение: может быть изменено без предварительного уведомления

  Примечание. Чтобы инициализировать таймер, вызовите эту function с помощью сброса = 1.

  Определение прошедшего времени и сброс таймера не являются atomic на всех платформах, поэтому после последовательности `{ get_timer(1); ...; time1 = get_timer(1); ...; time2 = get_timer(0) }` значение time1+time2 представляет собой лишь приблизительную задержку с момента первого сброса.

  </details>

  **Реализация C — варианты исходников:** [timing.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Ftiming.c&lang=ru#line-64) · [timing.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Ftiming.c&lang=ru#line-84)

  Источник: [timing.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Ftiming.c&lang=ru#line-43) · [timing.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Ftiming.h&lang=ru#line-46) · [Адаптер LMX: crypto.lm2:21946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21946)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6e12ae3b14864aeb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_version_check_feature`](../../docs/core_catalog/bindings/crypto.lm2#L10149)

  Проверьте, была ли поддержка функции скомпилирована в этот двоичный файл Mbed TLS. Это позволяет вам видеть во время выполнения, была ли библиотека, например, скомпилирована с поддержкой многопоточности или без нее.

  **Результат:** 0, если функция присутствует, -1, если функция отсутствует, и -2, если поддержка проверки функций в целом не была скомпилирована.

  **Форма вызова [`mbedtls_version_check_feature`](../../docs/core_catalog/bindings/crypto.lm2#L10149):**

  ```lm2
  crypto\mbedtls\mbedtls_version_check_feature(input_feature)
  ```

  <a id="worked-capi_13985606d745bab4"></a>
  **Пример на LMX · `mbedtls_version_check_feature`**

  Узнаем, включена ли в сборку возможность, имя которой передано в `feature`, например `MBEDTLS_AES_C`.

  ```lm2
  int:
      status := crypto\mbedtls\mbedtls_version_check_feature(feature)
      present := status = 0
      checkUnavailable := status = -2
  ```

  Ноль подтверждает наличие возможности. Код −1 означает, что её нет. При −2 сама проверка не входит в сборку.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: проверяется только соответствие определениям в разделах «Поддержка системы ", "Mbed TLS Modules" and "Mbed TLS Feature Support» в mbedtls_config.h

  </details>

  **Реализация C:** [version_features.c:829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fversion_features.c&lang=ru#line-829)

  Источник: [version.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fversion.h&lang=ru#line-53) · [Адаптер LMX: crypto.lm2:10140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10140) · [version.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fversion.h&lang=ru#line-70) · [Адаптер LMX: crypto.lm2:10140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10140)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_13985606d745bab4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_version_get_number`](../../docs/core_catalog/bindings/crypto.lm2#L22348)

  Получите номер версии.

  **Результат:** Созданный номер версии в format MMNNPP00 (Major, Minor, Patch).

  **Пример LMX:**

  ```lm2
  crypto\mbedtls\mbedtls_version_get_number()
  ```

  Ожидаемый результат — `50726656`.

  **Форма вызова [`mbedtls_version_get_number`](../../docs/core_catalog/bindings/crypto.lm2#L22348):**

  ```lm2
  crypto\mbedtls\mbedtls_version_get_number()
  ```

  **Реализация C:** [version.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fversion.c&lang=ru#line-15)

  Источник: [version.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fversion.h&lang=ru#line-26) · [Адаптер LMX: crypto.lm2:22341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22341) · [version.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fversion.h&lang=ru#line-32) · [Адаптер LMX: crypto.lm2:22341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22341)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b30b8cb798a1ae9c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_version_get_string`](../../docs/core_catalog/bindings/crypto.lm2#L22858)

  Получите string версии ("x.y.z").

  **Форма вызова [`mbedtls_version_get_string`](../../docs/core_catalog/bindings/crypto.lm2#L22858):**

  ```lm2
  crypto\mbedtls\mbedtls_version_get_string(input_string)
  ```

  **Реализация C:** [version.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fversion.c&lang=ru#line-20)

  Источник: [version.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fversion.h&lang=ru#line-34) · [Адаптер LMX: crypto.lm2:22853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22853) · [version.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fversion.h&lang=ru#line-40) · [Адаптер LMX: crypto.lm2:22853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22853)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ad1d7639d668cf5d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_version_get_string_full`](../../docs/core_catalog/bindings/crypto.lm2#L22865)

  Получите string полной версии ("Mbed TLS x.y.z").

  **Форма вызова [`mbedtls_version_get_string_full`](../../docs/core_catalog/bindings/crypto.lm2#L22865):**

  ```lm2
  crypto\mbedtls\mbedtls_version_get_string_full(input_string)
  ```

  **Реализация C:** [version.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fversion.c&lang=ru#line-26)

  Источник: [version.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fversion.h&lang=ru#line-42) · [Адаптер LMX: crypto.lm2:22853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22853) · [version.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fversion.h&lang=ru#line-51) · [Адаптер LMX: crypto.lm2:22853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22853)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e39261eb26b6e862).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_interruptible_get_max_ops`](../../docs/core_catalog/bindings/crypto.lm2#L22360)

  Получите максимальное количество операций, которые может выполнить прерываемая function за один вызов. Это вернет последнее значение, установленное psa_interruptible_set_max_ops() или #PSA_INTERRUPTIBLE_MAX_OPS_UNLIMITED, если эта function никогда не вызывалась.

  **Результат:** Максимальное количество операций, которые может выполнить прерываемая function за один вызов.

  **Форма вызова [`psa_interruptible_get_max_ops`](../../docs/core_catalog/bindings/crypto.lm2#L22360):**

  ```lm2
  crypto\mbedtls\psa_interruptible_get_max_ops()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: это бета-версия API, поэтому она может быть изменена в любой момент. Он не связан обычными обещаниями стабильности интерфейса.

  </details>

  **Реализация C:** [psa_crypto.c:3590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-3590)

  Источник: [crypto.h:4509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-4509) · [Адаптер LMX: crypto.lm2:22351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22351) · [crypto.h:4526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-4526) · [Адаптер LMX: crypto.lm2:22351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22351)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_2806cd90cb49d90f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\runtime_has_armcrypto`](../../docs/core_catalog/bindings/crypto.lm2#L6605)

  **Форма вызова [`sodium_runtime_has_armcrypto`](../../docs/core_catalog/bindings/crypto.lm2#L6605):**

  ```lm2
  crypto\libsodium\runtime_has_armcrypto()
  ```

  **Реализация C:** [runtime.c:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fruntime.c&lang=ru#line-337)

  Источник: [runtime.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fruntime.h&lang=ru#line-15) · [Адаптер LMX: crypto.lm2:6595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6595)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b86173be463e3863).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\runtime_has_avx`](../../docs/core_catalog/bindings/crypto.lm2#L6610)

  **Форма вызова [`sodium_runtime_has_avx`](../../docs/core_catalog/bindings/crypto.lm2#L6610):**

  ```lm2
  crypto\libsodium\runtime_has_avx()
  ```

  **Реализация C:** [runtime.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fruntime.c&lang=ru#line-367)

  Источник: [runtime.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fruntime.h&lang=ru#line-30) · [Адаптер LMX: crypto.lm2:6595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6595)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_0acb62567b9b5e24).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\runtime_has_avx2`](../../docs/core_catalog/bindings/crypto.lm2#L6615)

  **Форма вызова [`sodium_runtime_has_avx2`](../../docs/core_catalog/bindings/crypto.lm2#L6615):**

  ```lm2
  crypto\libsodium\runtime_has_avx2()
  ```

  **Реализация C:** [runtime.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fruntime.c&lang=ru#line-373)

  Источник: [runtime.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fruntime.h&lang=ru#line-33) · [Адаптер LMX: crypto.lm2:6595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6595)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_3319ddff1a1b6cd7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\runtime_has_avx512f`](../../docs/core_catalog/bindings/crypto.lm2#L6620)

  **Форма вызова [`sodium_runtime_has_avx512f`](../../docs/core_catalog/bindings/crypto.lm2#L6620):**

  ```lm2
  crypto\libsodium\runtime_has_avx512f()
  ```

  **Реализация C:** [runtime.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fruntime.c&lang=ru#line-379)

  Источник: [runtime.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fruntime.h&lang=ru#line-36) · [Адаптер LMX: crypto.lm2:6595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6595)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_23f4c5c1d34583dc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\runtime_has_neon`](../../docs/core_catalog/bindings/crypto.lm2#L6625)

  **Форма вызова [`sodium_runtime_has_neon`](../../docs/core_catalog/bindings/crypto.lm2#L6625):**

  ```lm2
  crypto\libsodium\runtime_has_neon()
  ```

  **Реализация C:** [runtime.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fruntime.c&lang=ru#line-331)

  Источник: [runtime.h:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fruntime.h&lang=ru#line-12) · [Адаптер LMX: crypto.lm2:6595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6595)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_2d11267ce918bf82).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\runtime_has_pclmul`](../../docs/core_catalog/bindings/crypto.lm2#L6630)

  **Форма вызова [`sodium_runtime_has_pclmul`](../../docs/core_catalog/bindings/crypto.lm2#L6630):**

  ```lm2
  crypto\libsodium\runtime_has_pclmul()
  ```

  **Реализация C:** [runtime.c:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fruntime.c&lang=ru#line-385)

  Источник: [runtime.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fruntime.h&lang=ru#line-39) · [Адаптер LMX: crypto.lm2:6595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6595)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_4270b6461070611c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\runtime_has_rdrand`](../../docs/core_catalog/bindings/crypto.lm2#L6635)

  **Форма вызова [`sodium_runtime_has_rdrand`](../../docs/core_catalog/bindings/crypto.lm2#L6635):**

  ```lm2
  crypto\libsodium\runtime_has_rdrand()
  ```

  **Реализация C:** [runtime.c:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fruntime.c&lang=ru#line-397)

  Источник: [runtime.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fruntime.h&lang=ru#line-45) · [Адаптер LMX: crypto.lm2:6595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6595)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_2df2816a3a1b38a0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\runtime_has_sse2`](../../docs/core_catalog/bindings/crypto.lm2#L6640)

  **Форма вызова [`sodium_runtime_has_sse2`](../../docs/core_catalog/bindings/crypto.lm2#L6640):**

  ```lm2
  crypto\libsodium\runtime_has_sse2()
  ```

  **Реализация C:** [runtime.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fruntime.c&lang=ru#line-343)

  Источник: [runtime.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fruntime.h&lang=ru#line-18) · [Адаптер LMX: crypto.lm2:6595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6595)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_8a1c33c4928cdcb4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\runtime_has_sse3`](../../docs/core_catalog/bindings/crypto.lm2#L6645)

  **Форма вызова [`sodium_runtime_has_sse3`](../../docs/core_catalog/bindings/crypto.lm2#L6645):**

  ```lm2
  crypto\libsodium\runtime_has_sse3()
  ```

  **Реализация C:** [runtime.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fruntime.c&lang=ru#line-349)

  Источник: [runtime.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fruntime.h&lang=ru#line-21) · [Адаптер LMX: crypto.lm2:6595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6595)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ad4b527602306498).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\runtime_has_sse41`](../../docs/core_catalog/bindings/crypto.lm2#L6650)

  **Форма вызова [`sodium_runtime_has_sse41`](../../docs/core_catalog/bindings/crypto.lm2#L6650):**

  ```lm2
  crypto\libsodium\runtime_has_sse41()
  ```

  **Реализация C:** [runtime.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fruntime.c&lang=ru#line-361)

  Источник: [runtime.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fruntime.h&lang=ru#line-27) · [Адаптер LMX: crypto.lm2:6595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6595)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_4dbae95d4824451f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\runtime_has_ssse3`](../../docs/core_catalog/bindings/crypto.lm2#L6655)

  **Форма вызова [`sodium_runtime_has_ssse3`](../../docs/core_catalog/bindings/crypto.lm2#L6655):**

  ```lm2
  crypto\libsodium\runtime_has_ssse3()
  ```

  **Реализация C:** [runtime.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fruntime.c&lang=ru#line-355)

  Источник: [runtime.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fruntime.h&lang=ru#line-24) · [Адаптер LMX: crypto.lm2:6595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6595)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_cf18d33646c49e2c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

<a id="example-capi_b30b8cb798a1ae9c"></a>
#### Пример на LMX · `mbedtls_version_get_number`

Номер версии Mbed TLS занимает четыре байта. Для выпуска 3.6.7 он равен `0x03060700`.

```lm2
MbedMajorVersion:
    return: uint
    run:
        uint: version := crypto\mbedtls\mbedtls_version_get_number()
        return: version >> 24
```

Сдвиг на 24 разряда оставляет число 3. Оно указывает основную версию библиотеки.

[`mbedtls_version_get_number`](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b30b8cb798a1ae9c) · [Исходные данные](../../docs/core_catalog/bindings/base_mbedtls.help.lm2#L49) · [Проверка вызова](../../docs/core_catalog/bindings/base_mbedtls.help.lm2#L62)

**Практические примеры**

- [Передать двоичные байты в тексте Base64](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#scenario-more_systems_mbedtls_base64)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

`pool` владеет состоянием APR crypto init. `psa_crypto_init` и `sodium_init` вызываются без аргументов.

- [`crypto\crypto_init`](../../docs/core_catalog/bindings/crypto.lm2#L480)

  Выполните однократную инициализацию. Звоните только один раз.

  **Результат:** APR_NOTIMPL в случае отсутствия поддержки шифрования.

  **Форма вызова [`apr_crypto_init`](../../docs/core_catalog/bindings/crypto.lm2#L480):**

  ```lm2
  crypto\apr_util\crypto_init(input_pool)
  ```

  <a id="worked-capi_9fc638f157ca79a3"></a>
  **Пример на LMX · `apr_crypto_init`**

  Вызовем `crypto_init` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  crypto\apr_util\apr_status_t: observed := crypto\apr_util\crypto_init(pool)
  int: matched := observed = expectedStatus
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [apr_crypto.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-94)

  Источник: [apr_crypto.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-172) · [Адаптер LMX: crypto.lm2:473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-473) · [apr_crypto.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-178) · [Адаптер LMX: crypto.lm2:473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-473)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_9fc638f157ca79a3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`crypto\psa_crypto_init`](../../docs/core_catalog/bindings/crypto.lm2#L22284)

  Инициализация библиотеки.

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

  Лицензия примера — Apache-2.0.

  **Форма вызова [`psa_crypto_init`](../../docs/core_catalog/bindings/crypto.lm2#L22284):**

  ```lm2
  crypto\mbedtls\psa_crypto_init()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Приложения должны вызывать эту function перед вызовом любой другой function в этом модуле.

  Приложения могут вызывать эту function более одного раза. После успешного вызова последующие вызовы гарантированно будут успешными.

  Если приложение вызывает другие function перед вызовом psa_crypto_init(), поведение не определено. Реализациям рекомендуется либо выполнять операцию, как если бы библиотека была инициализирована, либо возвращать
  #PSA_ERROR_BAD_STATE или другая применимая ошибка. В частности, реализации не должны возвращать статус успеха, если отсутствие инициализации может иметь последствия для безопасности, например, из-за неправильного заполнения генератора случайных чисел.

  </details>

  **Реализация C:** [psa_crypto.c:8611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-8611)

  Источник: [crypto.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-78) · [Адаптер LMX: crypto.lm2:22273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22273) · [crypto.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-106) · [Адаптер LMX: crypto.lm2:22273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22273)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7fe679f8d7ddb9d9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\init`](../../docs/core_catalog/bindings/crypto.lm2#L6786)

  **Форма вызова [`sodium_init`](../../docs/core_catalog/bindings/crypto.lm2#L6786):**

  ```lm2
  crypto\libsodium\init()
  ```

  **Реализация C:** [core.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fcore.c&lang=ru#line-28)

  Источник: [core.h:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcore.h&lang=ru#line-12) · [Адаптер LMX: crypto.lm2:6751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6751)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_868b576cb986a044).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

  <a id="scenario-more_systems_sodium_authentication"></a>
  **Проверить сообщение по ключевой контрольной метке**

  Создадим HMAC-SHA-256 для сообщения amount=10 и фиксированного учебного ключа. HMAC связывает метку с сообщением и секретным ключом.

  ```lm3
  include: "../bindings/crypto.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/base_libsodium.lm2"

  MoreSystemsSodiumAuthentication:
      return: int
      run:
          [SodiumNative\crypto_auth_hmacsha256_KEYBYTES()]uchar: key
          [SodiumNative\crypto_auth_hmacsha256_BYTES()]uchar: tag
          []uchar: message := [97 109 111 117 110 116 61 49 48 0]
          Standard\assert(crypto\libsodium\init() >= 0)
          uint: i := 0
          while: i < SodiumNative\crypto_auth_hmacsha256_KEYBYTES()
              key[i] := i
              i += 1
          Standard\assert(crypto\libsodium\crypto_auth_hmacsha256(@tag[0] @message[0] 9 @key[0]) = 0)
          Standard\assert(crypto\libsodium\crypto_auth_hmacsha256_verify(@tag[0] @message[0] 9 @key[0]) = 0)
          message[8] := 57
          Standard\assert(crypto\libsodium\crypto_auth_hmacsha256_verify(@tag[0] @message[0] 9 @key[0]) != 0)
          crypto\libsodium\memzero(@key[0] SodiumNative\crypto_auth_hmacsha256_KEYBYTES())
          i := 0
          while: i < SodiumNative\crypto_auth_hmacsha256_KEYBYTES()
              Standard\assert(key[i] = 0)
              i += 1
          Standard\puts("HMAC: original accepted, changed amount rejected")
          return: 0
  ```

  Проверка исходного сообщения успешна, изменение последней цифры отвергается. После проверки байты ключа очищаются через sodium_memzero.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_sodium_authentication.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_sodium_authentication.lm3&lang=ru&ref=main#line-1)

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

- [`crypto\mbedtls_debug_set_threshold`](../../docs/core_catalog/bindings/crypto.lm2#L10259)

  Установите пороговый уровень ошибок для глобальной обработки всех выходных данных отладки. Сообщения отладки, уровень которых превышает пороговое значение, отбрасываются. (Значение по умолчанию: 0 = Без отладки)

  **Форма вызова [`mbedtls_debug_set_threshold`](../../docs/core_catalog/bindings/crypto.lm2#L10259):**

  ```lm2
  crypto\mbedtls\mbedtls_debug_set_threshold(input_threshold)
  ```

  **Реализация C:** [debug.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdebug.c&lang=ru#line-36)

  Источник: [debug.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdebug.h&lang=ru#line-135) · [Адаптер LMX: crypto.lm2:10252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10252) · [debug.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdebug.h&lang=ru#line-150) · [Адаптер LMX: crypto.lm2:10252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10252)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3fde5b7a89e82022).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_platform_set_exit`](../../docs/core_catalog/bindings/crypto.lm2#L11460)

  Эта function динамически настраивает function выхода, которая вызывается, когда function mbedtls_exit() вызывается библиотекой.

  **Результат:** `0` об успехе.

  **Форма вызова [`mbedtls_platform_set_exit`](../../docs/core_catalog/bindings/crypto.lm2#L11460):**

  ```lm2
  crypto\mbedtls\mbedtls_platform_set_exit(input_exit_func)
  ```

  <a id="worked-capi_0e5afdb261fc146b"></a>
  **Пример на LMX · `mbedtls_platform_set_exit`**

  Проверим, успешно ли завершился вызов `mbedtls_platform_set_exit`.

  ```lm2
  int:
      status := crypto\mbedtls\mbedtls_platform_set_exit(exit_func)
      succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  **Реализация C:** [platform.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fplatform.c&lang=ru#line-254)

  Источник: [platform.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform.h&lang=ru#line-355) · [Адаптер LMX: crypto.lm2:11452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11452) · [platform.h:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform.h&lang=ru#line-364) · [Адаптер LMX: crypto.lm2:11452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11452)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0e5afdb261fc146b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_platform_set_fprintf`](../../docs/core_catalog/bindings/crypto.lm2#L11485)

  Эта function динамически настраивает function fprintf, которая вызывается, когда библиотека вызывает function mbedtls_fprintf().

  **Результат:** `0.`

  **Форма вызова [`mbedtls_platform_set_fprintf`](../../docs/core_catalog/bindings/crypto.lm2#L11485):**

  ```lm2
  crypto\mbedtls\mbedtls_platform_set_fprintf(input_fprintf_func)
  ```

  **Реализация C:** [platform.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fplatform.c&lang=ru#line-210)

  Источник: [platform.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform.h&lang=ru#line-178) · [Адаптер LMX: crypto.lm2:11477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11477) · [platform.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform.h&lang=ru#line-187) · [Адаптер LMX: crypto.lm2:11477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11477)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_5e4a53a88ba89427).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_platform_set_nv_seed`](../../docs/core_catalog/bindings/crypto.lm2#L12477)

  Эта function позволяет настраивать собственные function записи и чтения исходного файла.

  **Результат:** `0` об успехе.

  **Форма вызова [`mbedtls_platform_set_nv_seed`](../../docs/core_catalog/bindings/crypto.lm2#L12477):**

  ```lm2
  crypto\mbedtls\mbedtls_platform_set_nv_seed(input_nv_seed_read_func input_nv_seed_write_func)
  ```

  **Реализация C:** [platform.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fplatform.c&lang=ru#line-371)

  Источник: [platform.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform.h&lang=ru#line-436) · [Адаптер LMX: crypto.lm2:12466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12466) · [platform.h:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform.h&lang=ru#line-445) · [Адаптер LMX: crypto.lm2:12466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12466)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_859d35ed1eed726b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_platform_set_printf`](../../docs/core_catalog/bindings/crypto.lm2#L11534)

  Эта function динамически настраивает function snprintf, которая вызывается, когда библиотека вызывает function mbedtls_snprintf().

  **Результат:** `0` об успехе.

  **Форма вызова [`mbedtls_platform_set_printf`](../../docs/core_catalog/bindings/crypto.lm2#L11534):**

  ```lm2
  crypto\mbedtls\mbedtls_platform_set_printf(input_printf_func)
  ```

  **Реализация C:** [platform.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fplatform.c&lang=ru#line-185)

  Источник: [platform.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform.h&lang=ru#line-204) · [Адаптер LMX: crypto.lm2:11526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11526) · [platform.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform.h&lang=ru#line-213) · [Адаптер LMX: crypto.lm2:11526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11526)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_75eb93e0d3ae6e79).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_platform_set_setbuf`](../../docs/core_catalog/bindings/crypto.lm2#L11558)

  Динамически настройте function, которая вызывается, когда function mbedtls_setbuf() вызывается библиотекой.

  **Результат:** `0`

  **Форма вызова [`mbedtls_platform_set_setbuf`](../../docs/core_catalog/bindings/crypto.lm2#L11558):**

  ```lm2
  crypto\mbedtls\mbedtls_platform_set_setbuf(input_setbuf_func)
  ```

  **Реализация C:** [platform.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fplatform.c&lang=ru#line-232)

  Источник: [platform.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform.h&lang=ru#line-319) · [Адаптер LMX: crypto.lm2:11551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11551) · [platform.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform.h&lang=ru#line-328) · [Адаптер LMX: crypto.lm2:11551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11551)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_2c925460bbab5ae3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_platform_set_snprintf`](../../docs/core_catalog/bindings/crypto.lm2#L11583)

  Эта function позволяет настроить пользовательский pointer function snprintf.

  **Результат:** `0` об успехе.

  **Форма вызова [`mbedtls_platform_set_snprintf`](../../docs/core_catalog/bindings/crypto.lm2#L11583):**

  ```lm2
  crypto\mbedtls\mbedtls_platform_set_snprintf(input_snprintf_func)
  ```

  **Реализация C:** [platform.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fplatform.c&lang=ru#line-104)

  Источник: [platform.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform.h&lang=ru#line-240) · [Адаптер LMX: crypto.lm2:11575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11575) · [platform.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform.h&lang=ru#line-248) · [Адаптер LMX: crypto.lm2:11575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11575)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_4699a9ae92cc9962).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_platform_set_time`](../../docs/core_catalog/bindings/crypto.lm2#L11607)

  Установите свой собственный pointer function времени

  **Результат:** 0

  **Форма вызова [`mbedtls_platform_set_time`](../../docs/core_catalog/bindings/crypto.lm2#L11607):**

  ```lm2
  crypto\mbedtls\mbedtls_platform_set_time(input_time_func)
  ```

  **Реализация C:** [platform.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fplatform.c&lang=ru#line-279)

  Источник: [platform_time.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform_time.h&lang=ru#line-59) · [Адаптер LMX: crypto.lm2:11600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11600) · [platform_time.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform_time.h&lang=ru#line-66) · [Адаптер LMX: crypto.lm2:11600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11600)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_2cb42b4617126a04).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_platform_set_vsnprintf`](../../docs/core_catalog/bindings/crypto.lm2#L11632)

  Установите свой собственный function pointer snprintf

  **Результат:** `0`

  **Форма вызова [`mbedtls_platform_set_vsnprintf`](../../docs/core_catalog/bindings/crypto.lm2#L11632):**

  ```lm2
  crypto\mbedtls\mbedtls_platform_set_vsnprintf(input_vsnprintf_func)
  ```

  **Реализация C:** [platform.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fplatform.c&lang=ru#line-160)

  Источник: [platform.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform.h&lang=ru#line-278) · [Адаптер LMX: crypto.lm2:11624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11624) · [platform.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform.h&lang=ru#line-285) · [Адаптер LMX: crypto.lm2:11624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11624)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_1dc5969637af2b5b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_platform_setup`](../../docs/core_catalog/bindings/crypto.lm2#L24172)

  Эта function выполняет любые операции инициализации, специфичные для платформы.

  **Результат:** `0` об успехе.

  **Форма вызова [`mbedtls_platform_setup`](../../docs/core_catalog/bindings/crypto.lm2#L24172):**

  ```lm2
  crypto\mbedtls\mbedtls_platform_setup(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Настройка платформы-заполнителя, которая по умолчанию ничего не делает

  Примечание. Эту function следует вызывать перед любыми другими библиотечными function.

  Его реализация зависит от платформы, и если не предоставлен код, специфичный для платформы, он ничего не делает.

  Примечание. Использование и необходимость этой function зависят от платформы.

  </details>

  **Реализация C:** [platform.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fplatform.c&lang=ru#line-386)

  Источник: [platform.c:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fplatform.c&lang=ru#line-383) · [platform.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform.h&lang=ru#line-480) · [Адаптер LMX: crypto.lm2:24165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-24165)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8271615f3b979f53).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_threading_set_alt`](../../docs/core_catalog/bindings/crypto.lm2#L13100)

  Установите pointer function реализации альтернативной потоковой передачи и инициализируйте глобальные mutex. Если она используется, эта function должна быть вызвана один раз в main thread перед вызовом любой другой function Mbed TLS, а mbedtls_threading_free_alt() должна быть вызвана один раз в main thread после всех других function Mbed TLS.

  **Форма вызова [`mbedtls_threading_set_alt`](../../docs/core_catalog/bindings/crypto.lm2#L13100):**

  ```lm2
  crypto\mbedtls\mbedtls_threading_set_alt(input_mutex_init input_mutex_free input_mutex_lock input_mutex_unlock)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mutex_free должен освободить все ресурсы, связанные с mutex.
  mutex_init уже вызывался, но mutex_free еще не вызывался.
  Поведение не определено, если mutex не был инициализирован, если он уже уничтожен или в данный момент заблокирован вызывающим thread.

  Установите pointer на function и инициализируйте глобальные mutex.

  предупреждение: `mutex_init` и `mutex_free` не возвращают status code.
  В случае сбоя `mutex_init` он должен оставить mutex в таком состоянии, чтобы `mutex_lock` надежно возвращал результат.
  #MBEDTLS_ERR_THREADING_MUTEX_ERROR вызвал этот mutex, и `mutex_free` ничего не сделает.

  </details>

  **Реализация C:** [threading.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fthreading.c&lang=ru#line-133)

  Источник: [threading.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fthreading.c&lang=ru#line-130) · [threading.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fthreading.h&lang=ru#line-46) · [Адаптер LMX: crypto.lm2:13077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13077)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9f91e297c0d45dc6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_timing_set_delay`](../../docs/core_catalog/bindings/crypto.lm2#L13373)

  Установите пару задержек для просмотра (см. `mbedtls_timing_get_delay`().)

  **Форма вызова [`mbedtls_timing_set_delay`](../../docs/core_catalog/bindings/crypto.lm2#L13373):**

  ```lm2
  crypto\mbedtls\mbedtls_timing_set_delay(input_data input_int_ms input_fin_ms)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите задержку для просмотра

  примечание: Чтобы установить одиночную задержку, либо используйте `mbedtls_timing_set_timer` напрямую, либо используйте эту function с int_ms == fin_ms..

  </details>

  **Реализация C:** [timing.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Ftiming.c&lang=ru#line-106)

  Источник: [timing.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Ftiming.c&lang=ru#line-103) · [timing.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Ftiming.h&lang=ru#line-49) · [Адаптер LMX: crypto.lm2:13365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13365)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3ea520e1c65e48fa).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_interruptible_set_max_ops`](../../docs/core_catalog/bindings/crypto.lm2#L24661)

  Установите максимальное количество операций, которые может выполнить прерываемая function за один вызов.

  **Форма вызова [`psa_interruptible_set_max_ops`](../../docs/core_catalog/bindings/crypto.lm2#L24661):**

  ```lm2
  crypto\mbedtls\psa_interruptible_set_max_ops(input_max_ops)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  psa_sign_interruptible_get_num_ops() и psa_verify_interruptible_get_num_ops() предназначены для помощи в настройке этого значения.

  предупреждение: это бета-версия API, поэтому она может быть изменена в любой момент. Он не связан обычными обещаниями стабильности интерфейса.

  Примечание. Время, необходимое для выполнения одной операции, зависит от реализации и зависит от программного обеспечения, оборудования, алгоритма, type ключа и выбранной кривой. Даже в рамках одной операции последующие операции могут занимать разное количество времени. Единственная гарантия заключается в том, что более низкие значения `max_ops` означают, что function будут блокироваться на меньшее максимальное время. function
  Примечание. По умолчанию это значение равно
  #PSA_INTERRUPTIBLE_MAX_OPS_UNLIMITED, что означает, что вся операция будет выполнена за один раз, независимо от количества требуемых операций.

  Примечание. Если для завершения вычисления требуется больше операций, function, выполняющая вычисление, вернет #PSA_OPERATION_INCOMPLETE. В этом случае вызывающая сторона обязана либо выполнить повторный вызов с тем же context операции, пока она не вернет 0 или error code; или вызвать соответствующую function прерывания, если ответ больше не требуется.

  Примечание. Интерпретация `max_ops` также определяется реализацией. В системе жесткого реального времени это может указывать на жесткий срок, поскольку системе реального времени необходима гарантия, что она не будет тратить более X времени, однако в такой реализации необходимо соблюдать осторожность, чтобы избежать ситуации, когда вызовы просто возвращаются, не имея возможности выполнить какую-либо реальную работу в течение отведенного времени.

  В системе, не работающей в реальном времени, реализация может быть более мягкой, но опять же, следует ли интерпретировать это число как жесткий или мягкий предел или даже меньше или равно в отношении операций, выполняемых в одном вызове, определяется реализацией.

  Примечание. Для ключей в локальном storage, когда не применяется драйвер ускорителя, см. также документацию для `mbedtls_ecp_set_max_ops`(), которая в этих случаях является внутренней реализацией.

  предупреждение: в реализациях, которые интерпретируют это число как жесткое ограничение, установите это число слишком маленьким.
  может привести к бесконечному циклу, в котором каждый вызов приводит к немедленному возврату без выполнения каких-либо операций (поскольку для их выполнения недостаточно времени), и, следовательно, никакой результат никогда не будет достигнут.

  примечание: это относится только к function, в документации которых упоминается, что они могут возвращать
  #PSA_OPERATION_INCOMPLETE.

  </details>

  **Реализация C:** [psa_crypto.c:3585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-3585)

  Источник: [crypto.h:4435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-4435) · [Адаптер LMX: crypto.lm2:24655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-24655) · [crypto.h:4507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-4507) · [Адаптер LMX: crypto.lm2:24655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-24655)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_923d8f7dba1abf88).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\set_misuse_handler`](../../docs/core_catalog/bindings/crypto.lm2#L8731)

  LCOV_EXCL_STOP

  **Форма вызова [`sodium_set_misuse_handler`](../../docs/core_catalog/bindings/crypto.lm2#L8731):**

  ```lm2
  crypto\libsodium\set_misuse_handler(input_handler)
  ```

  **Реализация C:** [core.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fcore.c&lang=ru#line-209)

  Источник: [core.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fcore.c&lang=ru#line-206) · [core.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcore.h&lang=ru#line-18) · [Адаптер LMX: crypto.lm2:8724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8724)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_39977212e73887f4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
