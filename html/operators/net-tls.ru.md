# Защищённые соединения TLS

Защищённые соединения TLS — библиотека Mbed TLS.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net\tls`.

TLS защищает уже выбранное транспортное соединение. Подготовьте настройки и доверенные сертификаты, создайте сеанс, выполните handshake и затем передавайте данные. Повторное использование сессии позволяет возобновить согласованные параметры.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L32247) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |

## Содержание

- [Контексты, протоколы и настройки](#purpose-configuration)
- [Сертификаты и проверка узла](#purpose-identity)
- [Установление защищённого соединения](#purpose-handshake)
- [Сессии и возобновление](#purpose-sessions)
- [Защищённая передача данных](#purpose-io)

<a id="purpose-configuration"></a>
## Контексты, протоколы и настройки

Конфигурация выбирает протоколы, алгоритмы и callback транспорта до начала handshake.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `conf`, `ssl`, `ciphersuite_id`, `ciphersuite_name` | conf хранит общую конфигурацию, ssl — состояние соединения. Числовой идентификатор или имя выбирает описание набора шифров. |
| `protos`, `ciphersuites`, `curves`, `groups`, `sig_algs`, `hashes`, `profiles`, `order` | Списки задают протоколы ALPN, наборы шифров, группы обмена ключами, алгоритмы подписей/хешей и профили SRTP. Используйте завершающий элемент, указанный для соответствующего списка; order выбирает порядок предпочтений. |
| `endpoint`, `transport`, `mode`, `limit`, `early_data_enabled`, `ems`, `mfl_code`, `ignore_other_cids`, `len` | endpoint выбирает клиент/сервер, transport — TLS/DTLS; остальные параметры управляют anti-replay, пределом неверных MAC, early data, extended master secret и размером фрагмента. У conf_cid len — длина CID, ignore_other_cids — обработка чужих CID. |
| `f_async_sign`, `f_async_decrypt`, `f_async_resume`, `f_async_cancel`, `config_data`, `f_ca_cb`, `p_ca_cb`, `f_cookie_write`, `f_cookie_check`, `p_cookie`, `f_dbg`, `p_dbg`, `f_rng`, `p_rng` | Обработчики выполняют асинхронные операции с ключом, поиск CA, запись/проверку cookie, вывод диагностики и генерацию случайных байтов. Парные p_* и config_data сохраняют пользовательское состояние. |
| `ca_chain`, `ca_crl`, `crt`, `dhm_P`, `P_len`, `dhm_G`, `G_len`, `dhm_ctx`, `bitlen` | CA chain/CRL задают доверие и отзыв, crt — подсказки имён CA. DH получает модуль P и генератор G с байтовыми длинами либо готовый dhm_ctx; bitlen — минимальная длина DH в битах. |
| `buf`, `buf_len`, `olen` | Context_save пишет состояние в buf ёмкостью buf_len и сообщает необходимую/записанную длину через olen; после успеха ssl сбрасывается и больше не представляет сохранённое соединение. Context_load читает len байтов buf. |
| `prf`, `secret`, `slen`, `label`, `random`, `rlen`, `dstbuf`, `dlen` | PRF читает secret длиной slen, метку label и случайные данные длиной rlen; prf выбирает алгоритм, dstbuf получает dlen байтов. |

- [`net\tls\mbedtls_ssl_ciphersuite_from_id`](../../docs/core_catalog/bindings/net.lm2#L32378)

  **Форма вызова [`mbedtls_ssl_ciphersuite_from_id`](../../docs/core_catalog/bindings/net.lm2#L32378):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_ciphersuite_from_id(input_ciphersuite_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_ciphersuites.c:1862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_ciphersuites.c&lang=ru#line-1862)

  Источник: [ssl_ciphersuites.h:464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_ciphersuites.h#L464)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3338ccb25d7041a2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_ciphersuite_from_string`](../../docs/core_catalog/bindings/net.lm2#L32266)

  **Форма вызова [`mbedtls_ssl_ciphersuite_from_string`](../../docs/core_catalog/bindings/net.lm2#L32266):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_ciphersuite_from_string(input_ciphersuite_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_ciphersuites.c:1842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_ciphersuites.c&lang=ru#line-1842)

  Источник: [ssl_ciphersuites.h:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_ciphersuites.h#L463)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_935e8501d1dce361).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_alpn_protocols`](../../docs/core_catalog/bindings/net.lm2#L33020)

  Установите поддерживаемые протоколы прикладного уровня.

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_SSL_BAD_INPUT_DATA.

  **Форма вызова [`mbedtls_ssl_conf_alpn_protocols`](../../docs/core_catalog/bindings/net.lm2#L33020):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_alpn_protocols(input_conf input_protos)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:2895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-2895)

  Источник: [ssl.h:4302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4302) · [ssl.h:4314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4314)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_83efa9ea40a5edff).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_async_private_cb`](../../docs/core_catalog/bindings/net.lm2#L33604)

  Настройте callback асинхронных операций с private key.

  **Форма вызова [`mbedtls_ssl_conf_async_private_cb`](../../docs/core_catalog/bindings/net.lm2#L33604):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_async_private_cb(input_conf input_f_async_sign input_f_async_decrypt input_f_async_resume input_f_async_cancel input_config_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:3121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-3121)

  Источник: [ssl.h:2976](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2976) · [ssl.h:3006](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3006)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9edee5b021cad9a7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_ca_cb`](../../docs/core_catalog/bindings/net.lm2#L33463)

  Установите callback доверенного сертификата.

  **Форма вызова [`mbedtls_ssl_conf_ca_cb`](../../docs/core_catalog/bindings/net.lm2#L33463):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_ca_cb(input_conf input_f_ca_cb input_p_ca_cb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:1910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1910)

  Источник: [ssl.h:3641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3641) · [ssl.h:3692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3692)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_636168f3d6784d04).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_ca_chain`](../../docs/core_catalog/bindings/net.lm2#L33666)

  Установите данные, необходимые для проверки однорангового сертификата

  **Форма вызова [`mbedtls_ssl_conf_ca_chain`](../../docs/core_catalog/bindings/net.lm2#L33666):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_ca_chain(input_conf input_ca_chain input_ca_crl)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:1894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1894)

  Источник: [ssl.h:3605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3605) · [ssl.h:3616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3616)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_99e0bffd0e9bad2c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_cid`](../../docs/core_catalog/bindings/net.lm2#L33687)

  Укажите длину Connection IDs для входящих зашифрованных record DTLS, а также поведение при неожиданных CIDs.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_SSL_BAD_INPUT_DATA, если `len` слишком велик.

  **Форма вызова [`mbedtls_ssl_conf_cid`](../../docs/core_catalog/bindings/net.lm2#L33687):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_cid(input_conf input_len input_ignore_other_cids)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-82)

  Источник: [ssl_tls.c:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ssl_tls.c#L80) · [ssl.h:3555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3555)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_beea4094105e208d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_ciphersuites`](../../docs/core_catalog/bindings/net.lm2#L33053)

  Установите список разрешенных наборов шифров и порядок предпочтений. Первый в списке имеет наибольшее предпочтение.

  **Форма вызова [`mbedtls_ssl_conf_ciphersuites`](../../docs/core_catalog/bindings/net.lm2#L33053):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_ciphersuites(input_conf input_ciphersuites)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:1800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1800)

  Источник: [ssl.h:3461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3461) · [ssl.h:3502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3502)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_575a324f28f19b2b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_curves`](../../docs/core_catalog/bindings/net.lm2#L33505)

  Установите разрешенные кривые в порядке предпочтения.

  **Форма вызова [`mbedtls_ssl_conf_curves`](../../docs/core_catalog/bindings/net.lm2#L33505):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_curves(input_conf input_curves)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:2765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-2765)

  Источник: [ssl_tls.c:2757](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ssl_tls.c#L2757) · [ssl.h:3954](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3954)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_28875745a6781058).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_dbg`](../../docs/core_catalog/bindings/net.lm2#L33349)

  Установите callback отладки

  **Форма вызова [`mbedtls_ssl_conf_dbg`](../../docs/core_catalog/bindings/net.lm2#L33349):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_dbg(input_conf input_f_dbg input_p_dbg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:1692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1692)

  Источник: [ssl.h:2270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2270) · [ssl.h:2284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2284)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f251fdbbd8f9ebf1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_dh_param_bin`](../../docs/core_catalog/bindings/net.lm2#L33098)

  Установите общедоступные значения P и G Диффи-Хеллмана из двоичных представлений с прямым порядком байтов. (Значения по умолчанию: MBEDTLS_DHM_RFC3526_MODP_2048_[PG]_BIN)

  **Результат:** 0 в случае успеха

  **Форма вызова [`mbedtls_ssl_conf_dh_param_bin`](../../docs/core_catalog/bindings/net.lm2#L33098):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_dh_param_bin(input_conf input_dhm_P input_P_len input_dhm_G input_G_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:2682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-2682)

  Источник: [ssl.h:3910](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3910) · [ssl.h:3923](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3923)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_456cdf4bbaeb4793).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_dh_param_ctx`](../../docs/core_catalog/bindings/net.lm2#L33562)

  Установите общедоступные значения P и G Диффи-Хеллмана, считанные из существующего context (только на стороне сервера)

  **Результат:** 0 в случае успеха

  **Форма вызова [`mbedtls_ssl_conf_dh_param_ctx`](../../docs/core_catalog/bindings/net.lm2#L33562):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_dh_param_ctx(input_conf input_dhm_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:2701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-2701)

  Источник: [ssl.h:3927](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3927) · [ssl.h:3936](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3936)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d8d62ef6d03e5580).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_dhm_min_bitlen`](../../docs/core_catalog/bindings/net.lm2#L33717)

  Установите минимальную длину для parameter Диффи-Хеллмана. (Только на стороне клиента.) (По умолчанию: bit 1024.)

  **Форма вызова [`mbedtls_ssl_conf_dhm_min_bitlen`](../../docs/core_catalog/bindings/net.lm2#L33717):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_dhm_min_bitlen(input_conf input_bitlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:2725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-2725)

  Источник: [ssl_tls.c:2722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ssl_tls.c#L2722) · [ssl.h:3940](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3940)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_fc09e4af65bfeac0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_dn_hints`](../../docs/core_catalog/bindings/net.lm2#L33536)

  Установите подсказки DN, отправляемые клиенту в сообщении CertificateRequest.

  **Форма вызова [`mbedtls_ssl_conf_dn_hints`](../../docs/core_catalog/bindings/net.lm2#L33536):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_dn_hints(input_conf input_crt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [ssl.h:3633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-3633)

  Источник: [ssl.h:3621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3621) · [ssl.h:3633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3633)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_95ffe9d92893b6e1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_dtls_anti_replay`](../../docs/core_catalog/bindings/net.lm2#L33004)

  Включите или отключите защиту от повторного воспроизведения только для DTLS. (DTLS , не влияет на TLS.) По умолчанию: включено.

  **Форма вызова [`mbedtls_ssl_conf_dtls_anti_replay`](../../docs/core_catalog/bindings/net.lm2#L33004):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_dtls_anti_replay(input_conf input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:1642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1642)

  Источник: [ssl.h:3149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3149) · [ssl.h:3164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3164)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0e91d0d2ca784c53).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_dtls_badmac_limit`](../../docs/core_catalog/bindings/net.lm2#L33729)

  Установите ограничение на количество record с плохим MAC перед разрывом соединения. (Только DTLS, не влияет на TLS.) По умолчанию: 0 (отключено).

  **Форма вызова [`mbedtls_ssl_conf_dtls_badmac_limit`](../../docs/core_catalog/bindings/net.lm2#L33729):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_dtls_badmac_limit(input_conf input_limit)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:1648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1648)

  Источник: [ssl.h:3167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3167) · [ssl.h:3190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3190)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8d244d84ae50caae).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_dtls_cookies`](../../docs/core_catalog/bindings/net.lm2#L33620)

  Зарегистрируйте callback для файлов cookie DTLS (только для сервера. Только для DTLS.)

  **Форма вызова [`mbedtls_ssl_conf_dtls_cookies`](../../docs/core_catalog/bindings/net.lm2#L33620):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_dtls_cookies(input_conf input_f_cookie_write input_f_cookie_check input_p_cookie)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls12_server.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls12_server.c&lang=ru#line-68)

  Источник: [ssl.h:3090](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3090) · [ssl.h:3118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3118)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_035ba72b033d8629).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_dtls_srtp_protection_profiles`](../../docs/core_catalog/bindings/net.lm2#L33523)

  Установите поддерживаемые профили защиты DTLS-SRTP .

  **Результат:** 0 об успехе
  #MBEDTLS_ERR_SSL_BAD_INPUT_DATA, если список профилей защиты неверен.

  **Форма вызова [`mbedtls_ssl_conf_dtls_srtp_protection_profiles`](../../docs/core_catalog/bindings/net.lm2#L33523):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_dtls_srtp_protection_profiles(input_conf input_profiles)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:2952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-2952)

  Источник: [ssl.h:4362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4362) · [ssl.h:4381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4381)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_236598e8b073a198).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_early_data`](../../docs/core_catalog/bindings/net.lm2#L33193)

  Установить режим ранних данных. По умолчанию: отключен на сервере и клиенте.

  **Форма вызова [`mbedtls_ssl_conf_early_data`](../../docs/core_catalog/bindings/net.lm2#L33193):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_early_data(input_conf input_early_data_enabled)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:1814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1814)

  Источник: [ssl.h:2174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2174) · [ssl.h:2200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2200)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d4b3d70f72276dfa).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_endpoint`](../../docs/core_catalog/bindings/net.lm2#L33204)

  Установите текущий type конечной точки

  **Форма вызова [`mbedtls_ssl_conf_endpoint`](../../docs/core_catalog/bindings/net.lm2#L33204):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_endpoint(input_conf input_endpoint)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:1631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1631)

  Источник: [ssl_tls.c:1628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ssl_tls.c#L1628) · [ssl.h:2108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2108)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b70d269742e02fdc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_extended_master_secret`](../../docs/core_catalog/bindings/net.lm2#L32982)

  Включите или отключите согласование расширенного главного секрета. (По умолчанию: MBEDTLS_SSL_EXTENDED_MS_ENABLED)

  **Форма вызова [`mbedtls_ssl_conf_extended_master_secret`](../../docs/core_catalog/bindings/net.lm2#L32982):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_extended_master_secret(input_conf input_ems)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:3026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-3026)

  Источник: [ssl.h:4539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4539) · [ssl.h:4550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4550)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_5686907876a2099b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_groups`](../../docs/core_catalog/bindings/net.lm2#L33131)

  Установите разрешенные группы в порядке предпочтения.

  **Форма вызова [`mbedtls_ssl_conf_groups`](../../docs/core_catalog/bindings/net.lm2#L33131):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_groups(input_conf input_groups)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:2777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-2777)

  Источник: [ssl_tls.c:2774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ssl_tls.c#L2774) · [ssl.h:4000](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4000)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_76a7427e60b16453).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_max_frag_len`](../../docs/core_catalog/bindings/net.lm2#L33705)

  Установите максимальную длину фрагмента для отправки и/или согласования. (Типично: меньшее из #MBEDTLS_SSL_IN_CONTENT_LEN и #MBEDTLS_SSL_OUT_CONTENT_LEN, обычно `2^14` byte) (Сервер: устанавливает максимальную длину отправляемого фрагмента, обычно согласовывается клиентом во время рукопожатия) (Клиент: устанавливает максимальную длину отправляемого фрагмента *и* согласовывает с сервером во время рукопожатия) (По умолчанию: #MBEDTLS_SSL_MAX_FRAG_LEN_NONE)

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_SSL_BAD_INPUT_DATA.

  **Форма вызова [`mbedtls_ssl_conf_max_frag_len`](../../docs/core_catalog/bindings/net.lm2#L33705):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_max_frag_len(input_conf input_mfl_code)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:3033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-3033)

  Источник: [ssl.h:4568](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4568) · [ssl.h:4606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4606)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_045f75a2976a6e08).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_preference_order`](../../docs/core_catalog/bindings/net.lm2#L33229)

  Выберите порядок наборов шифров в соответствии со вторым parameter в модуле сервера SSL (MBEDTLS_SSL_SRV_C). (По умолчанию, если никогда не вызывалось: MBEDTLS_SSL_SRV_CIPHERSUITE_ORDER_SERVER)

  **Форма вызова [`mbedtls_ssl_conf_preference_order`](../../docs/core_catalog/bindings/net.lm2#L33229):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_preference_order(input_conf input_order)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls12_server.c:4306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls12_server.c&lang=ru#line-4306)

  Источник: [ssl.h:4610](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4610) · [ssl.h:4619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4619)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b4dcd35d4717429d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_rng`](../../docs/core_catalog/bindings/net.lm2#L33576)

  Установите callback генератора случайных чисел

  **Форма вызова [`mbedtls_ssl_conf_rng`](../../docs/core_catalog/bindings/net.lm2#L33576):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_rng(input_conf input_f_rng input_p_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:1684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1684)

  Источник: [ssl.h:2255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2255) · [ssl.h:2266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2266)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c4441e224880d7ce).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_sig_algs`](../../docs/core_catalog/bindings/net.lm2#L33145)

  Настройте разрешенные алгоритмы подписи для использования при key exchange TLS.

  **Форма вызова [`mbedtls_ssl_conf_sig_algs`](../../docs/core_catalog/bindings/net.lm2#L33145):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_sig_algs(input_conf input_sig_algs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:2745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-2745)

  Источник: [ssl_tls.c:2744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ssl_tls.c#L2744) · [ssl.h:4077](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4077)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_56116e47fd87ab04).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_sig_hashes`](../../docs/core_catalog/bindings/net.lm2#L33065)

  Установите разрешенные хэши для подписей во время рукопожатия.

  **Форма вызова [`mbedtls_ssl_conf_sig_hashes`](../../docs/core_catalog/bindings/net.lm2#L33065):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_sig_hashes(input_conf input_hashes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:2737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-2737)

  Источник: [ssl_tls.c:2734](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ssl_tls.c#L2734) · [ssl.h:4042](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4042)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_dc2280a87ea9452a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_transport`](../../docs/core_catalog/bindings/net.lm2#L33280)

  Установите type транспорта (TLS или DTLS). По умолчанию: TLS.

  **Форма вызова [`mbedtls_ssl_conf_transport`](../../docs/core_catalog/bindings/net.lm2#L33280):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_transport(input_conf input_transport)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:1636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1636)

  Источник: [ssl.h:2129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2129) · [ssl.h:2143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2143)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_a9686cb055999dbb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_context_load`](../../docs/core_catalog/bindings/net.lm2#L33850)

  Загрузите данные сериализованного соединения в context SSL.

  **Результат:** `0` в случае успеха.
  #MBEDTLS_ERR_SSL_ALLOC_FAILED, если не удалось выделить memory.
  #MBEDTLS_ERR_SSL_VERSION_MISMATCH, если сериализованные данные получены из другой версии или сборки Mbed TLS.
  #MBEDTLS_ERR_SSL_BAD_INPUT_DATA, если входные данные недействительны.

  **Форма вызова [`mbedtls_ssl_context_load`](../../docs/core_catalog/bindings/net.lm2#L33850):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_context_load(input_ssl input_buf input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:5599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-5599)

  Источник: [ssl_tls.c:5596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ssl_tls.c#L5596) · [ssl.h:5678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5678)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b740677474e23180).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_context_save`](../../docs/core_catalog/bindings/net.lm2#L34300)

  Сохраните активное соединение как сериализованные данные в buffer. Это позволяет освободить или повторно использовать context SSL, сохраняя при этом соединение позднее таким образом, чтобы оно было полностью прозрачным для однорангового узла.

  **Результат:** `0` в случае успеха.
  #MBEDTLS_ERR_SSL_BUFFER_TOO_SMALL, если `buf` слишком мал.
  #MBEDTLS_ERR_SSL_ALLOC_FAILED, если при сбросе context не удалось выделить memory.
  #MBEDTLS_ERR_SSL_BAD_INPUT_DATA, если выполняется рукопожатие, или имеются ожидающие данные для чтения или отправки, или соединение не использует DTLS 1.2  с набором шифров AEAD, или включено повторное согласование.

  **Форма вызова [`mbedtls_ssl_context_save`](../../docs/core_catalog/bindings/net.lm2#L34300):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_context_save(input_ssl input_buf input_buf_len input_olen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:5127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-5127)

  Источник: [ssl_tls.c:5089](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ssl_tls.c#L5089) · [ssl.h:5604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5604)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d355874ce8776f86).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_list_ciphersuites`](../../docs/core_catalog/bindings/net.lm2#L34523)

  **Форма вызова [`mbedtls_ssl_list_ciphersuites`](../../docs/core_catalog/bindings/net.lm2#L34523):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_list_ciphersuites()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C — варианты исходников:** [ssl_ciphersuites.c:1796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_ciphersuites.c&lang=ru#line-1796) · [ssl_ciphersuites.c:1814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_ciphersuites.c&lang=ru#line-1814)

  Источник: [ssl_ciphersuites.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_ciphersuites.h#L461)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_cf03703c910fc4c0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_tls_prf`](../../docs/core_catalog/bindings/net.lm2#L32824)

  TLS-PRF function для получения ключей.

  **Результат:** 0 об успехе. Конкретная ошибка SSL при сбое.

  **Форма вызова [`mbedtls_ssl_tls_prf`](../../docs/core_catalog/bindings/net.lm2#L32824):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_tls_prf(input_prf input_secret input_slen input_label input_random input_rlen input_dstbuf input_dlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-469)

  Источник: [ssl.h:5827](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5827) · [ssl.h:5842](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5842)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8dc63f728a2243a3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `conf`, `ssl`, `info`, `ciphersuite_name`, `ciphersuite_id`, `profile` | conf/ssl выбирает конфигурацию или соединение; info — описание набора шифров. Имена/идентификаторы шифра и profile преобразуются в соответствующее описание. |
| `tls_version`, `major`, `minor`, `max_early_data_size` | Функции conf_min/max задают границы версии: tls_version — значение enum, major/minor — прежнее представление. max_early_data_size ограничивает early data в байтах. |
| `support_mki_value`, `mki_value`, `mki_len` | support_mki_value разрешает SRTP MKI; mki_value содержит идентификатор ключа длиной mki_len байтов. |
| `enabled`, `own_cid`, `own_cid_len` | Выходы get_own_cid получают признак включения CID, его байты и длину. Буфер own_cid имеет размер MBEDTLS_SSL_CID_IN_LEN_MAX. |

- [`net\tls\mbedtls_ssl_ciphersuite_get_id`](../../docs/core_catalog/bindings/net.lm2#L34542)

  **Форма вызова [`mbedtls_ssl_ciphersuite_get_id`](../../docs/core_catalog/bindings/net.lm2#L34542):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_ciphersuite_get_id(input_info)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [ssl_ciphersuites.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_ciphersuites.h&lang=ru#line-471)

  Источник: [ssl_ciphersuites.h:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_ciphersuites.h#L471)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_1c862de0c6bdf45a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_ciphersuite_get_name`](../../docs/core_catalog/bindings/net.lm2#L34533)

  **Форма вызова [`mbedtls_ssl_ciphersuite_get_name`](../../docs/core_catalog/bindings/net.lm2#L34533):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_ciphersuite_get_name(input_info)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [ssl_ciphersuites.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_ciphersuites.h&lang=ru#line-466)

  Источник: [ssl_ciphersuites.h:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_ciphersuites.h#L466)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9f976055b824ec16).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_get_async_config_data`](../../docs/core_catalog/bindings/net.lm2#L34574)

  Получите данные конфигурации, установленные с помощью mbedtls_ssl_conf_async_private_cb().

  **Результат:** Данные конфигурации устанавливаются с помощью mbedtls_ssl_conf_async_private_cb().

  **Форма вызова [`mbedtls_ssl_conf_get_async_config_data`](../../docs/core_catalog/bindings/net.lm2#L34574):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_get_async_config_data(input_conf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:3136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-3136)

  Источник: [ssl.h:3013](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3013) · [ssl.h:3021](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3021)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_fef002cc15ab010a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_get_endpoint`](../../docs/core_catalog/bindings/net.lm2#L34563)

  Получить текущий type конечной точки

  **Результат:** type конечной точки: MBEDTLS_SSL_IS_CLIENT или MBEDTLS_SSL_IS_SERVER.

  **Форма вызова [`mbedtls_ssl_conf_get_endpoint`](../../docs/core_catalog/bindings/net.lm2#L34563):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_get_endpoint(input_conf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [ssl.h:2124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2124)

  Источник: [ssl.h:2116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2116) · [ssl.h:2124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2124)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6b9ebe2a57d44dcc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_get_user_data_n`](../../docs/core_catalog/bindings/net.lm2#L34786)

  Получите пользовательские данные в конфигурации SSL в виде integer.

  **Результат:** Текущее значение пользовательских данных.

  **Форма вызова [`mbedtls_ssl_conf_get_user_data_n`](../../docs/core_catalog/bindings/net.lm2#L34786):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_get_user_data_n(input_conf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [ssl.h:2906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2906)

  Источник: [ssl.h:2896](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2896) · [ssl.h:2906](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2906)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6978dad60671b81e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_get_user_data_p`](../../docs/core_catalog/bindings/net.lm2#L34775)

  Получите пользовательские данные в конфигурации SSL в виде pointer.

  **Результат:** Текущее значение пользовательских данных.

  **Форма вызова [`mbedtls_ssl_conf_get_user_data_p`](../../docs/core_catalog/bindings/net.lm2#L34775):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_get_user_data_p(input_conf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [ssl.h:2890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2890)

  Источник: [ssl.h:2880](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2880) · [ssl.h:2890](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2890)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8b056455ebcbac4f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_max_early_data_size`](../../docs/core_catalog/bindings/net.lm2#L33753)

  Установите максимальный объем данных 0-RTT  в byte. По умолчанию: #MBEDTLS_SSL_MAX_EARLY_DATA_SIZE.

  **Форма вызова [`mbedtls_ssl_conf_max_early_data_size`](../../docs/core_catalog/bindings/net.lm2#L33753):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_max_early_data_size(input_conf input_max_early_data_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:1821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1821)

  Источник: [ssl.h:2204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2204) · [ssl.h:2228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2228)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7d1ac4a11c210731).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_max_tls_version`](../../docs/core_catalog/bindings/net.lm2#L33419)

  Установите максимальную поддерживаемую версию, отправляемую со стороны клиента и/или принимаемую на стороне сервера.

  **Форма вызова [`mbedtls_ssl_conf_max_tls_version`](../../docs/core_catalog/bindings/net.lm2#L33419):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_max_tls_version(input_conf input_tls_version)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [ssl.h:4460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4460)

  Источник: [ssl.h:4448](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4448) · [ssl.h:4460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4460)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_5ad3b61b879d62d9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_max_version`](../../docs/core_catalog/bindings/net.lm2#L33308)

  Установите максимальную поддерживаемую версию, отправляемую со стороны клиента и/или принимаемую на стороне сервера.

  **Форма вызова [`mbedtls_ssl_conf_max_version`](../../docs/core_catalog/bindings/net.lm2#L33308):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_max_version(input_conf input_major input_minor)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:2999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-2999)

  Источник: [ssl.h:4427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4427) · [ssl.h:4444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4444)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_2bf02a9c1d512f2e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_min_tls_version`](../../docs/core_catalog/bindings/net.lm2#L33427)

  Установите минимальную поддерживаемую версию, отправляемую со стороны клиента и/или принимаемую на стороне сервера.

  **Форма вызова [`mbedtls_ssl_conf_min_tls_version`](../../docs/core_catalog/bindings/net.lm2#L33427):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_min_tls_version(input_conf input_tls_version)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [ssl.h:4517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4517)

  Источник: [ssl.h:4505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4505) · [ssl.h:4517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4517)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_850a5aa1e4685be1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_min_version`](../../docs/core_catalog/bindings/net.lm2#L33317)

  Установите минимально допустимую версию протокола SSL/TLS .

  **Форма вызова [`mbedtls_ssl_conf_min_version`](../../docs/core_catalog/bindings/net.lm2#L33317):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_min_version(input_conf input_major input_minor)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:3004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-3004)

  Источник: [ssl.h:4467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4467) · [ssl.h:4501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4501)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0718942e0dc46e19).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_srtp_mki_value_supported`](../../docs/core_catalog/bindings/net.lm2#L33268)

  Управление поддержкой значения mki (идентификатор master key) в расширении use_srtp. MKI — это дополнительная часть SRTP, используемая для управления ключами и повторного набора ключей. Подробности см. в разделе RFC3711 3.1. Значение по умолчанию — #MBEDTLS_SSL_DTLS_SRTP_MKI_UNSUPPORTED.

  **Форма вызова [`mbedtls_ssl_conf_srtp_mki_value_supported`](../../docs/core_catalog/bindings/net.lm2#L33268):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_srtp_mki_value_supported(input_conf input_support_mki_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:2929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-2929)

  Источник: [ssl.h:4346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4346) · [ssl.h:4359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4359)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_74e5bd03726241c8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_context_get_config`](../../docs/core_catalog/bindings/net.lm2#L34675)

  Верните structure конфигурации SSL, связанную с данным context SSL.

  **Результат:** pointer на конфигурацию SSL, связанную с `ssl.`.

  **Форма вызова [`mbedtls_ssl_context_get_config`](../../docs/core_catalog/bindings/net.lm2#L34675):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_context_get_config(input_ssl)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [ssl.h:2298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2298)

  Источник: [ssl.h:2288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2288) · [ssl.h:2298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2298)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_a383c763e28b1a0b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_dtls_srtp_set_mki_value`](../../docs/core_catalog/bindings/net.lm2#L34316)

  Установите mki_value для текущего сеанса DTLS-SRTP .

  **Результат:** 0 об успехе
  #MBEDTLS_ERR_SSL_BAD_INPUT_DATA
  #MBEDTLS_ERR_SSL_FEATURE_UNAVAILABLE

  **Форма вызова [`mbedtls_ssl_dtls_srtp_set_mki_value`](../../docs/core_catalog/bindings/net.lm2#L34316):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_dtls_srtp_set_mki_value(input_ssl input_mki_value input_mki_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:2935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-2935)

  Источник: [ssl.h:4385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4385) · [ssl.h:4401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4401)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_746d5dc7eeae7f45).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_alpn_protocol`](../../docs/core_catalog/bindings/net.lm2#L34587)

  Получите имя согласованного протокола прикладного уровня. Эту function следует вызывать после завершения рукопожатия.

  **Результат:** Имя протокола или NULL, если протокол не согласован.

  **Форма вызова [`mbedtls_ssl_get_alpn_protocol`](../../docs/core_catalog/bindings/net.lm2#L34587):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_alpn_protocol(input_ssl)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:2922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-2922)

  Источник: [ssl.h:4316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4316) · [ssl.h:4325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4325)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_50148febf4a6ceb3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_async_operation_data`](../../docs/core_catalog/bindings/net.lm2#L34664)

  Получите пользовательский context асинхронной операции.

  **Результат:** Пользовательский context асинхронной операции, который последний раз был установлен во время текущего установления связи. Если mbedtls_ssl_set_async_operation_data() еще не был вызван во время текущего рукопожатия, эта function возвращает

  **Форма вызова [`mbedtls_ssl_get_async_operation_data`](../../docs/core_catalog/bindings/net.lm2#L34664):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_async_operation_data(input_ssl)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:3141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-3141)

  Источник: [ssl.h:3023](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3023) · [ssl.h:3037](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3037)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_23eb3b692f81f948).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_bytes_avail`](../../docs/core_catalog/bindings/net.lm2#L34700)

  Возвращает количество byte данных приложения, оставшихся для чтения из текущей record.

  **Результат:** Сколько byte доступно в buffer чтения record данных приложения.

  **Форма вызова [`mbedtls_ssl_get_bytes_avail`](../../docs/core_catalog/bindings/net.lm2#L34700):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_bytes_avail(input_ssl)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_msg.c:5588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_msg.c&lang=ru#line-5588)

  Источник: [ssl_msg.c:5585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ssl_msg.c#L5585) · [ssl.h:4852](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4852)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6172b6075fb989a5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_ciphersuite`](../../docs/core_catalog/bindings/net.lm2#L34594)

  Вернуть имя текущего набора шифров

  **Результат:** string, содержащая имя набора шифров

  **Форма вызова [`mbedtls_ssl_get_ciphersuite`](../../docs/core_catalog/bindings/net.lm2#L34594):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_ciphersuite(input_ssl)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:3184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-3184)

  Источник: [ssl.h:4892](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4892) · [ssl.h:4899](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4899)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_2d5fd9f597860cbd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_ciphersuite_id`](../../docs/core_catalog/bindings/net.lm2#L32257)

  Вернуть ID набора шифров, связанного с данным именем.

  **Результат:** ID с набором шифров или 0, если не найден

  **Форма вызова [`mbedtls_ssl_get_ciphersuite_id`](../../docs/core_catalog/bindings/net.lm2#L32257):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_ciphersuite_id(input_ciphersuite_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_ciphersuites.c:1890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_ciphersuites.c&lang=ru#line-1890)

  Источник: [ssl.h:2043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2043) · [ssl.h:2051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2051)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_91a400a77cbc5c84).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_ciphersuite_id_from_ssl`](../../docs/core_catalog/bindings/net.lm2#L34619)

  Вернуть идентификатор текущего набора шифров

  **Результат:** идентификатор набора шифров

  **Форма вызова [`mbedtls_ssl_get_ciphersuite_id_from_ssl`](../../docs/core_catalog/bindings/net.lm2#L34619):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_ciphersuite_id_from_ssl(input_ssl)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:3175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-3175)

  Источник: [ssl.h:4883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4883) · [ssl.h:4890](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4890)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d35309cea96c41a1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_ciphersuite_name`](../../docs/core_catalog/bindings/net.lm2#L32278)

  Вернуть имя набора шифров, связанного с данным ID.

  **Результат:** string, содержащая имя набора шифров

  **Форма вызова [`mbedtls_ssl_get_ciphersuite_name`](../../docs/core_catalog/bindings/net.lm2#L32278):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_ciphersuite_name(input_ciphersuite_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_ciphersuites.c:1877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_ciphersuites.c&lang=ru#line-1877)

  Источник: [ssl.h:2033](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2033) · [ssl.h:2041](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2041)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_4ffa4f0e043501b9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_early_data_status`](../../docs/core_catalog/bindings/net.lm2#L34840)

  Получите статус переговоров об использовании ранних данных.

  **Результат:** #MBEDTLS_ERR_SSL_BAD_INPUT_DATA, если эта function вызывается со стороны сервера.

  #MBEDTLS_ERR_SSL_BAD_INPUT_DATA, если эта function вызывается до завершения рукопожатия.

  #MBEDTLS_SSL_EARLY_DATA_STATUS_NOT_INDICATED, если клиент не указал серверу использование ранних данных.

  #MBEDTLS_SSL_EARLY_DATA_STATUS_ACCEPTED, если клиент указал использование ранних данных и сервер их принял.

  #MBEDTLS_SSL_EARLY_DATA_STATUS_REJECTED, если клиент указал на использование ранних данных, но сервер отклонил их. В этой ситуации клиент может захотеть повторно отправить ранние данные, которые он, возможно, пытался отправить, вызвав mbedtls_ssl_write_early_data(), как обычные данные приложения после установления связи, вызвав mbedtls_ssl_write().

  **Форма вызова [`mbedtls_ssl_get_early_data_status`](../../docs/core_catalog/bindings/net.lm2#L34840):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_early_data_status(input_ssl)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls13_client.c:2347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls13_client.c&lang=ru#line-2347)

  Источник: [ssl.h:5565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5565) · [ssl.h:5591](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5591)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0100501611ea13cf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_own_cid`](../../docs/core_catalog/bindings/net.lm2#L34161)

  Получите информацию о нашем запросе на использование расширения CID в текущем соединении.

  **Результат:** `0` об успехе.
  Отрицательный error code в случае сбоя.

  **Форма вызова [`mbedtls_ssl_get_own_cid`](../../docs/core_catalog/bindings/net.lm2#L34161):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_own_cid(input_ssl input_enabled input_own_cid input_own_cid_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-132)

  Источник: [ssl.h:2434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2434) · [ssl.h:2463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2463)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d765d7283e12cfd7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_srtp_profile_as_string`](../../docs/core_catalog/bindings/net.lm2#L32728)

  **Форма вызова [`mbedtls_ssl_get_srtp_profile_as_string`](../../docs/core_catalog/bindings/net.lm2#L32728):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_srtp_profile_as_string(input_profile)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [ssl.h:4330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4330)

  Источник: [ssl.h:4330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4330)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_4dee9d12cbe5c8c2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_user_data_n`](../../docs/core_catalog/bindings/net.lm2#L34917)

  Получите пользовательские данные в context SSL как integer.

  **Результат:** Текущее значение пользовательских данных.

  **Форма вызова [`mbedtls_ssl_get_user_data_n`](../../docs/core_catalog/bindings/net.lm2#L34917):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_user_data_n(input_ssl)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [ssl.h:2969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2969)

  Источник: [ssl.h:2959](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2959) · [ssl.h:2969](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2969)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_5a1425638fdc2ff2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_user_data_p`](../../docs/core_catalog/bindings/net.lm2#L34906)

  Получите пользовательские данные в context SSL в виде pointer.

  **Результат:** Текущее значение пользовательских данных.

  **Форма вызова [`mbedtls_ssl_get_user_data_p`](../../docs/core_catalog/bindings/net.lm2#L34906):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_user_data_p(input_ssl)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [ssl.h:2953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2953)

  Источник: [ssl.h:2943](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2943) · [ssl.h:2953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2953)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3da6c841da593ff3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_version`](../../docs/core_catalog/bindings/net.lm2#L34601)

  Вернуть текущую версию TLS

  **Результат:** string, содержащая версию TLS

  **Форма вызова [`mbedtls_ssl_get_version`](../../docs/core_catalog/bindings/net.lm2#L34601):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_version(input_ssl)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:3193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-3193)

  Источник: [ssl.h:4919](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4919) · [ssl.h:4926](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4926)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_02859286543d80c9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_version_number`](../../docs/core_catalog/bindings/net.lm2#L34651)

  Возвращает версию протокола (D)TLS, согласованную в данном соединении.

  **Результат:** Согласованная версия протокола.

  **Форма вызова [`mbedtls_ssl_get_version_number`](../../docs/core_catalog/bindings/net.lm2#L34651):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_version_number(input_ssl)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [ssl.h:4913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4913)

  Источник: [ssl.h:4902](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4902) · [ssl.h:4913](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4913)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3c1138d6a45cb1bb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `conf`, `ssl`, `endpoint`, `transport`, `preset` | Config_defaults заполняет конфигурацию по роли, транспорту и набору стандартных настроек; setup связывает инициализированный ssl с conf. |
| `n`, `p`, `ctx` | n/p задаёт пользовательское число или указатель у конфигурации/соединения. В set_async_operation_data ctx — состояние операции; в cookie-функциях ctx — контекст DTLS cookie. |
| `f_rng`, `p_rng`, `delay` | Cookie_setup получает генератор случайных байтов и его состояние. delay — срок cookie: секунды при наличии времени, иначе число выданных cookie; 0 отключает истечение. |
| `p_bio`, `f_send`, `f_recv`, `f_recv_timeout`, `p_timer`, `f_set_timer`, `f_get_timer` | Транспортные обработчики отправляют/принимают зашифрованные данные с p_bio; обработчики таймера обслуживают тайм-ауты DTLS с p_timer. |
| `enable`, `own_cid`, `own_cid_len`, `info`, `ilen`, `allow_packing`, `mtu` | enable и own_cid задают собственный CID. info/ilen — идентификатор транспорта клиента для DTLS cookie. allow_packing разрешает упаковку записей, mtu ограничивает размер датаграммы в байтах. |
| `ca_chain`, `ca_crl`, `crt`, `pw`, `pw_len`, `pwd` | Для текущего handshake задаются цепочка доверия/CRL и подсказки CA. EC-JPAKE получает пароль pw длиной pw_len байтов либо идентификатор непрозрачного ключа pwd. |

- [`net\tls\mbedtls_ssl_conf_set_user_data_n`](../../docs/core_catalog/bindings/net.lm2#L33790)

  Задайте для пользовательских данных в конфигурации SSL integer.

  **Форма вызова [`mbedtls_ssl_conf_set_user_data_n`](../../docs/core_catalog/bindings/net.lm2#L33790):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_set_user_data_n(input_conf input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [ssl.h:2873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2873)

  Источник: [ssl.h:2866](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2866) · [ssl.h:2873](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2873)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ab04621720bcbf2c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_set_user_data_p`](../../docs/core_catalog/bindings/net.lm2#L33475)

  Установите пользовательские данные в конфигурации SSL в pointer.

  **Форма вызова [`mbedtls_ssl_conf_set_user_data_p`](../../docs/core_catalog/bindings/net.lm2#L33475):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_set_user_data_p(input_conf input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [ssl.h:2859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2859)

  Источник: [ssl.h:2849](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2849) · [ssl.h:2859](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2859)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_27e770f665a69aae).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_config_defaults`](../../docs/core_catalog/bindings/net.lm2#L33335)

  Загрузите разумные значения конфигурации по умолчанию SSL. (Сначала вам необходимо вызвать mbedtls_ssl_config_init().)

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_XXX_ALLOC_FAILED в случае ошибки memory allocation.

  **Форма вызова [`mbedtls_ssl_config_defaults`](../../docs/core_catalog/bindings/net.lm2#L33335):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_config_defaults(input_conf input_endpoint input_transport input_preset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:5927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-5927)

  Источник: [ssl_tls.c:5924](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ssl_tls.c#L5924) · [ssl.h:5784](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5784)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c557f7a29541c419).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_cookie_set_timeout`](../../docs/core_catalog/bindings/net.lm2#L34430)

  Установить задержку истечения срока действия файлов cookie (по умолчанию MBEDTLS_SSL_COOKIE_TIMEOUT).

  **Форма вызова [`mbedtls_ssl_cookie_set_timeout`](../../docs/core_catalog/bindings/net.lm2#L34430):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_cookie_set_timeout(input_ctx input_delay)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_cookie.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_cookie.c&lang=ru#line-80)

  Источник: [ssl_cookie.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_cookie.h#L76) · [ssl_cookie.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_cookie.h#L85)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ff3bc3e9556d562f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_cookie_setup`](../../docs/core_catalog/bindings/net.lm2#L34417)

  Настройка context cookie (генерация ключей)

  **Форма вызова [`mbedtls_ssl_cookie_setup`](../../docs/core_catalog/bindings/net.lm2#L34417):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_cookie_setup(input_ctx input_f_rng input_p_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_cookie.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_cookie.c&lang=ru#line-104)

  Источник: [ssl_cookie.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_cookie.h#L69) · [ssl_cookie.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_cookie.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_52882d721535dfaa).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_async_operation_data`](../../docs/core_catalog/bindings/net.lm2#L34023)

  Получите пользовательский context асинхронной операции.

  **Форма вызова [`mbedtls_ssl_set_async_operation_data`](../../docs/core_catalog/bindings/net.lm2#L34023):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_async_operation_data(input_ssl input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:3150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-3150)

  Источник: [ssl.h:3039](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3039) · [ssl.h:3050](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3050)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_edfb86301c55ae30).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_bio`](../../docs/core_catalog/bindings/net.lm2#L34052)

  Установите базовые callback BIO для записи, чтения и чтения с timeout.

  **Форма вызова [`mbedtls_ssl_set_bio`](../../docs/core_catalog/bindings/net.lm2#L34052):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_bio(input_ssl input_p_bio input_f_send input_f_recv input_f_recv_timeout)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:1700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1700)

  Источник: [ssl.h:2304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2304) · [ssl.h:2334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2334)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_1d272ce0b9947dce).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_cid`](../../docs/core_catalog/bindings/net.lm2#L33966)

  Настройте использование расширения Connection ID (CID)  при последующих рукопожатиях.

  **Результат:** `0` об успехе. В этом случае конфигурация CID применяется к последующим подтверждениям связи.
  Отрицательный error code в случае сбоя.

  **Форма вызова [`mbedtls_ssl_set_cid`](../../docs/core_catalog/bindings/net.lm2#L33966):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_cid(input_ssl input_enable input_own_cid input_own_cid_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-100)

  Источник: [ssl.h:2345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2345) · [ssl.h:2429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2429)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_14165147fe78d4fd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_client_transport_id`](../../docs/core_catalog/bindings/net.lm2#L33900)

  Установите идентификационную информацию транспортного уровня клиента. (Только сервер. Только DTLS.)

  **Результат:** 0 в случае успеха, MBEDTLS_ERR_SSL_BAD_INPUT_DATA, если используется на клиенте, MBEDTLS_ERR_SSL_ALLOC_FAILED, если недостаточно memory.

  **Форма вызова [`mbedtls_ssl_set_client_transport_id`](../../docs/core_catalog/bindings/net.lm2#L33900):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_client_transport_id(input_ssl input_info input_ilen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls12_server.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls12_server.c&lang=ru#line-48)

  Источник: [ssl.h:3123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3123) · [ssl.h:3142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3142)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f7a52eaa387f3e70).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_datagram_packing`](../../docs/core_catalog/bindings/net.lm2#L34375)

  Разрешить или запретить упаковку нескольких record рукопожатия в одну datagram.

  **Форма вызова [`mbedtls_ssl_set_datagram_packing`](../../docs/core_catalog/bindings/net.lm2#L34375):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_datagram_packing(input_ssl input_allow_packing)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:1655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1655)

  Источник: [ssl.h:3194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3194) · [ssl.h:3222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3222)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6d2a68c5d8606f29).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_hs_ca_chain`](../../docs/core_catalog/bindings/net.lm2#L34205)

  Установите данные, необходимые для проверки сертификата узла для текущего рукопожатия.

  **Форма вызова [`mbedtls_ssl_set_hs_ca_chain`](../../docs/core_catalog/bindings/net.lm2#L34205):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_hs_ca_chain(input_ssl input_ca_chain input_ca_crl)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:1941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1941)

  Источник: [ssl.h:4189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4189) · [ssl.h:4200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4200)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_a0da4bfe23e3516c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_hs_dn_hints`](../../docs/core_catalog/bindings/net.lm2#L34115)

  Установите подсказки DN, отправляемые клиенту в сообщении CertificateRequest.

  **Форма вызова [`mbedtls_ssl_set_hs_dn_hints`](../../docs/core_catalog/bindings/net.lm2#L34115):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_hs_dn_hints(input_ssl input_crt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:1950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1950)

  Источник: [ssl.h:4205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4205) · [ssl.h:4215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4215)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_66000048fce30246).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_hs_ecjpake_password`](../../docs/core_catalog/bindings/net.lm2#L33930)

  Установите пароль EC J-PAKE для текущего рукопожатия.

  **Результат:** 0 в случае успеха или отрицательный error code.

  **Форма вызова [`mbedtls_ssl_set_hs_ecjpake_password`](../../docs/core_catalog/bindings/net.lm2#L33930):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_hs_ecjpake_password(input_ssl input_pw input_pw_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [ssl_tls.c:2034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-2034) · [ssl_tls.c:2093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-2093)

  Источник: [ssl.h:4261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4261) · [ssl.h:4279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4279)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7123b2f4605509cb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_hs_ecjpake_password_opaque`](../../docs/core_catalog/bindings/net.lm2#L34010)

  Установите непрозрачный пароль EC J-PAKE для текущего рукопожатия.

  **Результат:** 0 в случае успеха или отрицательный error code.

  **Форма вызова [`mbedtls_ssl_set_hs_ecjpake_password_opaque`](../../docs/core_catalog/bindings/net.lm2#L34010):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_hs_ecjpake_password_opaque(input_ssl input_pwd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:2071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-2071)

  Источник: [ssl.h:4283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4283) · [ssl.h:4297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4297)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_696d0506754a164e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_mtu`](../../docs/core_catalog/bindings/net.lm2#L34390)

  Установите максимальную транспортную единицу (MTU). Специальное значение: 0 означает «не установлено» (без ограничений). Это представляет собой максимальный размер payload datagram, обрабатываемой транспортным уровнем (обычно UDP), определяемый сетевым каналом и stack. На практике это контролирует датаграмму максимального размера, которую уровень DTLS будет передавать callback f_send(), установленному с помощью `mbedtls_ssl_set_bio`().

  **Форма вызова [`mbedtls_ssl_set_mtu`](../../docs/core_catalog/bindings/net.lm2#L34390):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_mtu(input_ssl input_mtu)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:1713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1713)

  Источник: [ssl.h:2512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2512) · [ssl.h:2551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2551)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f06cf9086c412951).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_timer_cb`](../../docs/core_catalog/bindings/net.lm2#L34068)

  Установите callback таймера (обязательно для DTLS.)

  **Форма вызова [`mbedtls_ssl_set_timer_cb`](../../docs/core_catalog/bindings/net.lm2#L34068):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_timer_cb(input_ssl input_p_timer input_f_set_timer input_f_get_timer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:1724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1724)

  Источник: [ssl.h:2644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2644) · [ssl.h:2664](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2664)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_5190f7ba22d80092).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_user_data_n`](../../docs/core_catalog/bindings/net.lm2#L34402)

  Установите для пользовательских данных в context SSL integer.

  **Форма вызова [`mbedtls_ssl_set_user_data_n`](../../docs/core_catalog/bindings/net.lm2#L34402):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_user_data_n(input_ssl input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [ssl.h:2936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2936)

  Источник: [ssl.h:2929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2929) · [ssl.h:2936](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2936)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ce7b1bebd0defa8d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_user_data_p`](../../docs/core_catalog/bindings/net.lm2#L34034)

  Установите пользовательские данные в context SSL в pointer.

  **Форма вызова [`mbedtls_ssl_set_user_data_p`](../../docs/core_catalog/bindings/net.lm2#L34034):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_user_data_p(input_ssl input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [ssl.h:2922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2922)

  Источник: [ssl.h:2912](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2912) · [ssl.h:2922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2922)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_69508b38a00b7247).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_setup`](../../docs/core_catalog/bindings/net.lm2#L34082)

  Настройте context SSL для использования.

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_SSL_ALLOC_FAILED, если memory allocation не удалось.

  **Форма вызова [`mbedtls_ssl_setup`](../../docs/core_catalog/bindings/net.lm2#L34082):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_setup(input_ssl input_conf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:1384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1384)

  Источник: [ssl_tls.c:1380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ssl_tls.c#L1380) · [ssl.h:2062](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2062)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_00457f07f7cc4342).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

`conf`, `ctx` и `ssl` — соответственно конфигурация TLS, контекст cookie и соединение. Соответствующая free-функция освобождает принадлежащие им ресурсы.

- [`net\tls\mbedtls_ssl_config_free`](../../docs/core_catalog/bindings/net.lm2#L34795)

  Освободите context конфигурации SSL.

  **Форма вызова [`mbedtls_ssl_config_free`](../../docs/core_catalog/bindings/net.lm2#L34795):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_config_free(input_conf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:6156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-6156)

  Источник: [ssl_tls.c:6153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ssl_tls.c#L6153) · [ssl.h:5802](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5802)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_322be2c7778cc2f9).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_cookie_free`](../../docs/core_catalog/bindings/net.lm2#L34942)

  Бесплатный context файлов cookie

  **Форма вызова [`mbedtls_ssl_cookie_free`](../../docs/core_catalog/bindings/net.lm2#L34942):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_cookie_free(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_cookie.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_cookie.c&lang=ru#line-85)

  Источник: [ssl_cookie.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_cookie.h#L87) · [ssl_cookie.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_cookie.h#L90)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_46d14b012a9b2b06).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_free`](../../docs/core_catalog/bindings/net.lm2#L34926)

  Бесплатные элементы, на которые имеются ссылки, в context SSL и очистка memory.

  **Форма вызова [`mbedtls_ssl_free`](../../docs/core_catalog/bindings/net.lm2#L34926):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_free(input_ssl)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:5616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-5616)

  Источник: [ssl_tls.c:5613](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ssl_tls.c#L5613) · [ssl.h:5596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5596)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_144d5377e6f3d506).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

`conf`, `ctx` и `ssl` — выделенные вызывающим структуры конфигурации, cookie и соединения. Init подготавливает их перед дальнейшей настройкой и использованием.

- [`net\tls\mbedtls_ssl_config_init`](../../docs/core_catalog/bindings/net.lm2#L34802)

  Инициализируйте context конфигурации SSL. Просто подготавливает context для mbedtls_ssl_config_defaults() или mbedtls_ssl_config_free().

  **Форма вызова [`mbedtls_ssl_config_init`](../../docs/core_catalog/bindings/net.lm2#L34802):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_config_init(input_conf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:5691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-5691)

  Источник: [ssl_tls.c:5688](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ssl_tls.c#L5688) · [ssl.h:5772](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5772)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_35bc1a3d2b1a0f1a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_cookie_init`](../../docs/core_catalog/bindings/net.lm2#L34948)

  Инициализировать context cookie

  **Форма вызова [`mbedtls_ssl_cookie_init`](../../docs/core_catalog/bindings/net.lm2#L34948):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_cookie_init(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_cookie.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_cookie.c&lang=ru#line-61)

  Источник: [ssl_cookie.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ssl_cookie.c#L55) · [ssl_cookie.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_cookie.h#L64)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_1320d2d257c02851).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_init`](../../docs/core_catalog/bindings/net.lm2#L34932)

  Инициализировать context SSL. Просто подготавливает context для mbedtls_ssl_setup() или mbedtls_ssl_free().

  **Форма вызова [`mbedtls_ssl_init`](../../docs/core_catalog/bindings/net.lm2#L34932):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_init(input_ssl)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:1316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1316)

  Источник: [ssl_tls.c:1313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ssl_tls.c#L1313) · [ssl.h:2053](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2053)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3b844e25a57e75b7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

<a id="purpose-identity"></a>
## Сертификаты и проверка узла

Доверенные сертификаты и ожидаемое имя узла задают требования к удалённой стороне.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `ssl`, `info` | ssl — проверяемое соединение; запросы возвращают имя узла, сертификат партнёра или флаги проверки. info выбирает набор шифров для получения длины ключа в битах. |
| `name_len`, `enabled`, `peer_cid`, `peer_cid_len` | Get_hs_sni возвращает байты имени SNI и записывает длину в name_len. Get_peer_cid заполняет признак enabled, буфер peer_cid и его длину; ёмкость буфера — MBEDTLS_SSL_CID_OUT_LEN_MAX. |

- [`net\tls\mbedtls_ssl_ciphersuite_get_cipher_key_bitlen`](../../docs/core_catalog/bindings/net.lm2#L34551)

  **Форма вызова [`mbedtls_ssl_ciphersuite_get_cipher_key_bitlen`](../../docs/core_catalog/bindings/net.lm2#L34551):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_ciphersuite_get_cipher_key_bitlen(input_info)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_ciphersuites.c:1903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_ciphersuites.c&lang=ru#line-1903)

  Источник: [ssl_ciphersuites.h:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_ciphersuites.h#L476)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c2247abdfd7ddbcf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_hostname`](../../docs/core_catalog/bindings/net.lm2#L34815)

  Получите имя хоста, сверенное с полученным сертификатом сервера. Он также используется для установки расширения ServerName TLS, если это расширение включено. (только на стороне клиента)

  **Результат:** константный pointer на значение имени хоста

  **Форма вызова [`mbedtls_ssl_get_hostname`](../../docs/core_catalog/bindings/net.lm2#L34815):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_hostname(input_ssl)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [ssl.h:4142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4142)

  Источник: [ssl.h:4132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4132) · [ssl.h:4142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4142)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_614fe4d72c306c5e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_hs_sni`](../../docs/core_catalog/bindings/net.lm2#L34224)

  Получите значение расширения SNI для текущего рукопожатия. Доступно в `f_cert_cb` для `mbedtls_ssl_conf_cert_cb`(). Это то же значение, которое передается в callback `f_sni` для mbedtls_ssl_conf_sni() и может использоваться вместо mbedtls_ssl_conf_sni().

  **Результат:** const pointer на значение расширения SNI.
  - значение действительно только при вызове в `f_cert_cb`, зарегистрированном с помощью `mbedtls_ssl_conf_cert_cb`().
  - значение NULL, если расширение SNI отсутствует.
  - значение не заканчивается '\0'. Используйте `name_len` для длины.
  - ценность не должна быть освобождена.

  **Форма вызова [`mbedtls_ssl_get_hs_sni`](../../docs/core_catalog/bindings/net.lm2#L34224):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_hs_sni(input_ssl input_name_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:1926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1926)

  Источник: [ssl.h:4149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4149) · [ssl.h:4167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4167)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7db9d97f32407e0e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_peer_cert`](../../docs/core_catalog/bindings/net.lm2#L34689)

  Верните сертификат узла из текущего соединения.

  **Результат:** Текущий сертификат узла, если он доступен.
  Возвращенный сертификат принадлежит context SSL и действителен только до следующего вызова SSL API.
  `NULL` , если сертификат узла недоступен. Это может быть связано с тем, что выбранный набор шифров не использует CRT (например, наборы шифров на основе PSK) или потому, что
  #MBEDTLS_SSL_KEEP_PEER_CERTIFICATE отключен, что позволяет stack освободить CRT узла для экономии memory.

  **Форма вызова [`mbedtls_ssl_get_peer_cert`](../../docs/core_catalog/bindings/net.lm2#L34689):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_peer_cert(input_ssl)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:3407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-3407)

  Источник: [ssl.h:4986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4986) · [ssl.h:5016](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5016)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_759374ca3404d3ea).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_peer_cid`](../../docs/core_catalog/bindings/net.lm2#L34138)

  Получите информацию об использовании расширения CID в текущем соединении.

  **Результат:** `0` об успехе.
  Отрицательный error code в случае сбоя.

  **Форма вызова [`mbedtls_ssl_get_peer_cid`](../../docs/core_catalog/bindings/net.lm2#L34138):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_peer_cid(input_ssl input_enabled input_peer_cid input_peer_cid_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-162)

  Источник: [ssl.h:2468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2468) · [ssl.h:2505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2505)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d25abd9b26373505).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_verify_result`](../../docs/core_catalog/bindings/net.lm2#L34713)

  Вернуть результат проверки сертификата

  **Результат:** `0`, если проверка сертификата прошла успешно.
  \c -1u, если результат недоступен. Это может произойти, например. если рукопожатие прерывается раньше времени или callback проверки возвратил фатальную ошибку.
  Побитовая комбинация flag сбоя `MBEDTLS_X509_BADCERT_XXX` и `MBEDTLS_X509_BADCRL_XXX`; см. x509.h.

  **Форма вызова [`mbedtls_ssl_get_verify_result`](../../docs/core_catalog/bindings/net.lm2#L34713):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_verify_result(input_ssl)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:3162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-3162)

  Источник: [ssl_tls.c:3159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ssl_tls.c#L3159) · [ssl.h:4869](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4869)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_2d3b708c51367862).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `conf`, `ssl`, `authmode`, `profile`, `cert_req_ca_list`, `own_cert`, `pk_key`, `kex_modes` | conf/ssl выбирает конфигурацию или соединение. authmode задаёт обязательность проверки сертификата; profile ограничивает допустимые сертификаты, cert_req_ca_list включает список CA. own_cert/pk_key — собственный сертификат и ключ; kex_modes — режимы обмена TLS 1.3. |
| `psk`, `psk_len`, `psk_identity`, `psk_identity_len` | PSK и его идентификатор передаются как байты с длинами; в conf_psk_opaque psk — идентификатор ключа PSA вместо адреса байтов. |
| `f_cert_cb`, `f_psk`, `p_psk`, `f_sni`, `p_sni`, `f_vrfy`, `p_vrfy` | Обработчики выбирают сертификат, PSK по идентификатору, настройки по SNI и результат проверки; p_psk/p_sni/p_vrfy содержат пользовательское состояние. |
| `out`, `key_len`, `label`, `label_len`, `context`, `context_len`, `use_context` | Export_keying_material записывает key_len байтов в out. Метка label с длиной отделяет назначение ключа; use_context включает дополнительные context/context_len. |

- [`net\tls\mbedtls_ssl_conf_authmode`](../../docs/core_catalog/bindings/net.lm2#L33173)

  Установите режим проверки сертификата. По умолчанию: NONE на сервере, REQUIRED на клиенте.

  **Форма вызова [`mbedtls_ssl_conf_authmode`](../../docs/core_catalog/bindings/net.lm2#L33173):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_authmode(input_conf input_authmode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:1669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1669)

  Источник: [ssl.h:2145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2145) · [ssl.h:2171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2171)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3b6825a8d9244aae).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_cert_cb`](../../docs/core_catalog/bindings/net.lm2#L33406)

  Установите callback выбора сертификата (только на стороне сервера).

  **Форма вызова [`mbedtls_ssl_conf_cert_cb`](../../docs/core_catalog/bindings/net.lm2#L33406):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_cert_cb(input_conf input_f_cert_cb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [ssl.h:2680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2680)

  Источник: [ssl.h:2670](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2670) · [ssl.h:2680](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2680)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8770af14e4ebc429).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_cert_profile`](../../docs/core_catalog/bindings/net.lm2#L33548)

  Установите профиль безопасности X.509, используемый для проверки.

  **Форма вызова [`mbedtls_ssl_conf_cert_profile`](../../docs/core_catalog/bindings/net.lm2#L33548):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_cert_profile(input_conf input_profile)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:1832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1832)

  Источник: [ssl.h:3592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3592) · [ssl.h:3602](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3602)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_2a830d4dc1a740bb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_cert_req_ca_list`](../../docs/core_catalog/bindings/net.lm2#L32971)

  Отправлять ли список приемлемых центров сертификации в сообщениях CertificateRequest. (По умолчанию: отправить)

  **Форма вызова [`mbedtls_ssl_conf_cert_req_ca_list`](../../docs/core_catalog/bindings/net.lm2#L32971):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_cert_req_ca_list(input_conf input_cert_req_ca_list)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:3011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-3011)

  Источник: [ssl.h:4554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4554) · [ssl.h:4563](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4563)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_cc996aa48e9e86b8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_own_cert`](../../docs/core_catalog/bindings/net.lm2#L33652)

  Установите собственную цепочку сертификатов и private key.

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_SSL_ALLOC_FAILED

  **Форма вызова [`mbedtls_ssl_conf_own_cert`](../../docs/core_catalog/bindings/net.lm2#L33652):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_own_cert(input_conf input_own_cert input_pk_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:1887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1887)

  Источник: [ssl.h:3697](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3697) · [ssl.h:3733](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3733)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d7a6fe34ea72de88).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_psk`](../../docs/core_catalog/bindings/net.lm2#L33118)

  Настройте предварительно общие ключи (PSK) и их идентификаторы для использования в наборах шифров на основе PSK.

  **Результат:** `0` в случае успеха.
  #MBEDTLS_ERR_SSL_FEATURE_UNAVAILABLE, если больше PSK настроить невозможно. В этом случае старые PSK(s) остаются нетронутыми.
  Еще один отрицательный error code при других видах сбоев.

  **Форма вызова [`mbedtls_ssl_conf_psk`](../../docs/core_catalog/bindings/net.lm2#L33118):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_psk(input_conf input_psk input_psk_len input_psk_identity input_psk_identity_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:2196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-2196)

  Источник: [ssl.h:3739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3739) · [ssl.h:3771](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3771)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_22dd9c17076d8f0b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_psk_cb`](../../docs/core_catalog/bindings/net.lm2#L33364)

  Установите callback PSK (только на стороне сервера).

  **Форма вызова [`mbedtls_ssl_conf_psk_cb`](../../docs/core_catalog/bindings/net.lm2#L33364):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_psk_cb(input_conf input_f_psk input_p_psk)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:2362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-2362)

  Источник: [ssl.h:3864](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3864) · [ssl.h:3902](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3902)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_cf25b9a938aa3ce6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_psk_opaque`](../../docs/core_catalog/bindings/net.lm2#L33449)

  Настройте один или несколько непрозрачных предварительных общих ключей (PSK) и их идентификаторы для использования в наборах шифров на основе PSK.

  **Результат:** `0` в случае успеха.
  #MBEDTLS_ERR_SSL_FEATURE_UNAVAILABLE, если больше PSK настроить невозможно. В этом случае старые PSK(s) остаются нетронутыми.
  Еще один отрицательный error code при других видах сбоев.

  **Форма вызова [`mbedtls_ssl_conf_psk_opaque`](../../docs/core_catalog/bindings/net.lm2#L33449):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_psk_opaque(input_conf input_psk input_psk_identity input_psk_identity_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:2319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-2319)

  Источник: [ssl.h:3776](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3776) · [ssl.h:3813](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3813)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_86cda8e0f50add2e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_sni`](../../docs/core_catalog/bindings/net.lm2#L33378)

  Установите callback расширения ServerName TLS на стороне сервера (необязательно, только на стороне сервера).

  **Форма вызова [`mbedtls_ssl_conf_sni`](../../docs/core_catalog/bindings/net.lm2#L33378):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_sni(input_conf input_f_sni input_p_sni)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:2884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-2884)

  Источник: [ssl.h:4232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4232) · [ssl.h:4254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4254)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_191de635002098c2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_tls13_key_exchange_modes`](../../docs/core_catalog/bindings/net.lm2#L33040)

  Установите поддерживаемые режимы key exchange для подключений TLS 1.3 .

  **Форма вызова [`mbedtls_ssl_conf_tls13_key_exchange_modes`](../../docs/core_catalog/bindings/net.lm2#L33040):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_tls13_key_exchange_modes(input_conf input_kex_modes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:1807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1807)

  Источник: [ssl.h:3506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3506) · [ssl.h:3548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3548)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_521d96346ac7d9fd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_verify`](../../docs/core_catalog/bindings/net.lm2#L33393)

  Установите callback для проверки (необязательно).

  **Форма вызова [`mbedtls_ssl_conf_verify`](../../docs/core_catalog/bindings/net.lm2#L33393):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_verify(input_conf input_f_vrfy input_p_vrfy)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:1675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1675)

  Источник: [ssl.h:2235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2235) · [ssl.h:2250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2250)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_4b40080bc0605811).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_export_keying_material`](../../docs/core_catalog/bindings/net.lm2#L34344)

  TLS-Exporter для получения общих симметричных ключей между сервером и клиентом.

  **Результат:** 0 об успехе.
  MBEDTLS_ERR_SSL_BAD_INPUT_DATA, если рукопожатие еще не завершено.
  Ошибка, специфичная для SSL, при сбое.

  **Форма вызова [`mbedtls_ssl_export_keying_material`](../../docs/core_catalog/bindings/net.lm2#L34344):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_export_keying_material(input_ssl input_out input_key_len input_label input_label_len input_context input_context_len input_use_context)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:10190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-10190)

  Источник: [ssl.h:5855](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5855) · [ssl.h:5877](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5877)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_51321357f28e9167).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `ssl`, `hostname`, `authmode`, `own_cert`, `pk_key` | Настройки относятся к одному соединению или текущему handshake: hostname задаёт имя узла, authmode — режим проверки, own_cert/pk_key — сертификат с ключом. |
| `psk`, `psk_len` | Set_hs_psk получает psk_len байтов секрета; set_hs_psk_opaque получает идентификатор ключа PSA в psk. |
| `f_export_keys`, `p_export_keys`, `f_vrfy`, `p_vrfy` | Обработчик экспорта ключей и обработчик проверки получают соответствующее пользовательское состояние. |

- [`net\tls\mbedtls_ssl_set_export_keys_cb`](../../docs/core_catalog/bindings/net.lm2#L34175)

  Настройте callback экспорта ключа. (По умолчанию: нет.)

  **Форма вызова [`mbedtls_ssl_set_export_keys_cb`](../../docs/core_catalog/bindings/net.lm2#L34175):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_export_keys_cb(input_ssl input_f_export_keys input_p_export_keys)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:3112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-3112)

  Источник: [ssl.h:2827](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2827) · [ssl.h:2845](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2845)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_bb1d0c75f781b9a2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_hostname`](../../docs/core_catalog/bindings/net.lm2#L33808)

  Установите или сбросьте имя хоста, чтобы сверить его с полученным сертификатом узла. На клиенте это также устанавливает расширение ServerName TLS, если это расширение включено. На клиенте TLS 1.3  это также устанавливает имя сервера в билете возобновления сеанса, если эта функция включена.

  **Результат:** 0 в случае успеха, #MBEDTLS_ERR_SSL_ALLOC_FAILED в случае ошибки выделения, #MBEDTLS_ERR_SSL_BAD_INPUT_DATA в случае слишком длинного имени хоста.

  Имя хоста устанавливается на то, которое указано в случае успеха (очищается при NULL). При ошибке выделения имя хоста очищается.
  При слишком длинном сбое ввода старое имя хоста не изменяется.

  **Форма вызова [`mbedtls_ssl_set_hostname`](../../docs/core_catalog/bindings/net.lm2#L33808):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_hostname(input_ssl input_hostname)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:2839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-2839)

  Источник: [ssl.h:4099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4099) · [ssl.h:4130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4130)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ef3fc7f8e0868f6a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_hs_authmode`](../../docs/core_catalog/bindings/net.lm2#L33942)

  Установите режим авторизации для текущего рукопожатия.

  **Форма вызова [`mbedtls_ssl_set_hs_authmode`](../../docs/core_catalog/bindings/net.lm2#L33942):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_hs_authmode(input_ssl input_authmode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:1957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1957)

  Источник: [ssl.h:4219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4219) · [ssl.h:4229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4229)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d4dce6d4da36ff3e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_hs_own_cert`](../../docs/core_catalog/bindings/net.lm2#L34191)

  Установите собственный сертификат и ключ для текущего рукопожатия

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_SSL_ALLOC_FAILED

  **Форма вызова [`mbedtls_ssl_set_hs_own_cert`](../../docs/core_catalog/bindings/net.lm2#L34191):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_hs_own_cert(input_ssl input_own_cert input_pk_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:1933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1933)

  Источник: [ssl.h:4170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4170) · [ssl.h:4185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4185)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_07c08b398ed5ed70).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_hs_psk`](../../docs/core_catalog/bindings/net.lm2#L33915)

  Установите общий ключ (PSK) для текущего рукопожатия.

  **Результат:** `0` в случае успеха.
  error code `MBEDTLS_ERR_SSL_XXX` при сбое.

  **Форма вызова [`mbedtls_ssl_set_hs_psk`](../../docs/core_catalog/bindings/net.lm2#L33915):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_hs_psk(input_ssl input_psk input_psk_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:2255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-2255)

  Источник: [ssl.h:3819](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3819) · [ssl.h:3835](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3835)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7c703521245ac206).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_hs_psk_opaque`](../../docs/core_catalog/bindings/net.lm2#L33997)

  Установите непрозрачный общий ключ (PSK) для текущего рукопожатия.

  **Результат:** `0` в случае успеха.
  error code `MBEDTLS_ERR_SSL_XXX` при сбое.

  **Форма вызова [`mbedtls_ssl_set_hs_psk_opaque`](../../docs/core_catalog/bindings/net.lm2#L33997):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_hs_psk_opaque(input_ssl input_psk)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:2347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-2347)

  Источник: [ssl.h:3839](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3839) · [ssl.h:3859](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3859)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_fd684eab918b6822).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_verify`](../../docs/core_catalog/bindings/net.lm2#L33981)

  Установите callback для проверки конкретного соединения (optional).

  **Форма вызова [`mbedtls_ssl_set_verify`](../../docs/core_catalog/bindings/net.lm2#L33981):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_verify(input_ssl input_f_vrfy input_p_vrfy)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:1965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1965)

  Источник: [ssl.h:2555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2555) · [ssl.h:2573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2573)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_de0a20a80d83050f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

<a id="purpose-handshake"></a>
## Установление защищённого соединения

Handshake согласует параметры и проверяет стороны; его продолжают по запросам чтения или записи транспорта.

| Аргументы | Назначение и применение |
| --- | --- |
| `conf`, `ssl` | conf задаёт правила согласования; ssl хранит ход handshake/renegotiation. Handshake_step выполняет один шаг, is_handshake_over проверяет завершение. |
| `min`, `max`, `allow_legacy`, `renegotiation`, `max_records`, `period` | min/max — границы тайм-аута DTLS в миллисекундах. Флаги управляют повторным согласованием; max_records ограничивает ожидание реакции партнёра. period — порог счётчика записей как 64-битное число в big-endian, не интервал времени. |
| `dtls_srtp_info` | Выходная структура с согласованным профилем DTLS-SRTP и связанными параметрами. |

- [`net\tls\mbedtls_ssl_conf_handshake_timeout`](../../docs/core_catalog/bindings/net.lm2#L33778)

  Установите значения timeout повторной передачи для подтверждения связи DTLS. (Только для DTLS, на TLS это не влияет.)

  **Форма вызова [`mbedtls_ssl_conf_handshake_timeout`](../../docs/core_catalog/bindings/net.lm2#L33778):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_handshake_timeout(input_conf input_min input_max)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:1661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1661)

  Источник: [ssl.h:3225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3225) · [ssl.h:3256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3256)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_5cce765a69ec5b16).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_legacy_renegotiation`](../../docs/core_catalog/bindings/net.lm2#L33158)

  Предотвратите или разрешите пересмотр устаревших условий. (По умолчанию: MBEDTLS_SSL_LEGACY_NO_RENEGOTIATION)

  **Форма вызова [`mbedtls_ssl_conf_legacy_renegotiation`](../../docs/core_catalog/bindings/net.lm2#L33158):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_legacy_renegotiation(input_conf input_allow_legacy)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:3046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-3046)

  Источник: [ssl.h:4714](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4714) · [ssl.h:4741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4741)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_557c9f02c85d8a28).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_renegotiation`](../../docs/core_catalog/bindings/net.lm2#L33242)

  Включить/отключить поддержку повторного согласования для соединения, инициированного узлом (по умолчанию: MBEDTLS_SSL_RENEGOTIATION_DISABLED)

  **Форма вызова [`mbedtls_ssl_conf_renegotiation`](../../docs/core_catalog/bindings/net.lm2#L33242):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_renegotiation(input_conf input_renegotiation)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:3052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-3052)

  Источник: [ssl.h:4694](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4694) · [ssl.h:4711](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4711)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_46fe76af87eaed95).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_renegotiation_enforced`](../../docs/core_catalog/bindings/net.lm2#L33216)

  Принудительно выполнять запросы на повторное согласование. (По умолчанию: принудительно, max_records = 16)

  **Форма вызова [`mbedtls_ssl_conf_renegotiation_enforced`](../../docs/core_catalog/bindings/net.lm2#L33216):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_renegotiation_enforced(input_conf input_max_records)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:3057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-3057)

  Источник: [ssl.h:4744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4744) · [ssl.h:4781](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4781)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_45c988ea5d84160b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_renegotiation_period`](../../docs/core_catalog/bindings/net.lm2#L33077)

  Установите порог счетчика record для периодического повторного согласования. (По умолчанию: 2^48 - 1)

  **Форма вызова [`mbedtls_ssl_conf_renegotiation_period`](../../docs/core_catalog/bindings/net.lm2#L33077):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_renegotiation_period(input_conf input_period)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:3062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-3062)

  Источник: [ssl.h:4783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4783) · [ssl.h:4808](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4808)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_4e0fca0091589b19).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_dtls_srtp_negotiation_result`](../../docs/core_catalog/bindings/net.lm2#L32894)

  Получите согласованную информацию DTLS-SRTP : профиль защиты и значение MKI.

  **Форма вызова [`mbedtls_ssl_get_dtls_srtp_negotiation_result`](../../docs/core_catalog/bindings/net.lm2#L32894):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_dtls_srtp_negotiation_result(input_ssl input_dtls_srtp_info)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:2983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-2983)

  Источник: [ssl.h:4404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4404) · [ssl.h:4422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4422)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9ccc437a7b7e35df).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_handshake`](../../docs/core_catalog/bindings/net.lm2#L34862)

  Выполните рукопожатие SSL.

  **Результат:** `0` в случае успеха.
  #MBEDTLS_ERR_SSL_WANT_READ или #MBEDTLS_ERR_SSL_WANT_WRITE, если подтверждение связи не завершено и ожидает доступности данных для чтения или записи в базовый транспорт — в этом случае вы должны вызвать эту function еще раз, когда базовый транспорт готов к операции.
  #MBEDTLS_ERR_SSL_ASYNC_IN_PROGRESS, если выполняется асинхронная операция (см. mbedtls_ssl_conf_async_private_cb()) — в этом случае вы должны снова вызвать эту function, когда операция будет готова.
  #MBEDTLS_ERR_SSL_CRYPTO_IN_PROGRESS, если выполняется криптографическая операция (см. mbedtls_ecp_set_max_ops()) — в этом случае вам необходимо снова вызвать эту function, чтобы завершить рукопожатие, когда вы закончите выполнять другие задачи.
  #MBEDTLS_ERR_SSL_HELLO_VERIFY_REQUIRED, если DTLS используется и клиент еще не продемонстрировал доступность - в этом случае необходимо прекратить использование context (см. ниже).
  #MBEDTLS_ERR_SSL_RECEIVED_NEW_SESSION_TICKET, если получено сообщение TLS 1.3
  NewSessionTicket. Дополнительную информацию об этом error code см. в документации mbedtls_ssl_read().
  #MBEDTLS_ERR_SSL_RECEIVED_EARLY_DATA, если ранние данные, как определено в спецификации RFC 8446 (TLS 1.3 ), были получены как часть рукопожатия. Это зависит от сервера и может произойти только в том случае, если на сервере включена function ранних данных (см. документацию mbedtls_ssl_conf_early_data()). Вы должны вызвать mbedtls_ssl_read_early_data(), чтобы прочитать ранние данные, прежде чем возобновлять рукопожатие.
  Еще один error code SSL — в этом случае необходимо прекратить использование context (см. ниже).

  **Форма вызова [`mbedtls_ssl_handshake`](../../docs/core_catalog/bindings/net.lm2#L34862):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_handshake(input_ssl)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:4677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-4677)

  Источник: [ssl_tls.c:4674](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ssl_tls.c#L4674) · [ssl.h:5051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5051)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f26d693f39a2ab5d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_handshake_step`](../../docs/core_catalog/bindings/net.lm2#L34869)

  Выполните один шаг рукопожатия SSL.

  **Результат:** См. mbedtls_ssl_handshake().

  **Форма вызова [`mbedtls_ssl_handshake_step`](../../docs/core_catalog/bindings/net.lm2#L34869):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_handshake_step(input_ssl)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:4588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-4588)

  Источник: [ssl.h:5151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5151) · [ssl.h:5186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5186)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e9b59fe02771060d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_is_handshake_over`](../../docs/core_catalog/bindings/net.lm2#L34878)

  После вызова mbedtls_ssl_handshake() для запуска рукопожатия SSL вы можете вызвать эту function, чтобы проверить, завершилось ли рукопожатие для данного context SSL. Эту function также следует использовать для определения момента прекращения вызова mbedtls_handshake_step() для этого context.

  **Результат:** `1`, если рукопожатие завершено, `0`, если оно все еще продолжается.

  **Форма вызова [`mbedtls_ssl_is_handshake_over`](../../docs/core_catalog/bindings/net.lm2#L34878):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_is_handshake_over(input_ssl)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [ssl.h:5146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-5146)

  Источник: [ssl.h:5135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5135) · [ssl.h:5146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5146)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_5287956b5db49442).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_renegotiate`](../../docs/core_catalog/bindings/net.lm2#L34887)

  Инициируйте повторное согласование SSL в работающем соединении. Клиент: выполните повторное согласование прямо сейчас. Сервер: повторное согласование запроса, которое будет выполнено во время следующего вызова mbedtls_ssl_read(), если оно будет выполнено клиентом.

  **Результат:** 0 в случае успеха или любое return value mbedtls_ssl_handshake(), за исключением #MBEDTLS_ERR_SSL_CLIENT_RECONNECT, которое не может произойти во время повторного согласования.

  **Форма вызова [`mbedtls_ssl_renegotiate`](../../docs/core_catalog/bindings/net.lm2#L34887):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_renegotiate(input_ssl)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:4788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-4788)

  Источник: [ssl_tls.c:4784](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ssl_tls.c#L4784) · [ssl.h:5189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5189)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_bd50ad5e9fb2bb40).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

<a id="purpose-sessions"></a>
## Сессии и возобновление

Сохранённые данные сессии используются для допустимого возобновления защищённого соединения.

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

`cache`, `ctx` и `session` — освобождаемые кэш сеансов, контекст билетов и сохранённая сессия соответственно.

- [`net\tls\mbedtls_ssl_cache_free`](../../docs/core_catalog/bindings/net.lm2#L34757)

  Бесплатные ссылочные элементы в context cache и очистка memory.

  **Форма вызова [`mbedtls_ssl_cache_free`](../../docs/core_catalog/bindings/net.lm2#L34757):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_cache_free(input_cache)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_cache.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_cache.c&lang=ru#line-390)

  Источник: [ssl_cache.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_cache.h#L176) · [ssl_cache.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_cache.h#L181)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_795ffe3e44f5d086).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_session_free`](../../docs/core_catalog/bindings/net.lm2#L34958)

  Бесплатные ссылочные элементы в сеансе SSL, включая сертификат узла и очистку memory.

  **Форма вызова [`mbedtls_ssl_session_free`](../../docs/core_catalog/bindings/net.lm2#L34958):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_session_free(input_session)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:5011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-5011)

  Источник: [ssl.h:5816](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5816) · [ssl.h:5825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5825)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_51219455e6be4ce9).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_ticket_free`](../../docs/core_catalog/bindings/net.lm2#L34974)

  Освободите содержимое context и обнулите его.

  **Форма вызова [`mbedtls_ssl_ticket_free`](../../docs/core_catalog/bindings/net.lm2#L34974):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_ticket_free(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_ticket.c:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_ticket.c&lang=ru#line-535)

  Источник: [ssl_ticket.c:532](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ssl_ticket.c#L532) · [ssl_ticket.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_ticket.h#L188)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8ade087c28481a06).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `cache`, `data`, `session_id`, `session_id_len` | cache/data выбирает кэш; cache_get ищет запись по session_id длиной session_id_len байтов. Get_timeout возвращает срок хранения кэша в секундах. |
| `ssl`, `session`, `ticket_creation_time` | Get_session копирует сессию соединения ssl в session; cache_get тоже заполняет session. Остальные запросы читают её; ticket_creation_time получает время создания билета в миллисекундах. |

- [`net\tls\mbedtls_ssl_cache_get`](../../docs/core_catalog/bindings/net.lm2#L32879)

  Реализация callback для получения cache (thread-safe, если включен MBEDTLS_THREADING_C)

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_SSL_CACHE_ENTRY_NOT_FOUND, если не найдена запись в cache с указанным сеансом ID или любой другой отрицательный error code для других сбоев.

  **Форма вызова [`mbedtls_ssl_cache_get`](../../docs/core_catalog/bindings/net.lm2#L32879):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_cache_get(input_data input_session_id input_session_id_len input_session)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_cache.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_cache.c&lang=ru#line-74)

  Источник: [ssl_cache.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_cache.h#L83) · [ssl_cache.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_cache.h#L99)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3b801434d69547ce).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_cache_get_timeout`](../../docs/core_catalog/bindings/net.lm2#L34748)

  Получить timeout cache

  **Результат:** timeout записи в cache в секундах

  **Форма вызова [`mbedtls_ssl_cache_get_timeout`](../../docs/core_catalog/bindings/net.lm2#L34748):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_cache_get_timeout(input_cache)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [ssl_cache.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_cache.h&lang=ru#line-161)

  Источник: [ssl_cache.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_cache.h#L152) · [ssl_cache.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_cache.h#L161)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ed315a64c0c37275).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_session`](../../docs/core_catalog/bindings/net.lm2#L32912)

  Экспортируйте сеанс, чтобы возобновить его позже.

  **Результат:** `0` в случае успеха. В этом случае `session` можно использовать для возобновления сеанса, передав его в mbedtls_ssl_set_session(), и сериализовать для хранения через mbedtls_ssl_session_save().
  Еще один отрицательный error code при других видах сбоев.

  **Форма вызова [`mbedtls_ssl_get_session`](../../docs/core_catalog/bindings/net.lm2#L32912):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_session(input_ssl input_session)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:3422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-3422)

  Источник: [ssl.h:5020](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5020) · [ssl.h:5047](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5047)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_16a88148c20e61af).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_session_get_ciphersuite_id`](../../docs/core_catalog/bindings/net.lm2#L34725)

  Получите идентификатор набора шифров.

  **Результат:** Пресет int для набора шифров.

  **Форма вызова [`mbedtls_ssl_session_get_ciphersuite_id`](../../docs/core_catalog/bindings/net.lm2#L34725):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_session_get_ciphersuite_id(input_session)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [ssl.h:2822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2822)

  Источник: [ssl.h:2815](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2815) · [ssl.h:2822](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2822)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_621c7744588a72c0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_session_get_id_len`](../../docs/core_catalog/bindings/net.lm2#L34736)

  Получите размер идентификатора сеанса.

  **Результат:** size_t размер buffer идентификатора сеанса.

  **Форма вызова [`mbedtls_ssl_session_get_id_len`](../../docs/core_catalog/bindings/net.lm2#L34736):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_session_get_id_len(input_session)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [ssl.h:2810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2810)

  Источник: [ssl.h:2803](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2803) · [ssl.h:2810](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2810)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ef1f92a96f78ef03).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_session_get_ticket_creation_time`](../../docs/core_catalog/bindings/net.lm2#L34467)

  Получите время создания билета сеанса.

  **Результат:** 0 в случае успеха, MBEDTLS_ERR_SSL_BAD_INPUT_DATA, если ввод недействителен.

  **Форма вызова [`mbedtls_ssl_session_get_ticket_creation_time`](../../docs/core_catalog/bindings/net.lm2#L34467):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_session_get_ticket_creation_time(input_session input_ticket_creation_time)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [ssl.h:2775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2775)

  Источник: [ssl.h:2762](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2762) · [ssl.h:2775](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2775)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f0a43f64786f0690).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

| Аргументы | Назначение и применение |
| --- | --- |
| `cache`, `ctx`, `session`, `ssl` | Init подготавливает структуры кэша, билетов или сессии. Session_reset очищает состояние соединения ssl для повторного использования, сохраняя установленные приложением переменные и обработчики. |
| `conf`, `num_tickets`, `signal_new_session_tickets` | В конфигурации num_tickets задаёт число новых билетов TLS 1.3; signal_new_session_tickets включает уведомление приложения об их получении. |

- [`net\tls\mbedtls_ssl_cache_init`](../../docs/core_catalog/bindings/net.lm2#L34763)

  Инициализируйте context cache SSL.

  **Форма вызова [`mbedtls_ssl_cache_init`](../../docs/core_catalog/bindings/net.lm2#L34763):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_cache_init(input_cache)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_cache.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_cache.c&lang=ru#line-24)

  Источник: [ssl_cache.c:7](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ssl_cache.c#L7) · [ssl_cache.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_cache.h#L76)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3774247418e53f58).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_new_session_tickets`](../../docs/core_catalog/bindings/net.lm2#L33741)

  Количество сообщений NewSessionTicket, которые сервер должен отправить после завершения рукопожатия.

  **Форма вызова [`mbedtls_ssl_conf_new_session_tickets`](../../docs/core_catalog/bindings/net.lm2#L33741):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_new_session_tickets(input_conf input_num_tickets)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:3093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-3093)

  Источник: [ssl.h:4670](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4670) · [ssl.h:4687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4687)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_25e68b32fc89861d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_tls13_enable_signal_new_session_tickets`](../../docs/core_catalog/bindings/net.lm2#L33254)

  Включить/отключить обработку сообщений TLS 1.3 NewSessionTicket (только клиент, TLS 1.3 only).

  **Форма вызова [`mbedtls_ssl_conf_tls13_enable_signal_new_session_tickets`](../../docs/core_catalog/bindings/net.lm2#L33254):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_tls13_enable_signal_new_session_tickets(input_conf input_signal_new_session_tickets)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:3080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-3080)

  Источник: [ssl.h:4636](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4636) · [ssl.h:4661](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4661)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_97edd31bdd160c62).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_session_init`](../../docs/core_catalog/bindings/net.lm2#L34964)

  Инициализировать structure сеанса SSL

  **Форма вызова [`mbedtls_ssl_session_init`](../../docs/core_catalog/bindings/net.lm2#L34964):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_session_init(input_session)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:1054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1054)

  Источник: [ssl.h:5809](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5809) · [ssl.h:5814](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5814)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f99d2d402dc93103).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_session_reset`](../../docs/core_catalog/bindings/net.lm2#L34895)

  Сбросьте уже инициализированный context SSL для повторного использования, сохранив при этом заданные приложением переменные, pointer function и данные.

  **Результат:** 0 в случае успеха, или MBEDTLS_ERR_SSL_ALLOC_FAILED или MBEDTLS_ERR_SSL_HW_ACCEL_FAILED.

  **Форма вызова [`mbedtls_ssl_session_reset`](../../docs/core_catalog/bindings/net.lm2#L34895):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_session_reset(input_ssl)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:1623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1623)

  Источник: [ssl_tls.c:1619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ssl_tls.c#L1619) · [ssl.h:2097](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2097)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_947631777c9cecc2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_ticket_init`](../../docs/core_catalog/bindings/net.lm2#L34980)

  Инициализируйте context заявки. (Просто подготовьте его для mbedtls_ssl_ticket_setup() или mbedtls_ssl_ticket_free().)

  **Форма вызова [`mbedtls_ssl_ticket_init`](../../docs/core_catalog/bindings/net.lm2#L34980):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_ticket_init(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_ticket.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_ticket.c&lang=ru#line-36)

  Источник: [ssl_ticket.c:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ssl_ticket.c#L33) · [ssl_ticket.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_ticket.h#L87)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_00b9df1e1a7d7dd1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `data`, `session_id`, `session_id_len`, `conf`, `use_tickets` | data выбирает кэш, session_id с байтовой длиной — удаляемую запись. conf/use_tickets включает билеты в настройках соединения. |
| `p_cache`, `f_get_cache`, `f_set_cache`, `p_ticket`, `f_ticket_write`, `f_ticket_parse` | Обработчики читают/записывают кэш либо создают/разбирают билеты; p_cache/p_ticket — их пользовательское состояние. |
| `session`, `buf`, `len`, `buf_len`, `olen` | Session_load читает len байтов buf в session; save записывает её в buf ёмкостью buf_len и сообщает необходимую/записанную длину через olen. |
| `ctx`, `name`, `nlength`, `k`, `klength`, `lifetime` | Ticket_rotate меняет ключ контекста ctx: name/nlength — имя ключа, k/klength — его байты. lifetime — срок действия билета в секундах. |

- [`net\tls\mbedtls_ssl_cache_remove`](../../docs/core_catalog/bindings/net.lm2#L32841)

  Удалить запись cache сеанса ID (thread-safe, если MBEDTLS_THREADING_C включен)

  **Результат:** `0` об успехе. Это указывает на то, что запись cache для сеанса с предоставленным ID удалена или не существует.
  Отрицательный error code в случае сбоя.

  **Форма вызова [`mbedtls_ssl_cache_remove`](../../docs/core_catalog/bindings/net.lm2#L32841):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_cache_remove(input_data input_session_id input_session_id_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_cache.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_cache.c&lang=ru#line-321)

  Источник: [ssl_cache.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_cache.h#L122) · [ssl_cache.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_cache.h#L136)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_162ac2f2b9b4b41d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_session_cache`](../../docs/core_catalog/bindings/net.lm2#L33492)

  Установите callback cache сеанса (только на стороне сервера). Если этот параметр не установлен, возобновление сеанса не выполняется (за исключением случаев, когда билеты сеанса также включены).

  **Форма вызова [`mbedtls_ssl_conf_session_cache`](../../docs/core_catalog/bindings/net.lm2#L33492):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_session_cache(input_conf input_p_cache input_f_get_cache input_f_set_cache)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:1738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1738)

  Источник: [ssl.h:3260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3260) · [ssl.h:3297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3297)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_239c49c960ed4308).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_session_tickets`](../../docs/core_catalog/bindings/net.lm2#L33292)

  Включить/отключить билеты сеанса TLS 1.2  (только клиент, TLS 1.2 only). Включено по умолчанию.

  **Форма вызова [`mbedtls_ssl_conf_session_tickets`](../../docs/core_catalog/bindings/net.lm2#L33292):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_session_tickets(input_conf input_use_tickets)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:3072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-3072)

  Источник: [ssl.h:4623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4623) · [ssl.h:4633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4633)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3bcb30552182a80f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_session_tickets_cb`](../../docs/core_catalog/bindings/net.lm2#L33636)

  Настройте callback билета сеанса SSL (только для сервера). (По умолчанию: нет.)

  **Форма вызова [`mbedtls_ssl_conf_session_tickets_cb`](../../docs/core_catalog/bindings/net.lm2#L33636):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_session_tickets_cb(input_conf input_f_ticket_write input_f_ticket_parse input_p_ticket)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:3100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-3100)

  Источник: [ssl.h:2742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2742) · [ssl.h:2756](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2756)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_90356865043fcfd7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_session_load`](../../docs/core_catalog/bindings/net.lm2#L34453)

  Загрузите сериализованные данные сеанса в structure сеанса. На клиенте это можно использовать для загрузки сохраненных сеансов перед их возобновлением с помощью mbedtls_ssl_set_session(). На сервере это можно использовать для альтернативных реализаций cache сеансов или билетов сеансов.

  **Результат:** `0` в случае успеха.
  #MBEDTLS_ERR_SSL_ALLOC_FAILED, если не удалось выделить memory.
  #MBEDTLS_ERR_SSL_BAD_INPUT_DATA, если входные данные недействительны.
  #MBEDTLS_ERR_SSL_VERSION_MISMATCH, если сериализованные данные были созданы в другой версии или конфигурации Mbed TLS.
  Еще одно отрицательное значение для других типов ошибок (например, неподдерживаемых функций встроенного сертификата).

  **Форма вызова [`mbedtls_ssl_session_load`](../../docs/core_catalog/bindings/net.lm2#L34453):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_session_load(input_session input_buf input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:4536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-4536)

  Источник: [ssl_tls.c:4533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ssl_tls.c#L4533) · [ssl.h:3353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3353)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_682fff43be86772f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_session_save`](../../docs/core_catalog/bindings/net.lm2#L32936)

  Сохраните structure сеанса как сериализованные данные в buffer. На клиенте это можно использовать для сохранения данных сеанса, возможно, в энергонезависимом storage, для последующего возобновления. На сервере это можно использовать для альтернативных реализаций cache сеансов или билетов сеансов.

  **Результат:** `0` в случае успеха.
  #MBEDTLS_ERR_SSL_BUFFER_TOO_SMALL, если `buf` слишком мал.
  #MBEDTLS_ERR_SSL_FEATURE_UNAVAILABLE, если опция конфигурации MBEDTLS_SSL_SESSION_TICKETS отключена и сеанс является сеансом TLS 1.3 .

  **Форма вызова [`mbedtls_ssl_session_save`](../../docs/core_catalog/bindings/net.lm2#L32936):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_session_save(input_session input_buf input_buf_len input_olen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:4459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-4459)

  Источник: [ssl_tls.c:4456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ssl_tls.c#L4456) · [ssl.h:3410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3410)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0645b3c25608b8d4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_ticket_rotate`](../../docs/core_catalog/bindings/net.lm2#L34492)

  Заменить cryptographic key билета сеанса на новый указанный ключ. Обеспечивает внешнее управление ротацией cryptographic key билетов сеанса, например. для синхронизации между разными машинами. Если эта function не используется или не вызывается до истечения срока действия билета, новый cryptographic key билета сеанса генерируется внутри системы, чтобы избежать неограниченного lifetime cryptographic key билета сеанса.

  **Результат:** 0 в случае успеха или конкретный error code MBEDTLS_ERR_XXX.

  **Форма вызова [`mbedtls_ssl_ticket_rotate`](../../docs/core_catalog/bindings/net.lm2#L34492):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_ticket_rotate(input_ctx input_name input_nlength input_k input_klength input_lifetime)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_ticket.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_ticket.c&lang=ru#line-154)

  Источник: [ssl_ticket.c:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ssl_ticket.c#L151) · [ssl_ticket.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_ticket.h#L131)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_38a897fd3d13785c).

  **По теме:** [DevDocs: Арифметические и битовые операции C: по теме](https://devdocs.io/c/language/operator_arithmetic) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `data`, `session_id`, `session_id_len`, `session`, `ssl` | Cache_set сохраняет session под идентификатором session_id заданной длины в кэше data. Set_session задаёт ssl сохранённую сессию для возобновления. |
| `cache`, `max`, `timeout` | max ограничивает число записей кэша; timeout задаёт срок хранения в секундах. |
| `ctx`, `f_rng`, `p_rng`, `cipher`, `lifetime` | Ticket_setup получает генератор случайных байтов и его состояние, алгоритм защиты билетов cipher и срок действия lifetime в секундах. |

- [`net\tls\mbedtls_ssl_cache_set`](../../docs/core_catalog/bindings/net.lm2#L32859)

  Реализация callback набора cache (thread-safe, если включен MBEDTLS_THREADING_C)

  **Результат:** `0` об успехе.
  Отрицательный error code в случае сбоя.

  **Форма вызова [`mbedtls_ssl_cache_set`](../../docs/core_catalog/bindings/net.lm2#L32859):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_cache_set(input_data input_session_id input_session_id_len input_session)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_cache.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_cache.c&lang=ru#line-246)

  Источник: [ssl_cache.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_cache.h#L104) · [ssl_cache.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_cache.h#L117)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_84d2646f16f8e5af).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_cache_set_max_entries`](../../docs/core_catalog/bindings/net.lm2#L32948)

  Установите максимальное количество записей в cache (по умолчанию: MBEDTLS_SSL_CACHE_DEFAULT_MAX_ENTRIES (50))).

  **Форма вызова [`mbedtls_ssl_cache_set_max_entries`](../../docs/core_catalog/bindings/net.lm2#L32948):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_cache_set_max_entries(input_cache input_max)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_cache.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_cache.c&lang=ru#line-381)

  Источник: [ssl_cache.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_cache.h#L167) · [ssl_cache.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_cache.h#L174)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_da91bcd33e2bf95e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_cache_set_timeout`](../../docs/core_catalog/bindings/net.lm2#L32959)

  Установите timeout cache (по умолчанию: MBEDTLS_SSL_CACHE_DEFAULT_TIMEOUT (1 day))

  **Форма вызова [`mbedtls_ssl_cache_set_timeout`](../../docs/core_catalog/bindings/net.lm2#L32959):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_cache_set_timeout(input_cache input_timeout)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_cache.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_cache.c&lang=ru#line-371)

  Источник: [ssl_cache.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_cache.h#L141) · [ssl_cache.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_cache.h#L150)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_dfa84f879f80a18e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_session`](../../docs/core_catalog/bindings/net.lm2#L34102)

  Загрузите сеанс для возобновления сеанса.

  **Результат:** `0` в случае успеха.
  `MBEDTLS_ERR_SSL_FEATURE_UNAVAILABLE`, если сеанс не удалось загрузить, поскольку один сеанс уже загружен. Эта ошибка не является фатальной и не оказывает заметного влияния на context SSL или сеанс, который пытались загрузить.
  Еще один отрицательный error code при других видах сбоев.

  **Форма вызова [`mbedtls_ssl_set_session`](../../docs/core_catalog/bindings/net.lm2#L34102):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_session(input_ssl input_session)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:1750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1750)

  Источник: [ssl.h:3304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3304) · [ssl.h:3350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3350)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b5c6e7cc0487f26a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_ticket_setup`](../../docs/core_catalog/bindings/net.lm2#L34514)

  Подготовьте context для фактического использования

  **Результат:** 0 в случае успеха или конкретный error code MBEDTLS_ERR_XXX.

  **Форма вызова [`mbedtls_ssl_ticket_setup`](../../docs/core_catalog/bindings/net.lm2#L34514):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_ticket_setup(input_ctx input_f_rng input_p_rng input_cipher input_lifetime)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_ticket.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_ticket.c&lang=ru#line-214)

  Источник: [ssl_ticket.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_ticket.h#L96) · [ssl_ticket.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_ticket.h#L126)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ef3a85f25783b92b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

<a id="purpose-io"></a>
## Защищённая передача данных

Read и write обрабатывают прикладные байты через установленный TLS-сеанс.

| Аргументы | Назначение и применение |
| --- | --- |
| `ssl`, `conf`, `etm`, `timeout` | ssl — соединение, conf — его настройки. etm выбирает Encrypt-then-MAC, timeout задаёт тайм-аут чтения в миллисекундах. |
| `buf`, `len`, `buflen` | Read заполняет buf ёмкостью len, write читает len байтов; успешный результат сообщает фактическое число байтов. Check_record проверяет первую запись DTLS в буфере длиной buflen и изменяет этот буфер. |
| `level`, `message` | Уровень и код TLS alert, отправляемого партнёру; close_notify посылает уведомление о завершении соединения. |

- [`net\tls\mbedtls_ssl_check_pending`](../../docs/core_catalog/bindings/net.lm2#L34612)

  Проверьте, есть ли данные, уже прочитанные из базового транспорта, но еще не обработанные.

  **Результат:** 0, если ничего не ожидается, 1 в противном случае.

  **Форма вызова [`mbedtls_ssl_check_pending`](../../docs/core_catalog/bindings/net.lm2#L34612):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_check_pending(input_ssl)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_msg.c:5593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_msg.c&lang=ru#line-5593)

  Источник: [ssl.h:4812](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4812) · [ssl.h:4850](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4850)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8fa7b1f1b08677fa).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_check_record`](../../docs/core_catalog/bindings/net.lm2#L33830)

  Проверьте, содержит ли buffer действительную и аутентичную record, которую раньше не видели. (только DTLS).

  **Результат:** `0`, если record действительна и подлинна и ранее не наблюдалась.
  MBEDTLS_ERR_SSL_INVALID_MAC, если проверка завершилась успешно, но record оказалась неподлинной.
  MBEDTLS_ERR_SSL_INVALID_RECORD, если проверка завершилась успешно, но record оказалась недействительной по причине, отличной от проверки подлинности.
  MBEDTLS_ERR_SSL_UNEXPECTED_RECORD, если проверка завершилась успешно, но record оказалась неожиданной в состоянии context SSL, включая воспроизведенные record.
  Еще один отрицательный error code при разного рода сбоях.
  В этом случае context SSL становится непригодным для использования, и его необходимо освободить или сбросить перед повторным использованием.

  **Форма вызова [`mbedtls_ssl_check_record`](../../docs/core_catalog/bindings/net.lm2#L33830):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_check_record(input_ssl input_buf input_buflen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_msg.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_msg.c&lang=ru#line-320)

  Источник: [ssl.h:2596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2596) · [ssl.h:2640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2640)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_23c458326d72f4b2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_close_notify`](../../docs/core_catalog/bindings/net.lm2#L34826)

  Уведомить партнера о закрытии соединения

  **Результат:** 0 в случае успеха или конкретный error code SSL.

  **Форма вызова [`mbedtls_ssl_close_notify`](../../docs/core_catalog/bindings/net.lm2#L34826):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_close_notify(input_ssl)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_msg.c:6394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_msg.c&lang=ru#line-6394)

  Источник: [ssl.h:5408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5408) · [ssl.h:5421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5421)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_52e3d2c9f9f76d64).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_encrypt_then_mac`](../../docs/core_catalog/bindings/net.lm2#L32993)

  Включить или отключить Encrypt-then-MAC (по умолчанию: MBEDTLS_SSL_ETM_ENABLED)

  **Форма вызова [`mbedtls_ssl_conf_encrypt_then_mac`](../../docs/core_catalog/bindings/net.lm2#L32993):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_encrypt_then_mac(input_conf input_etm)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:3019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-3019)

  Источник: [ssl.h:4524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4524) · [ssl.h:4535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4535)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_5a501fe645e0815c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_read_timeout`](../../docs/core_catalog/bindings/net.lm2#L33764)

  Установите период timeout для mbedtls_ssl_read() (по умолчанию: без timeout.)

  **Форма вызова [`mbedtls_ssl_conf_read_timeout`](../../docs/core_catalog/bindings/net.lm2#L33764):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_read_timeout(input_conf input_timeout)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:1719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1719)

  Источник: [ssl.h:2578](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2578) · [ssl.h:2594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2594)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b4a957069c7ee4e1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_max_in_record_payload`](../../docs/core_catalog/bindings/net.lm2#L34626)

  Возвращает текущую максимальную payload входящей record в byte.

  **Результат:** Текущая максимальная payload для входящей record или отрицательный error code.

  **Форма вызова [`mbedtls_ssl_get_max_in_record_payload`](../../docs/core_catalog/bindings/net.lm2#L34626):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_max_in_record_payload(input_ssl)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:3387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-3387)

  Источник: [ssl.h:4965](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4965) · [ssl.h:4983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4983)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e33f031aa69524f7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_max_out_record_payload`](../../docs/core_catalog/bindings/net.lm2#L34633)

  Возвращает текущую максимальную payload исходящей record в byte.

  **Результат:** Текущая максимальная payload для исходящей record или отрицательный error code.

  **Форма вызова [`mbedtls_ssl_get_max_out_record_payload`](../../docs/core_catalog/bindings/net.lm2#L34633):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_max_out_record_payload(input_ssl)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_tls.c:3315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-3315)

  Источник: [ssl.h:4938](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4938) · [ssl.h:4963](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4963)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_2fbdc3f591a2ed36).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_record_expansion`](../../docs/core_catalog/bindings/net.lm2#L34640)

  Возвращает (максимальное) количество byte, добавленных слоем record: заголовок + шифрование/заголовок MAC (включая заполнение)

  **Результат:** Текущее максимальное расширение record в byte

  **Форма вызова [`mbedtls_ssl_get_record_expansion`](../../docs/core_catalog/bindings/net.lm2#L34640):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_record_expansion(input_ssl)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_msg.c:5646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_msg.c&lang=ru#line-5646)

  Источник: [ssl.h:4928](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4928) · [ssl.h:4936](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4936)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f9b59591795aeb7c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_read`](../../docs/core_catalog/bindings/net.lm2#L34262)

  Прочитать не более 'len' byte данных приложения.

  **Результат:** При успехе — положительное число прочитанных byte.
  `0`, если принимающая сторона нижележащего транспорта была закрыта без предварительной отправки CloseNotify. Это может происходить по разным причинам: из-за внутренней ошибки нижележащего stack, нарушения протокола удалённой стороной, не отправляющей CloseNotify, и т. п. В этом случае необходимо прекратить использование context (см. ниже).
  #MBEDTLS_ERR_SSL_PEER_CLOSE_NOTIFY, если нижележащий транспорт ещё работает, но удалённая сторона сообщила, что больше не будет отправлять данные.
  #MBEDTLS_ERR_SSL_WANT_READ или #MBEDTLS_ERR_SSL_WANT_WRITE, если согласование соединения ещё не завершено и ожидает возможности чтения из нижележащего транспорта или записи в него. В этом случае необходимо снова вызвать function, когда транспорт будет готов к соответствующей операции.
  #MBEDTLS_ERR_SSL_ASYNC_IN_PROGRESS, если выполняется асинхронная операция (см. mbedtls_ssl_conf_async_private_cb()). В этом случае необходимо снова вызвать function после завершения операции.
  #MBEDTLS_ERR_SSL_CRYPTO_IN_PROGRESS, если выполняется криптографическая операция (см. mbedtls_ecp_set_max_ops()). В этом случае, закончив обработку других задач, необходимо снова вызвать function, чтобы завершить согласование соединения.
  #MBEDTLS_ERR_SSL_CLIENT_RECONNECT, если это серверная сторона соединения DTLS и клиент начинает новое соединение с того же исходного порта. См. ниже.
  #MBEDTLS_ERR_SSL_RECEIVED_NEW_SESSION_TICKET, если получено сообщение NewSessionTicket протокола TLS 1.3. Этот error code возвращается только на клиентской стороне и только при включённой обработке сообщений TLS 1.3 NewSessionTicket через mbedtls_ssl_conf_tls13_enable_signal_new_session_tickets(). Он означает, что клиент успешно получил и разобрал такое сообщение. Данные билета можно получить из context SSL вызовом mbedtls_ssl_get_session(); они остаются доступны до следующего вызова mbedtls_ssl_read().
  #MBEDTLS_ERR_SSL_RECEIVED_EARLY_DATA, если во время согласования соединения получены ранние данные, определённые в RFC 8446 (спецификации TLS 1.3). Этот случай возможен только на сервере и только при включённой поддержке ранних данных (см. документацию mbedtls_ssl_conf_early_data()). Прежде чем продолжить согласование, необходимо прочитать ранние данные вызовом mbedtls_ssl_read_early_data().
  Другой error code SSL означает, что необходимо прекратить использование context (см. ниже).

  **Форма вызова [`mbedtls_ssl_read`](../../docs/core_catalog/bindings/net.lm2#L34262):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_read(input_ssl input_buf input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_msg.c:5989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_msg.c&lang=ru#line-5989)

  Источник: [ssl_msg.c:5986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ssl_msg.c#L5986) · [ssl.h:5215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5215)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b9e14ce70bc29964).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_read_early_data`](../../docs/core_catalog/bindings/net.lm2#L34275)

  Прочитайте не более 'len' byte ранних данных.

  **Результат:** (Положительное) количество byte, прочитанных в случае успеха.
  #MBEDTLS_ERR_SSL_BAD_INPUT_DATA, если входные данные недействительны.
  #MBEDTLS_ERR_SSL_CANNOT_READ_EARLY_DATA, если невозможно прочитать ранние данные для context SSL `ssl.`. Обратите внимание, что эта function предназначена для вызова для context SSL `ssl` только после вызова mbedtls_ssl_handshake(),
  mbedtls_ssl_handshake_step(), mbedtls_ssl_read()  или mbedtls_ssl_write() для `ssl`, который вернулся
  #MBEDTLS_ERR_SSL_RECEIVED_EARLY_DATA.

  **Форма вызова [`mbedtls_ssl_read_early_data`](../../docs/core_catalog/bindings/net.lm2#L34275):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_read_early_data(input_ssl input_buf input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_msg.c:6163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_msg.c&lang=ru#line-6163)

  Источник: [ssl.h:5426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5426) · [ssl.h:5473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5473)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_89b2578404f024d7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_send_alert_message`](../../docs/core_catalog/bindings/net.lm2#L34361)

  Отправить предупреждающее сообщение

  **Результат:** 0 в случае успеха или конкретный error code SSL.

  **Форма вызова [`mbedtls_ssl_send_alert_message`](../../docs/core_catalog/bindings/net.lm2#L34361):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_send_alert_message(input_ssl input_level input_message)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_msg.c:5344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_msg.c&lang=ru#line-5344)

  Источник: [ssl.h:5389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5389) · [ssl.h:5405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5405)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_23c0f54abfb64c04).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_write`](../../docs/core_catalog/bindings/net.lm2#L33872)

  Попробуйте записать ровно 'len' byte данных приложения

  **Результат:** (Неотрицательное) количество byte, фактически записанных в случае успеха (может быть меньше `len`).
  #MBEDTLS_ERR_SSL_WANT_READ или #MBEDTLS_ERR_SSL_WANT_WRITE, если подтверждение связи не завершено и ожидает доступности данных для чтения или записи в базовый транспорт — в этом случае вы должны вызвать эту function еще раз, когда базовый транспорт готов к операции.
  #MBEDTLS_ERR_SSL_ASYNC_IN_PROGRESS, если выполняется асинхронная операция (см. mbedtls_ssl_conf_async_private_cb()) — в этом случае вы должны снова вызвать эту function, когда операция будет готова.
  #MBEDTLS_ERR_SSL_CRYPTO_IN_PROGRESS, если выполняется криптографическая операция (см. mbedtls_ecp_set_max_ops()) — в этом случае вам необходимо снова вызвать эту function, чтобы завершить рукопожатие, когда вы закончите выполнять другие задачи.
  #MBEDTLS_ERR_SSL_RECEIVED_NEW_SESSION_TICKET, если получено сообщение TLS 1.3
  NewSessionTicket. Дополнительную информацию об этом error code см. в документации mbedtls_ssl_read().
  #MBEDTLS_ERR_SSL_RECEIVED_EARLY_DATA, если ранние данные, как определено в спецификации RFC 8446 (TLS 1.3 ), были получены как часть рукопожатия. Это зависит от сервера и может произойти только в том случае, если на сервере включена function ранних данных (см. документацию mbedtls_ssl_conf_early_data()). Вы должны вызвать mbedtls_ssl_read_early_data(), чтобы прочитать ранние данные, прежде чем возобновить рукопожатие.
  Еще один error code SSL — в этом случае необходимо прекратить использование context (см. ниже).

  **Форма вызова [`mbedtls_ssl_write`](../../docs/core_catalog/bindings/net.lm2#L33872):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_write(input_ssl input_buf input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_msg.c:6255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_msg.c&lang=ru#line-6255)

  Источник: [ssl_msg.c:6252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ssl_msg.c#L6252) · [ssl.h:5314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5314)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_da5046946eac0683).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_write_early_data`](../../docs/core_catalog/bindings/net.lm2#L33884)

  Попробуйте записать ровно 'len' byte данных приложения во время выполнения рукопожатия (ранние данные).

  **Результат:** (Неотрицательное) количество byte, фактически записанных в случае успеха (может быть меньше `len`).

  Еще один конкретный error code по сравнению с mbedtls_ssl_write():
  #MBEDTLS_ERR_SSL_CANNOT_WRITE_EARLY_DATA.

  #MBEDTLS_ERR_SSL_CANNOT_WRITE_EARLY_DATA возвращается, когда невозможно записать ранние данные для context SSL.

  **Форма вызова [`mbedtls_ssl_write_early_data`](../../docs/core_catalog/bindings/net.lm2#L33884):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_write_early_data(input_ssl input_buf input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ssl_msg.c:6287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_msg.c&lang=ru#line-6287)

  Источник: [ssl.h:5478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5478) · [ssl.h:5562](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5562)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6405ca305e26891b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

[Все группы операторов](../operators.ru.md)
