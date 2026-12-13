# Защищённые соединения TLS

Защищённые соединения TLS — библиотека Mbed TLS.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net\tls`.

TLS защищает уже выбранное транспортное соединение. Подготовьте настройки и доверенные сертификаты, создайте сеанс, выполните handshake и затем передавайте данные. Повторное использование сессии позволяет возобновить согласованные параметры.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L32866) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |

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

- [`net\tls\mbedtls_ssl_ciphersuite_from_id`](../../docs/core_catalog/bindings/net.lm2#L32907)

  **Форма вызова [`mbedtls_ssl_ciphersuite_from_id`](../../docs/core_catalog/bindings/net.lm2#L32907):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_ciphersuite_from_id(input_ciphersuite_id)
  ```

  **Реализация C:** [ssl_ciphersuites.c:1862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_ciphersuites.c&lang=ru#line-1862)

  Источник: [ssl_ciphersuites.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_ciphersuites.h&lang=ru#line-464) · [Адаптер LMX: net.lm2:32902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-32902)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3338ccb25d7041a2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_ciphersuite_from_string`](../../docs/core_catalog/bindings/net.lm2#L32885)

  **Форма вызова [`mbedtls_ssl_ciphersuite_from_string`](../../docs/core_catalog/bindings/net.lm2#L32885):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_ciphersuite_from_string(input_ciphersuite_name)
  ```

  **Реализация C:** [ssl_ciphersuites.c:1842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_ciphersuites.c&lang=ru#line-1842)

  Источник: [ssl_ciphersuites.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_ciphersuites.h&lang=ru#line-463) · [Адаптер LMX: net.lm2:32880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-32880)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_935e8501d1dce361).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_alpn_protocols`](../../docs/core_catalog/bindings/net.lm2#L33667)

  Установите поддерживаемые протоколы прикладного уровня.

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_SSL_BAD_INPUT_DATA.

  **Форма вызова [`mbedtls_ssl_conf_alpn_protocols`](../../docs/core_catalog/bindings/net.lm2#L33667):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_alpn_protocols(input_conf input_protos)
  ```

  **Реализация C:** [ssl_tls.c:2895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-2895)

  Источник: [ssl.h:4302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4302) · [Адаптер LMX: net.lm2:33656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33656) · [ssl.h:4314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4314) · [Адаптер LMX: net.lm2:33656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33656)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_83efa9ea40a5edff).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_async_private_cb`](../../docs/core_catalog/bindings/net.lm2#L34248)

  Настройте callback асинхронных операций с private key.

  **Форма вызова [`mbedtls_ssl_conf_async_private_cb`](../../docs/core_catalog/bindings/net.lm2#L34248):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_async_private_cb(input_conf input_f_async_sign input_f_async_decrypt input_f_async_resume input_f_async_cancel input_config_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  f_async_sign и `f_async_decrypt` — это NULL.

  </details>

  **Реализация C:** [ssl_tls.c:3121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-3121)

  Источник: [ssl.h:2976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2976) · [Адаптер LMX: net.lm2:34225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34225) · [ssl.h:3006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-3006) · [Адаптер LMX: net.lm2:34225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34225)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9edee5b021cad9a7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_ca_cb`](../../docs/core_catalog/bindings/net.lm2#L34107)

  Установите callback доверенного сертификата.

  **Форма вызова [`mbedtls_ssl_conf_ca_cb`](../../docs/core_catalog/bindings/net.lm2#L34107):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_ca_cb(input_conf input_f_ca_cb input_p_ca_cb)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Этот API позволяет регистрировать набор доверенных сертификатов посредством callback вместо связанного списка, настроенного mbedtls_ssl_conf_ca_chain().

  Это полезно, например, в context, где используется большое количество CAs и недопустима неэффективность их поддержания в связанном списке. Это также полезно, когда набор доверенных CAs необходимо часто изменять.

  Дополнительную информацию см. в документации `mbedtls_x509_crt_ca_cb_t`.

  примечание: этот API несовместим с mbedtls_ssl_conf_ca_chain():
  Любой вызов этой function перезаписывает значения, установленные предыдущими вызовами mbedtls_ssl_conf_ca_chain() или mbedtls_ssl_conf_ca_cb().

  Примечание. Этот API несовместим с указанием CA в сообщениях CertificateRequest: серверный context SSL, привязанный к конфигурации SSL, которая использует callback CA, настроенный через mbedtls_ssl_conf_ca_cb() и требующий аутентификации клиента, отправит пустое сообщение. Список CA в соответствующем сообщении CertificateRequest.

  примечание: этот API несовместим с mbedtls_ssl_set_hs_ca_chain():
  Если context SSL привязан к конфигурации SSL, которая использует callback CA, настроенные с помощью mbedtls_ssl_conf_ca_cb(), то вызовы mbedtls_ssl_set_hs_ca_chain() не имеют никакого эффекта.

  Примечание. Использование этого API отключает использование перезапускаемого ECC во время проверки подписи X.509 CRT  (но не влияет на другие виды использования).

  предупреждение: этот API несовместим с использованием CRL. Любой вызов mbedtls_ssl_conf_ca_cb() сбрасывает CRL, настроенные с помощью предыдущих вызовов mbedtls_ssl_conf_ca_chain().

  предупреждение: в многопоточных средах callback `f_ca_cb` должен быть thread-safe, и ответственность за это лежит на пользователе (например, с помощью mutex, содержащегося в context callback, на который указывает `p_ca_cb`).

  </details>

  **Реализация C:** [ssl_tls.c:1910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1910)

  Источник: [ssl.h:3641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-3641) · [Адаптер LMX: net.lm2:34098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34098) · [ssl.h:3692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-3692) · [Адаптер LMX: net.lm2:34098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34098)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_636168f3d6784d04).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_ca_chain`](../../docs/core_catalog/bindings/net.lm2#L34310)

  Установите данные, необходимые для проверки однорангового сертификата

  **Форма вызова [`mbedtls_ssl_conf_ca_chain`](../../docs/core_catalog/bindings/net.lm2#L34310):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_ca_chain(input_conf input_ca_chain input_ca_crl)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. См. `mbedtls_x509_crt_verify`() для примечаний относительно parameter ca_chain (сопоставляется с trust_ca для этой function) и ca_crl.

  </details>

  **Реализация C:** [ssl_tls.c:1894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1894)

  Источник: [ssl.h:3605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-3605) · [Адаптер LMX: net.lm2:34301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34301) · [ssl.h:3616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-3616) · [Адаптер LMX: net.lm2:34301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34301)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_99e0bffd0e9bad2c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_cid`](../../docs/core_catalog/bindings/net.lm2#L34331)

  Укажите длину Connection IDs для входящих зашифрованных record DTLS, а также поведение при неожиданных CIDs.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_SSL_BAD_INPUT_DATA, если `len` слишком велик.

  **Форма вызова [`mbedtls_ssl_conf_cid`](../../docs/core_catalog/bindings/net.lm2#L34331):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_cid(input_conf input_len input_ignore_other_cids)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  По умолчанию для длины CID установлено значение `0`, а неожиданные CID игнорируются.

  Соединение верхнего уровня ID API

  Примечание. Спецификация CID позволяет реализациям либо использовать общую длину для всех идентификаторов входящих соединений, либо разрешать входящие идентификаторы переменной длины. В настоящее время для Mbed TLS требуется общая длина для всех соединений, использующих одну и ту же конфигурацию SSL; это позволяет упростить анализ заголовков record.

  </details>

  **Реализация C:** [ssl_tls.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-82)

  Источник: [ssl_tls.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-80) · [ssl.h:3555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-3555) · [Адаптер LMX: net.lm2:34315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34315)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_beea4094105e208d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_ciphersuites`](../../docs/core_catalog/bindings/net.lm2#L33700)

  Установите список разрешенных наборов шифров и порядок предпочтений. Первый в списке имеет наибольшее предпочтение.

  **Форма вызова [`mbedtls_ssl_conf_ciphersuites`](../../docs/core_catalog/bindings/net.lm2#L33700):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_ciphersuites(input_conf input_ciphersuites)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Для TLS 1.2,  понятие набора шифров определяет как механизм key exchange, так и набор симметричных алгоритмов, которые будут использоваться во время и после рукопожатия.

  Для разработки TLS 1.3 (in понятие набора шифров определяет только набор симметричных алгоритмов, которые будут использоваться во время и после рукопожатия, тогда как механизмы key exchange настраиваются отдельно.

  В Mbed TLS наборы шифров для TLS 1.2  и TLS 1.3
  настраиваются с помощью этой function. Для пользователей TLS 1.3,
   будет отдельный API для настройки механизмов key exchange.

  Список наборов шифров, передаваемый этой function, может содержать смесь идентификаторов набора шифров TLS 1.2  и TLS 1.3 . Это полезно, если необходимо попытаться согласовать TLS 1.3
  , но допускается откат к TLS 1.2 .

  Примечание. По умолчанию сервер выбирает предпочтительный набор шифров среди тех, которые поддерживает клиент. Если mbedtls_ssl_conf_preference_order() вызывается для предпочтения предпочтений клиента, сервер вместо этого выбирает предпочтительный набор шифров клиента среди тех, которые поддерживает сервер.

  предупреждение: array ciphersuites `ciphersuites` не копируется.
  Он должен оставаться действительным в течение всего срока действия конфигурации SSL `conf.`.

  </details>

  **Реализация C:** [ssl_tls.c:1800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1800)

  Источник: [ssl.h:3461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-3461) · [Адаптер LMX: net.lm2:33692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33692) · [ssl.h:3502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-3502) · [Адаптер LMX: net.lm2:33692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33692)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_575a324f28f19b2b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_curves`](../../docs/core_catalog/bindings/net.lm2#L34149)

  Установите разрешенные кривые в порядке предпочтения.

  **Форма вызова [`mbedtls_ssl_conf_curves`](../../docs/core_catalog/bindings/net.lm2#L34149):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_curves(input_conf input_curves)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  На сервере: это влияет только на выбор кривой ECDHE; вместо этого кривые, используемые для ECDH и ECDSA, определяются списком доступных сертификатов.

  На клиенте: это влияет на список кривых, предлагаемых для любого использования. Сервер может переопределить наш порядок предпочтений.

  Обе стороны: ограничивает набор кривых, принятых для использования в ECDHE и в сертификате конечного объекта партнера.

  Установите разрешенные эллиптические кривые

  mbedtls_ssl_setup() принимает предоставленный список и преобразует его в список идентификаторов группы IANA TLS , хранящийся в ssl->handshake->group_list.

  устарел: заменен на mbedtls_ssl_conf_groups().

  Примечание. Это не влияет на то, какие кривые разрешены внутри цепочек сертификатов, для этого см. `mbedtls_ssl_conf_cert_profile`(). Однако для сертификата конечного объекта ключ будет принят только в том случае, если он разрешен как этим списком, так и профилем сертификата.

  Примечание. Этот список следует упорядочить по убыванию предпочтений (сначала предпочтительная кривая).

  Примечание. Список по умолчанию представляет собой тот же набор кривых, что и
  #mbedtls_x509_crt_profile_default позволяет, а также кривые только для ECDHE, выбранные в соответствии с теми же критериями.
  В этом порядке отдаются предпочтение кривым с наименьшим использованием ресурсов.

  Примечание. Новые второстепенные версии Mbed TLS могут расширить этот список, например, если в библиотеку будут добавлены новые кривые.
  Новые второстепенные версии Mbed TLS не будут удалять элементы из этого списка, если этого не потребуют серьезные проблемы безопасности.
  В новых второстепенных версиях Mbed TLS порядок может быть изменен в соответствии с общим принципом минимального использования ресурсов.

  </details>

  **Реализация C:** [ssl_tls.c:2765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-2765)

  Источник: [ssl_tls.c:2757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-2757) · [ssl.h:3954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-3954) · [Адаптер LMX: net.lm2:34141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34141)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_28875745a6781058).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_dbg`](../../docs/core_catalog/bindings/net.lm2#L33993)

  Установите callback отладки

  **Форма вызова [`mbedtls_ssl_conf_dbg`](../../docs/core_catalog/bindings/net.lm2#L33993):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_dbg(input_conf input_f_dbg input_p_dbg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  callback имеет следующий argument:
  void * непрозрачный context для callback int уровень отладки const char * имя файла int номер строки const char * сообщение

  </details>

  **Реализация C:** [ssl_tls.c:1692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1692)

  Источник: [ssl.h:2270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2270) · [Адаптер LMX: net.lm2:33984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33984) · [ssl.h:2284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2284) · [Адаптер LMX: net.lm2:33984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33984)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f251fdbbd8f9ebf1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_dh_param_bin`](../../docs/core_catalog/bindings/net.lm2#L33745)

  Установите общедоступные значения P и G Диффи-Хеллмана из двоичных представлений с прямым порядком байтов. (Значения по умолчанию: MBEDTLS_DHM_RFC3526_MODP_2048_[PG]_BIN)

  **Результат:** 0 в случае успеха

  **Форма вызова [`mbedtls_ssl_conf_dh_param_bin`](../../docs/core_catalog/bindings/net.lm2#L33745):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_dh_param_bin(input_conf input_dhm_P input_P_len input_dhm_G input_G_len)
  ```

  **Реализация C:** [ssl_tls.c:2682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-2682)

  Источник: [ssl.h:3910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-3910) · [Адаптер LMX: net.lm2:33729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33729) · [ssl.h:3923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-3923) · [Адаптер LMX: net.lm2:33729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33729)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_456cdf4bbaeb4793).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_dh_param_ctx`](../../docs/core_catalog/bindings/net.lm2#L34206)

  Установите общедоступные значения P и G Диффи-Хеллмана, считанные из существующего context (только на стороне сервера)

  **Результат:** 0 в случае успеха

  **Форма вызова [`mbedtls_ssl_conf_dh_param_ctx`](../../docs/core_catalog/bindings/net.lm2#L34206):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_dh_param_ctx(input_conf input_dhm_ctx)
  ```

  **Реализация C:** [ssl_tls.c:2701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-2701)

  Источник: [ssl.h:3927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-3927) · [Адаптер LMX: net.lm2:34197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34197) · [ssl.h:3936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-3936) · [Адаптер LMX: net.lm2:34197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34197)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d8d62ef6d03e5580).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_dhm_min_bitlen`](../../docs/core_catalog/bindings/net.lm2#L34361)

  Установите минимальную длину для parameter Диффи-Хеллмана. (Только на стороне клиента.) (По умолчанию: bit 1024.)

  **Форма вызова [`mbedtls_ssl_conf_dhm_min_bitlen`](../../docs/core_catalog/bindings/net.lm2#L34361):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_dhm_min_bitlen(input_conf input_bitlen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите минимальную длину для parameter Диффи-Хеллмана.

  </details>

  **Реализация C:** [ssl_tls.c:2725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-2725)

  Источник: [ssl_tls.c:2722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-2722) · [ssl.h:3940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-3940) · [Адаптер LMX: net.lm2:34354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34354)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_fc09e4af65bfeac0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_dn_hints`](../../docs/core_catalog/bindings/net.lm2#L34180)

  Установите подсказки DN, отправляемые клиенту в сообщении CertificateRequest.

  **Форма вызова [`mbedtls_ssl_conf_dn_hints`](../../docs/core_catalog/bindings/net.lm2#L34180):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_dn_hints(input_conf input_crt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: если не установлено, отличительные имена субъектов (DN) берутся из `mbedtls_ssl_conf_ca_chain`() или `mbedtls_ssl_set_hs_ca_chain`())

  </details>

  **Реализация в заголовке:** [ssl.h:3633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-3633) · [Адаптер LMX: net.lm2:34172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34172)

  Источник: [ssl.h:3621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-3621) · [Адаптер LMX: net.lm2:34172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34172) · [ssl.h:3633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-3633) · [Адаптер LMX: net.lm2:34172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34172)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_95ffe9d92893b6e1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_dtls_anti_replay`](../../docs/core_catalog/bindings/net.lm2#L33651)

  Включите или отключите защиту от повторного воспроизведения только для DTLS. (DTLS , не влияет на TLS.) По умолчанию: включено.

  **Форма вызова [`mbedtls_ssl_conf_dtls_anti_replay`](../../docs/core_catalog/bindings/net.lm2#L33651):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_dtls_anti_replay(input_conf input_mode)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: отключение этого параметра представляет угрозу безопасности, если протокол приложения не обрабатывает дублированные packet безопасным способом. Не следует отключать это без тщательного рассмотрения.
  Однако если ваше приложение уже обнаруживает дублированные packet и нуждается в информации о них для корректировки стратегии передачи, вам следует отключить эту функцию.

  </details>

  **Реализация C:** [ssl_tls.c:1642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1642)

  Источник: [ssl.h:3149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-3149) · [Адаптер LMX: net.lm2:33644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33644) · [ssl.h:3164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-3164) · [Адаптер LMX: net.lm2:33644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33644)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0e91d0d2ca784c53).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_dtls_badmac_limit`](../../docs/core_catalog/bindings/net.lm2#L34373)

  Установите ограничение на количество record с плохим MAC перед разрывом соединения. (Только DTLS, не влияет на TLS.) По умолчанию: 0 (отключено).

  **Форма вызова [`mbedtls_ssl_conf_dtls_badmac_limit`](../../docs/core_catalog/bindings/net.lm2#L34373):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_dtls_badmac_limit(input_conf input_limit)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Если предел равен N, то соединение разрывается при обнаружении N-й недостоверной record.

  Примечание. record с неверным заголовком не учитываются, а только те, которые проходят этап аутентификации-расшифровки.

  Примечание. Это компромисс с точки зрения безопасности, связанный с тем фактом, что активному злоумышленнику часто относительно легко внедрить датаграммы UDP. С одной стороны, установка здесь низкого предела позволяет злоумышленнику принудительно разорвать соединение. С другой стороны, высокий лимит или отсутствие лимита может привести к тому, что мы будем тратить ресурсы на проверку аутентификации во многих фиктивных packet.

  </details>

  **Реализация C:** [ssl_tls.c:1648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1648)

  Источник: [ssl.h:3167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-3167) · [Адаптер LMX: net.lm2:34365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34365) · [ssl.h:3190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-3190) · [Адаптер LMX: net.lm2:34365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34365)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8d244d84ae50caae).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_dtls_cookies`](../../docs/core_catalog/bindings/net.lm2#L34264)

  Зарегистрируйте callback для файлов cookie DTLS (только для сервера. Только для DTLS.)

  **Форма вызова [`mbedtls_ssl_conf_dtls_cookies`](../../docs/core_catalog/bindings/net.lm2#L34264):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_dtls_cookies(input_conf input_f_cookie_write input_f_cookie_check input_p_cookie)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  По умолчанию: фиктивные callback, которые не работают, чтобы заставить вас зарегистрировать рабочие callback (и инициализировать их context).

  Чтобы отключить HelloVerifyRequest, зарегистрируйте callback NULL.

  предупреждение: отключение проверки приветствия позволяет использовать ваш сервер для усиления DoS-атак на другие хосты.
  Отключайте только в том случае, если вы знаете, что это не может произойти в вашей конкретной среде.

  Примечание. См. комментарии к `mbedtls_ssl_handshake`() об обработке MBEDTLS_ERR_SSL_HELLO_VERIFY_REQUIRED, который ожидается при первой попытке установления связи, когда эта функция включена.

  Примечание. Это также необходимо для обработки повторного подключения клиента с того же порта, как описано в разделе RFC 6347  4.2.8 (, в настоящее время поддерживается только вариант с файлами cookie). Подробности смотрите в комментариях к `mbedtls_ssl_read`().

  </details>

  **Реализация C:** [ssl_tls12_server.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls12_server.c&lang=ru#line-68)

  Источник: [ssl.h:3090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-3090) · [Адаптер LMX: net.lm2:34253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34253) · [ssl.h:3118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-3118) · [Адаптер LMX: net.lm2:34253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34253)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_035ba72b033d8629).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_dtls_srtp_protection_profiles`](../../docs/core_catalog/bindings/net.lm2#L34167)

  Установите поддерживаемые профили защиты DTLS-SRTP .

  **Результат:** 0 об успехе
  #MBEDTLS_ERR_SSL_BAD_INPUT_DATA, если список профилей защиты неверен.

  **Форма вызова [`mbedtls_ssl_conf_dtls_srtp_protection_profiles`](../../docs/core_catalog/bindings/net.lm2#L34167):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_dtls_srtp_protection_profiles(input_conf input_profiles)
  ```

  **Реализация C:** [ssl_tls.c:2952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-2952)

  Источник: [ssl.h:4362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4362) · [Адаптер LMX: net.lm2:34154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34154) · [ssl.h:4381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4381) · [Адаптер LMX: net.lm2:34154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34154)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_236598e8b073a198).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_early_data`](../../docs/core_catalog/bindings/net.lm2#L33840)

  Установить режим ранних данных. По умолчанию: отключен на сервере и клиенте.

  **Форма вызова [`mbedtls_ssl_conf_early_data`](../../docs/core_catalog/bindings/net.lm2#L33840):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_early_data(input_conf input_early_data_enabled)
  ```

  **Реализация C:** [ssl_tls.c:1814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1814)

  Источник: [ssl.h:2174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2174) · [Адаптер LMX: net.lm2:33824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33824) · [ssl.h:2200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2200) · [Адаптер LMX: net.lm2:33824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33824)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d4b3d70f72276dfa).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_endpoint`](../../docs/core_catalog/bindings/net.lm2#L33851)

  Установите текущий type конечной точки

  **Форма вызова [`mbedtls_ssl_conf_endpoint`](../../docs/core_catalog/bindings/net.lm2#L33851):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_endpoint(input_conf input_endpoint)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SSL набор аксессуаров

  </details>

  **Реализация C:** [ssl_tls.c:1631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1631)

  Источник: [ssl_tls.c:1628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1628) · [ssl.h:2108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2108) · [Адаптер LMX: net.lm2:33844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33844)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b70d269742e02fdc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_extended_master_secret`](../../docs/core_catalog/bindings/net.lm2#L33629)

  Включите или отключите согласование расширенного главного секрета. (По умолчанию: MBEDTLS_SSL_EXTENDED_MS_ENABLED)

  **Форма вызова [`mbedtls_ssl_conf_extended_master_secret`](../../docs/core_catalog/bindings/net.lm2#L33629):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_extended_master_secret(input_conf input_ems)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: это всегда должно быть включено, это исправление безопасности протокола и не должно вызывать проблем с совместимостью (используется только в том случае, если партнер тоже его поддерживает).

  </details>

  **Реализация C:** [ssl_tls.c:3026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-3026)

  Источник: [ssl.h:4539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4539) · [Адаптер LMX: net.lm2:33622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33622) · [ssl.h:4550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4550) · [Адаптер LMX: net.lm2:33622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33622)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_5686907876a2099b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_groups`](../../docs/core_catalog/bindings/net.lm2#L33778)

  Установите разрешенные группы в порядке предпочтения.

  **Форма вызова [`mbedtls_ssl_conf_groups`](../../docs/core_catalog/bindings/net.lm2#L33778):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_groups(input_conf input_groups)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  На сервере: это влияет только на выбор механизма соглашения о ключах.

  На клиенте: это влияет на список групп, предлагаемых для любого использования. Сервер может переопределить наш порядок предпочтений.

  Обе стороны: ограничивает набор групп, принимаемых для использования при совместном использовании ключей.

  Установите разрешенные группы

  Примечание. Эта function заменяет устаревшую function mbedtls_ssl_conf_curves(), которая позволяет настраивать только кривые ECP.

  Примечание. Самый последний вызов mbedtls_ssl_conf_curves() или mbedtls_ssl_conf_groups() аннулирует все предыдущие вызовы обоих.

  Примечание. Этот список следует упорядочить по убыванию предпочтения (сначала предпочтительная группа).

  Примечание. Когда эта function не вызывается, используется список по умолчанию, состоящий из всех поддерживаемых кривых с bit 255 и выше, а также всех поддерживаемых конечных field с bit 2048 и выше.
  В этом порядке отдаются предпочтение группам с наименьшим использованием ресурсов.

  Примечание. Новые второстепенные версии Mbed TLS не будут удалять элементы из списка по умолчанию, если этого не требуют серьезные проблемы безопасности.
  В новых второстепенных версиях Mbed TLS порядок может быть изменен в соответствии с общим принципом минимального использования ресурсов.

  </details>

  **Реализация C:** [ssl_tls.c:2777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-2777)

  Источник: [ssl_tls.c:2774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-2774) · [ssl.h:4000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4000) · [Адаптер LMX: net.lm2:33770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33770)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_76a7427e60b16453).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_max_frag_len`](../../docs/core_catalog/bindings/net.lm2#L34349)

  Установите максимальную длину фрагмента для отправки и/или согласования. (Типично: меньшее из #MBEDTLS_SSL_IN_CONTENT_LEN и #MBEDTLS_SSL_OUT_CONTENT_LEN, обычно `2^14` byte) (Сервер: устанавливает максимальную длину отправляемого фрагмента, обычно согласовывается клиентом во время рукопожатия) (Клиент: устанавливает максимальную длину отправляемого фрагмента *и* согласовывает с сервером во время рукопожатия) (По умолчанию: #MBEDTLS_SSL_MAX_FRAG_LEN_NONE)

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_SSL_BAD_INPUT_DATA.

  **Форма вызова [`mbedtls_ssl_conf_max_frag_len`](../../docs/core_catalog/bindings/net.lm2#L34349):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_max_frag_len(input_conf input_mfl_code)
  ```

  <a id="worked-capi_045f75a2976a6e08"></a>
  **Пример на LMX · `mbedtls_ssl_conf_max_frag_len`**

  Проверим, успешно ли завершился вызов `mbedtls_ssl_conf_max_frag_len`.

  ```lm2
  int:
      status := net\tls\mbedtls\mbedtls_ssl_conf_max_frag_len(conf mfl_code)
      succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mbedtls_ssl_get_record_expansion().

  Примечание. На стороне клиента максимальное расширение длины фрагмента
  *не* будет использоваться, если с помощью этой function для максимальной длины фрагмента не установлено значение, отличное от
  #MBEDTLS_SSL_MAX_FRAG_LEN_NONE.

  Примечание. При использовании TLS в настоящее время это влияет только на ApplicationData (отправленные с помощью `mbedtls_ssl_read`()), а не на сообщения handshake.
  В случае с DTLS это влияет как на ApplicationData, так и на handshake.

  Примечание. Дефрагментация сообщений подтверждения TLS поддерживается с некоторыми ограничениями. См. документацию
  mbedtls_ssl_handshake() для получения подробной информации.

  Примечание. Это устанавливает максимальную длину payload record, исключая служебные данные record, которые будут добавлены к ней, см.
  Примечание. Для DTLS также можно установить ограничение на общий размер датаграмм, передаваемых на транспортный уровень, включая служебные данные record, см. `mbedtls_ssl_set_mtu`().

  </details>

  **Реализация C:** [ssl_tls.c:3033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-3033)

  Источник: [ssl.h:4568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4568) · [Адаптер LMX: net.lm2:34336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34336) · [ssl.h:4606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4606) · [Адаптер LMX: net.lm2:34336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34336)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_045f75a2976a6e08).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_preference_order`](../../docs/core_catalog/bindings/net.lm2#L33876)

  Выберите порядок наборов шифров в соответствии со вторым parameter в модуле сервера SSL (MBEDTLS_SSL_SRV_C). (По умолчанию, если никогда не вызывалось: MBEDTLS_SSL_SRV_CIPHERSUITE_ORDER_SERVER)

  **Форма вызова [`mbedtls_ssl_conf_preference_order`](../../docs/core_catalog/bindings/net.lm2#L33876):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_preference_order(input_conf input_order)
  ```

  **Реализация C:** [ssl_tls12_server.c:4306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls12_server.c&lang=ru#line-4306)

  Источник: [ssl.h:4610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4610) · [Адаптер LMX: net.lm2:33867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33867) · [ssl.h:4619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4619) · [Адаптер LMX: net.lm2:33867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33867)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b4dcd35d4717429d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_rng`](../../docs/core_catalog/bindings/net.lm2#L34220)

  Установите callback генератора случайных чисел

  **Форма вызова [`mbedtls_ssl_conf_rng`](../../docs/core_catalog/bindings/net.lm2#L34220):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_rng(input_conf input_f_rng input_p_rng)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. callback с его parameter должен оставаться действительным до тех пор, пока существует context SSL, использующий конфигурацию SSL.

  </details>

  **Реализация C:** [ssl_tls.c:1684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1684)

  Источник: [ssl.h:2255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2255) · [Адаптер LMX: net.lm2:34211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34211) · [ssl.h:2266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2266) · [Адаптер LMX: net.lm2:34211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34211)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c4441e224880d7ce).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_sig_algs`](../../docs/core_catalog/bindings/net.lm2#L33792)

  Настройте разрешенные алгоритмы подписи для использования при key exchange TLS.

  **Форма вызова [`mbedtls_ssl_conf_sig_algs`](../../docs/core_catalog/bindings/net.lm2#L33792):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_sig_algs(input_conf input_sig_algs)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Настройка разрешенных алгоритмов подписи для рукопожатия

  Примечание. Здесь рассматриваются только алгоритмы подписи, используемые при key exchange. Чтобы также обеспечить соблюдение ограничений при проверке сертификата, обратитесь к `mbedtls_ssl_conf_cert_profile`().

  </details>

  **Реализация C:** [ssl_tls.c:2745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-2745)

  Источник: [ssl_tls.c:2744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-2744) · [ssl.h:4077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4077) · [Адаптер LMX: net.lm2:33782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33782)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_56116e47fd87ab04).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_sig_hashes`](../../docs/core_catalog/bindings/net.lm2#L33712)

  Установите разрешенные хэши для подписей во время рукопожатия.

  **Форма вызова [`mbedtls_ssl_conf_sig_hashes`](../../docs/core_catalog/bindings/net.lm2#L33712):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_sig_hashes(input_conf input_hashes)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите разрешенные/предпочтительные хеши для подписей рукопожатия

  Примечание. Это влияет только на то, какие хэши предлагаются и могут использоваться для подписей во время рукопожатия. Хэши для аутентификации сообщений и TLS PRF a контролируются набором шифров, см. `mbedtls_ssl_conf_ciphersuites`(). Хэши, используемые для подписи сертификата, контролируются профилем проверки, см. `mbedtls_ssl_conf_cert_profile`().

  устарел: заменен на mbedtls_ssl_conf_sig_algs().

  Примечание. Этот список следует упорядочить по убыванию предпочтений (сначала предпочтителен хэш).

  Примечание. По умолчанию разрешены все поддерживаемые хеши длиной не менее 256 bit. Это тот же набор, что и для проверки сертификата по умолчанию (#mbedtls_x509_crt_profile_default).
  Порядок предпочтений в настоящее время не указан и может измениться в будущих версиях.

  Примечание. Новые второстепенные версии Mbed TLS могут расширить этот список, например, если в библиотеку будут добавлены новые кривые.
  Новые второстепенные версии Mbed TLS не будут удалять элементы из этого списка, если этого не потребуют серьезные проблемы безопасности.

  </details>

  **Реализация C:** [ssl_tls.c:2737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-2737)

  Источник: [ssl_tls.c:2734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-2734) · [ssl.h:4042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4042) · [Адаптер LMX: net.lm2:33704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33704)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_dc2280a87ea9452a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_transport`](../../docs/core_catalog/bindings/net.lm2#L33927)

  Установите type транспорта (TLS или DTLS). По умолчанию: TLS.

  **Форма вызова [`mbedtls_ssl_conf_transport`](../../docs/core_catalog/bindings/net.lm2#L33927):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_transport(input_conf input_transport)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mbedtls_ssl_set_bio(). Вам также необходимо предоставить callback таймера с помощью `mbedtls_ssl_set_timer_cb`().

  Примечание. Для DTLS необходимо либо предоставить callback Recv, который не блокируется, либо тот, который обрабатывает timeout, см.

  </details>

  **Реализация C:** [ssl_tls.c:1636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1636)

  Источник: [ssl.h:2129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2129) · [Адаптер LMX: net.lm2:33919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33919) · [ssl.h:2143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2143) · [Адаптер LMX: net.lm2:33919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33919)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_a9686cb055999dbb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_context_load`](../../docs/core_catalog/bindings/net.lm2#L34493)

  Загрузите данные сериализованного соединения в context SSL.

  **Результат:** `0` в случае успеха.
  #MBEDTLS_ERR_SSL_ALLOC_FAILED, если не удалось выделить memory.
  #MBEDTLS_ERR_SSL_VERSION_MISMATCH, если сериализованные данные получены из другой версии или сборки Mbed TLS.
  #MBEDTLS_ERR_SSL_BAD_INPUT_DATA, если входные данные недействительны.

  **Форма вызова [`mbedtls_ssl_context_load`](../../docs/core_catalog/bindings/net.lm2#L34493):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_context_load(input_ssl input_buf input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Десериализация context: общедоступная оболочка для очистки ошибок

  см.: mbedtls_ssl_context_save()

  предупреждение: одни и те же сериализованные данные никогда не должны загружаться более чем в один context. Чтобы гарантировать, что после успешной загрузки сериализованных данных в context SSL, вам следует немедленно уничтожить или сделать недействительными все копии сериализованных данных, которые были загружены. Загрузка одних и тех же данных в более чем одном context может привести к серьезным нарушениям безопасности, включая, помимо прочего, потерю конфиденциальности.

  предупреждение: сериализованные данные содержат очень конфиденциальный материал, включая главный секрет, из которого извлекаются ключи трафика сеанса.

  Сериализованные данные не защищены криптографически.
  Пользователь API mbedtls_ssl_context_save() и mbedtls_ssl_context_load() несет ответственность за обеспечение конфиденциальности и целостности при хранении или транспортировке.

  Нарушение конфиденциальности может привести к полной компрометации связанного сеанса TLS, включая потерю конфиденциальности и целостности прошлых и будущих данных приложения, защищенных в рамках этого сеанса.

  Нарушение целостности может позволить изменить сериализованные данные перед восстановлением. Поскольку он представляет собой доверенный внутренний context, его несанкционированное вмешательство потенциально может привести к выполнению произвольного кода или другой серьезной компрометации процесса размещения.

  Примечание. Перед вызовом этой function context SSL должен быть подготовлен одним из двух следующих способов. Первый способ — взять context, только что инициализированный с помощью mbedtls_ssl_init(), и вызвать для него mbedtls_ssl_setup() с той же structure ::mbedtls_ssl_config, которая использовалась в исходном соединении.

  Второй способ — вызвать mbedtls_ssl_session_reset() в context, который был предварительно подготовлен, как указано выше, но тем временем использовался. В любом случае вы не должны использовать context для установления связи между вызовом mbedtls_ssl_setup() или mbedtls_ssl_session_reset() и вызовом этой function. Однако в этот период времени вы можете вызвать другие function установки, как указано в примечании ниже.

  Примечание. До или после успешного вызова этой function вам также необходимо настроить некоторые callback и настройки для конкретного соединения, прежде чем вы сможете снова использовать соединение (если только они не были уже установлены перед вызовом mbedtls_ssl_session_reset() и значения подходят для текущего соединения). В частности, вы хотите вызвать как минимум mbedtls_ssl_set_bio(),
  mbedtls_ssl_set_timer_cb(),  и mbedtls_ssl_set_user_data_n() или mbedtls_ssl_set_user_data_p(), если они были установлены изначально.

  Все остальные function установки SSL вызывать не обязательно, либо потому, что они используются только при рукопожатиях, либо потому, что настройка уже сохранена. Вы можете в любом случае вызвать их, например, чтобы разделить код между случаями установления нового соединения и случаями загрузки уже установленного соединения.

  Примечание. Если у вас есть новая информация о пути MTU, вы хотите вызвать mbedtls_ssl_set_mtu() после вызова этой function, иначе эта function перезапишет ваше вновь настроенное значение значением, которое было активным при сохранении context.

  Примечание. Когда эта function возвращает error code, она вызывает mbedtls_ssl_free() для `ssl.`. В этом случае вам необходимо подготовить context с помощью обычной последовательности, начиная с вызова mbedtls_ssl_init(), если вы хотите использовать его снова.

  </details>

  **Реализация C:** [ssl_tls.c:5599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-5599)

  Источник: [ssl_tls.c:5596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-5596) · [ssl.h:5678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-5678) · [Адаптер LMX: net.lm2:34478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34478)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b740677474e23180).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_context_save`](../../docs/core_catalog/bindings/net.lm2#L34943)

  Сохраните активное соединение как сериализованные данные в buffer. Это позволяет освободить или повторно использовать context SSL, сохраняя при этом соединение позднее таким образом, чтобы оно было полностью прозрачным для однорангового узла.

  **Результат:** `0` в случае успеха.
  #MBEDTLS_ERR_SSL_BUFFER_TOO_SMALL, если `buf` слишком мал.
  #MBEDTLS_ERR_SSL_ALLOC_FAILED, если при сбросе context не удалось выделить memory.
  #MBEDTLS_ERR_SSL_BAD_INPUT_DATA, если выполняется рукопожатие, или имеются ожидающие данные для чтения или отправки, или соединение не использует DTLS 1.2  с набором шифров AEAD, или включено повторное согласование.

  **Форма вызова [`mbedtls_ssl_context_save`](../../docs/core_catalog/bindings/net.lm2#L34943):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_context_save(input_ssl input_buf input_buf_len input_olen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  0. Если return value отличается, значение olen не определено.

  Сериализуйте полный context SSL.

  format сериализованных данных:
  (на языке представления TLS, RFC 8446 раздела 3)

  // непрозрачный заголовок mbedtls_version[3];   // major, минор, патч непрозрачный context_format[5];    //  field, специфичное для версии, определяющее // format остальных // сериализованных данных.
  Примечание. При обновлении format не забудьте сохранить эти byte версия+format. (Мы можем сделать их размер частью API.)

  // непрозрачная подструктура сеанса session<1..2^32-1>;  // see mbedtls_ssl_session_save() // преобразующая подструктура uint8 random[64];           // ServerHello.random+ClientHello.random uint8 in_cid<0..2^8-1>      // Connection ID: ожидаемое входящее значение uint8 out_cid<0..2^8-1>     // Connection ID: исходящее значение для использования // field из ssl_context uint32 badmac_seen_or_in_hsfraglen;         // DTLS: количество record с ошибкой MAC uint64 in_window_top;       // DTLS: последняя проверенная record seq_num uint64 in_window;           // DTLS: bitmask для защиты от повтора uint8 disable_datagram_packing; // DTLS: только одна record на datagram uint64 cur_out_ctr;         // Уровень record: исходящий порядковый номер uint16 mtu;                 // DTLS: путь mtu (максимальный размер исходящего фрагмента) uint8 alpn_chosen<0..2^8-1> // ALPN: согласованный протокол приложения

  Обратите внимание, что многие field ssl_context или подструктур не сериализуются, поскольку они попадают в одну из следующих категорий:

  1. принудительное значение (например, in_left должно быть 0)
  2. pointer на динамически выделяемую memory (например, сеанс, преобразование) 3. значение может быть повторно получено из других данных (например, session key из MS)
  4. , значение было временным (например, содержимое input buffer) 5. значение будет предоставлено пользователем снова (например, callback ввода-вывода и context)

  см.: mbedtls_ssl_context_load()

  предупреждение: сериализованные данные содержат очень конфиденциальный материал, включая главный секрет, из которого извлекаются ключи трафика сеанса.

  Сериализованные данные не защищены криптографически.
  Пользователь API mbedtls_ssl_context_save() и mbedtls_ssl_context_load() несет ответственность за обеспечение конфиденциальности и целостности при хранении или транспортировке.

  Дополнительную информацию смотрите в документации mbedtls_ssl_context_load().

  Примечание. Сериализованные данные содержат только те данные, которые необходимы для возобновления соединения: параметры согласованного протокола, идентификатор сеанса, ключи и т. д.
  Загрузка сохраненного context SSL не восстанавливает настройки и состояние, связанные с тем, как приложение обращается к context, например настроенные callback, пользовательские данные, ожидающие входящие или исходящие данные и т. д.

  Примечание. В настоящее время эта function доступна только при определенных условиях, см. документацию по return value.
  #MBEDTLS_ERR_SSL_BAD_INPUT_DATA для подробностей.

  Примечание. Когда эта function завершается успешно, она вызывает mbedtls_ssl_session_reset() для `ssl`, который в результате больше не связан с сериализованным соединением. Это позволяет избежать создания копий состояния соединения. Затем вы можете либо повторно использовать structure context для другого соединения, либо вызвать для нее mbedtls_ssl_free(). Дополнительную информацию см. в документации mbedtls_ssl_session_reset().

  примечание: `olen` обновляется до правильного значения независимо от того, был ли `buf_len` достаточно большим. Это позволяет определить необходимый размер, вызвав эту function с `buf`, установленным в `NULL` и `buf_len` в `0.`. Однако значение `olen` гарантированно будет правильным только тогда, когда function возвращает #MBEDTLS_ERR_SSL_BUFFER_TOO_SMALL или

  </details>

  **Реализация C:** [ssl_tls.c:5127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-5127)

  Источник: [ssl_tls.c:5089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-5089) · [ssl.h:5604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-5604) · [Адаптер LMX: net.lm2:34923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34923)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d355874ce8776f86).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_list_ciphersuites`](../../docs/core_catalog/bindings/net.lm2#L35166)

  **Форма вызова [`mbedtls_ssl_list_ciphersuites`](../../docs/core_catalog/bindings/net.lm2#L35166):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_list_ciphersuites()
  ```

  **Реализация C — варианты исходников:** [ssl_ciphersuites.c:1796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_ciphersuites.c&lang=ru#line-1796) · [ssl_ciphersuites.c:1814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_ciphersuites.c&lang=ru#line-1814)

  Источник: [ssl_ciphersuites.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_ciphersuites.h&lang=ru#line-461) · [Адаптер LMX: net.lm2:35161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35161)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_cf03703c910fc4c0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_tls_prf`](../../docs/core_catalog/bindings/net.lm2#L33471)

  TLS-PRF function для получения ключей.

  **Результат:** 0 об успехе. Конкретная ошибка SSL при сбое.

  **Форма вызова [`mbedtls_ssl_tls_prf`](../../docs/core_catalog/bindings/net.lm2#L33471):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_tls_prf(input_prf input_secret input_slen input_label input_random input_rlen input_dstbuf input_dlen)
  ```

  **Реализация C:** [ssl_tls.c:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-469)

  Источник: [ssl.h:5827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-5827) · [Адаптер LMX: net.lm2:33450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33450) · [ssl.h:5842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-5842) · [Адаптер LMX: net.lm2:33450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33450)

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

- [`net\tls\mbedtls_ssl_ciphersuite_get_id`](../../docs/core_catalog/bindings/net.lm2#L35187)

  **Форма вызова [`mbedtls_ssl_ciphersuite_get_id`](../../docs/core_catalog/bindings/net.lm2#L35187):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_ciphersuite_get_id(input_info)
  ```

  **Реализация в заголовке:** [ssl_ciphersuites.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_ciphersuites.h&lang=ru#line-471) · [Адаптер LMX: net.lm2:35181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35181)

  Источник: [ssl_ciphersuites.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_ciphersuites.h&lang=ru#line-471) · [Адаптер LMX: net.lm2:35181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35181)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_1c862de0c6bdf45a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_ciphersuite_get_name`](../../docs/core_catalog/bindings/net.lm2#L35177)

  **Форма вызова [`mbedtls_ssl_ciphersuite_get_name`](../../docs/core_catalog/bindings/net.lm2#L35177):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_ciphersuite_get_name(input_info)
  ```

  **Реализация в заголовке:** [ssl_ciphersuites.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_ciphersuites.h&lang=ru#line-466) · [Адаптер LMX: net.lm2:35171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35171)

  Источник: [ssl_ciphersuites.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_ciphersuites.h&lang=ru#line-466) · [Адаптер LMX: net.lm2:35171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35171)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9f976055b824ec16).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_get_async_config_data`](../../docs/core_catalog/bindings/net.lm2#L35220)

  Получите данные конфигурации, установленные с помощью mbedtls_ssl_conf_async_private_cb().

  **Результат:** Данные конфигурации устанавливаются с помощью mbedtls_ssl_conf_async_private_cb().

  **Форма вызова [`mbedtls_ssl_conf_get_async_config_data`](../../docs/core_catalog/bindings/net.lm2#L35220):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_get_async_config_data(input_conf)
  ```

  **Реализация C:** [ssl_tls.c:3136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-3136)

  Источник: [ssl.h:3013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-3013) · [Адаптер LMX: net.lm2:35213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35213) · [ssl.h:3021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-3021) · [Адаптер LMX: net.lm2:35213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35213)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_fef002cc15ab010a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_get_endpoint`](../../docs/core_catalog/bindings/net.lm2#L35209)

  Получить текущий type конечной точки

  **Результат:** type конечной точки: MBEDTLS_SSL_IS_CLIENT или MBEDTLS_SSL_IS_SERVER.

  **Форма вызова [`mbedtls_ssl_conf_get_endpoint`](../../docs/core_catalog/bindings/net.lm2#L35209):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_get_endpoint(input_conf)
  ```

  **Реализация в заголовке:** [ssl.h:2124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2124) · [Адаптер LMX: net.lm2:35202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35202)

  Источник: [ssl.h:2116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2116) · [Адаптер LMX: net.lm2:35202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35202) · [ssl.h:2124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2124) · [Адаптер LMX: net.lm2:35202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35202)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6b9ebe2a57d44dcc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_get_user_data_n`](../../docs/core_catalog/bindings/net.lm2#L35432)

  Получите пользовательские данные в конфигурации SSL в виде integer.

  **Результат:** Текущее значение пользовательских данных.

  **Форма вызова [`mbedtls_ssl_conf_get_user_data_n`](../../docs/core_catalog/bindings/net.lm2#L35432):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_get_user_data_n(input_conf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это значение, установленное последним с помощью mbedtls_ssl_conf_set_user_data_n() или 0, если mbedtls_ssl_conf_set_user_data_n() ранее не вызывалась. Значение не определено, если mbedtls_ssl_conf_set_user_data_p() был вызван без последующего вызова mbedtls_ssl_conf_set_user_data_n().

  </details>

  **Реализация в заголовке:** [ssl.h:2906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2906) · [Адаптер LMX: net.lm2:35425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35425)

  Источник: [ssl.h:2896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2896) · [Адаптер LMX: net.lm2:35425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35425) · [ssl.h:2906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2906) · [Адаптер LMX: net.lm2:35425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35425)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6978dad60671b81e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_get_user_data_p`](../../docs/core_catalog/bindings/net.lm2#L35421)

  Получите пользовательские данные в конфигурации SSL в виде pointer.

  **Результат:** Текущее значение пользовательских данных.

  **Форма вызова [`mbedtls_ssl_conf_get_user_data_p`](../../docs/core_catalog/bindings/net.lm2#L35421):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_get_user_data_p(input_conf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это значение, установленное последним с помощью mbedtls_ssl_conf_set_user_data_p() или NULL, если mbedtls_ssl_conf_set_user_data_p() ранее не вызывалась. Значение не определено, если mbedtls_ssl_conf_set_user_data_n() был вызван без последующего вызова mbedtls_ssl_conf_set_user_data_p().

  </details>

  **Реализация в заголовке:** [ssl.h:2890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2890) · [Адаптер LMX: net.lm2:35414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35414)

  Источник: [ssl.h:2880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2880) · [Адаптер LMX: net.lm2:35414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35414) · [ssl.h:2890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2890) · [Адаптер LMX: net.lm2:35414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35414)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8b056455ebcbac4f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_max_early_data_size`](../../docs/core_catalog/bindings/net.lm2#L34397)

  Установите максимальный объем данных 0-RTT  в byte. По умолчанию: #MBEDTLS_SSL_MAX_EARLY_DATA_SIZE.

  **Форма вызова [`mbedtls_ssl_conf_max_early_data_size`](../../docs/core_catalog/bindings/net.lm2#L34397):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_max_early_data_size(input_conf input_max_early_data_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function устанавливает значение field max_early_data_size расширения индикации ранних данных, включенного в сообщения NewSessionTicket, которые может отправлять сервер.

  Значение определяет максимальный объем данных 0-RTT  в byte, который клиенту будет разрешено отправлять при использовании одного из билетов, определенных сообщениями NewSessionTicket.

  Примечание. Если при возобновлении сеанса с использованием билета сервер получает больше ранних данных, чем разрешено для билета, он разрывает соединение.
  Таким образом, максимальный объем данных 0-RTT  должен быть достаточно большим, чтобы обеспечить обмен минимумом ранних данных.

  предупреждение: этот интерфейс не влияет и не ограничивает объем ранних данных, которые могут быть получены через ранее созданные и выданные билеты, которые могут быть сохранены клиентами.

  </details>

  **Реализация C:** [ssl_tls.c:1821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1821)

  Источник: [ssl.h:2204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2204) · [Адаптер LMX: net.lm2:34390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34390) · [ssl.h:2228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2228) · [Адаптер LMX: net.lm2:34390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34390)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7d1ac4a11c210731).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_max_tls_version`](../../docs/core_catalog/bindings/net.lm2#L34063)

  Установите максимальную поддерживаемую версию, отправляемую со стороны клиента и/или принимаемую на стороне сервера.

  **Форма вызова [`mbedtls_ssl_conf_max_tls_version`](../../docs/core_catalog/bindings/net.lm2#L34063):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_max_tls_version(input_conf input_tls_version)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. После рукопожатия вы можете вызвать mbedtls_ssl_get_version_number(), чтобы узнать, какая версия была согласована.

  </details>

  **Реализация в заголовке:** [ssl.h:4460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4460) · [Адаптер LMX: net.lm2:34055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34055)

  Источник: [ssl.h:4448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4448) · [Адаптер LMX: net.lm2:34055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34055) · [ssl.h:4460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4460) · [Адаптер LMX: net.lm2:34055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34055)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_5ad3b61b879d62d9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_max_version`](../../docs/core_catalog/bindings/net.lm2#L33954)

  Установите максимальную поддерживаемую версию, отправляемую со стороны клиента и/или принимаемую на стороне сервера.

  **Форма вызова [`mbedtls_ssl_conf_max_version`](../../docs/core_catalog/bindings/net.lm2#L33954):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_max_version(input_conf input_major input_minor)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  См. также документацию mbedtls_ssl_conf_min_version().

  mbedtls_ssl_conf_max_tls_version()..

  Примечание. При этом игнорируются наборы шифров из более высоких версий.

  Примечание. Эта function устарела и заменена на

  </details>

  **Реализация C:** [ssl_tls.c:2999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-2999)

  Источник: [ssl.h:4427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4427) · [Адаптер LMX: net.lm2:33944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33944) · [ssl.h:4444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4444) · [Адаптер LMX: net.lm2:33944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33944)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_2bf02a9c1d512f2e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_min_tls_version`](../../docs/core_catalog/bindings/net.lm2#L34071)

  Установите минимальную поддерживаемую версию, отправляемую со стороны клиента и/или принимаемую на стороне сервера.

  **Форма вызова [`mbedtls_ssl_conf_min_tls_version`](../../docs/core_catalog/bindings/net.lm2#L34071):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_min_tls_version(input_conf input_tls_version)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. После рукопожатия вы можете вызвать mbedtls_ssl_get_version_number(), чтобы узнать, какая версия была согласована.

  </details>

  **Реализация в заголовке:** [ssl.h:4517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4517) · [Адаптер LMX: net.lm2:34055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34055)

  Источник: [ssl.h:4505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4505) · [Адаптер LMX: net.lm2:34055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34055) · [ssl.h:4517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4517) · [Адаптер LMX: net.lm2:34055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34055)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_850a5aa1e4685be1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_min_version`](../../docs/core_catalog/bindings/net.lm2#L33963)

  Установите минимально допустимую версию протокола SSL/TLS .

  **Форма вызова [`mbedtls_ssl_conf_min_version`](../../docs/core_catalog/bindings/net.lm2#L33963):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_min_version(input_conf input_major input_minor)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  второстепенный = #MBEDTLS_SSL_MINOR_VERSION_3
  - TLS 1.3: `major` = #MBEDTLS_SSL_MAJOR_VERSION_3, второстепенный = #MBEDTLS_SSL_MINOR_VERSION_4

  Обратите внимание, что цифры в именах констант — это номера внутренних протоколов TLS, а минорные версии отличаются на единицу от удобочитаемых версий!

  mbedtls_ssl_conf_min_tls_version().

  Примечание. По умолчанию принимаются все поддерживаемые версии.
  Будущие версии библиотеки могут по умолчанию отключать старые версии протокола, если они устаревают.

  Примечание. Поддерживаются следующие версии (если они включены во время компиляции):
  - (Д)TLS 1.2: `major` = #MBEDTLS_SSL_MAJOR_VERSION_3,
  Примечание. Ввод за пределами диапазона SSL_MAX_XXXXX_VERSION и SSL_MIN_XXXXX_VERSION игнорируется.

  Примечание. После рукопожатия вы можете вызвать mbedtls_ssl_get_version_number(), чтобы узнать, какая версия была согласована.

  Примечание. Эта function устарела и заменена на

  </details>

  **Реализация C:** [ssl_tls.c:3004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-3004)

  Источник: [ssl.h:4467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4467) · [Адаптер LMX: net.lm2:33944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33944) · [ssl.h:4501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4501) · [Адаптер LMX: net.lm2:33944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33944)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0718942e0dc46e19).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_srtp_mki_value_supported`](../../docs/core_catalog/bindings/net.lm2#L33915)

  Управление поддержкой значения mki (идентификатор master key) в расширении use_srtp. MKI — это дополнительная часть SRTP, используемая для управления ключами и повторного набора ключей. Подробности см. в разделе RFC3711 3.1. Значение по умолчанию — #MBEDTLS_SSL_DTLS_SRTP_MKI_UNSUPPORTED.

  **Форма вызова [`mbedtls_ssl_conf_srtp_mki_value_supported`](../../docs/core_catalog/bindings/net.lm2#L33915):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_srtp_mki_value_supported(input_conf input_support_mki_value)
  ```

  **Реализация C:** [ssl_tls.c:2929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-2929)

  Источник: [ssl.h:4346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4346) · [Адаптер LMX: net.lm2:33905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33905) · [ssl.h:4359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4359) · [Адаптер LMX: net.lm2:33905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33905)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_74e5bd03726241c8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_context_get_config`](../../docs/core_catalog/bindings/net.lm2#L35321)

  Верните structure конфигурации SSL, связанную с данным context SSL.

  **Результат:** pointer на конфигурацию SSL, связанную с `ssl.`.

  **Форма вызова [`mbedtls_ssl_context_get_config`](../../docs/core_catalog/bindings/net.lm2#L35321):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_context_get_config(input_ssl)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. pointer, возвращаемый этой function, гарантированно останется действительным до тех пор, пока context не будет освобожден.

  </details>

  **Реализация в заголовке:** [ssl.h:2298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2298) · [Адаптер LMX: net.lm2:35314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35314)

  Источник: [ssl.h:2288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2288) · [Адаптер LMX: net.lm2:35314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35314) · [ssl.h:2298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2298) · [Адаптер LMX: net.lm2:35314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35314)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_a383c763e28b1a0b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_dtls_srtp_set_mki_value`](../../docs/core_catalog/bindings/net.lm2#L34959)

  Установите mki_value для текущего сеанса DTLS-SRTP .

  **Результат:** 0 об успехе
  #MBEDTLS_ERR_SSL_BAD_INPUT_DATA
  #MBEDTLS_ERR_SSL_FEATURE_UNAVAILABLE

  **Форма вызова [`mbedtls_ssl_dtls_srtp_set_mki_value`](../../docs/core_catalog/bindings/net.lm2#L34959):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_dtls_srtp_set_mki_value(input_ssl input_mki_value input_mki_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Эта function актуальна только на стороне клиента.
  Сервер обнаруживает значение mki во время установления связи.
  Значение mki, установленное на стороне сервера с помощью этой function, игнорируется.

  </details>

  **Реализация C:** [ssl_tls.c:2935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-2935)

  Источник: [ssl.h:4385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4385) · [Адаптер LMX: net.lm2:34948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34948) · [ssl.h:4401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4401) · [Адаптер LMX: net.lm2:34948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34948)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_746d5dc7eeae7f45).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_alpn_protocol`](../../docs/core_catalog/bindings/net.lm2#L35233)

  Получите имя согласованного протокола прикладного уровня. Эту function следует вызывать после завершения рукопожатия.

  **Результат:** Имя протокола или NULL, если протокол не согласован.

  **Форма вызова [`mbedtls_ssl_get_alpn_protocol`](../../docs/core_catalog/bindings/net.lm2#L35233):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_alpn_protocol(input_ssl)
  ```

  **Реализация C:** [ssl_tls.c:2922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-2922)

  Источник: [ssl.h:4316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4316) · [Адаптер LMX: net.lm2:35225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35225) · [ssl.h:4325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4325) · [Адаптер LMX: net.lm2:35225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35225)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_50148febf4a6ceb3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_async_operation_data`](../../docs/core_catalog/bindings/net.lm2#L35310)

  Получите пользовательский context асинхронной операции.

  **Результат:** Пользовательский context асинхронной операции, который последний раз был установлен во время текущего установления связи. Если mbedtls_ssl_set_async_operation_data() еще не был вызван во время текущего рукопожатия, эта function возвращает

  **Форма вызова [`mbedtls_ssl_get_async_operation_data`](../../docs/core_catalog/bindings/net.lm2#L35310):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_async_operation_data(input_ssl)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  NULL.

  Примечание. Эту function можно вызывать только во время процесса установления связи.

  </details>

  **Реализация C:** [ssl_tls.c:3141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-3141)

  Источник: [ssl.h:3023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-3023) · [Адаптер LMX: net.lm2:35301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35301) · [ssl.h:3037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-3037) · [Адаптер LMX: net.lm2:35301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35301)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_23eb3b692f81f948).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_bytes_avail`](../../docs/core_catalog/bindings/net.lm2#L35346)

  Возвращает количество byte данных приложения, оставшихся для чтения из текущей record.

  **Результат:** Сколько byte доступно в buffer чтения record данных приложения.

  **Форма вызова [`mbedtls_ssl_get_bytes_avail`](../../docs/core_catalog/bindings/net.lm2#L35346):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_bytes_avail(input_ssl)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SSL получить аксессуары

  Примечание. При работе с транспортировкой datagram это полезно для определения границы текущей datagram в случае, если `mbedtls_ssl_read` записал максимальный объем данных, помещающийся во input buffer.

  </details>

  **Реализация C:** [ssl_msg.c:5588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_msg.c&lang=ru#line-5588)

  Источник: [ssl_msg.c:5585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_msg.c&lang=ru#line-5585) · [ssl.h:4852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4852) · [Адаптер LMX: net.lm2:35339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35339)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6172b6075fb989a5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_ciphersuite`](../../docs/core_catalog/bindings/net.lm2#L35240)

  Вернуть имя текущего набора шифров

  **Результат:** string, содержащая имя набора шифров

  **Форма вызова [`mbedtls_ssl_get_ciphersuite`](../../docs/core_catalog/bindings/net.lm2#L35240):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_ciphersuite(input_ssl)
  ```

  **Реализация C:** [ssl_tls.c:3184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-3184)

  Источник: [ssl.h:4892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4892) · [Адаптер LMX: net.lm2:35225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35225) · [ssl.h:4899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4899) · [Адаптер LMX: net.lm2:35225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35225)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_2d5fd9f597860cbd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_ciphersuite_id`](../../docs/core_catalog/bindings/net.lm2#L32876)

  Вернуть ID набора шифров, связанного с данным именем.

  **Результат:** ID с набором шифров или 0, если не найден

  **Форма вызова [`mbedtls_ssl_get_ciphersuite_id`](../../docs/core_catalog/bindings/net.lm2#L32876):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_ciphersuite_id(input_ciphersuite_name)
  ```

  **Реализация C:** [ssl_ciphersuites.c:1890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_ciphersuites.c&lang=ru#line-1890)

  Источник: [ssl.h:2043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2043) · [Адаптер LMX: net.lm2:32869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-32869) · [ssl.h:2051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2051) · [Адаптер LMX: net.lm2:32869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-32869)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_91a400a77cbc5c84).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_ciphersuite_id_from_ssl`](../../docs/core_catalog/bindings/net.lm2#L35265)

  Вернуть идентификатор текущего набора шифров

  **Результат:** идентификатор набора шифров

  **Форма вызова [`mbedtls_ssl_get_ciphersuite_id_from_ssl`](../../docs/core_catalog/bindings/net.lm2#L35265):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_ciphersuite_id_from_ssl(input_ssl)
  ```

  **Реализация C:** [ssl_tls.c:3175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-3175)

  Источник: [ssl.h:4883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4883) · [Адаптер LMX: net.lm2:35251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35251) · [ssl.h:4890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4890) · [Адаптер LMX: net.lm2:35251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35251)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d35309cea96c41a1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_ciphersuite_name`](../../docs/core_catalog/bindings/net.lm2#L32897)

  Вернуть имя набора шифров, связанного с данным ID.

  **Результат:** string, содержащая имя набора шифров

  **Форма вызова [`mbedtls_ssl_get_ciphersuite_name`](../../docs/core_catalog/bindings/net.lm2#L32897):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_ciphersuite_name(input_ciphersuite_id)
  ```

  **Реализация C:** [ssl_ciphersuites.c:1877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_ciphersuites.c&lang=ru#line-1877)

  Источник: [ssl.h:2033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2033) · [Адаптер LMX: net.lm2:32890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-32890) · [ssl.h:2041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2041) · [Адаптер LMX: net.lm2:32890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-32890)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_4ffa4f0e043501b9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_early_data_status`](../../docs/core_catalog/bindings/net.lm2#L35486)

  Получите статус переговоров об использовании ранних данных.

  **Результат:** #MBEDTLS_ERR_SSL_BAD_INPUT_DATA, если эта function вызывается со стороны сервера.

  #MBEDTLS_ERR_SSL_BAD_INPUT_DATA, если эта function вызывается до завершения рукопожатия.

  #MBEDTLS_SSL_EARLY_DATA_STATUS_NOT_INDICATED, если клиент не указал серверу использование ранних данных.

  #MBEDTLS_SSL_EARLY_DATA_STATUS_ACCEPTED, если клиент указал использование ранних данных и сервер их принял.

  #MBEDTLS_SSL_EARLY_DATA_STATUS_REJECTED, если клиент указал на использование ранних данных, но сервер отклонил их. В этой ситуации клиент может захотеть повторно отправить ранние данные, которые он, возможно, пытался отправить, вызвав mbedtls_ssl_write_early_data(), как обычные данные приложения после установления связи, вызвав mbedtls_ssl_write().

  **Форма вызова [`mbedtls_ssl_get_early_data_status`](../../docs/core_catalog/bindings/net.lm2#L35486):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_early_data_status(input_ssl)
  ```

  **Реализация C:** [ssl_tls13_client.c:2347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls13_client.c&lang=ru#line-2347)

  Источник: [ssl.h:5565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-5565) · [Адаптер LMX: net.lm2:35465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35465) · [ssl.h:5591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-5591) · [Адаптер LMX: net.lm2:35465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35465)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0100501611ea13cf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_own_cid`](../../docs/core_catalog/bindings/net.lm2#L34804)

  Получите информацию о нашем запросе на использование расширения CID в текущем соединении.

  **Результат:** `0` об успехе.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_ssl_get_own_cid`](../../docs/core_catalog/bindings/net.lm2#L34804):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_own_cid(input_ssl input_enabled input_own_cid input_own_cid_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  NULL на случай, если значение нашего CID не понадобится. Если это не `NULL`, `own_cid_len` , то и `NULL.`
  NULL,  тоже не должно быть.

  Примечание. Если мы запрашиваем пустой CID, эта function устанавливает для `*enabled` значение #MBEDTLS_SSL_CID_DISABLED (обоснование этого заключается в том, что конечный результат такой же, как если бы расширения CID не запрашивались).

  </details>

  **Реализация C:** [ssl_tls.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-132)

  Источник: [ssl.h:2434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2434) · [Адаптер LMX: net.lm2:34786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34786) · [ssl.h:2463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2463) · [Адаптер LMX: net.lm2:34786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34786)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d765d7283e12cfd7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_srtp_profile_as_string`](../../docs/core_catalog/bindings/net.lm2#L33337)

  **Форма вызова [`mbedtls_ssl_get_srtp_profile_as_string`](../../docs/core_catalog/bindings/net.lm2#L33337):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_srtp_profile_as_string(input_profile)
  ```

  **Реализация в заголовке:** [ssl.h:4330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4330) · [Адаптер LMX: net.lm2:33332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33332)

  Источник: [ssl.h:4330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4330) · [Адаптер LMX: net.lm2:33332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33332)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_4dee9d12cbe5c8c2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_user_data_n`](../../docs/core_catalog/bindings/net.lm2#L35563)

  Получите пользовательские данные в context SSL как integer.

  **Результат:** Текущее значение пользовательских данных.

  **Форма вызова [`mbedtls_ssl_get_user_data_n`](../../docs/core_catalog/bindings/net.lm2#L35563):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_user_data_n(input_ssl)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это значение, установленное последним с помощью mbedtls_ssl_set_user_data_n() или 0, если mbedtls_ssl_set_user_data_n() ранее не вызывалась. Значение не определено, если mbedtls_ssl_set_user_data_p() был вызван без последующего вызова mbedtls_ssl_set_user_data_n().

  </details>

  **Реализация в заголовке:** [ssl.h:2969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2969) · [Адаптер LMX: net.lm2:35556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35556)

  Источник: [ssl.h:2959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2959) · [Адаптер LMX: net.lm2:35556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35556) · [ssl.h:2969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2969) · [Адаптер LMX: net.lm2:35556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35556)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_5a1425638fdc2ff2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_user_data_p`](../../docs/core_catalog/bindings/net.lm2#L35552)

  Получите пользовательские данные в context SSL в виде pointer.

  **Результат:** Текущее значение пользовательских данных.

  **Форма вызова [`mbedtls_ssl_get_user_data_p`](../../docs/core_catalog/bindings/net.lm2#L35552):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_user_data_p(input_ssl)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это значение, установленное последним с помощью mbedtls_ssl_set_user_data_p() или NULL, если mbedtls_ssl_set_user_data_p() ранее не вызывалась. Значение не определено, если mbedtls_ssl_set_user_data_n() был вызван без последующего вызова mbedtls_ssl_set_user_data_p().

  </details>

  **Реализация в заголовке:** [ssl.h:2953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2953) · [Адаптер LMX: net.lm2:35545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35545)

  Источник: [ssl.h:2943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2943) · [Адаптер LMX: net.lm2:35545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35545) · [ssl.h:2953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2953) · [Адаптер LMX: net.lm2:35545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35545)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3da6c841da593ff3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_version`](../../docs/core_catalog/bindings/net.lm2#L35247)

  Вернуть текущую версию TLS

  **Результат:** string, содержащая версию TLS

  **Форма вызова [`mbedtls_ssl_get_version`](../../docs/core_catalog/bindings/net.lm2#L35247):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_version(input_ssl)
  ```

  <a id="worked-capi_02859286543d80c9"></a>
  **Пример на LMX · `mbedtls_ssl_get_version`**

  Сохраним адрес, возвращённый `mbedtls_ssl_get_version`, и проверим его перед обращением к данным.

  ```lm2
  const: @char: address := net\tls\mbedtls\mbedtls_ssl_get_version(ssl)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [ssl_tls.c:3193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-3193)

  Источник: [ssl.h:4919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4919) · [Адаптер LMX: net.lm2:35225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35225) · [ssl.h:4926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4926) · [Адаптер LMX: net.lm2:35225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35225)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_02859286543d80c9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_version_number`](../../docs/core_catalog/bindings/net.lm2#L35297)

  Возвращает версию протокола (D)TLS, согласованную в данном соединении.

  **Результат:** Согласованная версия протокола.

  **Форма вызова [`mbedtls_ssl_get_version_number`](../../docs/core_catalog/bindings/net.lm2#L35297):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_version_number(input_ssl)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Если вы вызовете эту function слишком рано во время первоначального установления связи, прежде чем обе стороны согласуют версию, эта function вернет #MBEDTLS_SSL_VERSION_UNKNOWN.

  </details>

  **Реализация в заголовке:** [ssl.h:4913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4913) · [Адаптер LMX: net.lm2:35290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35290)

  Источник: [ssl.h:4902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4902) · [Адаптер LMX: net.lm2:35290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35290) · [ssl.h:4913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4913) · [Адаптер LMX: net.lm2:35290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35290)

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

- [`net\tls\mbedtls_ssl_conf_set_user_data_n`](../../docs/core_catalog/bindings/net.lm2#L34433)

  Задайте для пользовательских данных в конфигурации SSL integer.

  **Форма вызова [`mbedtls_ssl_conf_set_user_data_n`](../../docs/core_catalog/bindings/net.lm2#L34433):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_set_user_data_n(input_conf input_n)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вы можете получить это значение позже с помощью mbedtls_ssl_conf_get_user_data_n().

  </details>

  **Реализация в заголовке:** [ssl.h:2873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2873) · [Адаптер LMX: net.lm2:34426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34426)

  Источник: [ssl.h:2866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2866) · [Адаптер LMX: net.lm2:34426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34426) · [ssl.h:2873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2873) · [Адаптер LMX: net.lm2:34426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34426)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ab04621720bcbf2c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_set_user_data_p`](../../docs/core_catalog/bindings/net.lm2#L34119)

  Установите пользовательские данные в конфигурации SSL в pointer.

  **Форма вызова [`mbedtls_ssl_conf_set_user_data_p`](../../docs/core_catalog/bindings/net.lm2#L34119):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_set_user_data_p(input_conf input_p)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вы можете получить это значение позже с помощью mbedtls_ssl_conf_get_user_data_p().

  примечание: библиотека хранит `p` без доступа к нему. Ответственность за то, чтобы pointer оставался действительным, лежит на вызывающей стороне.

  </details>

  **Реализация в заголовке:** [ssl.h:2859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2859) · [Адаптер LMX: net.lm2:34112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34112)

  Источник: [ssl.h:2849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2849) · [Адаптер LMX: net.lm2:34112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34112) · [ssl.h:2859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2859) · [Адаптер LMX: net.lm2:34112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34112)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_27e770f665a69aae).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_config_defaults`](../../docs/core_catalog/bindings/net.lm2#L33979)

  Загрузите разумные значения конфигурации по умолчанию SSL. (Сначала вам необходимо вызвать mbedtls_ssl_config_init().)

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_XXX_ALLOC_FAILED в случае ошибки memory allocation.

  **Форма вызова [`mbedtls_ssl_config_defaults`](../../docs/core_catalog/bindings/net.lm2#L33979):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_config_defaults(input_conf input_endpoint input_transport input_preset)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Загрузить по умолчанию в mbedtls_ssl_config

  примечание: см. `mbedtls_ssl_conf_transport`() для примечаний по DTLS.

  </details>

  **Реализация C:** [ssl_tls.c:5927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-5927)

  Источник: [ssl_tls.c:5924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-5924) · [ssl.h:5784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-5784) · [Адаптер LMX: net.lm2:33968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33968)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c557f7a29541c419).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_cookie_set_timeout`](../../docs/core_catalog/bindings/net.lm2#L35073)

  Установить задержку истечения срока действия файлов cookie (по умолчанию MBEDTLS_SSL_COOKIE_TIMEOUT).

  **Форма вызова [`mbedtls_ssl_cookie_set_timeout`](../../docs/core_catalog/bindings/net.lm2#L35073):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_cookie_set_timeout(input_ctx input_delay)
  ```

  **Реализация C:** [ssl_cookie.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_cookie.c&lang=ru#line-80)

  Источник: [ssl_cookie.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_cookie.h&lang=ru#line-76) · [Адаптер LMX: net.lm2:35065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35065) · [ssl_cookie.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_cookie.h&lang=ru#line-85) · [Адаптер LMX: net.lm2:35065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35065)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ff3bc3e9556d562f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_cookie_setup`](../../docs/core_catalog/bindings/net.lm2#L35060)

  Настройка context cookie (генерация ключей)

  **Форма вызова [`mbedtls_ssl_cookie_setup`](../../docs/core_catalog/bindings/net.lm2#L35060):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_cookie_setup(input_ctx input_f_rng input_p_rng)
  ```

  **Реализация C:** [ssl_cookie.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_cookie.c&lang=ru#line-104)

  Источник: [ssl_cookie.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_cookie.h&lang=ru#line-69) · [Адаптер LMX: net.lm2:35049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35049) · [ssl_cookie.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_cookie.h&lang=ru#line-72) · [Адаптер LMX: net.lm2:35049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35049)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_52882d721535dfaa).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_async_operation_data`](../../docs/core_catalog/bindings/net.lm2#L34666)

  Получите пользовательский context асинхронной операции.

  **Форма вызова [`mbedtls_ssl_set_async_operation_data`](../../docs/core_catalog/bindings/net.lm2#L34666):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_async_operation_data(input_ssl input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Эту function можно вызывать только во время процесса установления связи.

  </details>

  **Реализация C:** [ssl_tls.c:3150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-3150)

  Источник: [ssl.h:3039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-3039) · [Адаптер LMX: net.lm2:34658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34658) · [ssl.h:3050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-3050) · [Адаптер LMX: net.lm2:34658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34658)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_edfb86301c55ae30).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_bio`](../../docs/core_catalog/bindings/net.lm2#L34695)

  Установите базовые callback BIO для записи, чтения и чтения с timeout.

  **Форма вызова [`mbedtls_ssl_set_bio`](../../docs/core_catalog/bindings/net.lm2#L34695):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_bio(input_ssl input_p_bio input_f_send input_f_recv input_f_recv_timeout)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mbedtls_ssl_recv_t и `mbedtls_ssl_recv_timeout_t` — соглашения, которым должны следовать эти callback.

  mbedtls_net_send(), `mbedtls_net_recv`()  и mbedtls_net_recv_timeout(), которые подходят для использования здесь.

  Примечание: один из f_recv или f_recv_timeout может быть NULL; в этом случае
  используется другой. Если оба non-NULL, используется f_recv_timeout,
  а f_recv игнорируется, как если бы он был NULL.

  Примечание: два наиболее распространённых варианта использования:
  - non-blocking I/O, f_recv != NULL, f_recv_timeout == NULL
  - blocking I/O, f_recv == NULL, f_recv_timeout != NULL

  Примечание: для DTLS необходимо предоставить либо non-NULL
  callback f_recv_timeout, либо f_recv, который не блокируется.

  Примечание: см. документацию `mbedtls_ssl_send_t`,
  примечание: на некоторых платформах net_sockets.c предоставляет

  </details>

  **Реализация C:** [ssl_tls.c:1700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1700)

  Источник: [ssl.h:2304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2304) · [Адаптер LMX: net.lm2:34682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34682) · [ssl.h:2334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2334) · [Адаптер LMX: net.lm2:34682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34682)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_1d272ce0b9947dce).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_cid`](../../docs/core_catalog/bindings/net.lm2#L34609)

  Настройте использование расширения Connection ID (CID)  при последующих рукопожатиях.

  **Результат:** `0` об успехе. В этом случае конфигурация CID применяется к последующим подтверждениям связи.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_ssl_set_cid`](../../docs/core_catalog/bindings/net.lm2#L34609):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_cid(input_ssl input_enable input_own_cid input_own_cid_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ссылка: RFC 9146 ( или Draft-ietf-tls-dtls-connection-id-05
  https://tools.ietf.org/html/draft-ietf-tls-dtls-connection-id-05
   для устаревшей версии)

  Расширение DTLS CID  обеспечивает надежную связь записей DTLS с соединениями DTLS при изменениях базового транспорта (измененные метаданные IP и порта) путем добавления явных идентификаторов соединений (CID) в заголовки зашифрованных записей DTLS. Желаемые CID настраиваются на уровне приложения и передаются в новых расширениях `ClientHello` / `ServerHello`  во время рукопожатия, где каждая сторона указывает CID, который она хочет, чтобы партнер использовал при написании зашифрованных сообщений.

  Идентификаторы CID используются после шифрования записей: stack отбрасывает все входящие записи, которые не содержат настроенный CID в своем заголовке, и добавляет запрошенный партнером CID в заголовки исходящих сообщений.

  Этот API включает или отключает использование расширения CID в последующих рукопожатиях и устанавливает значение CID, которое будет использоваться для входящих сообщений.

  parameter len передается в mbedtls_ssl_conf_cid() при настройке ::mbedtls_ssl_config, к которому привязан `ssl`.

  примечание: значение `own_cid_len` должно совпадать со значением
  Примечание. Эта конфигурация CID применяется к последующим подтверждениям связи, выполняемым в context SSL `ssl`, но не запускает их. Вам все равно придется вызвать `mbedtls_ssl_handshake()` (для первоначального подтверждения связи) или `mbedtls_ssl_renegotiate()` (для повторного подтверждения связи) явно после успешного вызова этой function, чтобы запустить подтверждение связи.

  Примечание. Этот вызов не может гарантировать, что использование CID будет успешно согласовано в последующих рукопожатиях, поскольку партнер может его не поддерживать. В частности:
  - На клиенте включение использования CID посредством этого вызова означает, что `ClientHello` в последующих рукопожатиях будет включать расширение CID, тем самым предлагая серверу использование CID. Только если `ServerHello` также содержит расширение CID, расширение CID действительно будет использоваться.
  - На сервере включение использования CID посредством этого вызова означает, что сервер будет искать расширение CID в `ClientHello` от клиента и, если оно присутствует, ответит расширением CID в своем `ServerHello`.

  Примечание. Чтобы проверить, было ли использование CID согласовано после завершения последующего рукопожатия, используйте API mbedtls_ssl_get_peer_cid().

  . Предупреждение: если в этом вызове включено использование расширения CID и последующее рукопожатие согласовывает его использование, Mbed TLS автоматически отбросит каждый packet, CID которого не соответствует CID настроен в `own_cid.`. Пользователь несет ответственность за адаптацию базового транспорта для обеспечения демультиплексирования на основе CID перед передачей датаграмм в Mbed TLS.

  </details>

  **Реализация C:** [ssl_tls.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-100)

  Источник: [ssl.h:2345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2345) · [Адаптер LMX: net.lm2:34590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34590) · [ssl.h:2429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2429) · [Адаптер LMX: net.lm2:34590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34590)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_14165147fe78d4fd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_client_transport_id`](../../docs/core_catalog/bindings/net.lm2#L34543)

  Установите идентификационную информацию транспортного уровня клиента. (Только сервер. Только DTLS.)

  **Результат:** 0 в случае успеха, MBEDTLS_ERR_SSL_BAD_INPUT_DATA, если используется на клиенте, MBEDTLS_ERR_SSL_ALLOC_FAILED, если недостаточно memory.

  **Форма вызова [`mbedtls_ssl_set_client_transport_id`](../../docs/core_catalog/bindings/net.lm2#L34543):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_client_transport_id(input_ssl input_info input_ilen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обычно это адрес IP (и порт), но может быть что угодно, идентифицирующее клиента, в зависимости от базового сетевого stack. Используется для HelloVerifyRequest с DTLS.
  Это *не* используется для маршрутизации реальных packet.

  Примечание. Создается внутренняя копия, поэтому информационный buffer можно использовать повторно.

  </details>

  **Реализация C:** [ssl_tls12_server.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls12_server.c&lang=ru#line-48)

  Источник: [ssl.h:3123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-3123) · [Адаптер LMX: net.lm2:34531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34531) · [ssl.h:3142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-3142) · [Адаптер LMX: net.lm2:34531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34531)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f7a52eaa387f3e70).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_datagram_packing`](../../docs/core_catalog/bindings/net.lm2#L35017)

  Разрешить или запретить упаковку нескольких record рукопожатия в одну datagram.

  **Форма вызова [`mbedtls_ssl_set_datagram_packing`](../../docs/core_catalog/bindings/net.lm2#L35017):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_datagram_packing(input_ssl input_allow_packing)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Эта функция включена по умолчанию, и ее следует отключать только в целях тестирования или если упаковка datagram вызывает проблемы взаимодействия с узлами, которые ее не поддерживают.

  Примечание. Разрешение упаковки datagram снижает нагрузку на сеть, поскольку снижается накладная нагрузка, если несколько сообщений используют одну и ту же datagram. Кроме того, это увеличивает эффективность установления связи, поскольку сообщения, принадлежащие одной datagram, не будут переупорядочиваться при передаче, и поэтому будущая буферизация сообщений или повторная передача полета (если буферизация не используется) в качестве средства борьбы с переупорядочением требуются реже.

  Примечание. Эта опция не влияет на record приложений, и в настоящее время они всегда отправляются в отдельных датаграммах.

  </details>

  **Реализация C:** [ssl_tls.c:1655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1655)

  Источник: [ssl.h:3194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-3194) · [Адаптер LMX: net.lm2:35008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35008) · [ssl.h:3222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-3222) · [Адаптер LMX: net.lm2:35008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35008)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6d2a68c5d8606f29).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_hs_ca_chain`](../../docs/core_catalog/bindings/net.lm2#L34848)

  Установите данные, необходимые для проверки сертификата узла для текущего рукопожатия.

  **Форма вызова [`mbedtls_ssl_set_hs_ca_chain`](../../docs/core_catalog/bindings/net.lm2#L34848):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_hs_ca_chain(input_ssl input_ca_chain input_ca_crl)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. То же, что и `mbedtls_ssl_conf_ca_chain`(), но для использования в callback SNI или callback выбора сертификата.

  </details>

  **Реализация C:** [ssl_tls.c:1941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1941)

  Источник: [ssl.h:4189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4189) · [Адаптер LMX: net.lm2:34839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34839) · [ssl.h:4200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4200) · [Адаптер LMX: net.lm2:34839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34839)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_a0da4bfe23e3516c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_hs_dn_hints`](../../docs/core_catalog/bindings/net.lm2#L34758)

  Установите подсказки DN, отправляемые клиенту в сообщении CertificateRequest.

  **Форма вызова [`mbedtls_ssl_set_hs_dn_hints`](../../docs/core_catalog/bindings/net.lm2#L34758):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_hs_dn_hints(input_ssl input_crt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. То же, что и `mbedtls_ssl_conf_dn_hints`(), но для использования в callback SNI или callback выбора сертификата.

  </details>

  **Реализация C:** [ssl_tls.c:1950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1950)

  Источник: [ssl.h:4205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4205) · [Адаптер LMX: net.lm2:34750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34750) · [ssl.h:4215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4215) · [Адаптер LMX: net.lm2:34750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34750)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_66000048fce30246).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_hs_ecjpake_password`](../../docs/core_catalog/bindings/net.lm2#L34573)

  Установите пароль EC J-PAKE для текущего рукопожатия.

  **Результат:** 0 в случае успеха или отрицательный error code.

  **Форма вызова [`mbedtls_ssl_set_hs_ecjpake_password`](../../docs/core_catalog/bindings/net.lm2#L34573):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_hs_ecjpake_password(input_ssl input_pw input_pw_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mbedtls_ssl_reset() и `mbedtls_ssl_handshake`().
  Пароль не может быть пустым (см. RFC 8236).

  Примечание. Создается внутренняя копия, которая уничтожается сразу после завершения рукопожатия или при сбросе или освобождении context SSL.

  Примечание. context SSL должен быть уже настроен. Правильное место для вызова этой function — между `mbedtls_ssl_setup`() или

  </details>

  **Реализация C — варианты исходников:** [ssl_tls.c:2034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-2034) · [ssl_tls.c:2093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-2093)

  Источник: [ssl.h:4261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4261) · [Адаптер LMX: net.lm2:34562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34562) · [ssl.h:4279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4279) · [Адаптер LMX: net.lm2:34562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34562)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7123b2f4605509cb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_hs_ecjpake_password_opaque`](../../docs/core_catalog/bindings/net.lm2#L34653)

  Установите непрозрачный пароль EC J-PAKE для текущего рукопожатия.

  **Результат:** 0 в случае успеха или отрицательный error code.

  **Форма вызова [`mbedtls_ssl_set_hs_ecjpake_password_opaque`](../../docs/core_catalog/bindings/net.lm2#L34653):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_hs_ecjpake_password_opaque(input_ssl input_pwd)
  ```

  <a id="worked-capi_696d0506754a164e"></a>
  **Пример на LMX · `mbedtls_ssl_set_hs_ecjpake_password_opaque`**

  Проверим, успешно ли завершился вызов `mbedtls_ssl_set_hs_ecjpake_password_opaque`.

  ```lm2
  int:
      status := net\tls\mbedtls\mbedtls_ssl_set_hs_ecjpake_password_opaque(ssl pwd)
      succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mbedtls_ssl_reset() и `mbedtls_ssl_handshake`().

  Примечание. Ключ должен оставаться действительным до завершения рукопожатия.

  Примечание. context SSL должен быть уже настроен. Правильное место для вызова этой function — между `mbedtls_ssl_setup`() или

  </details>

  **Реализация C:** [ssl_tls.c:2071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-2071)

  Источник: [ssl.h:4283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4283) · [Адаптер LMX: net.lm2:34644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34644) · [ssl.h:4297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4297) · [Адаптер LMX: net.lm2:34644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34644)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_696d0506754a164e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_mtu`](../../docs/core_catalog/bindings/net.lm2#L35032)

  Установите максимальную транспортную единицу (MTU). Специальное значение: 0 означает «не установлено» (без ограничений). Это представляет собой максимальный размер payload datagram, обрабатываемой транспортным уровнем (обычно UDP), определяемый сетевым каналом и stack. На практике это контролирует датаграмму максимального размера, которую уровень DTLS будет передавать callback f_send(), установленному с помощью `mbedtls_ssl_set_bio`().

  **Форма вызова [`mbedtls_ssl_set_mtu`](../../docs/core_catalog/bindings/net.lm2#L35032):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_mtu(input_ssl input_mtu)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Ограничение размера датаграммы преобразуется в ограничение payload record путем вычитания текущих затрат на инкапсуляцию и шифрование/аутентификацию, если таковые имеются.

  Примечание. Это можно вызвать в любой момент во время соединения, например, когда оценка максимальной единицы передачи пути (PMTU) становится доступной из других источников, таких как нижние (или более высокие) уровни протокола.

  Примечание. Этот параметр контролирует только размер отправляемых нами packet и не ограничивает размер датаграмм, которые мы готовы получать. На стороне клиента вы можете запросить сервер использовать record меньшего размера с помощью \c mbedtls_ssl_conf_max_frag_len().

  Примечание. Если и MTU, и максимальная длина фрагмента были настроены (или согласованы с партнером), используется полученный нижний предел payload record (см. первое примечание).

  Примечание. Это можно использовать только для уменьшения максимального размера отправляемых датаграмм (следовательно, record, см. первое примечание). Его нельзя использовать для увеличения максимального размера record сверх ограничения, установленного #MBEDTLS_SSL_OUT_CONTENT_LEN.

  Примечание. Значения ниже текущего расширения уровня record приведут к ошибке при попытке отправить данные.

  </details>

  **Реализация C:** [ssl_tls.c:1713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1713)

  Источник: [ssl.h:2512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2512) · [Адаптер LMX: net.lm2:35022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35022) · [ssl.h:2551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2551) · [Адаптер LMX: net.lm2:35022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35022)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f06cf9086c412951).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_timer_cb`](../../docs/core_catalog/bindings/net.lm2#L34711)

  Установите callback таймера (обязательно для DTLS.)

  **Форма вызова [`mbedtls_ssl_set_timer_cb`](../../docs/core_catalog/bindings/net.lm2#L34711):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_timer_cb(input_ssl input_p_timer input_f_set_timer input_f_get_timer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mbedtls_ssl_get_timer_t — соглашения, которым должна следовать эта пара callback.

  mbedtls_timing_set_delay() и mbedtls_timing_get_delay(), которые подходят для использования здесь, за исключением случая использования стиля, управляемого событиями.

  примечание: см. документацию `mbedtls_ssl_set_timer_t` и
  примечание: на некоторых платформах Timing.c предоставляет
  Примечание. См. также статью "DTLS tutorial" в нашей базе знаний.
  https://mbed-tls.readthedocs.io/en/latest/kb/how-to/dtls-tutorial

  </details>

  **Реализация C:** [ssl_tls.c:1724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1724)

  Источник: [ssl.h:2644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2644) · [Адаптер LMX: net.lm2:34700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34700) · [ssl.h:2664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2664) · [Адаптер LMX: net.lm2:34700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34700)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_5190f7ba22d80092).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_user_data_n`](../../docs/core_catalog/bindings/net.lm2#L35044)

  Установите для пользовательских данных в context SSL integer.

  **Форма вызова [`mbedtls_ssl_set_user_data_n`](../../docs/core_catalog/bindings/net.lm2#L35044):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_user_data_n(input_ssl input_n)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вы можете получить это значение позже с помощью mbedtls_ssl_get_user_data_n().

  </details>

  **Реализация в заголовке:** [ssl.h:2936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2936) · [Адаптер LMX: net.lm2:35037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35037)

  Источник: [ssl.h:2929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2929) · [Адаптер LMX: net.lm2:35037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35037) · [ssl.h:2936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2936) · [Адаптер LMX: net.lm2:35037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35037)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ce7b1bebd0defa8d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_user_data_p`](../../docs/core_catalog/bindings/net.lm2#L34677)

  Установите пользовательские данные в context SSL в pointer.

  **Форма вызова [`mbedtls_ssl_set_user_data_p`](../../docs/core_catalog/bindings/net.lm2#L34677):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_user_data_p(input_ssl input_p)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вы можете получить это значение позже с помощью mbedtls_ssl_get_user_data_p().

  примечание: библиотека хранит `p` без доступа к нему. Ответственность за то, чтобы pointer оставался действительным, лежит на вызывающей стороне.

  </details>

  **Реализация в заголовке:** [ssl.h:2922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2922) · [Адаптер LMX: net.lm2:34670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34670)

  Источник: [ssl.h:2912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2912) · [Адаптер LMX: net.lm2:34670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34670) · [ssl.h:2922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2922) · [Адаптер LMX: net.lm2:34670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34670)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_69508b38a00b7247).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_setup`](../../docs/core_catalog/bindings/net.lm2#L34725)

  Настройте context SSL для использования.

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_SSL_ALLOC_FAILED, если memory allocation не удалось.

  **Форма вызова [`mbedtls_ssl_setup`](../../docs/core_catalog/bindings/net.lm2#L34725):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_setup(input_ssl input_conf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Настройте context SSL.

  примечание: копия context конфигурации не создается, она может использоваться многими structure mbedtls_ssl_context.

  предупреждение: доступ к structure conf будет возможен во время сеанса.
  Его нельзя изменять или освобождать, пока активен сеанс.

  предупреждение: Эту function необходимо вызывать ровно один раз для каждого context.
  Повторный вызов mbedtls_ssl_setup не поддерживается, даже если ни один сеанс не активен.

  предупреждение: после настройки context клиента, если включена аутентификация на основе сертификатов, вам следует вызвать mbedtls_ssl_set_hostname(), чтобы указать ожидаемое имя сервера. Без этого в большинстве сценариев соединение TLS будет небезопасным. См.
  #MBEDTLS_ERR_SSL_CERTIFICATE_VERIFICATION_WITHOUT_HOSTNAME для получения дополнительной информации.

  Примечание. Если #MBEDTLS_USE_PSA_CRYPTO включен, криптоподсистема PSA должна быть инициализирована путем вызова psa_crypto_init() перед вызовом этой function.

  </details>

  **Реализация C:** [ssl_tls.c:1384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1384)

  Источник: [ssl_tls.c:1380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1380) · [ssl.h:2062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2062) · [Адаптер LMX: net.lm2:34716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34716)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_00457f07f7cc4342).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

`conf`, `ctx` и `ssl` — соответственно конфигурация TLS, контекст cookie и соединение. Соответствующая free-функция освобождает принадлежащие им ресурсы.

- [`net\tls\mbedtls_ssl_config_free`](../../docs/core_catalog/bindings/net.lm2#L35441)

  Освободите context конфигурации SSL.

  **Форма вызова [`mbedtls_ssl_config_free`](../../docs/core_catalog/bindings/net.lm2#L35441):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_config_free(input_conf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Освобождает mbedtls_ssl_config

  </details>

  **Реализация C:** [ssl_tls.c:6156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-6156)

  Источник: [ssl_tls.c:6153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-6153) · [ssl.h:5802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-5802) · [Адаптер LMX: net.lm2:35436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35436)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_322be2c7778cc2f9).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_cookie_free`](../../docs/core_catalog/bindings/net.lm2#L35589)

  Бесплатный context файлов cookie

  **Форма вызова [`mbedtls_ssl_cookie_free`](../../docs/core_catalog/bindings/net.lm2#L35589):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_cookie_free(input_ctx)
  ```

  **Реализация C:** [ssl_cookie.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_cookie.c&lang=ru#line-85)

  Источник: [ssl_cookie.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_cookie.h&lang=ru#line-87) · [Адаптер LMX: net.lm2:35583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35583) · [ssl_cookie.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_cookie.h&lang=ru#line-90) · [Адаптер LMX: net.lm2:35583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35583)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_46d14b012a9b2b06).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_free`](../../docs/core_catalog/bindings/net.lm2#L35572)

  Бесплатные элементы, на которые имеются ссылки, в context SSL и очистка memory.

  **Форма вызова [`mbedtls_ssl_free`](../../docs/core_catalog/bindings/net.lm2#L35572):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_free(input_ssl)
  ```

  <a id="worked-capi_144d5377e6f3d506"></a>
  **Пример на LMX · `mbedtls_ssl_free`**

  Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

  ```lm2
  if: releasePending
      net\tls\mbedtls\mbedtls_ssl_free(ssl)
      releasePending := 0
  ```

  Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `mbedtls_ssl_free`.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Освободите context SSL

  </details>

  **Реализация C:** [ssl_tls.c:5616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-5616)

  Источник: [ssl_tls.c:5613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-5613) · [ssl.h:5596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-5596) · [Адаптер LMX: net.lm2:35567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35567)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_144d5377e6f3d506).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

`conf`, `ctx` и `ssl` — выделенные вызывающим структуры конфигурации, cookie и соединения. Init подготавливает их перед дальнейшей настройкой и использованием.

- [`net\tls\mbedtls_ssl_config_init`](../../docs/core_catalog/bindings/net.lm2#L35448)

  Инициализируйте context конфигурации SSL. Просто подготавливает context для mbedtls_ssl_config_defaults() или mbedtls_ssl_config_free().

  **Форма вызова [`mbedtls_ssl_config_init`](../../docs/core_catalog/bindings/net.lm2#L35448):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_config_init(input_conf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Инициализировать mbedtls_ssl_config

  Примечание. Вам необходимо вызвать mbedtls_ssl_config_defaults(), если только вы вручную не задали все соответствующие field.

  </details>

  **Реализация C:** [ssl_tls.c:5691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-5691)

  Источник: [ssl_tls.c:5688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-5688) · [ssl.h:5772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-5772) · [Адаптер LMX: net.lm2:35436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35436)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_35bc1a3d2b1a0f1a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_cookie_init`](../../docs/core_catalog/bindings/net.lm2#L35596)

  Инициализировать context cookie

  **Форма вызова [`mbedtls_ssl_cookie_init`](../../docs/core_catalog/bindings/net.lm2#L35596):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_cookie_init(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Файлы cookie состоят из отметки времени 4 (или серийного номера) и отметки времени HMAC и клиента ID.

  </details>

  **Реализация C:** [ssl_cookie.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_cookie.c&lang=ru#line-61)

  Источник: [ssl_cookie.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_cookie.c&lang=ru#line-55) · [ssl_cookie.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_cookie.h&lang=ru#line-64) · [Адаптер LMX: net.lm2:35583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35583)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_1320d2d257c02851).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_init`](../../docs/core_catalog/bindings/net.lm2#L35578)

  Инициализировать context SSL. Просто подготавливает context для mbedtls_ssl_setup() или mbedtls_ssl_free().

  **Форма вызова [`mbedtls_ssl_init`](../../docs/core_catalog/bindings/net.lm2#L35578):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_init(input_ssl)
  ```

  <a id="worked-capi_3b844e25a57e75b7"></a>
  **Пример на LMX · `mbedtls_ssl_init`**

  Вызовем `mbedtls_ssl_init` только при изменении настроек.

  ```lm2
  if: settingsChanged
      net\tls\mbedtls\mbedtls_ssl_init(ssl)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Инициализируйте context SSL.

  </details>

  **Реализация C:** [ssl_tls.c:1316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1316)

  Источник: [ssl_tls.c:1313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1313) · [ssl.h:2053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2053) · [Адаптер LMX: net.lm2:35567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35567)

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

- [`net\tls\mbedtls_ssl_ciphersuite_get_cipher_key_bitlen`](../../docs/core_catalog/bindings/net.lm2#L35197)

  **Форма вызова [`mbedtls_ssl_ciphersuite_get_cipher_key_bitlen`](../../docs/core_catalog/bindings/net.lm2#L35197):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_ciphersuite_get_cipher_key_bitlen(input_info)
  ```

  <a id="worked-capi_c2247abdfd7ddbcf"></a>
  **Пример на LMX · `mbedtls_ssl_ciphersuite_get_cipher_key_bitlen`**

  Сверим ответ `mbedtls_ssl_ciphersuite_get_cipher_key_bitlen` с контрольным значением `expected` того же типа.

  ```lm2
  size_t: observed := net\tls\mbedtls\mbedtls_ssl_ciphersuite_get_cipher_key_bitlen(info)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [ssl_ciphersuites.c:1903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_ciphersuites.c&lang=ru#line-1903)

  Источник: [ssl_ciphersuites.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_ciphersuites.h&lang=ru#line-476) · [Адаптер LMX: net.lm2:35191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35191)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c2247abdfd7ddbcf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_hostname`](../../docs/core_catalog/bindings/net.lm2#L35461)

  Получите имя хоста, сверенное с полученным сертификатом сервера. Он также используется для установки расширения ServerName TLS, если это расширение включено. (только на стороне клиента)

  **Результат:** константный pointer на значение имени хоста

  **Форма вызова [`mbedtls_ssl_get_hostname`](../../docs/core_catalog/bindings/net.lm2#L35461):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_hostname(input_ssl)
  ```

  **Реализация в заголовке:** [ssl.h:4142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4142) · [Адаптер LMX: net.lm2:35453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35453)

  Источник: [ssl.h:4132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4132) · [Адаптер LMX: net.lm2:35453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35453) · [ssl.h:4142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4142) · [Адаптер LMX: net.lm2:35453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35453)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_614fe4d72c306c5e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_hs_sni`](../../docs/core_catalog/bindings/net.lm2#L34867)

  Получите значение расширения SNI для текущего рукопожатия. Доступно в `f_cert_cb` для `mbedtls_ssl_conf_cert_cb`(). Это то же значение, которое передается в callback `f_sni` для mbedtls_ssl_conf_sni() и может использоваться вместо mbedtls_ssl_conf_sni().

  **Результат:** const pointer на значение расширения SNI.
  - значение действительно только при вызове в `f_cert_cb`, зарегистрированном с помощью `mbedtls_ssl_conf_cert_cb`().
  - значение NULL, если расширение SNI отсутствует.
  - значение не заканчивается '\0'. Используйте `name_len` для длины.
  - ценность не должна быть освобождена.

  **Форма вызова [`mbedtls_ssl_get_hs_sni`](../../docs/core_catalog/bindings/net.lm2#L34867):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_hs_sni(input_ssl input_name_len)
  ```

  **Реализация C:** [ssl_tls.c:1926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1926)

  Источник: [ssl.h:4149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4149) · [Адаптер LMX: net.lm2:34853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34853) · [ssl.h:4167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4167) · [Адаптер LMX: net.lm2:34853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34853)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7db9d97f32407e0e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_peer_cert`](../../docs/core_catalog/bindings/net.lm2#L35335)

  Верните сертификат узла из текущего соединения.

  **Результат:** Текущий сертификат узла, если он доступен.
  Возвращенный сертификат принадлежит context SSL и действителен только до следующего вызова SSL API.
  `NULL` , если сертификат узла недоступен. Это может быть связано с тем, что выбранный набор шифров не использует CRT (например, наборы шифров на основе PSK) или потому, что
  #MBEDTLS_SSL_KEEP_PEER_CERTIFICATE отключен, что позволяет stack освободить CRT узла для экономии memory.

  **Форма вызова [`mbedtls_ssl_get_peer_cert`](../../docs/core_catalog/bindings/net.lm2#L35335):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_peer_cert(input_ssl)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Для однократной проверки сертификата узла во время рукопожатия рассмотрите возможность регистрации callback проверки X.509 CRT  через mbedtls_ssl_conf_verify() вместо вызова этой function. Использование mbedtls_ssl_conf_verify() также позволяет вам влиять на процесс проверки, например, маскируя ожидаемые и допустимые ошибки проверки.

  предупреждение: вы не должны использовать pointer, возвращаемый этой function, после любого дальнейшего вызова SSL API, , включая mbedtls_ssl_read() и mbedtls_ssl_write(); это связано с тем, что pointer может измениться во время повторного согласования, которое происходит незаметно для пользователя.
  Если вы хотите использовать сертификат для вызовов API, вам необходимо сделать копию.

  </details>

  **Реализация C:** [ssl_tls.c:3407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-3407)

  Источник: [ssl.h:4986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4986) · [Адаптер LMX: net.lm2:35325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35325) · [ssl.h:5016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-5016) · [Адаптер LMX: net.lm2:35325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35325)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_759374ca3404d3ea).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_peer_cid`](../../docs/core_catalog/bindings/net.lm2#L34781)

  Получите информацию об использовании расширения CID в текущем соединении.

  **Результат:** `0` об успехе.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_ssl_get_peer_cid`](../../docs/core_catalog/bindings/net.lm2#L34781):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_peer_cid(input_ssl input_enabled input_peer_cid input_peer_cid_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  NULL тоже.

  Примечание. Это относится к состоянию CID, согласованному при последнем полном рукопожатии. Если происходит рукопожатие, эта function сначала попытается завершить рукопожатие.

  Примечание. Если были заменены расширения CID, но и клиент, и сервер решили использовать пустой CID, эта function устанавливает для `*enabled` значение #MBEDTLS_SSL_CID_DISABLED (обоснование этого заключается в том, что конечный результат обмена данными такой же, как если бы расширения CID не использовались).

  </details>

  **Реализация C:** [ssl_tls.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-162)

  Источник: [ssl.h:2468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2468) · [Адаптер LMX: net.lm2:34763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34763) · [ssl.h:2505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2505) · [Адаптер LMX: net.lm2:34763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34763)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d25abd9b26373505).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_verify_result`](../../docs/core_catalog/bindings/net.lm2#L35359)

  Вернуть результат проверки сертификата

  **Результат:** `0`, если проверка сертификата прошла успешно.
  \c -1u, если результат недоступен. Это может произойти, например. если рукопожатие прерывается раньше времени или callback проверки возвратил фатальную ошибку.
  Побитовая комбинация flag сбоя `MBEDTLS_X509_BADCERT_XXX` и `MBEDTLS_X509_BADCRL_XXX`; см. x509.h.

  **Форма вызова [`mbedtls_ssl_get_verify_result`](../../docs/core_catalog/bindings/net.lm2#L35359):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_verify_result(input_ssl)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SSL получить аксессуары

  </details>

  **Реализация C:** [ssl_tls.c:3162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-3162)

  Источник: [ssl_tls.c:3159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-3159) · [ssl.h:4869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4869) · [Адаптер LMX: net.lm2:35350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35350)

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

- [`net\tls\mbedtls_ssl_conf_authmode`](../../docs/core_catalog/bindings/net.lm2#L33820)

  Установите режим проверки сертификата. По умолчанию: NONE на сервере, REQUIRED на клиенте.

  **Форма вызова [`mbedtls_ssl_conf_authmode`](../../docs/core_catalog/bindings/net.lm2#L33820):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_authmode(input_conf input_authmode)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. На клиенте рекомендуемым режимом является MBEDTLS_SSL_VERIFY_REQUIRED.
  При использовании MBEDTLS_SSL_VERIFY_OPTIONAL пользователю необходимо вызвать mbedtls_ssl_get_verify_result() в нужное время, что может быть неочевидно, в то время как REQUIRED всегда выполняет проверку как можно скорее. Например, REQUIRED защищал от атаки "triple handshake" еще до того, как был обнаружен.

  </details>

  **Реализация C:** [ssl_tls.c:1669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1669)

  Источник: [ssl.h:2145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2145) · [Адаптер LMX: net.lm2:33809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33809) · [ssl.h:2171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2171) · [Адаптер LMX: net.lm2:33809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33809)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3b6825a8d9244aae).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_cert_cb`](../../docs/core_catalog/bindings/net.lm2#L34050)

  Установите callback выбора сертификата (только на стороне сервера).

  **Форма вызова [`mbedtls_ssl_conf_cert_cb`](../../docs/core_catalog/bindings/net.lm2#L34050):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_cert_cb(input_conf input_f_cert_cb)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если установлено, callback всегда вызывается при каждом рукопожатии после завершения обработки `ClientHello`.

  </details>

  **Реализация в заголовке:** [ssl.h:2680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2680) · [Адаптер LMX: net.lm2:34042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34042)

  Источник: [ssl.h:2670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2670) · [Адаптер LMX: net.lm2:34042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34042) · [ssl.h:2680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2680) · [Адаптер LMX: net.lm2:34042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34042)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8770af14e4ebc429).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_cert_profile`](../../docs/core_catalog/bindings/net.lm2#L34192)

  Установите профиль безопасности X.509, используемый для проверки.

  **Форма вызова [`mbedtls_ssl_conf_cert_profile`](../../docs/core_catalog/bindings/net.lm2#L34192):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_cert_profile(input_conf input_profile)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Ограничения применяются ко всем сертификатам в цепочке. Однако подписи в рукопожатии регулируются не этим параметром, а `mbedtls_ssl_conf_sig_hashes`().

  </details>

  **Реализация C:** [ssl_tls.c:1832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1832)

  Источник: [ssl.h:3592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-3592) · [Адаптер LMX: net.lm2:34185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34185) · [ssl.h:3602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-3602) · [Адаптер LMX: net.lm2:34185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34185)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_2a830d4dc1a740bb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_cert_req_ca_list`](../../docs/core_catalog/bindings/net.lm2#L33618)

  Отправлять ли список приемлемых центров сертификации в сообщениях CertificateRequest. (По умолчанию: отправить)

  **Форма вызова [`mbedtls_ssl_conf_cert_req_ca_list`](../../docs/core_catalog/bindings/net.lm2#L33618):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_cert_req_ca_list(input_conf input_cert_req_ca_list)
  ```

  **Реализация C:** [ssl_tls.c:3011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-3011)

  Источник: [ssl.h:4554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4554) · [Адаптер LMX: net.lm2:33611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33611) · [ssl.h:4563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4563) · [Адаптер LMX: net.lm2:33611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33611)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_cc996aa48e9e86b8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_own_cert`](../../docs/core_catalog/bindings/net.lm2#L34296)

  Установите собственную цепочку сертификатов и private key.

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_SSL_ALLOC_FAILED

  **Форма вызова [`mbedtls_ssl_conf_own_cert`](../../docs/core_catalog/bindings/net.lm2#L34296):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_own_cert(input_conf input_own_cert input_pk_key)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. own_cert должен содержать цепочку сертификатов по порядку снизу вверх. Верхний сертификат (самозаверяющий) можно опустить.

  Примечание. На сервере эту function можно вызывать несколько раз для предоставления более одной пары сертификат/ключ (например, один ECDSA, один RSA с SHA-256, one RSA с SHA-1). . Соответствующий сертификат будет выбран в соответствии с заявленными возможностями клиента. В случае, если достаточно нескольких сертификатов, предпочтение отдается тому, который установлен первый вызов этой function, затем второй и т.д.

  Примечание. На клиенте эффект имеет только первый вызов. То есть можно предоставить только один сертификат клиента. Предпочтения сервера в сообщении CertificateRequest будут игнорироваться, и наш единственный сертификат будет отправлен независимо от того, соответствует ли он этим предпочтениям — тогда сервер может решить, что он хочет с ним делать.

  Примечание. Предоставленный `pk_key` должен соответствовать public key в первом сертификате в `own_cert`, иначе все рукопожатия с использованием этого сертификата завершится неудачно. Вы несете ответственность за это; эта function не будет выполнять никаких проверок.
  Вы можете использовать mbedtls_pk_check_pair(), чтобы выполнить эту проверку самостоятельно, но имейте в виду, что эта function может быть дорогостоящей в вычислительном отношении для некоторых type ключей.

  </details>

  **Реализация C:** [ssl_tls.c:1887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1887)

  Источник: [ssl.h:3697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-3697) · [Адаптер LMX: net.lm2:34285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34285) · [ssl.h:3733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-3733) · [Адаптер LMX: net.lm2:34285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34285)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d7a6fe34ea72de88).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_psk`](../../docs/core_catalog/bindings/net.lm2#L33765)

  Настройте предварительно общие ключи (PSK) и их идентификаторы для использования в наборах шифров на основе PSK.

  **Результат:** `0` в случае успеха.
  #MBEDTLS_ERR_SSL_FEATURE_UNAVAILABLE, если больше PSK настроить невозможно. В этом случае старые PSK(s) остаются нетронутыми.
  Еще один отрицательный error code при других видах сбоев.

  **Форма вызова [`mbedtls_ssl_conf_psk`](../../docs/core_catalog/bindings/net.lm2#L33765):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_psk(input_conf input_psk input_psk_len input_psk_identity input_psk_identity_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Можно зарегистрировать только один PSK с помощью mbedtls_ssl_conf_psk() или mbedtls_ssl_conf_psk_opaque().
  Если вы попытаетесь зарегистрировать более одного PSK, эта function завершится неудачей, хотя это может измениться в будущих версиях, которые могут добавить поддержку нескольких PSK.

  Примечание. Это в основном полезно для клиентов. Вместо этого серверы обычно предпочитают использовать `mbedtls_ssl_conf_psk_cb`().

  Примечание: PSK, установленный `mbedtls_ssl_set_hs_psk`() в callback PSK, имеет приоритет над PSK, настроенным этой function.

  Примечание. PSK и его идентификатор копируются внутри системы и, следовательно, не должны сохраняться вызывающей стороной в течение всего срока службы конфигурации SSL.

  </details>

  **Реализация C:** [ssl_tls.c:2196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-2196)

  Источник: [ssl.h:3739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-3739) · [Адаптер LMX: net.lm2:33749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33749) · [ssl.h:3771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-3771) · [Адаптер LMX: net.lm2:33749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33749)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_22dd9c17076d8f0b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_psk_cb`](../../docs/core_catalog/bindings/net.lm2#L34008)

  Установите callback PSK (только на стороне сервера).

  **Форма вызова [`mbedtls_ssl_conf_psk_cb`](../../docs/core_catalog/bindings/net.lm2#L34008):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_psk_cb(input_conf input_f_psk input_p_psk)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если установлено, callback PSK вызывается для каждого рукопожатия, при котором согласовывался набор шифров на основе PSK.
  Вызывающая сторона предоставляет полученный идентификатор и хочет получить фактические данные и длину PSK.

  callback имеет следующие parameter:
  - `void*`: непрозрачный pointer `p_psk.`
  - `mbedtls_ssl_context*`: . context SSL, к которому применяется операция.
  - `const` без знака char*: идентификатор PSK, выбранный клиентом.
  - `size_t`: длина идентификатора PSK, выбранного клиентом.

  Если найден действительный идентификатор PSK, callback должен использовать mbedtls_ssl_set_hs_psk() или mbedtls_ssl_set_hs_psk_opaque() в context SSL, чтобы установить правильный PSK и вернуть `0.`. Любое другое return value приведет к отклонению идентификатора PSK.

  mbedtls_ssl_conf_psk() или mbedtls_ssl_conf_psk_opaque()).
  Это означает, что если вы устанавливаете callback PSK с помощью этой function, вам не нужно устанавливать PSK с помощью mbedtls_ssl_conf_psk() или mbedtls_ssl_conf_psk_opaque()).

  Примечание: dynamic PSK, то есть заданный callback PSK, имеет
  приоритет над static PSK, то есть заданным с помощью

  </details>

  **Реализация C:** [ssl_tls.c:2362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-2362)

  Источник: [ssl.h:3864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-3864) · [Адаптер LMX: net.lm2:33998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33998) · [ssl.h:3902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-3902) · [Адаптер LMX: net.lm2:33998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33998)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_cf25b9a938aa3ce6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_psk_opaque`](../../docs/core_catalog/bindings/net.lm2#L34093)

  Настройте один или несколько непрозрачных предварительных общих ключей (PSK) и их идентификаторы для использования в наборах шифров на основе PSK.

  **Результат:** `0` в случае успеха.
  #MBEDTLS_ERR_SSL_FEATURE_UNAVAILABLE, если больше PSK настроить невозможно. В этом случае старые PSK(s) остаются нетронутыми.
  Еще один отрицательный error code при других видах сбоев.

  **Форма вызова [`mbedtls_ssl_conf_psk_opaque`](../../docs/core_catalog/bindings/net.lm2#L34093):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_psk_opaque(input_conf input_psk input_psk_identity input_psk_identity_len)
  ```

  <a id="worked-capi_86cda8e0f50add2e"></a>
  **Пример на LMX · `mbedtls_ssl_conf_psk_opaque`**

  Проверим, успешно ли завершился вызов `mbedtls_ssl_conf_psk_opaque`.

  ```lm2
  int:
      status := net\tls\mbedtls\mbedtls_ssl_conf_psk_opaque(conf psk psk_identity psk_identity_len)
      succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Можно зарегистрировать только один PSK с помощью mbedtls_ssl_conf_psk() или mbedtls_ssl_conf_psk_opaque().
  Если вы попытаетесь зарегистрировать более одного PSK, эта function завершится неудачей, хотя это может измениться в будущих версиях, которые могут добавить поддержку нескольких PSK.

  Примечание. Это в основном полезно для клиентов. Вместо этого серверы обычно предпочитают использовать `mbedtls_ssl_conf_psk_cb`().

  примечание: непрозрачный PSK, установленный `mbedtls_ssl_set_hs_psk_opaque`() в callback PSK, имеет приоритет над непрозрачным PSK, настроенным этой function.

  Примечание. Подсказка идентификации PSK копируется внутри системы и, следовательно, не должна сохраняться вызывающей стороной в течение всего срока службы конфигурации SSL.

  </details>

  **Реализация C:** [ssl_tls.c:2319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-2319)

  Источник: [ssl.h:3776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-3776) · [Адаптер LMX: net.lm2:34076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34076) · [ssl.h:3813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-3813) · [Адаптер LMX: net.lm2:34076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34076)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_86cda8e0f50add2e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_sni`](../../docs/core_catalog/bindings/net.lm2#L34022)

  Установите callback расширения ServerName TLS на стороне сервера (необязательно, только на стороне сервера).

  **Форма вызова [`mbedtls_ssl_conf_sni`](../../docs/core_catalog/bindings/net.lm2#L34022):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_sni(input_conf input_f_sni input_p_sni)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если установлено, callback ServerName вызывается всякий раз, когда сервер получает расширение ServerName TLS от клиента во время рукопожатия. callback ServerName имеет следующие parameter: (void *parameter, mbedtls_ssl_context *ssl, const без знака char *hostname, size_t len).

  Если подходящий сертификат найден, callback должен установить сертификат(ы) и ключ(и) для использования с \c mbedtls_ssl_set_hs_own_cert() (может вызываться повторно) и может дополнительно настроить CA и связанный CRL с \c mbedtls_ssl_set_hs_ca_chain(), а также режим аутентификации клиента с помощью `mbedtls_ssl_set_hs_authmode`(), а затем должен вернуться 0. Если подходящее имя не найдено, callback может вернуть ненулевое значение, чтобы прервать рукопожатие.

  </details>

  **Реализация C:** [ssl_tls.c:2884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-2884)

  Источник: [ssl.h:4232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4232) · [Адаптер LMX: net.lm2:34013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34013) · [ssl.h:4254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4254) · [Адаптер LMX: net.lm2:34013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34013)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_191de635002098c2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_tls13_key_exchange_modes`](../../docs/core_catalog/bindings/net.lm2#L33687)

  Установите поддерживаемые режимы key exchange для подключений TLS 1.3 .

  **Форма вызова [`mbedtls_ssl_conf_tls13_key_exchange_modes`](../../docs/core_catalog/bindings/net.lm2#L33687):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_tls13_key_exchange_modes(input_conf input_kex_modes)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В отличие от TLS 1.2,  концепция набора шифров в TLS 1.3  не включает в себя выбор механизма key exchange. Поэтому он не охвачен API mbedtls_ssl_conf_ciphersuites(). . Дополнительную информацию о концепции набора шифров в TLS 1.2  и TLS 1.3.

  см. в документации mbedtls_ssl_conf_ciphersuites(). Данная function специфична для TLS 1.3  и позволяет пользователям настраивать набор поддерживаемых механизмов key exchange в TLS 1.3..

  Примечание. Если должен поддерживаться режим key exchange на основе PSK, приложения также должны использовать API mbedtls_ssl_conf_psk(), mbedtls_ssl_conf_psk_cb() или mbedtls_ssl_conf_psk_opaque() для настройки используемых PSK.

  Примечание. Если должен поддерживаться режим обмена чисто эфемерными ключами, серверные приложения также должны предоставить сертификат через mbedtls_ssl_conf_own_cert().

  </details>

  **Реализация C:** [ssl_tls.c:1807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1807)

  Источник: [ssl.h:3506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-3506) · [Адаптер LMX: net.lm2:33672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33672) · [ssl.h:3548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-3548) · [Адаптер LMX: net.lm2:33672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33672)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_521d96346ac7d9fd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_verify`](../../docs/core_catalog/bindings/net.lm2#L34037)

  Установите callback для проверки (необязательно).

  **Форма вызова [`mbedtls_ssl_conf_verify`](../../docs/core_catalog/bindings/net.lm2#L34037):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_verify(input_conf input_f_vrfy input_p_vrfy)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если установлено, предоставленный callback проверки вызывается для каждого сертификата в цепочке CRT узла, включая доверенный корень. Для получения дополнительной информации см. документацию mbedtls_x509_crt_verify().

  Примечание. Для callback и context для каждого context вместо этого используйте mbedtls_ssl_set_verify().

  </details>

  **Реализация C:** [ssl_tls.c:1675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1675)

  Источник: [ssl.h:2235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2235) · [Адаптер LMX: net.lm2:34027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34027) · [ssl.h:2250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2250) · [Адаптер LMX: net.lm2:34027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34027)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_4b40080bc0605811).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_export_keying_material`](../../docs/core_catalog/bindings/net.lm2#L34987)

  TLS-Exporter для получения общих симметричных ключей между сервером и клиентом.

  **Результат:** 0 об успехе.
  MBEDTLS_ERR_SSL_BAD_INPUT_DATA, если рукопожатие еще не завершено.
  Ошибка, специфичная для SSL, при сбое.

  **Форма вызова [`mbedtls_ssl_export_keying_material`](../../docs/core_catalog/bindings/net.lm2#L34987):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_export_keying_material(input_ssl input_out input_key_len input_label input_label_len input_context input_context_len input_use_context)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: TLS 1.2  проводит различие между context длины 0 и отсутствием context.
  Вот почему существует argument use_context. TLS 1.3  не делает этого различия. Если use_context — это 0 и используется TLS 1.3 , context и context_len игнорируются и используется context длиной 0.

  </details>

  **Реализация C:** [ssl_tls.c:10190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-10190)

  Источник: [ssl.h:5855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-5855) · [Адаптер LMX: net.lm2:34964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34964) · [ssl.h:5877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-5877) · [Адаптер LMX: net.lm2:34964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34964)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_51321357f28e9167).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `ssl`, `hostname`, `authmode`, `own_cert`, `pk_key` | Настройки относятся к одному соединению или текущему handshake: hostname задаёт имя узла, authmode — режим проверки, own_cert/pk_key — сертификат с ключом. |
| `psk`, `psk_len` | Set_hs_psk получает psk_len байтов секрета; set_hs_psk_opaque получает идентификатор ключа PSA в psk. |
| `f_export_keys`, `p_export_keys`, `f_vrfy`, `p_vrfy` | Обработчик экспорта ключей и обработчик проверки получают соответствующее пользовательское состояние. |

- [`net\tls\mbedtls_ssl_set_export_keys_cb`](../../docs/core_catalog/bindings/net.lm2#L34818)

  Настройте callback экспорта ключа. (По умолчанию: нет.)

  **Форма вызова [`mbedtls_ssl_set_export_keys_cb`](../../docs/core_catalog/bindings/net.lm2#L34818):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_export_keys_cb(input_ssl input_f_export_keys input_p_export_keys)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Этот API можно использовать для двух целей:
  - Отладка: используйте этот API, например. создайте файл NSSKeylog и используйте его для проверки зашифрованного трафика с помощью таких инструментов, как Wireshark.
  - Экспорт для конкретного приложения: используйте этот API для реализации ключевых экспортеров, например. для EAP-TLS  или DTLS-SRTP.

  </details>

  **Реализация C:** [ssl_tls.c:3112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-3112)

  Источник: [ssl.h:2827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2827) · [Адаптер LMX: net.lm2:34809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34809) · [ssl.h:2845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2845) · [Адаптер LMX: net.lm2:34809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34809)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_bb1d0c75f781b9a2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_hostname`](../../docs/core_catalog/bindings/net.lm2#L34451)

  Установите или сбросьте имя хоста, чтобы сверить его с полученным сертификатом узла. На клиенте это также устанавливает расширение ServerName TLS, если это расширение включено. На клиенте TLS 1.3  это также устанавливает имя сервера в билете возобновления сеанса, если эта функция включена.

  **Результат:** 0 в случае успеха, #MBEDTLS_ERR_SSL_ALLOC_FAILED в случае ошибки выделения, #MBEDTLS_ERR_SSL_BAD_INPUT_DATA в случае слишком длинного имени хоста.

  Имя хоста устанавливается на то, которое указано в случае успеха (очищается при NULL). При ошибке выделения имя хоста очищается.
  При слишком длинном сбое ввода старое имя хоста не изменяется.

  **Форма вызова [`mbedtls_ssl_set_hostname`](../../docs/core_catalog/bindings/net.lm2#L34451):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_hostname(input_ssl input_hostname)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: максимальная длина имени хоста #MBEDTLS_SSL_MAX_HOST_NAME_LEN.

  Примечание. Если имя хоста на клиенте — `NULL`, то сервер не аутентифицируется: ему нужен только действительный сертификат, а не сертификат, соответствующий его имени.
  Поэтому вам всегда следует вызывать эту function на клиенте, если только соединение не настроено на разрешение только общих ключей или в сценариях, где олицетворение сервера не является проблемой. См. документацию
  #MBEDTLS_ERR_SSL_CERTIFICATE_VERIFICATION_WITHOUT_HOSTNAME для более подробной информации.

  </details>

  **Реализация C:** [ssl_tls.c:2839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-2839)

  Источник: [ssl.h:4099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4099) · [Адаптер LMX: net.lm2:34438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34438) · [ssl.h:4130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4130) · [Адаптер LMX: net.lm2:34438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34438)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ef3fc7f8e0868f6a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_hs_authmode`](../../docs/core_catalog/bindings/net.lm2#L34585)

  Установите режим авторизации для текущего рукопожатия.

  **Форма вызова [`mbedtls_ssl_set_hs_authmode`](../../docs/core_catalog/bindings/net.lm2#L34585):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_hs_authmode(input_ssl input_authmode)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. То же, что и `mbedtls_ssl_conf_authmode`(), но для использования в callback SNI или callback выбора сертификата.

  </details>

  **Реализация C:** [ssl_tls.c:1957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1957)

  Источник: [ssl.h:4219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4219) · [Адаптер LMX: net.lm2:34578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34578) · [ssl.h:4229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4229) · [Адаптер LMX: net.lm2:34578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34578)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d4dce6d4da36ff3e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_hs_own_cert`](../../docs/core_catalog/bindings/net.lm2#L34834)

  Установите собственный сертификат и ключ для текущего рукопожатия

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_SSL_ALLOC_FAILED

  **Форма вызова [`mbedtls_ssl_set_hs_own_cert`](../../docs/core_catalog/bindings/net.lm2#L34834):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_hs_own_cert(input_ssl input_own_cert input_pk_key)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. То же, что и `mbedtls_ssl_conf_own_cert`(), но для использования в callback SNI или callback выбора сертификата.

  Примечание. При передаче нулевого значения `own_cert` список сертификатов для текущего рукопожатия очищается.

  </details>

  **Реализация C:** [ssl_tls.c:1933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1933)

  Источник: [ssl.h:4170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4170) · [Адаптер LMX: net.lm2:34823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34823) · [ssl.h:4185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4185) · [Адаптер LMX: net.lm2:34823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34823)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_07c08b398ed5ed70).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_hs_psk`](../../docs/core_catalog/bindings/net.lm2#L34558)

  Установите общий ключ (PSK) для текущего рукопожатия.

  **Результат:** `0` в случае успеха.
  error code `MBEDTLS_ERR_SSL_XXX` при сбое.

  **Форма вызова [`mbedtls_ssl_set_hs_psk`](../../docs/core_catalog/bindings/net.lm2#L34558):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_hs_psk(input_ssl input_psk input_psk_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Это следует вызывать только внутри callback PSK, т. е. function, передаваемой в `mbedtls_ssl_conf_psk_cb`().

  Примечание. PSK, установленный этой function, имеет приоритет над PSK, настроенным с помощью `mbedtls_ssl_conf_psk`().

  </details>

  **Реализация C:** [ssl_tls.c:2255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-2255)

  Источник: [ssl.h:3819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-3819) · [Адаптер LMX: net.lm2:34547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34547) · [ssl.h:3835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-3835) · [Адаптер LMX: net.lm2:34547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34547)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7c703521245ac206).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_hs_psk_opaque`](../../docs/core_catalog/bindings/net.lm2#L34640)

  Установите непрозрачный общий ключ (PSK) для текущего рукопожатия.

  **Результат:** `0` в случае успеха.
  error code `MBEDTLS_ERR_SSL_XXX` при сбое.

  **Форма вызова [`mbedtls_ssl_set_hs_psk_opaque`](../../docs/core_catalog/bindings/net.lm2#L34640):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_hs_psk_opaque(input_ssl input_psk)
  ```

  <a id="worked-capi_fd684eab918b6822"></a>
  **Пример на LMX · `mbedtls_ssl_set_hs_psk_opaque`**

  Проверим, успешно ли завершился вызов `mbedtls_ssl_set_hs_psk_opaque`.

  ```lm2
  int:
      status := net\tls\mbedtls\mbedtls_ssl_set_hs_psk_opaque(ssl psk)
      succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Это следует вызывать только внутри callback PSK, т. е. function, передаваемой в `mbedtls_ssl_conf_psk_cb`().

  Примечание. Непрозрачный PSK, установленный этой function, имеет приоритет над непрозрачным PSK, настроенным с помощью `mbedtls_ssl_conf_psk_opaque`().

  </details>

  **Реализация C:** [ssl_tls.c:2347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-2347)

  Источник: [ssl.h:3839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-3839) · [Адаптер LMX: net.lm2:34629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34629) · [ssl.h:3859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-3859) · [Адаптер LMX: net.lm2:34629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34629)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_fd684eab918b6822).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_verify`](../../docs/core_catalog/bindings/net.lm2#L34624)

  Установите callback для проверки конкретного соединения (optional).

  **Форма вызова [`mbedtls_ssl_set_verify`](../../docs/core_catalog/bindings/net.lm2#L34624):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_verify(input_ssl input_f_vrfy input_p_vrfy)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если установлено, предоставленный callback проверки вызывается для каждого сертификата в цепочке CRT узла, включая доверенный корень. Для получения дополнительной информации см. документацию mbedtls_x509_crt_verify().

  Примечание. Этот вызов аналогичен mbedtls_ssl_conf_verify(), но привязывает callback проверки и context к context SSL, а не к конфигурации SSL.
  Если используются оба mbedtls_ssl_conf_verify() и mbedtls_ssl_set_verify(), mbedtls_ssl_set_verify() имеет приоритет.

  </details>

  **Реализация C:** [ssl_tls.c:1965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1965)

  Источник: [ssl.h:2555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2555) · [Адаптер LMX: net.lm2:34614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34614) · [ssl.h:2573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2573) · [Адаптер LMX: net.lm2:34614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34614)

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

- [`net\tls\mbedtls_ssl_conf_handshake_timeout`](../../docs/core_catalog/bindings/net.lm2#L34421)

  Установите значения timeout повторной передачи для подтверждения связи DTLS. (Только для DTLS, на TLS это не влияет.)

  **Форма вызова [`mbedtls_ssl_conf_handshake_timeout`](../../docs/core_catalog/bindings/net.lm2#L34421):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_handshake_timeout(input_conf input_min input_max)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Значения по умолчанию взяты из раздела RFC 6347  4.2.4.1.

  . Примечание. Значение 'min' обычно должно быть немного больше ожидаемого времени прохождения туда и обратно до вашего узла плюс время, необходимое узлу для обработки сообщения. Например, если ваш RTT составляет около 600 мс, а вашему партнеру требуется до 1 с для выполнения криптографических операций при рукопожатии, вам следует установить 'min' немного выше 1600. Меньшие значения 'min' могут вызвать ложные повторные отправки, которые приводят к потере сетевых ресурсов, а большее значение 'min' приведет к увеличению общей задержки на ненадежных сетевых каналах.

  Примечание. Чем более ненадежно ваше сетевое соединение, тем больше должно быть соотношение макс/мин для достижения надежных рукопожатий.

  Примечание. Сообщения передаются повторно до log2(ceil(max/min)) раз.
  Например, если min = 1 с и max = 5 с, план повторной передачи
  идет: отправить... 1с -> отправить повторно... 2с -> отправить повторно... 4с -> отправить повторно... 5с -> сдаться и вернуть ошибку timeout.

  </details>

  **Реализация C:** [ssl_tls.c:1661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1661)

  Источник: [ssl.h:3225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-3225) · [Адаптер LMX: net.lm2:34413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34413) · [ssl.h:3256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-3256) · [Адаптер LMX: net.lm2:34413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34413)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_5cce765a69ec5b16).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_legacy_renegotiation`](../../docs/core_catalog/bindings/net.lm2#L33805)

  Предотвратите или разрешите пересмотр устаревших условий. (По умолчанию: MBEDTLS_SSL_LEGACY_NO_RENEGOTIATION)

  **Форма вызова [`mbedtls_ssl_conf_legacy_renegotiation`](../../docs/core_catalog/bindings/net.lm2#L33805):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_legacy_renegotiation(input_conf input_allow_legacy)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  MBEDTLS_SSL_LEGACY_NO_RENEGOTIATION позволяет устанавливать соединения, даже если партнер не поддерживает безопасное повторное согласование, но не позволяет выполнять повторное согласование, если оно небезопасно.
  (Взаимодействующая и безопасная опция)

  MBEDTLS_SSL_LEGACY_ALLOW_RENEGOTIATION позволяет повторное согласование с необновленными узлами. Разрешение устаревшего повторного согласования делает соединение уязвимым для атак конкретного человека посередине. (См. RFC 5746)
  (. Самый совместимый и наименее безопасный вариант)

  MBEDTLS_SSL_LEGACY_BREAK_HANDSHAKE разрывает соединения, если одноранговый узел не поддерживает безопасное повторное согласование. Приводит к проблемам совместимости с необновленными узлами, которые вообще не поддерживают повторное согласование.
  (Наиболее безопасный вариант, проблемы совместимости)

  </details>

  **Реализация C:** [ssl_tls.c:3046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-3046)

  Источник: [ssl.h:4714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4714) · [Адаптер LMX: net.lm2:33797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33797) · [ssl.h:4741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4741) · [Адаптер LMX: net.lm2:33797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33797)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_557c9f02c85d8a28).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_renegotiation`](../../docs/core_catalog/bindings/net.lm2#L33889)

  Включить/отключить поддержку повторного согласования для соединения, инициированного узлом (по умолчанию: MBEDTLS_SSL_RENEGOTIATION_DISABLED)

  **Форма вызова [`mbedtls_ssl_conf_renegotiation`](../../docs/core_catalog/bindings/net.lm2#L33889):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_renegotiation(input_conf input_renegotiation)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: рекомендуется всегда отключать повторное согласование, если вы не уверены, что оно вам нужно, и не знаете, что делаете. В прошлом было несколько проблем, связанных с пересмотром условий или плохим пониманием их свойств.

  Примечание. Включение повторного согласования на стороне сервера также делает сервер уязвимым для DoS-атак со стороны злонамеренного клиента.

  </details>

  **Реализация C:** [ssl_tls.c:3052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-3052)

  Источник: [ssl.h:4694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4694) · [Адаптер LMX: net.lm2:33880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33880) · [ssl.h:4711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4711) · [Адаптер LMX: net.lm2:33880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33880)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_46fe76af87eaed95).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_renegotiation_enforced`](../../docs/core_catalog/bindings/net.lm2#L33863)

  Принудительно выполнять запросы на повторное согласование. (По умолчанию: принудительно, max_records = 16)

  **Форма вызова [`mbedtls_ssl_conf_renegotiation_enforced`](../../docs/core_catalog/bindings/net.lm2#L33863):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_renegotiation_enforced(input_conf input_max_records)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Когда мы запрашиваем повторное согласование, партнер может выполнить или проигнорировать запрос. Эта function позволяет нам решить, следует ли принудительно выполнять наши запросы на повторное согласование путем закрытия соединения, если партнер не выполняет требования.

  Однако record могут уже находиться в пути от узла на момент отправки запроса. Чтобы повысить надежность, мы можем принять несколько record до ожидаемых record рукопожатия.

  Оптимальное значение сильно зависит от конкретного сценария использования.

  Примечание. При использовании DTLS и повторного согласования, инициируемого сервером, HelloRequest передается повторно каждый раз, когда mbedtls_ssl_read() истекает время или получает данные приложения, до тех пор, пока:
  - Обнаружены записи max_records, если они >= 0, или
  - достигнуто количество повторных передач, которое могло бы произойти во время фактического рукопожатия.
  Помните, что запрос может быть потерян несколько раз, если вы решите установить для max_records действительно низкое значение.

  предупреждение: на клиенте льготный период может произойти только во время mbedtls_ssl_read(), в отличие от mbedtls_ssl_write() и mbedtls_ssl_renegotiate(), которые всегда ведут себя так, как если бы max_record был 0. Причина в том, что если мы получаем данные приложения с сервера, нам нужно место для их записи, что происходит только во время mbedtls_ssl_read().

  </details>

  **Реализация C:** [ssl_tls.c:3057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-3057)

  Источник: [ssl.h:4744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4744) · [Адаптер LMX: net.lm2:33855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33855) · [ssl.h:4781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4781) · [Адаптер LMX: net.lm2:33855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33855)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_45c988ea5d84160b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_renegotiation_period`](../../docs/core_catalog/bindings/net.lm2#L33724)

  Установите порог счетчика record для периодического повторного согласования. (По умолчанию: 2^48 - 1)

  **Форма вызова [`mbedtls_ssl_conf_renegotiation_period`](../../docs/core_catalog/bindings/net.lm2#L33724):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_renegotiation_period(input_conf input_period)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Повторное согласование запускается автоматически, когда счетчик record (исходящих или входящих) пересекает определенный порог. Значение по умолчанию предназначено для предотвращения закрытия соединения, когда счетчик приближается к максимальному значению (перенос не допускается).

  Меньшие значения можно использовать для реализации таких политик, как «ключи должны обновляться каждые N packet с шифром X».

  Период повторного согласования можно отключить, установив для conf->disable_renegotiation значение MBEDTLS_SSL_RENEGOTIATION_DISABLED.

  примечание: если настроен транспорт MBEDTLS_SSL_TRANSPORT_DATAGRAM, максимальный период повторного согласования составляет 2^48 - 1, , а для MBEDTLS_SSL_TRANSPORT_STREAM максимальный период повторного согласования составляет 2^64 - 1..

  </details>

  **Реализация C:** [ssl_tls.c:3062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-3062)

  Источник: [ssl.h:4783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4783) · [Адаптер LMX: net.lm2:33717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33717) · [ssl.h:4808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4808) · [Адаптер LMX: net.lm2:33717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33717)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_4e0fca0091589b19).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_dtls_srtp_negotiation_result`](../../docs/core_catalog/bindings/net.lm2#L33541)

  Получите согласованную информацию DTLS-SRTP : профиль защиты и значение MKI.

  **Форма вызова [`mbedtls_ssl_get_dtls_srtp_negotiation_result`](../../docs/core_catalog/bindings/net.lm2#L33541):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_dtls_srtp_negotiation_result(input_ssl input_dtls_srtp_info)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: эту function необходимо вызывать после завершения рукопожатия. Значение, возвращаемое этой function, не должно вызывать доверия или действовать до завершения рукопожатия.

  </details>

  **Реализация C:** [ssl_tls.c:2983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-2983)

  Источник: [ssl.h:4404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4404) · [Адаптер LMX: net.lm2:33531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33531) · [ssl.h:4422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4422) · [Адаптер LMX: net.lm2:33531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33531)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9ccc437a7b7e35df).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_handshake`](../../docs/core_catalog/bindings/net.lm2#L35508)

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

  **Форма вызова [`mbedtls_ssl_handshake`](../../docs/core_catalog/bindings/net.lm2#L35508):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_handshake(input_ssl)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  0,
  #MBEDTLS_ERR_SSL_WANT_READ,
  #MBEDTLS_ERR_SSL_WANT_WRITE,
  #MBEDTLS_ERR_SSL_ASYNC_IN_PROGRESS или
  #MBEDTLS_ERR_SSL_CRYPTO_IN_PROGRESS или
  #MBEDTLS_ERR_SSL_RECEIVED_NEW_SESSION_TICKET или
  #MBEDTLS_ERR_SSL_RECEIVED_EARLY_DATA,
  необходимо прекратить использование SSL context для чтения и записи,
  а перед повторным использованием для нового connection либо освободить его,
  либо вызвать для него `mbedtls_ssl_session_reset`(); текущий
  connection необходимо закрыть.

  Выполнить SSL handshake

  предупреждение: если эта function возвращает что-то отличное от
  примечание: если используется DTLS, вы можете выбрать обработку
  #MBEDTLS_ERR_SSL_HELLO_VERIFY_REQUIRED специально для целей ведения журнала, поскольку это ожидаемое return value, а не фактическая ошибка, но вам все равно необходимо сбросить/освободить context.

  примечание: Замечания относительно управляемого событиями DTLS:
  Если function возвращает #MBEDTLS_ERR_SSL_WANT_READ, ни одна datagram базового транспортного уровня в настоящее время не обрабатывается, и можно безопасно простаивать до тех пор, пока таймер или базовый транспортный уровень не сигнализируют о новом событии. Это не относится к успешному подтверждению связи, и в этом случае datagram базового транспорта, обрабатываемая в данный момент, может содержать или не содержать дополнительные record DTLS.

  Примечание. Если #MBEDTLS_USE_PSA_CRYPTO включен, криптоподсистема PSA должна быть инициализирована путем вызова psa_crypto_init() перед вызовом этой function.
  В противном случае рукопожатие может вызвать psa_crypto_init(), если происходит согласование с участием TLS 1.3  (это может иметь место, даже если TLS 1.3  предлагается, но в конечном итоге не выбран).

  примечание: в TLS прием фрагментированных сообщений подтверждения поддерживается с некоторыми ограничениями (эти ограничения не распространяются на DTLS, где дефрагментация поддерживается полностью):
  - Длина первого фрагмента сообщения установления связи должна быть не менее 4 byte.
  - record, не связанные с квитированием, не должны чередоваться между фрагментами сообщения квитирования. (Это разрешено в TLS 1.2 , но не в TLS 1.3, , но Mbed TLS отклоняет это даже в TLS 1.2.).

  </details>

  **Реализация C:** [ssl_tls.c:4677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-4677)

  Источник: [ssl_tls.c:4674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-4674) · [ssl.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-5051) · [Адаптер LMX: net.lm2:35465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35465)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f26d693f39a2ab5d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_handshake_step`](../../docs/core_catalog/bindings/net.lm2#L35515)

  Выполните один шаг рукопожатия SSL.

  **Результат:** См. mbedtls_ssl_handshake().

  **Форма вызова [`mbedtls_ssl_handshake_step`](../../docs/core_catalog/bindings/net.lm2#L35515):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_handshake_step(input_ssl)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Состояние context (ssl->state) будет следующим после того, как эта function вернет `0.`. Не вызывайте эту function, если mbedtls_ssl_is_handshake_over() возвращает `1.`.

  предупреждение: хотя в прошлом вы могли использовать прямой доступ к состоянию context (ssl->state), чтобы определить, когда следует прекратить вызов этой function, и хотя вы все еще можете сделать это с помощью чего-то вроде ssl->MBEDTLS_PRIVATE(state) или путем определения MBEDTLS_ALLOW_PRIVATE_ACCESS, теперь это считается устаревшим и может быть сломано в любом будущем выпуске. Если вы по-прежнему считаете, что у вас есть веская причина для такого прямого доступа, пожалуйста, свяжитесь с командой, чтобы объяснить это (поднять проблему или опубликовать сообщение в списке рассылки), чтобы мы могли добавить решение вашей проблемы, которое гарантированно будет работать в будущем.

  предупреждение: если эта function возвращает что-то отличное от `0`,
  #MBEDTLS_ERR_SSL_WANT_READ, #MBEDTLS_ERR_SSL_WANT_WRITE,
  #MBEDTLS_ERR_SSL_ASYNC_IN_PROGRESS,
  #MBEDTLS_ERR_SSL_CRYPTO_IN_PROGRESS или
  #MBEDTLS_ERR_SSL_RECEIVED_NEW_SESSION_TICKET или
  #MBEDTLS_ERR_SSL_RECEIVED_EARLY_DATA, вы должны прекратить использовать context SSL для чтения или записи и либо освободить его, либо вызвать для него `mbedtls_ssl_session_reset`(), прежде чем повторно использовать его для нового соединения; текущее соединение должно быть закрыто.

  </details>

  **Реализация C:** [ssl_tls.c:4588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-4588)

  Источник: [ssl.h:5151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-5151) · [Адаптер LMX: net.lm2:35465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35465) · [ssl.h:5186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-5186) · [Адаптер LMX: net.lm2:35465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35465)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e9b59fe02771060d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_is_handshake_over`](../../docs/core_catalog/bindings/net.lm2#L35524)

  После вызова mbedtls_ssl_handshake() для запуска рукопожатия SSL вы можете вызвать эту function, чтобы проверить, завершилось ли рукопожатие для данного context SSL. Эту function также следует использовать для определения момента прекращения вызова mbedtls_handshake_step() для этого context.

  **Результат:** `1`, если рукопожатие завершено, `0`, если оно все еще продолжается.

  **Форма вызова [`mbedtls_ssl_is_handshake_over`](../../docs/core_catalog/bindings/net.lm2#L35524):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_is_handshake_over(input_ssl)
  ```

  <a id="worked-capi_5287956b5db49442"></a>
  **Пример на LMX · `mbedtls_ssl_is_handshake_over`**

  Сохраним ответ `mbedtls_ssl_is_handshake_over` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0, flag := net\tls\mbedtls\mbedtls_ssl_is_handshake_over(ssl)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация в заголовке:** [ssl.h:5146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-5146) · [Адаптер LMX: net.lm2:35465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35465)

  Источник: [ssl.h:5135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-5135) · [Адаптер LMX: net.lm2:35465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35465) · [ssl.h:5146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-5146) · [Адаптер LMX: net.lm2:35465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35465)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_5287956b5db49442).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_renegotiate`](../../docs/core_catalog/bindings/net.lm2#L35533)

  Инициируйте повторное согласование SSL в работающем соединении. Клиент: выполните повторное согласование прямо сейчас. Сервер: повторное согласование запроса, которое будет выполнено во время следующего вызова mbedtls_ssl_read(), если оно будет выполнено клиентом.

  **Результат:** 0 в случае успеха или любое return value mbedtls_ssl_handshake(), за исключением #MBEDTLS_ERR_SSL_CLIENT_RECONNECT, которое не может произойти во время повторного согласования.

  **Форма вызова [`mbedtls_ssl_renegotiate`](../../docs/core_catalog/bindings/net.lm2#L35533):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_renegotiate(input_ssl)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Пересогласуйте текущее соединение на клиенте или запросите повторное согласование на сервере.

  предупреждение: если эта function возвращает что-то отличное от `0`,
  #MBEDTLS_ERR_SSL_WANT_READ, #MBEDTLS_ERR_SSL_WANT_WRITE,
  #MBEDTLS_ERR_SSL_ASYNC_IN_PROGRESS или
  #MBEDTLS_ERR_SSL_CRYPTO_IN_PROGRESS, вы должны прекратить использовать context SSL для чтения или записи и либо освободить его, либо вызвать для него `mbedtls_ssl_session_reset`(), прежде чем повторно использовать его для нового соединения; текущее соединение должно быть закрыто.

  </details>

  **Реализация C:** [ssl_tls.c:4788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-4788)

  Источник: [ssl_tls.c:4784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-4784) · [ssl.h:5189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-5189) · [Адаптер LMX: net.lm2:35465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35465)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_bd50ad5e9fb2bb40).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

<a id="purpose-sessions"></a>
## Сессии и возобновление

Сохранённые данные сессии используются для допустимого возобновления защищённого соединения.

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

`cache`, `ctx` и `session` — освобождаемые кэш сеансов, контекст билетов и сохранённая сессия соответственно.

- [`net\tls\mbedtls_ssl_cache_free`](../../docs/core_catalog/bindings/net.lm2#L35403)

  Бесплатные ссылочные элементы в context cache и очистка memory.

  **Форма вызова [`mbedtls_ssl_cache_free`](../../docs/core_catalog/bindings/net.lm2#L35403):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_cache_free(input_cache)
  ```

  <a id="worked-capi_795ffe3e44f5d086"></a>
  **Пример на LMX · `mbedtls_ssl_cache_free`**

  Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

  ```lm2
  if: releasePending
      net\tls\mbedtls\mbedtls_ssl_cache_free(cache)
      releasePending := 0
  ```

  Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `mbedtls_ssl_cache_free`.

  **Реализация C:** [ssl_cache.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_cache.c&lang=ru#line-390)

  Источник: [ssl_cache.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_cache.h&lang=ru#line-176) · [Адаптер LMX: net.lm2:35398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35398) · [ssl_cache.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_cache.h&lang=ru#line-181) · [Адаптер LMX: net.lm2:35398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35398)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_795ffe3e44f5d086).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_session_free`](../../docs/core_catalog/bindings/net.lm2#L35606)

  Бесплатные ссылочные элементы в сеансе SSL, включая сертификат узла и очистку memory.

  **Форма вызова [`mbedtls_ssl_session_free`](../../docs/core_catalog/bindings/net.lm2#L35606):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_session_free(input_session)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. object сеанса можно освободить, даже если context SSL, который использовался для получения сеанса, все еще используется.

  </details>

  **Реализация C:** [ssl_tls.c:5011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-5011)

  Источник: [ssl.h:5816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-5816) · [Адаптер LMX: net.lm2:35601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35601) · [ssl.h:5825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-5825) · [Адаптер LMX: net.lm2:35601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35601)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_51219455e6be4ce9).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_ticket_free`](../../docs/core_catalog/bindings/net.lm2#L35622)

  Освободите содержимое context и обнулите его.

  **Форма вызова [`mbedtls_ssl_ticket_free`](../../docs/core_catalog/bindings/net.lm2#L35622):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_ticket_free(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Свободный context

  </details>

  **Реализация C:** [ssl_ticket.c:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_ticket.c&lang=ru#line-535)

  Источник: [ssl_ticket.c:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_ticket.c&lang=ru#line-532) · [ssl_ticket.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_ticket.h&lang=ru#line-188) · [Адаптер LMX: net.lm2:35617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35617)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8ade087c28481a06).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `cache`, `data`, `session_id`, `session_id_len` | cache/data выбирает кэш; cache_get ищет запись по session_id длиной session_id_len байтов. Get_timeout возвращает срок хранения кэша в секундах. |
| `ssl`, `session`, `ticket_creation_time` | Get_session копирует сессию соединения ssl в session; cache_get тоже заполняет session. Остальные запросы читают её; ticket_creation_time получает время создания билета в миллисекундах. |

- [`net\tls\mbedtls_ssl_cache_get`](../../docs/core_catalog/bindings/net.lm2#L33526)

  Реализация callback для получения cache (thread-safe, если включен MBEDTLS_THREADING_C)

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_SSL_CACHE_ENTRY_NOT_FOUND, если не найдена запись в cache с указанным сеансом ID или любой другой отрицательный error code для других сбоев.

  **Форма вызова [`mbedtls_ssl_cache_get`](../../docs/core_catalog/bindings/net.lm2#L33526):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_cache_get(input_data input_session_id input_session_id_len input_session)
  ```

  **Реализация C:** [ssl_cache.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_cache.c&lang=ru#line-74)

  Источник: [ssl_cache.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_cache.h&lang=ru#line-83) · [Адаптер LMX: net.lm2:33511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33511) · [ssl_cache.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_cache.h&lang=ru#line-99) · [Адаптер LMX: net.lm2:33511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33511)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3b801434d69547ce).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_cache_get_timeout`](../../docs/core_catalog/bindings/net.lm2#L35394)

  Получить timeout cache

  **Результат:** timeout записи в cache в секундах

  **Форма вызова [`mbedtls_ssl_cache_get_timeout`](../../docs/core_catalog/bindings/net.lm2#L35394):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_cache_get_timeout(input_cache)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  timeout 0 указывает на отсутствие timeout.

  </details>

  **Реализация в заголовке:** [ssl_cache.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_cache.h&lang=ru#line-161) · [Адаптер LMX: net.lm2:35387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35387)

  Источник: [ssl_cache.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_cache.h&lang=ru#line-152) · [Адаптер LMX: net.lm2:35387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35387) · [ssl_cache.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_cache.h&lang=ru#line-161) · [Адаптер LMX: net.lm2:35387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35387)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ed315a64c0c37275).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_session`](../../docs/core_catalog/bindings/net.lm2#L33559)

  Экспортируйте сеанс, чтобы возобновить его позже.

  **Результат:** `0` в случае успеха. В этом случае `session` можно использовать для возобновления сеанса, передав его в mbedtls_ssl_set_session(), и сериализовать для хранения через mbedtls_ssl_session_save().
  Еще один отрицательный error code при других видах сбоев.

  **Форма вызова [`mbedtls_ssl_get_session`](../../docs/core_catalog/bindings/net.lm2#L33559):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_session(input_ssl input_session)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Эта function может обрабатывать различные механизмы сеанса.
  возобновление: для TLS 1.2,  будет рассматриваться как возобновление сеанса ID, так и возобновление на основе билета. Сеансы TLS 1.3,
   приравниваются к билетам, и если билеты сеанса включены (см. параметр конфигурации #MBEDTLS_SSL_SESSION_TICKETS), эта function экспортирует последний полученный билет, и экспортированный сеанс можно использовать для возобновления сеанса TLS 1.3
  . Если билеты сеанса отключены, экспортированные сеансы нельзя использовать для возобновления сеанса TLS 1.3 .

  са: mbedtls_ssl_set_session()
  са: mbedtls_ssl_session_save()

  </details>

  **Реализация C:** [ssl_tls.c:3422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-3422)

  Источник: [ssl.h:5020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-5020) · [Адаптер LMX: net.lm2:33546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33546) · [ssl.h:5047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-5047) · [Адаптер LMX: net.lm2:33546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33546)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_16a88148c20e61af).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_session_get_ciphersuite_id`](../../docs/core_catalog/bindings/net.lm2#L35371)

  Получите идентификатор набора шифров.

  **Результат:** Пресет int для набора шифров.

  **Форма вызова [`mbedtls_ssl_session_get_ciphersuite_id`](../../docs/core_catalog/bindings/net.lm2#L35371):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_session_get_ciphersuite_id(input_session)
  ```

  **Реализация в заголовке:** [ssl.h:2822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2822) · [Адаптер LMX: net.lm2:35364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35364)

  Источник: [ssl.h:2815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2815) · [Адаптер LMX: net.lm2:35364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35364) · [ssl.h:2822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2822) · [Адаптер LMX: net.lm2:35364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35364)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_621c7744588a72c0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_session_get_id_len`](../../docs/core_catalog/bindings/net.lm2#L35382)

  Получите размер идентификатора сеанса.

  **Результат:** size_t размер buffer идентификатора сеанса.

  **Форма вызова [`mbedtls_ssl_session_get_id_len`](../../docs/core_catalog/bindings/net.lm2#L35382):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_session_get_id_len(input_session)
  ```

  <a id="worked-capi_ef1f92a96f78ef03"></a>
  **Пример на LMX · `mbedtls_ssl_session_get_id_len`**

  Сверим ответ `mbedtls_ssl_session_get_id_len` с контрольным значением `expected` того же типа.

  ```lm2
  size_t: observed := net\tls\mbedtls\mbedtls_ssl_session_get_id_len(session)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация в заголовке:** [ssl.h:2810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2810) · [Адаптер LMX: net.lm2:35375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35375)

  Источник: [ssl.h:2803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2803) · [Адаптер LMX: net.lm2:35375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35375) · [ssl.h:2810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2810) · [Адаптер LMX: net.lm2:35375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35375)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ef1f92a96f78ef03).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_session_get_ticket_creation_time`](../../docs/core_catalog/bindings/net.lm2#L35110)

  Получите время создания билета сеанса.

  **Результат:** 0 в случае успеха, MBEDTLS_ERR_SSL_BAD_INPUT_DATA, если ввод недействителен.

  **Форма вызова [`mbedtls_ssl_session_get_ticket_creation_time`](../../docs/core_catalog/bindings/net.lm2#L35110):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_session_get_ticket_creation_time(input_session input_ticket_creation_time)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: информацию о предполагаемом использовании этой function см. в документации `ticket_creation_time`.

  </details>

  **Реализация в заголовке:** [ssl.h:2775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2775) · [Адаптер LMX: net.lm2:35101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35101)

  Источник: [ssl.h:2762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2762) · [Адаптер LMX: net.lm2:35101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35101) · [ssl.h:2775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2775) · [Адаптер LMX: net.lm2:35101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35101)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f0a43f64786f0690).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

| Аргументы | Назначение и применение |
| --- | --- |
| `cache`, `ctx`, `session`, `ssl` | Init подготавливает структуры кэша, билетов или сессии. Session_reset очищает состояние соединения ssl для повторного использования, сохраняя установленные приложением переменные и обработчики. |
| `conf`, `num_tickets`, `signal_new_session_tickets` | В конфигурации num_tickets задаёт число новых билетов TLS 1.3; signal_new_session_tickets включает уведомление приложения об их получении. |

- [`net\tls\mbedtls_ssl_cache_init`](../../docs/core_catalog/bindings/net.lm2#L35409)

  Инициализируйте context cache SSL.

  **Форма вызова [`mbedtls_ssl_cache_init`](../../docs/core_catalog/bindings/net.lm2#L35409):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_cache_init(input_cache)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эти callback сеанса используют простой связанный список для хранения и получения информации о сеансе.

  </details>

  **Реализация C:** [ssl_cache.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_cache.c&lang=ru#line-24)

  Источник: [ssl_cache.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_cache.c&lang=ru#line-7) · [ssl_cache.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_cache.h&lang=ru#line-76) · [Адаптер LMX: net.lm2:35398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35398)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3774247418e53f58).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_new_session_tickets`](../../docs/core_catalog/bindings/net.lm2#L34385)

  Количество сообщений NewSessionTicket, которые сервер должен отправить после завершения рукопожатия.

  **Форма вызова [`mbedtls_ssl_conf_new_session_tickets`](../../docs/core_catalog/bindings/net.lm2#L34385):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_new_session_tickets(input_conf input_num_tickets)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  MBEDTLS_SSL_TLS1_3_DEFAULT_NEW_SESSION_TICKETS.

  Примечание. Значение по умолчанию:
  Примечание. В случае возобновления сеанса этот параметр применяется лишь частично.
  В этом случае отправляется не более одного билета, чтобы просто обновить пул билетов клиента. Обоснование состоит в том, чтобы избежать быстрого выхода количества билетов на сервер из-под контроля, когда сервер имеет одинаковую конфигурацию для всех instance подключений.

  </details>

  **Реализация C:** [ssl_tls.c:3093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-3093)

  Источник: [ssl.h:4670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4670) · [Адаптер LMX: net.lm2:34378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34378) · [ssl.h:4687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4687) · [Адаптер LMX: net.lm2:34378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34378)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_25e68b32fc89861d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_tls13_enable_signal_new_session_tickets`](../../docs/core_catalog/bindings/net.lm2#L33901)

  Включить/отключить обработку сообщений TLS 1.3 NewSessionTicket (только клиент, TLS 1.3 only).

  **Форма вызова [`mbedtls_ssl_conf_tls13_enable_signal_new_session_tickets`](../../docs/core_catalog/bindings/net.lm2#L33901):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_tls13_enable_signal_new_session_tickets(input_conf input_signal_new_session_tickets)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обработка сообщений TLS 1.3 NewSessionTicket отключена по умолчанию.

  В TLS 1.3, серверы могут отправлять сообщение NewSessionTicket в любое время и могут отправлять несколько сообщений NewSessionTicket. По умолчанию клиенты TLS 1.3
   игнорируют сообщения NewSessionTicket.

  Для поддержки билетов сеанса в клиентах TLS 1.3  вызовите эту function с #MBEDTLS_SSL_TLS1_3_SIGNAL_NEW_SESSION_TICKETS_ENABLED. Когда это включено, когда клиент получает сообщение NewSessionTicket, следующий вызов function обработки сообщений (в частности, mbedtls_ssl_handshake() и mbedtls_ssl_read()) вернет
  #MBEDTLS_ERR_SSL_RECEIVED_NEW_SESSION_TICKET. Затем клиент должен вызвать mbedtls_ssl_get_session(), чтобы получить билет сеанса, прежде чем снова вызывать ту же function обработки сообщения.

  </details>

  **Реализация C:** [ssl_tls.c:3080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-3080)

  Источник: [ssl.h:4636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4636) · [Адаптер LMX: net.lm2:33893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33893) · [ssl.h:4661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4661) · [Адаптер LMX: net.lm2:33893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33893)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_97edd31bdd160c62).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_session_init`](../../docs/core_catalog/bindings/net.lm2#L35612)

  Инициализировать structure сеанса SSL

  **Форма вызова [`mbedtls_ssl_session_init`](../../docs/core_catalog/bindings/net.lm2#L35612):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_session_init(input_session)
  ```

  **Реализация C:** [ssl_tls.c:1054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1054)

  Источник: [ssl.h:5809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-5809) · [Адаптер LMX: net.lm2:35601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35601) · [ssl.h:5814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-5814) · [Адаптер LMX: net.lm2:35601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35601)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f99d2d402dc93103).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_session_reset`](../../docs/core_catalog/bindings/net.lm2#L35541)

  Сбросьте уже инициализированный context SSL для повторного использования, сохранив при этом заданные приложением переменные, pointer function и данные.

  **Результат:** 0 в случае успеха, или MBEDTLS_ERR_SSL_ALLOC_FAILED или MBEDTLS_ERR_SSL_HW_ACCEL_FAILED.

  **Форма вызова [`mbedtls_ssl_session_reset`](../../docs/core_catalog/bindings/net.lm2#L35541):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_session_reset(input_ssl)
  ```

  <a id="worked-capi_947631777c9cecc2"></a>
  **Пример на LMX · `mbedtls_ssl_session_reset`**

  Проверим, успешно ли завершился вызов `mbedtls_ssl_session_reset`.

  ```lm2
  int: status := net\tls\mbedtls\mbedtls_ssl_session_reset(ssl), succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Сбросьте инициализированный и используемый context SSL для повторного использования, сохранив при этом все заданные приложением переменные, pointer function и данные.

  </details>

  **Реализация C:** [ssl_tls.c:1623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1623)

  Источник: [ssl_tls.c:1619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1619) · [ssl.h:2097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2097) · [Адаптер LMX: net.lm2:35465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35465)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_947631777c9cecc2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_ticket_init`](../../docs/core_catalog/bindings/net.lm2#L35628)

  Инициализируйте context заявки. (Просто подготовьте его для mbedtls_ssl_ticket_setup() или mbedtls_ssl_ticket_free().)

  **Форма вызова [`mbedtls_ssl_ticket_init`](../../docs/core_catalog/bindings/net.lm2#L35628):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_ticket_init(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Инициализировать context

  </details>

  **Реализация C:** [ssl_ticket.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_ticket.c&lang=ru#line-36)

  Источник: [ssl_ticket.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_ticket.c&lang=ru#line-33) · [ssl_ticket.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_ticket.h&lang=ru#line-87) · [Адаптер LMX: net.lm2:35617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35617)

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

- [`net\tls\mbedtls_ssl_cache_remove`](../../docs/core_catalog/bindings/net.lm2#L33488)

  Удалить запись cache сеанса ID (thread-safe, если MBEDTLS_THREADING_C включен)

  **Результат:** `0` об успехе. Это указывает на то, что запись cache для сеанса с предоставленным ID удалена или не существует.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_ssl_cache_remove`](../../docs/core_catalog/bindings/net.lm2#L33488):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_cache_remove(input_data input_session_id input_session_id_len)
  ```

  <a id="worked-capi_162ac2f2b9b4b41d"></a>
  **Пример на LMX · `mbedtls_ssl_cache_remove`**

  Проверим, успешно ли завершился вызов `mbedtls_ssl_cache_remove`.

  ```lm2
  int:
      status := net\tls\mbedtls\mbedtls_ssl_cache_remove(data session_id session_id_len)
      succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  **Реализация C:** [ssl_cache.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_cache.c&lang=ru#line-321)

  Источник: [ssl_cache.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_cache.h&lang=ru#line-122) · [Адаптер LMX: net.lm2:33476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33476) · [ssl_cache.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_cache.h&lang=ru#line-136) · [Адаптер LMX: net.lm2:33476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33476)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_162ac2f2b9b4b41d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_session_cache`](../../docs/core_catalog/bindings/net.lm2#L34136)

  Установите callback cache сеанса (только на стороне сервера). Если этот параметр не установлен, возобновление сеанса не выполняется (за исключением случаев, когда билеты сеанса также включены).

  **Форма вызова [`mbedtls_ssl_conf_session_cache`](../../docs/core_catalog/bindings/net.lm2#L34136):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_session_cache(input_conf input_p_cache input_f_get_cache input_f_set_cache)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  cache сеанса отвечает за проверку устаревших записей на основе timeout. Рекомендации см. в RFC 5246 .

  Внимание: файл session.peer_cert очищается слоем SSL/TLS  при завершении соединения, поэтому не кэшируйте pointer! Либо установите для него значение NULL, либо сделайте полную копию сертификата.

  callback get вызывается один раз во время первоначального рукопожатия, чтобы разрешить возобновление сеанса. function get имеет следующие parameter: (void *parameter, mbedtls_ssl_session *session). Если найдена допустимая запись, она должна заполнить мастер object сеанса кэшированными значениями и вернуть 0, в противном случае вернуть 1. При желании также можно установить peer_cert, если он правильно присутствует в записи cache.

  callback set вызывается один раз во время первоначального рукопожатия, чтобы обеспечить возобновление сеанса после завершения всего рукопожатия. function set имеет следующие parameter:
  (void *parameter, константа mbedtls_ssl_session *сессия). function должна создать запись в cache для будущего извлечения на основе данных в structure сеанса и учитывать, что представленный object mbedtls_ssl_session (и все его ссылочные данные) очищается слоем SSL/TLS  при разрыве соединения. Рекомендуется добавить метаданные, чтобы определить, действительна ли запись в будущем. Верните 0 в случае успешного кэширования, в противном случае верните 1.

  </details>

  **Реализация C:** [ssl_tls.c:1738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1738)

  Источник: [ssl.h:3260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-3260) · [Адаптер LMX: net.lm2:34124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34124) · [ssl.h:3297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-3297) · [Адаптер LMX: net.lm2:34124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34124)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_239c49c960ed4308).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_session_tickets`](../../docs/core_catalog/bindings/net.lm2#L33939)

  Включить/отключить билеты сеанса TLS 1.2  (только клиент, TLS 1.2 only). Включено по умолчанию.

  **Форма вызова [`mbedtls_ssl_conf_session_tickets`](../../docs/core_catalog/bindings/net.lm2#L33939):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_session_tickets(input_conf input_use_tickets)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: на сервере используйте `mbedtls_ssl_conf_session_tickets_cb`().

  </details>

  **Реализация C:** [ssl_tls.c:3072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-3072)

  Источник: [ssl.h:4623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4623) · [Адаптер LMX: net.lm2:33931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33931) · [ssl.h:4633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4633) · [Адаптер LMX: net.lm2:33931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33931)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3bcb30552182a80f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_session_tickets_cb`](../../docs/core_catalog/bindings/net.lm2#L34280)

  Настройте callback билета сеанса SSL (только для сервера). (По умолчанию: нет.)

  **Форма вызова [`mbedtls_ssl_conf_session_tickets_cb`](../../docs/core_catalog/bindings/net.lm2#L34280):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_session_tickets_cb(input_conf input_f_ticket_write input_f_ticket_parse input_p_ticket)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. На сервере билеты сеанса активируются путем предоставления callback, отличных от NULL.

  примечание: на клиенте используйте `mbedtls_ssl_conf_session_tickets`().

  </details>

  **Реализация C:** [ssl_tls.c:3100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-3100)

  Источник: [ssl.h:2742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2742) · [Адаптер LMX: net.lm2:34269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34269) · [ssl.h:2756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2756) · [Адаптер LMX: net.lm2:34269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34269)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_90356865043fcfd7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_session_load`](../../docs/core_catalog/bindings/net.lm2#L35096)

  Загрузите сериализованные данные сеанса в structure сеанса. На клиенте это можно использовать для загрузки сохраненных сеансов перед их возобновлением с помощью mbedtls_ssl_set_session(). На сервере это можно использовать для альтернативных реализаций cache сеансов или билетов сеансов.

  **Результат:** `0` в случае успеха.
  #MBEDTLS_ERR_SSL_ALLOC_FAILED, если не удалось выделить memory.
  #MBEDTLS_ERR_SSL_BAD_INPUT_DATA, если входные данные недействительны.
  #MBEDTLS_ERR_SSL_VERSION_MISMATCH, если сериализованные данные были созданы в другой версии или конфигурации Mbed TLS.
  Еще одно отрицательное значение для других типов ошибок (например, неподдерживаемых функций встроенного сертификата).

  **Форма вызова [`mbedtls_ssl_session_load`](../../docs/core_catalog/bindings/net.lm2#L35096):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_session_load(input_session input_buf input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Сеанс десериализации: общедоступная оболочка для очистки ошибок

  предупреждение: сериализованные данные содержат очень конфиденциальный материал, включая ключ возобновления (TLS 1.3)  или главный секрет (TLS 1.2) , из которого извлекаются ключи трафика сеанса).

  Сериализованные данные не защищены криптографически.
  Пользователь API mbedtls_ssl_session_save() и mbedtls_ssl_session_load() несет ответственность за обеспечение конфиденциальности и целостности при хранении или транспортировке.

  Нарушение конфиденциальности может привести к полной компрометации связанного сеанса TLS, включая потерю конфиденциальности и целостности прошлых и будущих данных приложения, защищенных в рамках этого сеанса.

  Нарушение целостности может позволить изменить сериализованные данные перед восстановлением. Поскольку он представляет собой доверенный внутренний context, его несанкционированное вмешательство потенциально может привести к выполнению произвольного кода или другой серьезной компрометации процесса размещения.

  предупреждение: если с сеансом связана цепочка сертификатов однорангового узла, сериализованное состояние будет содержать только сертификат конечного объекта однорангового узла и результат проверки цепочки (если проверка не была отключена), но не остальную часть цепочки.

  см.: mbedtls_ssl_session_save()
  см.: mbedtls_ssl_set_session()

  </details>

  **Реализация C:** [ssl_tls.c:4536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-4536)

  Источник: [ssl_tls.c:4533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-4533) · [ssl.h:3353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-3353) · [Адаптер LMX: net.lm2:35078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35078)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_682fff43be86772f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_session_save`](../../docs/core_catalog/bindings/net.lm2#L33583)

  Сохраните structure сеанса как сериализованные данные в buffer. На клиенте это можно использовать для сохранения данных сеанса, возможно, в энергонезависимом storage, для последующего возобновления. На сервере это можно использовать для альтернативных реализаций cache сеансов или билетов сеансов.

  **Результат:** `0` в случае успеха.
  #MBEDTLS_ERR_SSL_BUFFER_TOO_SMALL, если `buf` слишком мал.
  #MBEDTLS_ERR_SSL_FEATURE_UNAVAILABLE, если опция конфигурации MBEDTLS_SSL_SESSION_TICKETS отключена и сеанс является сеансом TLS 1.3 .

  **Форма вызова [`mbedtls_ssl_session_save`](../../docs/core_catalog/bindings/net.lm2#L33583):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_session_save(input_session input_buf input_buf_len input_olen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Публичная оболочка для ssl_session_save()

  см.: mbedtls_ssl_session_load()

  предупреждение: сериализованные данные содержат очень конфиденциальный материал, включая ключ возобновления (TLS 1.3)  или главный секрет (TLS 1.2) , из которого извлекаются ключи трафика сеанса).

  Сериализованные данные не защищены криптографически.
  Пользователь API mbedtls_ssl_session_save() и mbedtls_ssl_session_load() несет ответственность за обеспечение конфиденциальности и целостности при хранении или транспортировке.

  Дополнительную информацию смотрите в документации mbedtls_ssl_session_load().

  примечание: `olen` обновляется до правильного значения независимо от того, был ли `buf_len` достаточно большим. Это позволяет определить необходимый размер, вызвав эту function с `buf`, установленным в `NULL` и `buf_len` в `0.`.

  Примечание. Для сеансов TLS 1.3  эта function поддерживается только в том случае, если включен параметр конфигурации MBEDTLS_SSL_SESSION_TICKETS, поскольку в сеансе TLS 1.3  возобновление сеанса возможно только с помощью билетов.

  </details>

  **Реализация C:** [ssl_tls.c:4459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-4459)

  Источник: [ssl_tls.c:4456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-4456) · [ssl.h:3410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-3410) · [Адаптер LMX: net.lm2:33564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33564)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0645b3c25608b8d4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_ticket_rotate`](../../docs/core_catalog/bindings/net.lm2#L35135)

  Заменить cryptographic key билета сеанса на новый указанный ключ. Обеспечивает внешнее управление ротацией cryptographic key билетов сеанса, например. для синхронизации между разными машинами. Если эта function не используется или не вызывается до истечения срока действия билета, новый cryptographic key билета сеанса генерируется внутри системы, чтобы избежать неограниченного lifetime cryptographic key билета сеанса.

  **Результат:** 0 в случае успеха или конкретный error code MBEDTLS_ERR_XXX.

  **Форма вызова [`mbedtls_ssl_ticket_rotate`](../../docs/core_catalog/bindings/net.lm2#L35135):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_ticket_rotate(input_ctx input_name input_nlength input_k input_klength input_lifetime)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ротация cryptographic key билета активного сеанса

  Примечание. Рекомендуется, чтобы `name` и `k` были криптографически случайными данными.

  примечание: `nlength` должен соответствовать sizeof( ctx->name ).

  примечание: `klength` должно быть достаточно для использования шифра, указанного в `mbedtls_ssl_ticket_setup`.

  Примечание. Рекомендуется выбрать разумный срок действия, чтобы не свести на нет преимущества прямой секретности.

  Примечание. В спецификации TLS 1.3  указано, что срок действия билета должен быть менее семи дней. Если в этом модуле для срока действия билета установлено значение, превышающее семь дней, то, если TLS 1.3  настроен на отправку билетов после подтверждения связи, при попытке отправить первый билет произойдет сбой соединения.

  </details>

  **Реализация C:** [ssl_ticket.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_ticket.c&lang=ru#line-154)

  Источник: [ssl_ticket.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_ticket.c&lang=ru#line-151) · [ssl_ticket.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_ticket.h&lang=ru#line-131) · [Адаптер LMX: net.lm2:35115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35115)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_38a897fd3d13785c).

  **По теме:** [DevDocs: Арифметические и битовые операции C: по теме](https://devdocs.io/c/language/operator_arithmetic) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `data`, `session_id`, `session_id_len`, `session`, `ssl` | Cache_set сохраняет session под идентификатором session_id заданной длины в кэше data. Set_session задаёт ssl сохранённую сессию для возобновления. |
| `cache`, `max`, `timeout` | max ограничивает число записей кэша; timeout задаёт срок хранения в секундах. |
| `ctx`, `f_rng`, `p_rng`, `cipher`, `lifetime` | Ticket_setup получает генератор случайных байтов и его состояние, алгоритм защиты билетов cipher и срок действия lifetime в секундах. |

- [`net\tls\mbedtls_ssl_cache_set`](../../docs/core_catalog/bindings/net.lm2#L33506)

  Реализация callback набора cache (thread-safe, если включен MBEDTLS_THREADING_C)

  **Результат:** `0` об успехе.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_ssl_cache_set`](../../docs/core_catalog/bindings/net.lm2#L33506):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_cache_set(input_data input_session_id input_session_id_len input_session)
  ```

  **Реализация C:** [ssl_cache.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_cache.c&lang=ru#line-246)

  Источник: [ssl_cache.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_cache.h&lang=ru#line-104) · [Адаптер LMX: net.lm2:33493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33493) · [ssl_cache.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_cache.h&lang=ru#line-117) · [Адаптер LMX: net.lm2:33493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33493)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_84d2646f16f8e5af).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_cache_set_max_entries`](../../docs/core_catalog/bindings/net.lm2#L33595)

  Установите максимальное количество записей в cache (по умолчанию: MBEDTLS_SSL_CACHE_DEFAULT_MAX_ENTRIES (50))).

  **Форма вызова [`mbedtls_ssl_cache_set_max_entries`](../../docs/core_catalog/bindings/net.lm2#L33595):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_cache_set_max_entries(input_cache input_max)
  ```

  **Реализация C:** [ssl_cache.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_cache.c&lang=ru#line-381)

  Источник: [ssl_cache.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_cache.h&lang=ru#line-167) · [Адаптер LMX: net.lm2:33588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33588) · [ssl_cache.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_cache.h&lang=ru#line-174) · [Адаптер LMX: net.lm2:33588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33588)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_da91bcd33e2bf95e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_cache_set_timeout`](../../docs/core_catalog/bindings/net.lm2#L33606)

  Установите timeout cache (по умолчанию: MBEDTLS_SSL_CACHE_DEFAULT_TIMEOUT (1 day))

  **Форма вызова [`mbedtls_ssl_cache_set_timeout`](../../docs/core_catalog/bindings/net.lm2#L33606):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_cache_set_timeout(input_cache input_timeout)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  timeout 0 указывает на отсутствие timeout.

  </details>

  **Реализация C:** [ssl_cache.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_cache.c&lang=ru#line-371)

  Источник: [ssl_cache.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_cache.h&lang=ru#line-141) · [Адаптер LMX: net.lm2:33599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33599) · [ssl_cache.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_cache.h&lang=ru#line-150) · [Адаптер LMX: net.lm2:33599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33599)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_dfa84f879f80a18e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_session`](../../docs/core_catalog/bindings/net.lm2#L34745)

  Загрузите сеанс для возобновления сеанса.

  **Результат:** `0` в случае успеха.
  `MBEDTLS_ERR_SSL_FEATURE_UNAVAILABLE`, если сеанс не удалось загрузить, поскольку один сеанс уже загружен. Эта ошибка не является фатальной и не оказывает заметного влияния на context SSL или сеанс, который пытались загрузить.
  Еще один отрицательный error code при других видах сбоев.

  **Форма вызова [`mbedtls_ssl_set_session`](../../docs/core_catalog/bindings/net.lm2#L34745):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_session(input_ssl input_session)
  ```

  <a id="worked-capi_b5c6e7cc0487f26a"></a>
  **Пример на LMX · `mbedtls_ssl_set_session`**

  Проверим, успешно ли завершился вызов `mbedtls_ssl_set_session`.

  ```lm2
  int:
      status := net\tls\mbedtls\mbedtls_ssl_set_session(ssl session)
      succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Сеансы, загруженные посредством этого вызова, будут рассматриваться для возобновления сеанса при следующем рукопожатии.

  Примечание. Даже если этот вызов будет успешным, не гарантируется, что следующее рукопожатие действительно будет сокращено за счет возобновления сеанса: сервер всегда может отклонить любую попытку возобновления и вернуться к полному рукопожатию.

  Примечание. Эта function может обрабатывать различные механизмы сеанса.
  возобновление: для TLS 1.2,  будет рассматриваться как возобновление сеанса ID, так и возобновление на основе билета. Для TLS 1.3,
   сеансы приравниваются к билетам, и загрузка одного сеанса путем вызова этой function приведет к тому, что соответствующий билет будет объявлен клиентом как возобновление PSK. Это зависит от того, включены ли билеты сеанса (см.
  Параметр конфигурации #MBEDTLS_SSL_SESSION_TICKETS).
  Если билеты сеанса отключены, вызов этой function с сеансом TLS 1.3  не окажет никакого влияния на следующее рукопожатие для context SSL `ssl.`.

  са: mbedtls_ssl_get_session()
  са: mbedtls_ssl_session_load()

  </details>

  **Реализация C:** [ssl_tls.c:1750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1750)

  Источник: [ssl.h:3304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-3304) · [Адаптер LMX: net.lm2:34730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34730) · [ssl.h:3350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-3350) · [Адаптер LMX: net.lm2:34730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34730)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b5c6e7cc0487f26a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_ticket_setup`](../../docs/core_catalog/bindings/net.lm2#L35157)

  Подготовьте context для фактического использования

  **Результат:** 0 в случае успеха или конкретный error code MBEDTLS_ERR_XXX.

  **Форма вызова [`mbedtls_ssl_ticket_setup`](../../docs/core_catalog/bindings/net.lm2#L35157):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_ticket_setup(input_ctx input_f_rng input_p_rng input_cipher input_lifetime)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Настоятельно рекомендуется выбирать шифр, который по крайней мере столь же надежен, как и самый стойкий поддерживаемый набор шифров. Обычно это означает битовый ключ 256.

  Примечание. Рекомендуется выбрать разумный срок действия, чтобы не свести на нет преимущества прямой секретности.

  Примечание. В спецификации TLS 1.3  указано, что срок действия билета должен быть менее семи дней. Если в этом модуле для срока действия билета установлено значение, превышающее семь дней, то, если TLS 1.3  настроен на отправку билетов после подтверждения связи, при попытке отправить первый билет произойдет сбой соединения.

  </details>

  **Реализация C:** [ssl_ticket.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_ticket.c&lang=ru#line-214)

  Источник: [ssl_ticket.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_ticket.h&lang=ru#line-96) · [Адаптер LMX: net.lm2:35140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35140) · [ssl_ticket.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_ticket.h&lang=ru#line-126) · [Адаптер LMX: net.lm2:35140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35140)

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

- [`net\tls\mbedtls_ssl_check_pending`](../../docs/core_catalog/bindings/net.lm2#L35258)

  Проверьте, есть ли данные, уже прочитанные из базового транспорта, но еще не обработанные.

  **Результат:** 0, если ничего не ожидается, 1 в противном случае.

  **Форма вызова [`mbedtls_ssl_check_pending`](../../docs/core_catalog/bindings/net.lm2#L35258):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_check_pending(input_ssl)
  ```

  <a id="worked-capi_8fa7b1f1b08677fa"></a>
  **Пример на LMX · `mbedtls_ssl_check_pending`**

  Сверим ответ `mbedtls_ssl_check_pending` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := net\tls\mbedtls\mbedtls_ssl_check_pending(ssl)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mbedtls_ssl_get_bytes_avail тем, что он учитывает любые необработанные данные, а не только непрочитанные данные приложения. Если `mbedtls_ssl_get_bytes` возвращает ненулевое значение, эта function также будет сигнализировать об ожидающих данных, но обратное не выполняется. Например, в DTLS могут быть дополнительные record, ожидающие обработки из текущей базовой транспортной datagram.

  mbedtls_ssl_read предоставит любые данные; например, необработанные данные могут оказаться предупреждением или сообщением установления связи.

  Примечание. По назначению и поведению это отличается от
  Примечание. Если эта function возвращает 1 (ожидание данных), это не означает, что последующий вызов
  Примечание.

  Эта function полезна в следующей ситуации:
  Если модуль SSL/TLS  успешно возвращается из операции - например. рукопожатие или чтение record приложения - и вы ожидаете входящие данные, вы не должны немедленно простаивать на базовом транспорте, чтобы данные были готовы, но вам нужно сначала проверить значение этой function. Причина в том, что нужные данные могут уже быть прочитаны, но еще не обработаны.

  Если, напротив, предыдущий вызов модуля SSL/TLS  вернул MBEDTLS_ERR_SSL_WANT_READ, нет необходимости вызывать эту function, поскольку последний error code влечет за собой обработку всех внутренних данных.

  </details>

  **Реализация C:** [ssl_msg.c:5593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_msg.c&lang=ru#line-5593)

  Источник: [ssl.h:4812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4812) · [Адаптер LMX: net.lm2:35251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35251) · [ssl.h:4850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4850) · [Адаптер LMX: net.lm2:35251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35251)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8fa7b1f1b08677fa).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_check_record`](../../docs/core_catalog/bindings/net.lm2#L34473)

  Проверьте, содержит ли buffer действительную и аутентичную record, которую раньше не видели. (только DTLS).

  **Результат:** `0`, если record действительна и подлинна и ранее не наблюдалась.
  MBEDTLS_ERR_SSL_INVALID_MAC, если проверка завершилась успешно, но record оказалась неподлинной.
  MBEDTLS_ERR_SSL_INVALID_RECORD, если проверка завершилась успешно, но record оказалась недействительной по причине, отличной от проверки подлинности.
  MBEDTLS_ERR_SSL_UNEXPECTED_RECORD, если проверка завершилась успешно, но record оказалась неожиданной в состоянии context SSL, включая воспроизведенные record.
  Еще один отрицательный error code при разного рода сбоях.
  В этом случае context SSL становится непригодным для использования, и его необходимо освободить или сбросить перед повторным использованием.

  **Форма вызова [`mbedtls_ssl_check_record`](../../docs/core_catalog/bindings/net.lm2#L34473):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_check_record(input_ssl input_buf input_buflen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function не меняет видимое пользователю состояние context SSL. Его единственная цель — обеспечить указание на легитимность входящей record.

  Это может быть полезно, например. в распределенных серверных средах с использованием function DTLS Connection ID, в которой может потребоваться передача соединений между instance службы при изменении однорангового адреса, но где такие разрушительные операции должны происходить только после подтверждения действительности входящих record.

  Примечание. Эта процедура только проверяет, начинается ли предоставленный buffer с действительной и аутентичной record, которая ранее не наблюдалась, но не проверяет потенциальные данные, следующие за исходной record. В частности, можно передавать датаграммы DTLS, содержащие несколько record, и в этом случае проверяется только первая record.

  примечание: эта function изменяет input buffer `buf.`. Если вам нужно сохранить исходную record, вам необходимо сохранить копию.

  </details>

  **Реализация C:** [ssl_msg.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_msg.c&lang=ru#line-320)

  Источник: [ssl.h:2596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2596) · [Адаптер LMX: net.lm2:34456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34456) · [ssl.h:2640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2640) · [Адаптер LMX: net.lm2:34456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34456)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_23c458326d72f4b2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_close_notify`](../../docs/core_catalog/bindings/net.lm2#L35472)

  Уведомить партнера о закрытии соединения

  **Результат:** 0 в случае успеха или конкретный error code SSL.

  **Форма вызова [`mbedtls_ssl_close_notify`](../../docs/core_catalog/bindings/net.lm2#L35472):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_close_notify(input_ssl)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: если эта function возвращает что-то отличное от 0 или MBEDTLS_ERR_SSL_WANT_READ/WRITE, , вы должны прекратить использовать context SSL для чтения или записи и либо освободить его, либо вызвать для него `mbedtls_ssl_session_reset`(), прежде чем повторно использовать его для нового соединения; текущее соединение должно быть закрыто.

  </details>

  **Реализация C:** [ssl_msg.c:6394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_msg.c&lang=ru#line-6394)

  Источник: [ssl.h:5408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-5408) · [Адаптер LMX: net.lm2:35465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35465) · [ssl.h:5421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-5421) · [Адаптер LMX: net.lm2:35465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35465)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_52e3d2c9f9f76d64).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_encrypt_then_mac`](../../docs/core_catalog/bindings/net.lm2#L33640)

  Включить или отключить Encrypt-then-MAC (по умолчанию: MBEDTLS_SSL_ETM_ENABLED)

  **Форма вызова [`mbedtls_ssl_conf_encrypt_then_mac`](../../docs/core_catalog/bindings/net.lm2#L33640):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_encrypt_then_mac(input_conf input_etm)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: это всегда должно быть включено, это улучшение безопасности и не должно вызывать проблем с совместимостью (используется только в том случае, если партнер тоже поддерживает это).

  </details>

  **Реализация C:** [ssl_tls.c:3019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-3019)

  Источник: [ssl.h:4524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4524) · [Адаптер LMX: net.lm2:33633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33633) · [ssl.h:4535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4535) · [Адаптер LMX: net.lm2:33633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-33633)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_5a501fe645e0815c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_read_timeout`](../../docs/core_catalog/bindings/net.lm2#L34408)

  Установите период timeout для mbedtls_ssl_read() (по умолчанию: без timeout.)

  **Форма вызова [`mbedtls_ssl_conf_read_timeout`](../../docs/core_catalog/bindings/net.lm2#L34408):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_read_timeout(input_conf input_timeout)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  f_recv_timeout был установлен с помощью `mbedtls_ssl_set_bio`().
  При неблокирующем вводе-выводе это будет работать только в том случае, если callback таймера были установлены с помощью `mbedtls_ssl_set_timer_cb`().

  Примечание. При блокировке ввода-вывода это будет работать только в том случае, если не NULL.
  Примечание. При неблокирующем вводе-выводе вы также можете вообще пропустить эту function и обрабатывать timeout на уровне приложения.

  </details>

  **Реализация C:** [ssl_tls.c:1719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-1719)

  Источник: [ssl.h:2578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2578) · [Адаптер LMX: net.lm2:34401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34401) · [ssl.h:2594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-2594) · [Адаптер LMX: net.lm2:34401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34401)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b4a957069c7ee4e1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_max_in_record_payload`](../../docs/core_catalog/bindings/net.lm2#L35272)

  Возвращает текущую максимальную payload входящей record в byte.

  **Результат:** Текущая максимальная payload для входящей record или отрицательный error code.

  **Форма вызова [`mbedtls_ssl_get_max_in_record_payload`](../../docs/core_catalog/bindings/net.lm2#L35272):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_max_in_record_payload(input_ssl)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Логика определения максимальной payload входящей record зависит от версии. Он учитывает различные факторы, такие как параметр mbedtls_config.h `MBEDTLS_SSL_IN_CONTENT_LEN`, расширения, такие как расширение максимальной длины фрагмента или расширение ограничения размера record, если оно используется, а также текущее расширение record.

  са: mbedtls_ssl_set_mtu()
  са: mbedtls_ssl_get_max_in_record_payload()
  са: mbedtls_ssl_get_record_expansion()

  </details>

  **Реализация C:** [ssl_tls.c:3387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-3387)

  Источник: [ssl.h:4965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4965) · [Адаптер LMX: net.lm2:35251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35251) · [ssl.h:4983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4983) · [Адаптер LMX: net.lm2:35251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35251)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e33f031aa69524f7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_max_out_record_payload`](../../docs/core_catalog/bindings/net.lm2#L35279)

  Возвращает текущую максимальную payload исходящей record в byte.

  **Результат:** Текущая максимальная payload для исходящей record или отрицательный error code.

  **Форма вызова [`mbedtls_ssl_get_max_out_record_payload`](../../docs/core_catalog/bindings/net.lm2#L35279):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_max_out_record_payload(input_ssl)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Логика определения максимальной payload исходящей записи зависит от версии. Он учитывает различные факторы, такие как параметр mbedtls_config.h `MBEDTLS_SSL_OUT_CONTENT_LEN`, расширения, такие как максимальная длина фрагмента или расширение ограничения размера записи, если оно используется, а для DTLS путь MTU в соответствии с настройками и текущее расширение записи.

  примечание: DTLS, `mbedtls_ssl_write`()  вернет ошибку, если вызвать с большим значением длины.
  С помощью TLS, `mbedtls_ssl_write`()  при необходимости фрагментирует входные данные и вернет количество записанных byte; вызывающая сторона должна снова вызвать `mbedtls_ssl_write`(), чтобы отправить оставшиеся byte, если таковые имеются.

  са: mbedtls_ssl_get_max_out_record_payload()
  са: mbedtls_ssl_get_record_expansion()

  </details>

  **Реализация C:** [ssl_tls.c:3315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=ru#line-3315)

  Источник: [ssl.h:4938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4938) · [Адаптер LMX: net.lm2:35251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35251) · [ssl.h:4963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4963) · [Адаптер LMX: net.lm2:35251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35251)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_2fbdc3f591a2ed36).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_record_expansion`](../../docs/core_catalog/bindings/net.lm2#L35286)

  Возвращает (максимальное) количество byte, добавленных слоем record: заголовок + шифрование/заголовок MAC (включая заполнение)

  **Результат:** Текущее максимальное расширение record в byte

  **Форма вызова [`mbedtls_ssl_get_record_expansion`](../../docs/core_catalog/bindings/net.lm2#L35286):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_record_expansion(input_ssl)
  ```

  **Реализация C:** [ssl_msg.c:5646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_msg.c&lang=ru#line-5646)

  Источник: [ssl.h:4928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4928) · [Адаптер LMX: net.lm2:35251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35251) · [ssl.h:4936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-4936) · [Адаптер LMX: net.lm2:35251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-35251)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f9b59591795aeb7c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_read`](../../docs/core_catalog/bindings/net.lm2#L34905)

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

  **Форма вызова [`mbedtls_ssl_read`](../../docs/core_catalog/bindings/net.lm2#L34905):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_read(input_ssl input_buf input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mbedtls_ssl_check_pending для проверки оставшихся record.

  Получить данные приложения, расшифрованные на уровне SSL.

  Предупреждение: если function вернула что-либо, кроме положительного значения,
  #MBEDTLS_ERR_SSL_WANT_READ,
  #MBEDTLS_ERR_SSL_WANT_WRITE,
  #MBEDTLS_ERR_SSL_ASYNC_IN_PROGRESS,
  #MBEDTLS_ERR_SSL_CRYPTO_IN_PROGRESS,
  #MBEDTLS_ERR_SSL_CLIENT_RECONNECT,
  #MBEDTLS_ERR_SSL_RECEIVED_NEW_SESSION_TICKET или
  #MBEDTLS_ERR_SSL_RECEIVED_EARLY_DATA,
  необходимо прекратить чтение и запись через этот context SSL. Перед повторным использованием для нового соединения context нужно либо освободить, либо сбросить вызовом `mbedtls_ssl_session_reset`(). Текущее соединение необходимо закрыть.

  Примечание: возврат #MBEDTLS_ERR_SSL_CLIENT_RECONNECT, возможный только на сервере, означает, что клиент начинает новое соединение с того же исходного порта. Можно считать прежнее соединение закрытым и ждать повторной отправки ClientHello либо сразу продолжить вызовом `mbedtls_ssl_handshake`() с тем же context, поскольку он уже сброшен внутри библиотеки. В любом случае приложение должно считать соединение новым: состояние приложения, если оно есть, нужно сбросить, а подлинность клиента — проверить заново. ПРЕДУПРЕЖДЕНИЕ: если не проверить подлинность клиента повторно или не передать сведения о новом клиенте на уровень приложения, станет возможен обход проверки подлинности!

  Примечание о DTLS с обработкой по событиям:
  - Если function вернула #MBEDTLS_ERR_SSL_WANT_READ, сейчас не обрабатывается ни одна datagram нижележащего транспорта. Можно безопасно ждать нового события от таймера или транспорта.
  - function может вернуть MBEDTLS_ERR_SSL_WANT_READ, даже если первоначально в нижележащем транспорте были данные: это могли быть, например, только повторные сообщения или запрос повторного согласования. Поэтому необходимо быть готовым к MBEDTLS_ERR_SSL_WANT_READ даже при обработке события о поступлении данных от транспорта.
  - При успешном чтении обрабатываемая datagram нижележащего транспорта может содержать дополнительные записи DTLS. Следует вызвать

  </details>

  **Реализация C:** [ssl_msg.c:5989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_msg.c&lang=ru#line-5989)

  Источник: [ssl_msg.c:5986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_msg.c&lang=ru#line-5986) · [ssl.h:5215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-5215) · [Адаптер LMX: net.lm2:34872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34872)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b9e14ce70bc29964).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_read_early_data`](../../docs/core_catalog/bindings/net.lm2#L34918)

  Прочитайте не более 'len' byte ранних данных.

  **Результат:** (Положительное) количество byte, прочитанных в случае успеха.
  #MBEDTLS_ERR_SSL_BAD_INPUT_DATA, если входные данные недействительны.
  #MBEDTLS_ERR_SSL_CANNOT_READ_EARLY_DATA, если невозможно прочитать ранние данные для context SSL `ssl.`. Обратите внимание, что эта function предназначена для вызова для context SSL `ssl` только после вызова mbedtls_ssl_handshake(),
  mbedtls_ssl_handshake_step(), mbedtls_ssl_read()  или mbedtls_ssl_write() для `ssl`, который вернулся
  #MBEDTLS_ERR_SSL_RECEIVED_EARLY_DATA.

  **Форма вызова [`mbedtls_ssl_read_early_data`](../../docs/core_catalog/bindings/net.lm2#L34918):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_read_early_data(input_ssl input_buf input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Этот API зависит от сервера.

  предупреждение: ранние данные определены в спецификации TLS 1.3 , RFC 8446.
  . Важное примечание из раздела 2.3 спецификации:

  Свойства безопасности данных 0-RTT  слабее, чем у других типов данных TLS. В частности:
  - Эти данные не являются секретными, поскольку они зашифрованы исключительно ключами, полученными с использованием предлагаемого PSK.
  - Гарантий неповторения между соединениями нет.
  Защита от повтора для обычных данных TLS 1.3 1-RTT  обеспечивается посредством значения Random сервера, но данные 0-RTT  не зависят от ServerHello и поэтому имеют более слабые гарантии. Это особенно актуально, если данные аутентифицируются либо с помощью аутентификации клиента TLS, либо внутри протокола приложения. Те же предупреждения применимы к любому использованию early_exporter_master_secret.

  предупреждение: Mbed TLS не реализует никакой защиты от повторного воспроизведения
  определено в разделе 8 спецификации TLS 1.3 :
  однократное использование билетов или запись ClientHello в течение заданного временного окна.

  Примечание. Эта function используется вместе с mbedtls_ssl_handshake(), mbedtls_ssl_handshake_step(),
  mbedtls_ssl_read()  и mbedtls_ssl_write() для чтения ранних данных, когда эти function возвращают значение.
  #MBEDTLS_ERR_SSL_RECEIVED_EARLY_DATA.

  </details>

  **Реализация C:** [ssl_msg.c:6163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_msg.c&lang=ru#line-6163)

  Источник: [ssl.h:5426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-5426) · [Адаптер LMX: net.lm2:34872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34872) · [ssl.h:5473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-5473) · [Адаптер LMX: net.lm2:34872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34872)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_89b2578404f024d7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_send_alert_message`](../../docs/core_catalog/bindings/net.lm2#L35003)

  Отправить предупреждающее сообщение

  **Результат:** 0 в случае успеха или конкретный error code SSL.

  **Форма вызова [`mbedtls_ssl_send_alert_message`](../../docs/core_catalog/bindings/net.lm2#L35003):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_send_alert_message(input_ssl input_level input_message)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: если эта function возвращает что-то отличное от 0 или MBEDTLS_ERR_SSL_WANT_READ/WRITE, , вы должны прекратить использовать context SSL для чтения или записи и либо освободить его, либо вызвать для него `mbedtls_ssl_session_reset`(), прежде чем повторно использовать его для нового соединения; текущее соединение должно быть закрыто.

  </details>

  **Реализация C:** [ssl_msg.c:5344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_msg.c&lang=ru#line-5344)

  Источник: [ssl.h:5389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-5389) · [Адаптер LMX: net.lm2:34992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34992) · [ssl.h:5405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-5405) · [Адаптер LMX: net.lm2:34992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34992)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_23c0f54abfb64c04).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_write`](../../docs/core_catalog/bindings/net.lm2#L34515)

  Попробуйте записать ровно 'len' byte данных приложения

  **Результат:** (Неотрицательное) количество byte, фактически записанных в случае успеха (может быть меньше `len`).
  #MBEDTLS_ERR_SSL_WANT_READ или #MBEDTLS_ERR_SSL_WANT_WRITE, если подтверждение связи не завершено и ожидает доступности данных для чтения или записи в базовый транспорт — в этом случае вы должны вызвать эту function еще раз, когда базовый транспорт готов к операции.
  #MBEDTLS_ERR_SSL_ASYNC_IN_PROGRESS, если выполняется асинхронная операция (см. mbedtls_ssl_conf_async_private_cb()) — в этом случае вы должны снова вызвать эту function, когда операция будет готова.
  #MBEDTLS_ERR_SSL_CRYPTO_IN_PROGRESS, если выполняется криптографическая операция (см. mbedtls_ecp_set_max_ops()) — в этом случае вам необходимо снова вызвать эту function, чтобы завершить рукопожатие, когда вы закончите выполнять другие задачи.
  #MBEDTLS_ERR_SSL_RECEIVED_NEW_SESSION_TICKET, если получено сообщение TLS 1.3
  NewSessionTicket. Дополнительную информацию об этом error code см. в документации mbedtls_ssl_read().
  #MBEDTLS_ERR_SSL_RECEIVED_EARLY_DATA, если ранние данные, как определено в спецификации RFC 8446 (TLS 1.3 ), были получены как часть рукопожатия. Это зависит от сервера и может произойти только в том случае, если на сервере включена function ранних данных (см. документацию mbedtls_ssl_conf_early_data()). Вы должны вызвать mbedtls_ssl_read_early_data(), чтобы прочитать ранние данные, прежде чем возобновить рукопожатие.
  Еще один error code SSL — в этом случае необходимо прекратить использование context (см. ниже).

  **Форма вызова [`mbedtls_ssl_write`](../../docs/core_catalog/bindings/net.lm2#L34515):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_write(input_ssl input_buf input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mbedtls_ssl_get_max_out_record_payload() может использоваться для запроса максимальной длины активного фрагмента.

  Запись данных приложения (общедоступная оболочка)

  предупреждение: в некоторых случаях эта function будет выполнять частичную запись. Если return value неотрицательно, но меньше длины, function необходимо вызвать снова с обновленными argument:
  buf + ret, len – ret (если ret — return value), пока не вернет значение, равное последнему argument 'len'.

  предупреждение: если эта function возвращает нечто отличное от неотрицательного значения,
  #MBEDTLS_ERR_SSL_WANT_READ,
  #MBEDTLS_ERR_SSL_WANT_WRITE,
  #MBEDTLS_ERR_SSL_ASYNC_IN_PROGRESS,
  #MBEDTLS_ERR_SSL_CRYPTO_IN_PROGRESS или
  #MBEDTLS_ERR_SSL_RECEIVED_NEW_SESSION_TICKET или
  #MBEDTLS_ERR_SSL_RECEIVED_EARLY_DATA, вы должны прекратить использовать context SSL для чтения или записи и либо освободить его, либо вызвать для него `mbedtls_ssl_session_reset`(), прежде чем повторно использовать его для нового соединения; текущее соединение должно быть закрыто.

  Примечание. Когда эта function возвращает #MBEDTLS_ERR_SSL_WANT_WRITE/READ,
  , ее необходимо вызывать позже с *те же* argument, пока она не вернет значение, большее или равное 0. Когда function возвращает #MBEDTLS_ERR_SSL_WANT_WRITE, в output buffer могут быть частичные данные, однако они еще не отправлены.

  Примечание. Если запрошенная длина превышает максимальную длину фрагмента (либо встроенный предел, либо тот, который установлен или согласован с партнером), то:
  - при TLS записывается меньше byte, чем запрошено.
  - с DTLS, MBEDTLS_ERR_SSL_BAD_INPUT_DATA  возвращается.
  Примечание. Попытка записи byte 0 приведет к отправке пустой записи приложения TLS.

  </details>

  **Реализация C:** [ssl_msg.c:6255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_msg.c&lang=ru#line-6255)

  Источник: [ssl_msg.c:6252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_msg.c&lang=ru#line-6252) · [ssl.h:5314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-5314) · [Адаптер LMX: net.lm2:34478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34478)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_da5046946eac0683).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_write_early_data`](../../docs/core_catalog/bindings/net.lm2#L34527)

  Попробуйте записать ровно 'len' byte данных приложения во время выполнения рукопожатия (ранние данные).

  **Результат:** (Неотрицательное) количество byte, фактически записанных в случае успеха (может быть меньше `len`).

  Еще один конкретный error code по сравнению с mbedtls_ssl_write():
  #MBEDTLS_ERR_SSL_CANNOT_WRITE_EARLY_DATA.

  #MBEDTLS_ERR_SSL_CANNOT_WRITE_EARLY_DATA возвращается, когда невозможно записать ранние данные для context SSL.

  **Форма вызова [`mbedtls_ssl_write_early_data`](../../docs/core_catalog/bindings/net.lm2#L34527):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_write_early_data(input_ssl input_buf input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SSL.

  Это могло быть возможно, но больше невозможно, потому что клиент получил сообщение сервера «Завершено», сервер отклонил ранние данные или было достигнуто максимальное количество разрешенных ранних данных для используемого PSK.

  Возможно, это никогда не было возможно и никогда не будет возможно для context SSL `ssl`, поскольку использование ранних данных отключено для этого context или, в более общем смысле, context неправильно настроен для включения ранних данных или первый вызов function был выполнен, когда рукопожатие уже было завершено.

  Невозможно записать ранние данные для SSL context SSL, и любой последующий вызов этого API вернет этот error code. Но это не мешает использовать его с mbedtls_ssl_write(), mbedtls_ssl_read()  или mbedtls_ssl_handshake(), и рукопожатие можно завершить, вызвав один из этих API.

  предупреждение: ранние данные определены в спецификации TLS 1.3 , RFC 8446.
  . Важное примечание из раздела 2.3 спецификации:

  Свойства безопасности данных 0-RTT  слабее, чем у других типов данных TLS. В частности:
  - Эти данные не являются секретными, поскольку они зашифрованы исключительно ключами, полученными с использованием предлагаемого PSK.
  - Гарантий неповторения между соединениями нет.
  Защита от повтора для обычных TLS 1.3 1-RTT данных
  предоставляется через случайное значение сервера, но данные 0-RTT data не зависят от ServerHello и поэтому имеют более слабые гарантии. Это особенно актуально, если данные аутентифицируются либо с помощью аутентификации клиента TLS, либо внутри протокола приложения. Те же предупреждения применимы к любому использованию early_exporter_master_secret.

  Примечание. Эта function в основном ведет себя как mbedtls_ssl_write().
  спецификация mbedtls_ssl_write(), относящаяся к TLS 1.3
  (, поэтому к этой function не применимы части, специфичные для (D)TLS1.2) , и настоящая документация в основном ограничивается различиями с mbedtls_ssl_write(). Однако одно заметное отличие заключается в том, что mbedtls_ssl_write() стремится завершить рукопожатие перед записью данных приложения, а mbedtls_ssl_write_early() стремится провести рукопожатие сразу после того момента, когда уже невозможно отправлять ранние данные.

  Примечание. Эта function может записывать ранние данные только в том случае, если context SSL настроен для подтверждения связи с PSK, для которого разрешены ранние данные.

  Примечание. Чтобы максимизировать количество ранних данных, которые могут быть записаны в ходе рукопожатия, ожидается, что эта function запускает рукопожатие для context SSL `ssl.`. Но это не обязательно.

  Примечание. Эта function не предоставляет никакой информации о том,
  сервер принял или примет ранние данные или нет.
  Когда он возвращает положительное значение, это просто означает, что он записал на сервер ранние данные. Чтобы узнать, принял ли сервер ранние данные или нет, вы должны вызвать mbedtls_ssl_get_early_data_status() после завершения рукопожатия.

  </details>

  **Реализация C:** [ssl_msg.c:6287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_msg.c&lang=ru#line-6287)

  Источник: [ssl.h:5478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-5478) · [Адаптер LMX: net.lm2:34478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34478) · [ssl.h:5562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=ru#line-5562) · [Адаптер LMX: net.lm2:34478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=ru#line-34478)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6405ca305e26891b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

[Все группы операторов](../operators.ru.md)
