# Передача данных и запросы

Передача данных и запросы — библиотеки Apache APR-util, libcurl и lwIP.

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `net`.

Передача начинается с настройки URL, обработчиков данных и параметров запроса. Easy-интерфейс выполняет отдельную передачу; multi обслуживает несколько передач. После завершения получают код результата и сведения о соединении, затем освобождают его объекты.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libcurl | [Справка](../../docs/core_catalog/bindings/base_curl.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L1821) | Передача по URL, вспомогательные операции протоколов и дескрипторы easy/multi. |
| lwIP | [Справка](../../docs/core_catalog/bindings/control_extra_lwip.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L18800) | Компактный стек IP/TCP/UDP с явной настройкой платформенного слоя и аллокатора. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/net.lm2#L992) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |

<a id="purpose-http-transfer"></a>
## Передача данных и запросы

### Получение типизированного результата

Форма getinfo задаёт точный тип результата запроса сведений о передаче.

Эти служебные функции не принимают аргументов. Header libcurl использует их для сообщения о несовместимом типе аргумента getinfo; обычные операции выполняются через curl_easy_getinfo.

- [`net\Wcurl_easy_getinfo_err_curl_certinfo`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_71867c21a4060fd2)

  **Форма вызова `Wcurl_easy_getinfo_err_curl_certinfo`:** Результат: несбалансированное объявление C

  **Реализация в заголовке:** [typecheck-gcc.h:384 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-384) · [тело макроса: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-272)

  Источник: [typecheck-gcc.h:384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L384)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_71867c21a4060fd2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_getinfo_err_curl_off_t`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_46f10466f2814998)

  **Форма вызова `Wcurl_easy_getinfo_err_curl_off_t`:** Результат: несбалансированное объявление C

  **Реализация в заголовке:** [typecheck-gcc.h:389 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-389) · [тело макроса: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-272)

  Источник: [typecheck-gcc.h:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L389)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_46f10466f2814998).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_getinfo_err_curl_slist`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_5bd8bd198bc578b7)

  **Форма вызова `Wcurl_easy_getinfo_err_curl_slist`:** Результат: несбалансированное объявление C

  **Реализация в заголовке:** [typecheck-gcc.h:379 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-379) · [тело макроса: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-272)

  Источник: [typecheck-gcc.h:379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L379)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_5bd8bd198bc578b7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_getinfo_err_curl_socket`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_041bb469d3981de5)

  **Форма вызова `Wcurl_easy_getinfo_err_curl_socket`:** Результат: несбалансированное объявление C

  **Реализация в заголовке:** [typecheck-gcc.h:387 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-387) · [тело макроса: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-272)

  Источник: [typecheck-gcc.h:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L387)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_041bb469d3981de5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_getinfo_err_curl_tlssessioninfo`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_1c543750085015d0)

  **Форма вызова `Wcurl_easy_getinfo_err_curl_tlssessioninfo`:** Результат: несбалансированное объявление C

  **Реализация в заголовке:** [typecheck-gcc.h:381 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-381) · [тело макроса: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-272)

  Источник: [typecheck-gcc.h:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L381)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_1c543750085015d0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_getinfo_err_double`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_24ad6ec9182dd704)

  **Форма вызова `Wcurl_easy_getinfo_err_double`:** Результат: несбалансированное объявление C

  **Реализация в заголовке:** [typecheck-gcc.h:377 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-377) · [тело макроса: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-272)

  Источник: [typecheck-gcc.h:377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L377)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_24ad6ec9182dd704).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_getinfo_err_long`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_cf6f10ba3fefb776)

  **Форма вызова `Wcurl_easy_getinfo_err_long`:** Результат: несбалансированное объявление C

  **Реализация в заголовке:** [typecheck-gcc.h:375 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-375) · [тело макроса: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-272)

  Источник: [typecheck-gcc.h:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L375)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_cf6f10ba3fefb776).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_getinfo_err_string`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_7b203014f78d8912)

  **Форма вызова `Wcurl_easy_getinfo_err_string`:** Результат: несбалансированное объявление C

  **Реализация в заголовке:** [typecheck-gcc.h:373 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-373) · [тело макроса: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-272)

  Источник: [typecheck-gcc.h:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L373)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_7b203014f78d8912).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

### Настройка типизированных параметров

Форма setopt задаёт тип передаваемого значения или callback.

Эти служебные функции не принимают аргументов. Header libcurl использует их для сообщения о несовместимом типе аргумента setopt; обычные операции выполняются через curl_easy_setopt или curl_multi_setopt.

- [`net\Wcurl_easy_setopt_err_CURLSH`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_02e8c04c6270368e)

  **Форма вызова `Wcurl_easy_setopt_err_CURLSH`:** Результат: несбалансированное объявление C

  **Реализация в заголовке:** [typecheck-gcc.h:371 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-371) · [тело макроса: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-272)

  Источник: [typecheck-gcc.h:371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L371)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_02e8c04c6270368e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_FILE`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_a73dcead24380559)

  **Форма вызова `Wcurl_easy_setopt_err_FILE`:** Результат: несбалансированное объявление C

  **Реализация в заголовке:** [typecheck-gcc.h:359 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-359) · [тело макроса: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-272)

  Источник: [typecheck-gcc.h:359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L359)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_a73dcead24380559).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_cb_data`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_39d6a2a49c67622e)

  **Форма вызова `Wcurl_easy_setopt_err_cb_data`:** Результат: несбалансированное объявление C

  **Реализация в заголовке:** [typecheck-gcc.h:327 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-327) · [тело макроса: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-272)

  Источник: [typecheck-gcc.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L327)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_39d6a2a49c67622e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_chunk_bgn_cb`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_2586e6260bf390c4)

  **Форма вызова `Wcurl_easy_setopt_err_chunk_bgn_cb`:** Результат: несбалансированное объявление C

  **Реализация в заголовке:** [typecheck-gcc.h:330 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-330) · [тело макроса: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-272)

  Источник: [typecheck-gcc.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L330)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_2586e6260bf390c4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_chunk_end_cb`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_62f13ac2eff6708f)

  **Форма вызова `Wcurl_easy_setopt_err_chunk_end_cb`:** Результат: несбалансированное объявление C

  **Реализация в заголовке:** [typecheck-gcc.h:332 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-332) · [тело макроса: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-272)

  Источник: [typecheck-gcc.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L332)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_62f13ac2eff6708f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_close_socket_cb`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_e42afc6b152f409e)

  **Форма вызова `Wcurl_easy_setopt_err_close_socket_cb`:** Результат: несбалансированное объявление C

  **Реализация в заголовке:** [typecheck-gcc.h:334 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-334) · [тело макроса: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-272)

  Источник: [typecheck-gcc.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L334)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_e42afc6b152f409e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_conv_cb`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_92b588d04ba30ab4)

  **Форма вызова `Wcurl_easy_setopt_err_conv_cb`:** Результат: несбалансированное объявление C

  **Реализация в заголовке:** [typecheck-gcc.h:323 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-323) · [тело макроса: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-272)

  Источник: [typecheck-gcc.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L323)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_92b588d04ba30ab4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_curl`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_4abbf7a853f41760)

  **Форма вызова `Wcurl_easy_setopt_err_curl`:** Результат: несбалансированное объявление C

  **Реализация в заголовке:** [typecheck-gcc.h:357 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-357) · [тело макроса: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-272)

  Источник: [typecheck-gcc.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L357)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_4abbf7a853f41760).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_curl_httpost`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_ad73eb4bd142e7b3)

  **Форма вызова `Wcurl_easy_setopt_err_curl_httpost`:** Результат: несбалансированное объявление C

  **Реализация в заголовке:** [typecheck-gcc.h:363 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-363) · [тело макроса: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-272)

  Источник: [typecheck-gcc.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L363)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_ad73eb4bd142e7b3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_curl_mimepost`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_7c8e58db67765ab8)

  **Форма вызова `Wcurl_easy_setopt_err_curl_mimepost`:** Результат: несбалансированное объявление C

  **Реализация в заголовке:** [typecheck-gcc.h:366 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-366) · [тело макроса: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-272)

  Источник: [typecheck-gcc.h:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L366)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_7c8e58db67765ab8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_curl_off_t`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_cb22c5eb1211a1a3)

  **Форма вызова `Wcurl_easy_setopt_err_curl_off_t`:** Результат: несбалансированное объявление C

  **Реализация в заголовке:** [typecheck-gcc.h:296 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-296) · [тело макроса: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-272)

  Источник: [typecheck-gcc.h:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L296)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_cb22c5eb1211a1a3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_curl_slist`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_cd8c5be376c57fe5)

  **Форма вызова `Wcurl_easy_setopt_err_curl_slist`:** Результат: несбалансированное объявление C

  **Реализация в заголовке:** [typecheck-gcc.h:369 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-369) · [тело макроса: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-272)

  Источник: [typecheck-gcc.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L369)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_cd8c5be376c57fe5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_curlu`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_1faa1ea1b41eda07)

  **Форма вызова `Wcurl_easy_setopt_err_curlu`:** Результат: несбалансированное объявление C

  **Реализация в заголовке:** [typecheck-gcc.h:355 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-355) · [тело макроса: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-272)

  Источник: [typecheck-gcc.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L355)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_1faa1ea1b41eda07).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_debug_cb`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_dddcfdf81bdd6edd)

  **Форма вызова `Wcurl_easy_setopt_err_debug_cb`:** Результат: несбалансированное объявление C

  **Реализация в заголовке:** [typecheck-gcc.h:319 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-319) · [тело макроса: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-272)

  Источник: [typecheck-gcc.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L319)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_dddcfdf81bdd6edd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_error_buffer`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_2c770dc064774799)

  **Форма вызова `Wcurl_easy_setopt_err_error_buffer`:** Результат: несбалансированное объявление C

  **Реализация в заголовке:** [typecheck-gcc.h:352 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-352) · [тело макроса: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-272)

  Источник: [typecheck-gcc.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L352)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_2c770dc064774799).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_fnmatch_cb`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_d1a8d3c433beab28)

  **Форма вызова `Wcurl_easy_setopt_err_fnmatch_cb`:** Результат: несбалансированное объявление C

  **Реализация в заголовке:** [typecheck-gcc.h:336 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-336) · [тело макроса: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-272)

  Источник: [typecheck-gcc.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L336)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_d1a8d3c433beab28).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_hstsread_cb`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_e183e38a563c16a1)

  **Форма вызова `Wcurl_easy_setopt_err_hstsread_cb`:** Результат: несбалансированное объявление C

  **Реализация в заголовке:** [typecheck-gcc.h:338 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-338) · [тело макроса: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-272)

  Источник: [typecheck-gcc.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L338)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_e183e38a563c16a1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_hstswrite_cb`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_42f6fb76f9a66ed1)

  **Форма вызова `Wcurl_easy_setopt_err_hstswrite_cb`:** Результат: несбалансированное объявление C

  **Реализация в заголовке:** [typecheck-gcc.h:340 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-340) · [тело макроса: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-272)

  Источник: [typecheck-gcc.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L340)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_42f6fb76f9a66ed1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_interleave_cb`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_b62388d25c4691ec)

  **Форма вызова `Wcurl_easy_setopt_err_interleave_cb`:** Результат: несбалансированное объявление C

  **Реализация в заголовке:** [typecheck-gcc.h:346 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-346) · [тело макроса: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-272)

  Источник: [typecheck-gcc.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L346)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_b62388d25c4691ec).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_ioctl_cb`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_eb3aaa15c7b77d2b)

  **Форма вызова `Wcurl_easy_setopt_err_ioctl_cb`:** Результат: несбалансированное объявление C

  **Реализация в заголовке:** [typecheck-gcc.h:308 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-308) · [тело макроса: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-272)

  Источник: [typecheck-gcc.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L308)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_eb3aaa15c7b77d2b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_long`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_4917216838ac4ff3)

  **Форма вызова `Wcurl_easy_setopt_err_long`:** Результат: несбалансированное объявление C

  **Реализация в заголовке:** [typecheck-gcc.h:294 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-294) · [тело макроса: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-272)

  Источник: [typecheck-gcc.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L294)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_4917216838ac4ff3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_opensocket_cb`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_b9f3ab5aa48bb728)

  **Форма вызова `Wcurl_easy_setopt_err_opensocket_cb`:** Результат: несбалансированное объявление C

  **Реализация в заголовке:** [typecheck-gcc.h:312 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-312) · [тело макроса: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-272)

  Источник: [typecheck-gcc.h:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L312)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_b9f3ab5aa48bb728).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_postfields`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_df65aac35b6dd71d)

  **Форма вызова `Wcurl_easy_setopt_err_postfields`:** Результат: несбалансированное объявление C

  **Реализация в заголовке:** [typecheck-gcc.h:361 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-361) · [тело макроса: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-272)

  Источник: [typecheck-gcc.h:361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L361)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_df65aac35b6dd71d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_prereq_cb`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_851ec29a8dbf6da2)

  **Форма вызова `Wcurl_easy_setopt_err_prereq_cb`:** Результат: несбалансированное объявление C

  **Реализация в заголовке:** [typecheck-gcc.h:348 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-348) · [тело макроса: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-272)

  Источник: [typecheck-gcc.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L348)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_851ec29a8dbf6da2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_progress_cb`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_f8c099c40fe319ba)

  **Форма вызова `Wcurl_easy_setopt_err_progress_cb`:** Результат: несбалансированное объявление C

  **Реализация в заголовке:** [typecheck-gcc.h:315 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-315) · [тело макроса: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-272)

  Источник: [typecheck-gcc.h:315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L315)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_f8c099c40fe319ba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_read_cb`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_a84a3d416eff9faa)

  **Форма вызова `Wcurl_easy_setopt_err_read_cb`:** Результат: несбалансированное объявление C

  **Реализация в заголовке:** [typecheck-gcc.h:306 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-306) · [тело макроса: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-272)

  Источник: [typecheck-gcc.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L306)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_a84a3d416eff9faa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_resolver_start_callback`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_bb21757badaa54e4)

  **Форма вызова `Wcurl_easy_setopt_err_resolver_start_callback`:** Результат: несбалансированное объявление C

  **Реализация в заголовке:** [typecheck-gcc.h:303 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-303) · [тело макроса: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-272)

  Источник: [typecheck-gcc.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L303)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_bb21757badaa54e4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_seek_cb`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_f66d72a3126c2e4c)

  **Форма вызова `Wcurl_easy_setopt_err_seek_cb`:** Результат: несбалансированное объявление C

  **Реализация в заголовке:** [typecheck-gcc.h:325 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-325) · [тело макроса: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-272)

  Источник: [typecheck-gcc.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L325)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_f66d72a3126c2e4c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_sockopt_cb`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_fff172a9e68896d7)

  **Форма вызова `Wcurl_easy_setopt_err_sockopt_cb`:** Результат: несбалансированное объявление C

  **Реализация в заголовке:** [typecheck-gcc.h:310 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-310) · [тело макроса: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-272)

  Источник: [typecheck-gcc.h:310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L310)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_fff172a9e68896d7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_ssh_hostkey_cb`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_1655242d77493420)

  **Форма вызова `Wcurl_easy_setopt_err_ssh_hostkey_cb`:** Результат: несбалансированное объявление C

  **Реализация в заголовке:** [typecheck-gcc.h:344 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-344) · [тело макроса: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-272)

  Источник: [typecheck-gcc.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L344)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_1655242d77493420).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_ssh_key_cb`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_cba389d5d1d9133d)

  **Форма вызова `Wcurl_easy_setopt_err_ssh_key_cb`:** Результат: несбалансированное объявление C

  **Реализация в заголовке:** [typecheck-gcc.h:342 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-342) · [тело макроса: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-272)

  Источник: [typecheck-gcc.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L342)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_cba389d5d1d9133d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_ssl_ctx_cb`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_20bddeea57719574)

  **Форма вызова `Wcurl_easy_setopt_err_ssl_ctx_cb`:** Результат: несбалансированное объявление C

  **Реализация в заголовке:** [typecheck-gcc.h:321 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-321) · [тело макроса: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-272)

  Источник: [typecheck-gcc.h:321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L321)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_20bddeea57719574).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_string`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_979a7bf098201461)

  **Форма вызова `Wcurl_easy_setopt_err_string`:** Результат: для type C необходимо определить соответствующее объявление

  **Реализация в заголовке:** [typecheck-gcc.h:298 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-298) · [тело макроса: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-272)

  Источник: [typecheck-gcc.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L298)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_979a7bf098201461).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_trailer_cb`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_fc270ae18b6eaf82)

  **Форма вызова `Wcurl_easy_setopt_err_trailer_cb`:** Результат: несбалансированное объявление C

  **Реализация в заголовке:** [typecheck-gcc.h:350 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-350) · [тело макроса: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-272)

  Источник: [typecheck-gcc.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L350)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_fc270ae18b6eaf82).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_write_callback`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_f3bffa7b9a42dd97)

  **Форма вызова `Wcurl_easy_setopt_err_write_callback`:** Результат: несбалансированное объявление C

  **Реализация в заголовке:** [typecheck-gcc.h:301 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-301) · [тело макроса: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-272)

  Источник: [typecheck-gcc.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L301)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_f3bffa7b9a42dd97).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_xferinfo_cb`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_7dc95a54224e822a)

  **Форма вызова `Wcurl_easy_setopt_err_xferinfo_cb`:** Результат: несбалансированное объявление C

  **Реализация в заголовке:** [typecheck-gcc.h:317 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-317) · [тело макроса: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-272)

  Источник: [typecheck-gcc.h:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L317)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_7dc95a54224e822a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\Wcurl_multi_setopt_err_cb_data`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_6d10a95f27f1aaf7)

  **Форма вызова `Wcurl_multi_setopt_err_cb_data`:** Результат: несбалансированное объявление C

  **Реализация в заголовке:** [typecheck-gcc.h:281 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-281) · [тело макроса: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-272)

  Источник: [typecheck-gcc.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L281)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_6d10a95f27f1aaf7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\Wcurl_multi_setopt_err_charpp`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_64fb6b4273df88e3)

  **Форма вызова `Wcurl_multi_setopt_err_charpp`:** Результат: несбалансированное объявление C

  **Реализация в заголовке:** [typecheck-gcc.h:283 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-283) · [тело макроса: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-272)

  Источник: [typecheck-gcc.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L283)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_64fb6b4273df88e3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\Wcurl_multi_setopt_err_curl_off_t`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_190857a67dbf4492)

  **Форма вызова `Wcurl_multi_setopt_err_curl_off_t`:** Результат: несбалансированное объявление C

  **Реализация в заголовке:** [typecheck-gcc.h:279 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-279) · [тело макроса: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-272)

  Источник: [typecheck-gcc.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L279)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_190857a67dbf4492).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\Wcurl_multi_setopt_err_long`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_0df37b342782d84a)

  **Форма вызова `Wcurl_multi_setopt_err_long`:** Результат: несбалансированное объявление C

  **Реализация в заголовке:** [typecheck-gcc.h:277 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-277) · [тело макроса: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-272)

  Источник: [typecheck-gcc.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L277)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_0df37b342782d84a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\Wcurl_multi_setopt_err_notifycb`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_ff9b392e35f0d885)

  **Форма вызова `Wcurl_multi_setopt_err_notifycb`:** Результат: несбалансированное объявление C

  **Реализация в заголовке:** [typecheck-gcc.h:287 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-287) · [тело макроса: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-272)

  Источник: [typecheck-gcc.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L287)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_ff9b392e35f0d885).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\Wcurl_multi_setopt_err_pushcb`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_c0d61211967ca896)

  **Форма вызова `Wcurl_multi_setopt_err_pushcb`:** Результат: несбалансированное объявление C

  **Реализация в заголовке:** [typecheck-gcc.h:285 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-285) · [тело макроса: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-272)

  Источник: [typecheck-gcc.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L285)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_c0d61211967ca896).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\Wcurl_multi_setopt_err_socketcb`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_ee648cfb5e74f23a)

  **Форма вызова `Wcurl_multi_setopt_err_socketcb`:** Результат: несбалансированное объявление C

  **Реализация в заголовке:** [typecheck-gcc.h:289 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-289) · [тело макроса: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-272)

  Источник: [typecheck-gcc.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L289)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_ee648cfb5e74f23a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\Wcurl_multi_setopt_err_timercb`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_43d9c9c1dd3b5942)

  **Форма вызова `Wcurl_multi_setopt_err_timercb`:** Результат: несбалансированное объявление C

  **Реализация в заголовке:** [typecheck-gcc.h:291 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-291) · [тело макроса: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=ru#line-272)

  Источник: [typecheck-gcc.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L291)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_43d9c9c1dd3b5942).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

### Символы, строки и преобразования

Вспомогательные функции сравнивают и преобразуют текстовые значения.

| Аргументы | Назначение и применение |
| --- | --- |
| `p`, `uri`, `hostinfo`, `uptr`, `scheme_str`, `flags` | APR parse читает uri/hostinfo и записывает части URI в uptr, используя pool p; unparse читает uptr, flags выбирает включаемые части. Scheme_str задаёт схему для запроса стандартного порта. У getdate p — строка даты. |
| `format`, `varargs`, `args`, `fd`, `buffer`, `maxlength` | Format и аргументы задают форматируемый текст. Fd — поток вывода; buffer — выходная память. Maxlength ограничивает запись в байтах, включая завершающий NUL. |
| `s1`, `s2`, `n`, `variable`, `unused` | S1/s2 — сравниваемые строки; n ограничивает длину сравнения. Variable — имя переменной окружения. Unused у getdate зарезервирован и передаётся как NULL. |
| `arg1`, `arg2`, `arg3`, `arg4` | У fread/fwrite arg1 — буфер (выход/вход), arg2 — размер элемента в байтах, arg3 — число элементов, arg4 — поток. У strcasecmp/strncasecmp arg1/arg2 — строки, arg3 — предел сравнения. |

- [`net\uri_parse`](../../docs/core_catalog/bindings/net.lm2#L1085)

  Разберите заданный URI, заполните все предоставленные field structure apr_uri_t. Это устраняет необходимость многократного извлечения информации о хосте, порте, пути и запросе в модулях.

  **Результат:** APR_SUCCESS для кода успеха или ошибки.

  **Форма вызова [`apr_uri_parse`](../../docs/core_catalog/bindings/net.lm2#L1085):**

  ```lm2
  net\apr_util\uri_parse(input_p input_uri input_uptr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_uri.c:722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Furi%2Fapr_uri.c&lang=ru#line-722)

  Источник: [apr_uri.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uri.h#L150) · [apr_uri.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uri.h#L159)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_3e5d83a8f4dbb99d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`net\uri_parse_hostinfo`](../../docs/core_catalog/bindings/net.lm2#L1069)

  Особый случай для анализа CONNECT: он поставляется только с частью информации о хосте.

  **Результат:** APR_SUCCESS для кода успеха или ошибки.

  **Форма вызова [`apr_uri_parse_hostinfo`](../../docs/core_catalog/bindings/net.lm2#L1069):**

  ```lm2
  net\apr_util\uri_parse_hostinfo(input_p input_hostinfo input_uptr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_uri.c:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Furi%2Fapr_uri.c&lang=ru#line-916)

  Источник: [apr_uri.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uri.h#L162) · [apr_uri.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uri.h#L169)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_91c7f4fd77a10eaf).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`net\uri_port_of_scheme`](../../docs/core_catalog/bindings/net.lm2#L1053)

  Возвращает порт по умолчанию для данной схемы. Распознаваемые схемы: http, ftp, https, gopher, wais, nntp, snews и prospero.

  **Результат:** Порт по умолчанию для этой схемы

  **Форма вызова [`apr_uri_port_of_scheme`](../../docs/core_catalog/bindings/net.lm2#L1053):**

  ```lm2
  net\apr_util\uri_port_of_scheme(input_scheme_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_uri.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Furi%2Fapr_uri.c&lang=ru#line-73)

  Источник: [apr_uri.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uri.h#L121) · [apr_uri.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uri.h#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_83d297b6a90ebddd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`net\uri_unparse`](../../docs/core_catalog/bindings/net.lm2#L1105)

  Разобрать structure apr_uri_t на string URI. При необходимости отключите пароль из соображений безопасности.

  **Результат:** URI как string

  **Форма вызова [`apr_uri_unparse`](../../docs/core_catalog/bindings/net.lm2#L1105):**

  ```lm2
  net\apr_util\uri_unparse(input_p input_uptr input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_uri.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Furi%2Fapr_uri.c&lang=ru#line-90)

  Источник: [apr_uri.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uri.h#L129) · [apr_uri.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uri.h#L146)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_264d6a2fe0d67480).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`net\curl_getdate`](../../docs/core_catalog/bindings/net.lm2#L2401)

  NAME curl_getdate()

  **Форма вызова [`curl_getdate`](../../docs/core_catalog/bindings/net.lm2#L2401):**

  ```lm2
  net\curl\curl_getdate(input_p input_unused)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [parsedate.c:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fparsedate.c&lang=ru#line-718)

  Источник: [curl.h:2890](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2890) · [curl.h:2899](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2899)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_025e62202beef778).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_getdate](https://curl.se/libcurl/c/curl_getdate.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_getenv`](../../docs/core_catalog/bindings/net.lm2#L2129)

  NAME curl_getenv()

  **Форма вызова [`curl_getenv`](../../docs/core_catalog/bindings/net.lm2#L2129):**

  ```lm2
  net\curl\curl_getenv(input_variable)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [getenv.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fgetenv.c&lang=ru#line-26)

  Источник: [curl.h:2700](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2700) · [curl.h:2708](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2708)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_c02ce1a818ab347d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_getenv](https://curl.se/libcurl/c/curl_getenv.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_maprintf`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_c617cd188add3188)

  **Форма вызова `curl_maprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [mprintf.c:1417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=ru#line-1417)

  Источник: [mprintf.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/mprintf.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_c617cd188add3188).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_maprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_mfprintf`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_edabcf503cdc9b8e)

  **Форма вызова `curl_mfprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [mprintf.c:1488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=ru#line-1488)

  Источник: [mprintf.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/mprintf.h#L58)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_edabcf503cdc9b8e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_mfprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_mprintf`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_861cfc914dec0395)

  **Форма вызова `curl_mprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [mprintf.c:1498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=ru#line-1498)

  Источник: [mprintf.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/mprintf.h#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_861cfc914dec0395).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_mprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_msnprintf`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_6e51b34b7b5738b3)

  **Форма вызова `curl_msnprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [mprintf.c:1272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=ru#line-1272)

  Источник: [mprintf.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/mprintf.h#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_6e51b34b7b5738b3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_msnprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_msprintf`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_33c81082a283eab3)

  **Форма вызова `curl_msprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [mprintf.c:1444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=ru#line-1444)

  Источник: [mprintf.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/mprintf.h#L60)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_33c81082a283eab3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_msprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_mvaprintf`](../../docs/core_catalog/bindings/net.lm2#L2424)

  **Форма вызова [`curl_mvaprintf`](../../docs/core_catalog/bindings/net.lm2#L2424):**

  ```lm2
  net\curl\curl_mvaprintf(input_format input_args)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mprintf.c:1395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=ru#line-1395)

  Источник: [mprintf.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/mprintf.h#L76)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_b6cb9c4558a62f17).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_mvaprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_mvfprintf`](../../docs/core_catalog/bindings/net.lm2#L2916)

  **Форма вызова [`curl_mvfprintf`](../../docs/core_catalog/bindings/net.lm2#L2916):**

  ```lm2
  net\curl\curl_mvfprintf(input_fd input_format input_args)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mprintf.c:1476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=ru#line-1476)

  Источник: [mprintf.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/mprintf.h#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_2c55277186ea4d38).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_mvfprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_mvprintf`](../../docs/core_catalog/bindings/net.lm2#L2413)

  **Форма вызова [`curl_mvprintf`](../../docs/core_catalog/bindings/net.lm2#L2413):**

  ```lm2
  net\curl\curl_mvprintf(input_format input_args)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mprintf.c:1515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=ru#line-1515)

  Источник: [mprintf.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/mprintf.h#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_b47b652328fdee2b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_mvprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_mvsnprintf`](../../docs/core_catalog/bindings/net.lm2#L2962)

  **Форма вызова [`curl_mvsnprintf`](../../docs/core_catalog/bindings/net.lm2#L2962):**

  ```lm2
  net\curl\curl_mvsnprintf(input_buffer input_maxlength input_format input_args)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mprintf.c:1247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=ru#line-1247)

  Источник: [mprintf.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/mprintf.h#L71)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_d2cc9e88a0d69e8e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_mvsnprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_mvsprintf`](../../docs/core_catalog/bindings/net.lm2#L2946)

  **Форма вызова [`curl_mvsprintf`](../../docs/core_catalog/bindings/net.lm2#L2946):**

  ```lm2
  net\curl\curl_mvsprintf(input_buffer input_format input_args)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [mprintf.c:1508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=ru#line-1508)

  Источник: [mprintf.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/mprintf.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_57feed99c313c3b5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_mvsprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_strequal`](../../docs/core_catalog/bindings/net.lm2#L2119)

  curl_strequal() и curl_strnequal() подлежат удалению в будущем выпуске.

  **Форма вызова [`curl_strequal`](../../docs/core_catalog/bindings/net.lm2#L2119):**

  ```lm2
  net\curl\curl_strequal(input_s1 input_s2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [strequal.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fstrequal.c&lang=ru#line-76)

  Источник: [strequal.c:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/strequal.c#L75) · [curl.h:2451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2451)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_24a6fc47304e058f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_strequal](https://curl.se/libcurl/c/curl_strequal.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_strnequal`](../../docs/core_catalog/bindings/net.lm2#L2368)

  --- общественная function ---

  **Форма вызова [`curl_strnequal`](../../docs/core_catalog/bindings/net.lm2#L2368):**

  ```lm2
  net\curl\curl_strnequal(input_s1 input_s2 input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [strequal.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fstrequal.c&lang=ru#line-87)

  Источник: [strequal.c:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/strequal.c#L86) · [curl.h:2454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2454)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_fbbdc53a0aa06eeb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_strnequal](https://curl.se/libcurl/c/curl_strnequal.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\fread`](../../docs/core_catalog/bindings/net.lm2#L2932)

  **Форма вызова [`fread`](../../docs/core_catalog/bindings/net.lm2#L2932):**

  ```lm2
  net\curl\fread(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stdcheaders.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/stdcheaders.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_0163eb10f6af60f4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\fwrite`](../../docs/core_catalog/bindings/net.lm2#L2440)

  **Фрагмент исходного примера:**

  ```c
      /* open file for writing */
      out->stream = fopen(out->filename, "wb");
      if(!out->stream)
        return 0; /* failure, cannot open file to write */
    }
    return fwrite(buffer, size, nmemb, out->stream);
  }

  int main(void)
  {
    CURL *curl;
    struct FtpFile ftpfile = {
      "yourfile.bin", /* name to store the file as if successful */
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: curl; COPYING сохранён. Пример не запускался (NOT_RUN). Условия запуска: Доступный SSH/SFTP-сервер, учётная запись и SSH-agent с ключом, поддерживаемым libssh2.

  **Форма вызова [`fwrite`](../../docs/core_catalog/bindings/net.lm2#L2440):**

  ```lm2
  net\curl\fwrite(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stdcheaders.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/stdcheaders.h#L30) · [sftpget.c:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/curl/docs/examples/sftpget.c#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_91398fd9669fc0ef).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\strcasecmp`](../../docs/core_catalog/bindings/net.lm2#L2088)

  **Форма вызова [`strcasecmp`](../../docs/core_catalog/bindings/net.lm2#L2088):**

  ```lm2
  net\curl\strcasecmp(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stdcheaders.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/stdcheaders.h#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_1899621977d001ce).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\strncasecmp`](../../docs/core_catalog/bindings/net.lm2#L2354)

  **Форма вызова [`strncasecmp`](../../docs/core_catalog/bindings/net.lm2#L2354):**

  ```lm2
  net\curl\strncasecmp(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stdcheaders.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/stdcheaders.h#L33)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_b62ca0d2b02e9f8c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Репозиторий: curl](https://github.com/curl/curl)

<a id="example-capi_24a6fc47304e058f"></a>
#### Шаблон вызова: `net\curl_strequal`

Сравнение двух ASCII-имён протоколов без учёта регистра.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        const_char_ptr: s1
        const_char_ptr: s2
        return: int
        run:
            return: net\curl_strequal(s1 s2)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `s1` | `"HTTP"` — A zero-terminated ASCII string. |
| `s2` | `"http"` — The same letters with different case. |

Условия этого примера:

- Use the pinned compatibility symbol; curl_strequal is deprecated for future removal in the local public header. No network transfer is performed.

Проверка ожидает нативный результат: `1`.

[Пример LMX](../../docs/core_catalog/bindings/base_curl.help.lm2#L57) · [Проверка LMX](../../docs/core_catalog/bindings/base_curl.help.lm2#L71)

Статус исполнения проверок: `NOT_RUN`.

### Одна передача: easy

Создайте easy-объект, задайте параметры, выполните передачу и запросите её результат.

| Аргументы | Назначение и применение |
| --- | --- |
| `curl`, `option`, `info`, `varargs` | Curl — easy handle. Option определяет тип входного аргумента setopt; info — тип выходного указателя getinfo. |
| `id`, `name`, `prev`, `action`, `error` | Id/name выбирает описание option; next продолжает обход после prev. Action — маска pause/resume. Error — код для текстового описания. |
| `buffer`, `buflen`, `n` | Send читает buffer, recv заполняет его; buflen — число доступных байтов. N получает фактическое число переданных байтов. |
| `export_fn`, `userptr`, `session_key`, `shmac`, `shmac_len`, `sdata`, `sdata_len` | Export_fn получает сохранённые TLS sessions вместе с userptr. Import принимает ранее экспортированные session_key, shmac и sdata; две длины измеряются в байтах. |

- [`net\curl_easy_cleanup`](../../docs/core_catalog/bindings/net.lm2#L3249)

  curl_easy_cleanup() — это внешний интерфейс для очистки/освобождения данного простого handle.

  **Фрагмент исходного примера:**

  ```c
      if(result != CURLE_OK)
        fprintf(stderr, "curl_easy_perform() failed: %s\n",
                curl_easy_strerror(result));

      /* always cleanup */
      curl_easy_cleanup(curl);
    }
    curl_global_cleanup();
    return (int)result;
  }
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: curl; COPYING сохранён. Пример не запускался (NOT_RUN). Условия запуска: Собственный HTTP-адрес для POST: postit.example.com в исходнике является заполнителем.

  **Форма вызова [`curl_easy_cleanup`](../../docs/core_catalog/bindings/net.lm2#L3249):**

  ```lm2
  net\curl\curl_easy_cleanup(input_curl)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [easy.c:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-883)

  Источник: [easy.c:879](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/easy.c#L879) · [easy.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/easy.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_225046a52fbf3ea1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_cleanup](https://curl.se/libcurl/c/curl_easy_cleanup.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_easy_duphandle`](../../docs/core_catalog/bindings/net.lm2#L3214)

  NAME curl_easy_duphandle()

  **Форма вызова [`curl_easy_duphandle`](../../docs/core_catalog/bindings/net.lm2#L3214):**

  ```lm2
  net\curl\curl_easy_duphandle(input_curl)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [easy.c:1002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-1002)

  Источник: [easy.c:997](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/easy.c#L997) · [easy.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/easy.h#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_beaf9af516f52561).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_duphandle](https://curl.se/libcurl/c/curl_easy_duphandle.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_easy_getinfo`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_64e04b4d26bae66b)

  NAME curl_easy_getinfo()

  **Форма вызова `curl_easy_getinfo`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Фрагмент исходного примера:**

  ```c
  {
    struct myprogress *myp = (struct myprogress *)p;
    CURL *curl = myp->curl;
    curl_off_t curtime = 0;

    curl_easy_getinfo(curl, CURLINFO_TOTAL_TIME_T, &curtime);

    /* under certain circumstances it may be desirable for certain functionality
       to only run every N seconds, in order to do this the transaction time can
       be used */
    if((curtime - myp->lastruntime) >= MINIMAL_PROGRESS_FUNCTIONALITY_INTERVAL) {
      myp->lastruntime = curtime;
      fprintf(stderr, "TOTAL TIME: %" CURL_FORMAT_CURL_OFF_T
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: curl; COPYING сохранён. Пример не запускался (NOT_RUN). Условия запуска: Доступный сервер по URL, указанному в исходнике; для HTTPS — набор доверенных сертификатов CA.

  **Реализация C:** [easy.c:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-902)

  Источник: [easy.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/easy.h#L46) · [easy.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/easy.h#L59)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_64e04b4d26bae66b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_getinfo](https://curl.se/libcurl/c/curl_easy_getinfo.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_easy_init`](../../docs/core_catalog/bindings/net.lm2#L3149)

  curl_easy_init() — это внешний интерфейс для выделения, настройки и инициализации возвращаемого простого handle. Если что-то пойдет не так, возвращается NULL.

  **Фрагмент исходного примера:**

  ```c
  result = curl_global_init(CURL_GLOBAL_ALL);
  if(result != CURLE_OK)
    return (int)result;

  /* get a curl handle */
  curl = curl_easy_init();
  if(curl) {
    /* First set the URL that is about to receive our POST. This URL can
       be an https:// URL if that is what should receive the data. */
    curl_easy_setopt(curl, CURLOPT_URL, "http://postit.example.com/moo.cgi");
    /* Now specify the POST data */
    curl_easy_setopt(curl, CURLOPT_POSTFIELDS, "name=daniel&project=curl");

  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: curl; COPYING сохранён. Пример не запускался (NOT_RUN). Условия запуска: Собственный HTTP-адрес для POST: postit.example.com в исходнике является заполнителем.

  **Форма вызова [`curl_easy_init`](../../docs/core_catalog/bindings/net.lm2#L3149):**

  ```lm2
  net\curl\curl_easy_init()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [easy.c:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-368)

  Источник: [easy.c:364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/easy.c#L364) · [easy.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/easy.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_bb3a1e7def17c747).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_init](https://curl.se/libcurl/c/curl_easy_init.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_easy_option_by_id`](../../docs/core_catalog/bindings/net.lm2#L2035)

  **Форма вызова [`curl_easy_option_by_id`](../../docs/core_catalog/bindings/net.lm2#L2035):**

  ```lm2
  net\curl\curl_easy_option_by_id(input_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [easygetopt.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasygetopt.c&lang=ru#line-59) · [easygetopt.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasygetopt.c&lang=ru#line-85)

  Источник: [options.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/options.h#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_d83f346608fa9c1c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_option_by_id](https://curl.se/libcurl/c/curl_easy_option_by_id.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_easy_option_by_name`](../../docs/core_catalog/bindings/net.lm2#L2107)

  **Форма вызова [`curl_easy_option_by_name`](../../docs/core_catalog/bindings/net.lm2#L2107):**

  ```lm2
  net\curl\curl_easy_option_by_name(input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [easygetopt.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasygetopt.c&lang=ru#line-53) · [easygetopt.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasygetopt.c&lang=ru#line-79)

  Источник: [options.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/options.h#L59)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_aaf3d553857445ad).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_option_by_name](https://curl.se/libcurl/c/curl_easy_option_by_name.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_easy_option_next`](../../docs/core_catalog/bindings/net.lm2#L3339)

  Перебирает доступные параметры

  **Форма вызова [`curl_easy_option_next`](../../docs/core_catalog/bindings/net.lm2#L3339):**

  ```lm2
  net\curl\curl_easy_option_next(input_prev)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [easygetopt.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasygetopt.c&lang=ru#line-65) · [easygetopt.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasygetopt.c&lang=ru#line-91)

  Источник: [easygetopt.c:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/easygetopt.c#L64) · [options.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/options.h#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_3631c6d89d8fbb87).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_option_next](https://curl.se/libcurl/c/curl_easy_option_next.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_easy_pause`](../../docs/core_catalog/bindings/net.lm2#L2819)

  NAME curl_easy_pause()

  **Форма вызова [`curl_easy_pause`](../../docs/core_catalog/bindings/net.lm2#L2819):**

  ```lm2
  net\curl\curl_easy_pause(input_curl input_action)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [easy.c:1194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-1194)

  Источник: [easy.c:1181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/easy.c#L1181) · [curl.h:3273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L3273)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_ab559074f9c3151d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_pause](https://curl.se/libcurl/c/curl_easy_pause.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_easy_recv`](../../docs/core_catalog/bindings/net.lm2#L2836)

  NAME curl_easy_recv()

  **Форма вызова [`curl_easy_recv`](../../docs/core_catalog/bindings/net.lm2#L2836):**

  ```lm2
  net\curl\curl_easy_recv(input_curl input_buffer input_buflen input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [easy.c:1300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-1300)

  Источник: [easy.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/easy.h#L88) · [easy.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/easy.h#L96)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_92223f22e4fb4985).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_recv](https://curl.se/libcurl/c/curl_easy_recv.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_easy_reset`](../../docs/core_catalog/bindings/net.lm2#L3255)

  NAME curl_easy_reset()

  **Форма вызова [`curl_easy_reset`](../../docs/core_catalog/bindings/net.lm2#L3255):**

  ```lm2
  net\curl\curl_easy_reset(input_curl)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [easy.c:1142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-1142)

  Источник: [easy.c:1138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/easy.c#L1138) · [easy.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/easy.h#L75)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_3a658951007c2916).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_reset](https://curl.se/libcurl/c/curl_easy_reset.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_easy_send`](../../docs/core_catalog/bindings/net.lm2#L2785)

  NAME curl_easy_send()

  **Форма вызова [`curl_easy_send`](../../docs/core_catalog/bindings/net.lm2#L2785):**

  ```lm2
  net\curl\curl_easy_send(input_curl input_buffer input_buflen input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [easy.c:1371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-1371)

  Источник: [easy.c:1367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/easy.c#L1367) · [easy.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/easy.h#L99)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_b9ff88788ecc8aaf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_send](https://curl.se/libcurl/c/curl_easy_send.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_easy_setopt`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_0aa67a0801ca23dc)

  **Форма вызова `curl_easy_setopt`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Фрагмент исходного примера:**

  ```c
  /* get a curl handle */
  curl = curl_easy_init();
  if(curl) {
    /* First set the URL that is about to receive our POST. This URL can
       be an https:// URL if that is what should receive the data. */
    curl_easy_setopt(curl, CURLOPT_URL, "http://postit.example.com/moo.cgi");
    /* Now specify the POST data */
    curl_easy_setopt(curl, CURLOPT_POSTFIELDS, "name=daniel&project=curl");

    /* Perform the request, result gets the return code */
    result = curl_easy_perform(curl);
    /* Check for errors */
    if(result != CURLE_OK)
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: curl; COPYING сохранён. Пример не запускался (NOT_RUN). Условия запуска: Собственный HTTP-адрес для POST: postit.example.com в исходнике является заполнителем.

  **Реализация C:** [setopt.c:2932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=ru#line-2932)

  Источник: [easy.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/easy.h#L42) · [http-post.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/curl/docs/examples/http-post.c#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_0aa67a0801ca23dc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_setopt](https://curl.se/libcurl/c/curl_easy_setopt.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_easy_ssls_export`](../../docs/core_catalog/bindings/net.lm2#L2870)

  NAME curl_easy_ssls_export()

  **Форма вызова [`curl_easy_ssls_export`](../../docs/core_catalog/bindings/net.lm2#L2870):**

  ```lm2
  net\curl\curl_easy_ssls_export(input_curl input_export_fn input_userptr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [easy.c:1437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-1437)

  Источник: [curl.h:3322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L3322) · [curl.h:3332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L3332)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_fbe67489847645ac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_ssls_export](https://curl.se/libcurl/c/curl_easy_ssls_export.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_easy_ssls_import`](../../docs/core_catalog/bindings/net.lm2#L2715)

  NAME curl_easy_ssls_import()

  **Форма вызова [`curl_easy_ssls_import`](../../docs/core_catalog/bindings/net.lm2#L2715):**

  ```lm2
  net\curl\curl_easy_ssls_import(input_curl input_session_key input_shmac input_shmac_len input_sdata input_sdata_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [easy.c:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-1409)

  Источник: [curl.h:3293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L3293) · [curl.h:3301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L3301)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_b214fdcd95bfb5d9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_ssls_import](https://curl.se/libcurl/c/curl_easy_ssls_import.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_easy_strerror`](../../docs/core_catalog/bindings/net.lm2#L2015)

  NAME curl_easy_strerror()

  **Фрагмент исходного примера:**

  ```c
      /* Perform the request, result gets the return code */
      result = curl_easy_perform(curl);
      /* Check for errors */
      if(result != CURLE_OK)
        fprintf(stderr, "curl_easy_perform() failed: %s\n",
                curl_easy_strerror(result));

      /* always cleanup */
      curl_easy_cleanup(curl);
    }
    curl_global_cleanup();
    return (int)result;
  }
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: curl; COPYING сохранён. Пример не запускался (NOT_RUN). Условия запуска: Собственный HTTP-адрес для POST: postit.example.com в исходнике является заполнителем.

  **Форма вызова [`curl_easy_strerror`](../../docs/core_catalog/bindings/net.lm2#L2015):**

  ```lm2
  net\curl\curl_easy_strerror(input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [strerror.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fstrerror.c&lang=ru#line-34)

  Источник: [curl.h:3251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L3251) · [curl.h:3260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L3260)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_2f7fae68b63fb233).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_strerror](https://curl.se/libcurl/c/curl_easy_strerror.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_easy_upkeep`](../../docs/core_catalog/bindings/net.lm2#L3230)

  NAME curl_easy_upkeep()

  **Форма вызова [`curl_easy_upkeep`](../../docs/core_catalog/bindings/net.lm2#L3230):**

  ```lm2
  net\curl\curl_easy_upkeep(input_curl)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [easy.c:1396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-1396)

  Источник: [easy.c:1393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/easy.c#L1393) · [easy.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/easy.h#L110)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_e4c4e2223f807aab).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_upkeep](https://curl.se/libcurl/c/curl_easy_upkeep.html) · [Репозиторий: curl](https://github.com/curl/curl)

### URL и заголовки

Разбор и кодирование URL отделены от формирования и чтения заголовков запроса.

| Аргументы | Назначение и применение |
| --- | --- |
| `curl`, `string`, `length`, `inlength`, `outlength` | Escape/unescape читает string заданной байтовой длины; нулевая входная длина означает строку до NUL. Outlength получает длину декодированных байтов. Возвращённая строка освобождается curl_free. |
| `name`, `nameindex`, `origin`, `request`, `hout`, `prev`, `h`, `num` | Header выбирает name и его вхождение nameindex, источник origin и номер request, возвращая запись через hout. Nextheader продолжает после prev. Pushheader ищет в h по name либо индексу num. |
| `list`, `data`, `u`, `in`, `what`, `part`, `flags`, `error` | Slist_append добавляет строку data к list. U/in — URL object; what выбирает часть URL. Set читает part, get возвращает выделенную строку через part; flags задаёт режим. Error выбирает текст ошибки. |
| `p`, `q`, `header_size_increment`, `header_size`, `size` | P/q — pbuf. Add_header резервирует header_size_increment байтов перед payload; remove/free_header убирает указанное число байтов. У pbuf_header положительный header_size добавляет место, отрицательный убирает. |

- [`net\curl_easy_escape`](../../docs/core_catalog/bindings/net.lm2#L2730)

  NAME curl_easy_escape()

  **Форма вызова [`curl_easy_escape`](../../docs/core_catalog/bindings/net.lm2#L2730):**

  ```lm2
  net\curl\curl_easy_escape(input_curl input_string input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [escape.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fescape.c&lang=ru#line-156)

  Источник: [escape.c:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/escape.c#L153) · [curl.h:2719](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2719)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_d906f296f48c763b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_escape](https://curl.se/libcurl/c/curl_easy_escape.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_easy_header`](../../docs/core_catalog/bindings/net.lm2#L2768)

  общедоступный API

  **Фрагмент исходного примера:**

  ```c
  /* Check for errors */
  if(result != CURLE_OK)
    fprintf(stderr, "curl_easy_perform() failed: %s\n",
            curl_easy_strerror(result));

  if(CURLHE_OK == curl_easy_header(curl, "Content-Type", 0, CURLH_HEADER,
                                   -1, &header))
    printf("Got content-type: %s\n", header->value);

  printf("All server headers:\n");
  {
    struct curl_header *h;
    struct curl_header *prev = NULL;
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: curl; COPYING сохранён. Пример не запускался (NOT_RUN). Условия запуска: Доступный сервер по URL, указанному в исходнике; для HTTPS — набор доверенных сертификатов CA.

  **Форма вызова [`curl_easy_header`](../../docs/core_catalog/bindings/net.lm2#L2768):**

  ```lm2
  net\curl\curl_easy_header(input_curl input_name input_nameindex input_origin input_request input_hout)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [headers.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fheaders.c&lang=ru#line-56) · [headers.c:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fheaders.c&lang=ru#line-485)

  Источник: [headers.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/headers.c#L55) · [header.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/header.h#L58)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_d0c2ec1b38c6544e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_header](https://curl.se/libcurl/c/curl_easy_header.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_easy_nextheader`](../../docs/core_catalog/bindings/net.lm2#L2902)

  общедоступный API

  **Фрагмент исходного примера:**

  ```c
  printf("All server headers:\n");
  {
    struct curl_header *h;
    struct curl_header *prev = NULL;
    do {
      h = curl_easy_nextheader(curl, CURLH_HEADER, -1, prev);
      if(h)
        printf(" %s: %s (%u)\n", h->name, h->value, (unsigned int)h->amount);
      prev = h;
    } while(h);
  }
  /* always cleanup */
  curl_easy_cleanup(curl);
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: curl; COPYING сохранён. Пример не запускался (NOT_RUN). Условия запуска: Доступный сервер по URL, указанному в исходнике; для HTTPS — набор доверенных сертификатов CA.

  **Форма вызова [`curl_easy_nextheader`](../../docs/core_catalog/bindings/net.lm2#L2902):**

  ```lm2
  net\curl\curl_easy_nextheader(input_curl input_origin input_request input_prev)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [headers.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fheaders.c&lang=ru#line-218) · [headers.c:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fheaders.c&lang=ru#line-501)

  Источник: [headers.c:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/headers.c#L217) · [header.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/header.h#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_2a234657cd441322).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_nextheader](https://curl.se/libcurl/c/curl_easy_nextheader.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_easy_unescape`](../../docs/core_catalog/bindings/net.lm2#L2747)

  NAME curl_easy_unescape()

  **Форма вызова [`curl_easy_unescape`](../../docs/core_catalog/bindings/net.lm2#L2747):**

  ```lm2
  net\curl\curl_easy_unescape(input_curl input_string input_inlength input_outlength)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [escape.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fescape.c&lang=ru#line-312)

  Источник: [escape.c:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/escape.c#L305) · [curl.h:2736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2736)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_31b6df92ceabde26).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_unescape](https://curl.se/libcurl/c/curl_easy_unescape.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_escape`](../../docs/core_catalog/bindings/net.lm2#L2381)

  предыдущая версия:

  **Форма вызова [`curl_escape`](../../docs/core_catalog/bindings/net.lm2#L2381):**

  ```lm2
  net\curl\curl_escape(input_string input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [escape.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fescape.c&lang=ru#line-36)

  Источник: [escape.c:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/escape.c#L35) · [curl.h:2732](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2732)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_da64c0f3926c796e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_escape](https://curl.se/libcurl/c/curl_escape.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_pushheader_byname`](../../docs/core_catalog/bindings/net.lm2#L3113)

  function доступа к заголовку push. Используется только из callback push

  **Форма вызова [`curl_pushheader_byname`](../../docs/core_catalog/bindings/net.lm2#L3113):**

  ```lm2
  net\curl\curl_pushheader_byname(input_h input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [http2.c:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fhttp2.c&lang=ru#line-696) · [http2.c:3009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fhttp2.c&lang=ru#line-3009)

  Источник: [http2.c:693](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/http2.c#L693) · [multi.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L513)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_3f88402d7ade763e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_pushheader_byname](https://curl.se/libcurl/c/curl_pushheader_byname.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_pushheader_bynum`](../../docs/core_catalog/bindings/net.lm2#L3125)

  **Форма вызова [`curl_pushheader_bynum`](../../docs/core_catalog/bindings/net.lm2#L3125):**

  ```lm2
  net\curl\curl_pushheader_bynum(input_h input_num)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [http2.c:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fhttp2.c&lang=ru#line-680) · [http2.c:3002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fhttp2.c&lang=ru#line-3002)

  Источник: [multi.h:511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L511)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_51bbd504ea7aa380).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_pushheader_bynum](https://curl.se/libcurl/c/curl_pushheader_bynum.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_slist_append`](../../docs/core_catalog/bindings/net.lm2#L3138)

  NAME curl_slist_append()

  **Фрагмент исходного примера:**

  ```c
  curl = curl_easy_init();
  if(curl) {
    struct curl_slist *chunk = NULL;

    /* Remove a header curl would otherwise add by itself */
    chunk = curl_slist_append(chunk, "Accept:");

    /* Add a custom header */
    chunk = curl_slist_append(chunk, "Another: yes");

    /* Modify a header curl otherwise adds differently */
    chunk = curl_slist_append(chunk, "Host: example.com");

  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: curl; COPYING сохранён. Пример не запускался (NOT_RUN). Условия запуска: Локальный HTTP-сервер либо заменённый адрес localhost.

  **Форма вызова [`curl_slist_append`](../../docs/core_catalog/bindings/net.lm2#L3138):**

  ```lm2
  net\curl\curl_slist_append(input_list input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [slist.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fslist.c&lang=ru#line-85)

  Источник: [slist.c:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/slist.c#L78) · [curl.h:2870](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2870)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_77ed6ee7f7815598).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_slist_append](https://curl.se/libcurl/c/curl_slist_append.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_slist_free_all`](../../docs/core_catalog/bindings/net.lm2#L3369)

  NAME curl_slist_free_all()

  **Фрагмент исходного примера:**

  ```c

      /* always cleanup */
      curl_easy_cleanup(curl);

      /* free the custom headers */
      curl_slist_free_all(chunk);
    }
    curl_global_cleanup();
    return (int)result;
  }
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: curl; COPYING сохранён. Пример не запускался (NOT_RUN). Условия запуска: Локальный HTTP-сервер либо заменённый адрес localhost.

  **Форма вызова [`curl_slist_free_all`](../../docs/core_catalog/bindings/net.lm2#L3369):**

  ```lm2
  net\curl\curl_slist_free_all(input_list)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [slist.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fslist.c&lang=ru#line-124)

  Источник: [slist.c:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/slist.c#L123) · [curl.h:2881](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2881)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_92dbb5fb8e17cde2).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_slist_free_all](https://curl.se/libcurl/c/curl_slist_free_all.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_unescape`](../../docs/core_catalog/bindings/net.lm2#L2388)

  предыдущая версия

  **Форма вызова [`curl_unescape`](../../docs/core_catalog/bindings/net.lm2#L2388):**

  ```lm2
  net\curl\curl_unescape(input_string input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [escape.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fescape.c&lang=ru#line-42)

  Источник: [escape.c:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/escape.c#L41) · [curl.h:2752](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2752)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_9c8f34182d0750e1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_unescape](https://curl.se/libcurl/c/curl_unescape.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_url`](../../docs/core_catalog/bindings/net.lm2#L3176)

  curl_url() создает новый handle CURLU и возвращает pointer на него. Должен быть освобожден с помощью curl_url_cleanup().

  **Фрагмент исходного примера:**

  ```c
  CURLcode result = curl_global_init(CURL_GLOBAL_ALL);
  if(result != CURLE_OK)
    return (int)result;

  /* init curl URL */
  urlp = curl_url();
  uc = curl_url_set(urlp, CURLUPART_URL,
                    "http://example.com/path/index.html", 0);

  if(uc) {
    fprintf(stderr, "curl_url_set() failed: %s", curl_url_strerror(uc));
    goto cleanup;
  }
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: curl; COPYING сохранён. Пример не запускался (NOT_RUN). Условия запуска: Доступный сервер по URL, указанному в исходнике; для HTTPS — набор доверенных сертификатов CA.

  **Форма вызова [`curl_url`](../../docs/core_catalog/bindings/net.lm2#L3176):**

  ```lm2
  net\curl\curl_url()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [urlapi.c:1412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Furlapi.c&lang=ru#line-1412)

  Источник: [urlapi.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/urlapi.h#L110) · [urlapi.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/urlapi.h#L114)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_c6d8a63c6aafabe5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_url](https://curl.se/libcurl/c/curl_url.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_url_cleanup`](../../docs/core_catalog/bindings/net.lm2#L3316)

  curl_url_cleanup() освобождает handle CURLU и связанные с ним ресурсы, используемые для анализа URL. Он не освобождает string, ранее возвращенные с помощью URL API..

  **Фрагмент исходного примера:**

  ```c
        fprintf(stderr, "curl_easy_perform() failed: %s\n",
                curl_easy_strerror(result));
    }

  cleanup:
    curl_url_cleanup(urlp);
    curl_easy_cleanup(curl);
    curl_global_cleanup();
    return (int)result;
  }
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: curl; COPYING сохранён. Пример не запускался (NOT_RUN). Условия запуска: Доступный сервер по URL, указанному в исходнике; для HTTPS — набор доверенных сертификатов CA.

  **Форма вызова [`curl_url_cleanup`](../../docs/core_catalog/bindings/net.lm2#L3316):**

  ```lm2
  net\curl\curl_url_cleanup(input_u)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [urlapi.c:1417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Furlapi.c&lang=ru#line-1417)

  Источник: [urlapi.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/urlapi.h#L116) · [urlapi.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/urlapi.h#L121)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_4c6a748e9b425ef1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_url_cleanup](https://curl.se/libcurl/c/curl_url_cleanup.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_url_dup`](../../docs/core_catalog/bindings/net.lm2#L3328)

  curl_url_dup() дублирует handle CURLU и возвращает новую копию. Новый handle также необходимо освободить с помощью curl_url_cleanup().

  **Форма вызова [`curl_url_dup`](../../docs/core_catalog/bindings/net.lm2#L3328):**

  ```lm2
  net\curl\curl_url_dup(input_in)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [urlapi.c:1434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Furlapi.c&lang=ru#line-1434)

  Источник: [urlapi.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/urlapi.h#L123) · [urlapi.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/urlapi.h#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_d77164632747734a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_url_dup](https://curl.se/libcurl/c/curl_url_dup.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_url_get`](../../docs/core_catalog/bindings/net.lm2#L2980)

  curl_url_get() извлекает определенную часть URL из handle CURLU. Возвращает error code. Возвращенный pointer впоследствии необходимо освободить с помощью curl_free().

  **Форма вызова [`curl_url_get`](../../docs/core_catalog/bindings/net.lm2#L2980):**

  ```lm2
  net\curl\curl_url_get(input_u input_what input_part input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [urlapi.c:1682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Furlapi.c&lang=ru#line-1682)

  Источник: [urlapi.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/urlapi.h#L129) · [urlapi.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/urlapi.h#L134)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_9361f87c1683fde4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_url_get](https://curl.se/libcurl/c/curl_url_get.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_url_set`](../../docs/core_catalog/bindings/net.lm2#L2694)

  curl_url_set() устанавливает определенную часть URL в handle CURLU. Возвращает error code. Переданная string копируется. Передача NULL вместо string части очищает эту часть.

  **Фрагмент исходного примера:**

  ```c
  if(result != CURLE_OK)
    return (int)result;

  /* init curl URL */
  urlp = curl_url();
  uc = curl_url_set(urlp, CURLUPART_URL,
                    "http://example.com/path/index.html", 0);

  if(uc) {
    fprintf(stderr, "curl_url_set() failed: %s", curl_url_strerror(uc));
    goto cleanup;
  }

  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: curl; COPYING сохранён. Пример не запускался (NOT_RUN). Условия запуска: Доступный сервер по URL, указанному в исходнике; для HTTPS — набор доверенных сертификатов CA.

  **Форма вызова [`curl_url_set`](../../docs/core_catalog/bindings/net.lm2#L2694):**

  ```lm2
  net\curl\curl_url_set(input_u input_what input_part input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [urlapi.c:2090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Furlapi.c&lang=ru#line-2090)

  Источник: [urlapi.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/urlapi.h#L137) · [urlapi.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/urlapi.h#L142)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_f5e5d0ca05df4fe6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_url_set](https://curl.se/libcurl/c/curl_url_set.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_url_strerror`](../../docs/core_catalog/bindings/net.lm2#L1994)

  curl_url_strerror() превращает значение CURLUcode в эквивалентную удобочитаемую string ошибки. Это полезно для печати значимых сообщений об ошибках.

  **Фрагмент исходного примера:**

  ```c
  urlp = curl_url();
  uc = curl_url_set(urlp, CURLUPART_URL,
                    "http://example.com/path/index.html", 0);

  if(uc) {
    fprintf(stderr, "curl_url_set() failed: %s", curl_url_strerror(uc));
    goto cleanup;
  }

  /* get a curl handle */
  curl = curl_easy_init();
  if(curl) {
    /* set urlp to use as working URL */
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: curl; COPYING сохранён. Пример не запускался (NOT_RUN). Условия запуска: Доступный сервер по URL, указанному в исходнике; для HTTPS — набор доверенных сертификатов CA.

  **Форма вызова [`curl_url_strerror`](../../docs/core_catalog/bindings/net.lm2#L1994):**

  ```lm2
  net\curl\curl_url_strerror(input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [strerror.c:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fstrerror.c&lang=ru#line-420)

  Источник: [urlapi.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/urlapi.h#L145) · [urlapi.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/urlapi.h#L150)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_f8fddac1b197a527).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_url_strerror](https://curl.se/libcurl/c/curl_url_strerror.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\pbuf_add_header`](../../docs/core_catalog/bindings/net.lm2#L22336)

  Корректирует pointer payload для отображения заголовков в payload.

  **Результат:** ненулевое значение в случае неудачи, ноль в случае успеха.

  **Форма вызова [`pbuf_add_header`](../../docs/core_catalog/bindings/net.lm2#L22336):**

  ```lm2
  net\lwip\pbuf_add_header(input_p input_header_size_increment)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pbuf.c:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-556)

  Источник: [pbuf.c:535](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L535) · [pbuf.h:288](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L288)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_3673f12eb7816299).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip: pbuf_add_header](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L288)

- [`net\pbuf_add_header_force`](../../docs/core_catalog/bindings/net.lm2#L22344)

  То же, что `pbuf_add_header`, но не проверяет, разрешено ли «header_size > 0». Это используется только для внутреннего использования, чтобы разрешить PBUF_REF для RX.

  **Форма вызова [`pbuf_add_header_force`](../../docs/core_catalog/bindings/net.lm2#L22344):**

  ```lm2
  net\lwip\pbuf_add_header_force(input_p input_header_size_increment)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pbuf.c:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-566)

  Источник: [pbuf.c:561](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L561) · [pbuf.h:289](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L289)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_f8a1dfc1fd2cd4bb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip: pbuf_add_header_force](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L289)

- [`net\pbuf_free_header`](../../docs/core_catalog/bindings/net.lm2#L22385)

  Аналогично pbuf_header(-size), но удаляет ссылку на заголовок pbufs для (размер >= p->len)

  **Результат:** новая голова, пбуф

  **Форма вызова [`pbuf_free_header`](../../docs/core_catalog/bindings/net.lm2#L22385):**

  ```lm2
  net\lwip\pbuf_free_header(input_q input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pbuf.c:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-676)

  Источник: [pbuf.c:666](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L666) · [pbuf.h:291](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L291)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_fa7f683291442755).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip: pbuf_free_header](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L291)

- [`net\pbuf_header`](../../docs/core_catalog/bindings/net.lm2#L22311)

  Настраивает pointer payload, чтобы скрыть или показать заголовки в payload.

  **Результат:** ненулевое значение в случае неудачи, ноль в случае успеха.

  **Форма вызова [`pbuf_header`](../../docs/core_catalog/bindings/net.lm2#L22311):**

  ```lm2
  net\lwip\pbuf_header(input_p input_header_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pbuf.c:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-651)

  Источник: [pbuf.c:630](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L630) · [pbuf.h:286](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L286)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_893076b6f59346b4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip: pbuf_header](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L286)

- [`net\pbuf_header_force`](../../docs/core_catalog/bindings/net.lm2#L22319)

  То же, что pbuf_header, но не проверяет, разрешено ли «header_size > 0». Это используется только для внутреннего использования, чтобы разрешить PBUF_REF для RX.

  **Форма вызова [`pbuf_header_force`](../../docs/core_catalog/bindings/net.lm2#L22319):**

  ```lm2
  net\lwip\pbuf_header_force(input_p input_header_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pbuf.c:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-661)

  Источник: [pbuf.c:656](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L656) · [pbuf.h:287](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L287)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_5c1d7fd536950af0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip: pbuf_header_force](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L287)

- [`net\pbuf_remove_header`](../../docs/core_catalog/bindings/net.lm2#L22358)

  Настраивает pointer payload, чтобы скрыть заголовки в payload.

  **Результат:** ненулевое значение в случае неудачи, ноль в случае успеха.

  **Форма вызова [`pbuf_remove_header`](../../docs/core_catalog/bindings/net.lm2#L22358):**

  ```lm2
  net\lwip\pbuf_remove_header(input_p input_header_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pbuf.c:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=ru#line-587)

  Источник: [pbuf.c:571](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L571) · [pbuf.h:290](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L290)

  [Полная справка](../../docs/core_catalog/bindings/help/control_extra_lwip.ru.md#method-capi_3ad1a9c7b5b5781c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: LwIP](https://ru.wikipedia.org/wiki/LwIP) · [Репозиторий: lwip: pbuf_remove_header](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L290)

### Тело запроса и multipart

Части multipart задают данные, имя поля и связанные заголовки тела запроса.

| Аргументы | Назначение и применение |
| --- | --- |
| `curl`, `easy`, `mime`, `part`, `subparts`, `form`, `httppost`, `last_post` | Easy/curl выбирает передачу; mime/form хранит multipart-тело, part — его часть. Formadd обновляет начало httppost и конец last_post; subparts вкладывает другое MIME-тело. |
| `data`, `datasize`, `filename`, `name`, `mimetype`, `encoding` | Data — содержимое части, datasize — его длина в байтах. Filedata читает файл filename; mime_filename задаёт имя файла для получателя. Name/mimetype/encoding задают имя поля, MIME type и кодирование. |
| `readfunc`, `seekfunc`, `freefunc`, `append`, `arg`, `varargs` | Data_cb получает callbacks чтения, перемещения и освобождения с общим arg. Formget передаёт сериализованные части callback append с arg. Varargs у formadd задаёт свойства добавляемой части. |
| `headers`, `take_ownership` | Headers — список заголовков части; take_ownership определяет, освобождает ли его MIME object. |

- [`net\curl_easy_perform`](../../docs/core_catalog/bindings/net.lm2#L3224)

  curl_easy_perform() — это внешний интерфейс, который выполняет блокирующую передачу, как было настроено ранее.

  **Фрагмент исходного примера:**

  ```c
  curl_easy_setopt(curl, CURLOPT_URL, "http://postit.example.com/moo.cgi");
  /* Now specify the POST data */
  curl_easy_setopt(curl, CURLOPT_POSTFIELDS, "name=daniel&project=curl");

  /* Perform the request, result gets the return code */
  result = curl_easy_perform(curl);
  /* Check for errors */
  if(result != CURLE_OK)
    fprintf(stderr, "curl_easy_perform() failed: %s\n",
            curl_easy_strerror(result));

  /* always cleanup */
  curl_easy_cleanup(curl);
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: curl; COPYING сохранён. Пример не запускался (NOT_RUN). Условия запуска: Собственный HTTP-адрес для POST: postit.example.com в исходнике является заполнителем.

  **Форма вызова [`curl_easy_perform`](../../docs/core_catalog/bindings/net.lm2#L3224):**

  ```lm2
  net\curl\curl_easy_perform(input_curl)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [easy.c:849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-849)

  Источник: [easy.c:845](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/easy.c#L845) · [easy.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/easy.h#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_e6f36bbff10761af).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_easy_perform](https://curl.se/libcurl/c/curl_easy_perform.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_formadd`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_d7429ac70a754f82)

  **Форма вызова `curl_formadd`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.; Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C — варианты исходников:** [formdata.c:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fformdata.c&lang=ru#line-615) · [formdata.c:850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fformdata.c&lang=ru#line-850)

  Источник: [curl.h:2662](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2662)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_d7429ac70a754f82).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_formadd](https://curl.se/libcurl/c/curl_formadd.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_formfree`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_ca5c02049f0b8508)

  curl_formfree() — это внешняя function, позволяющая освободить всю цепочку сообщений формы.

  **Форма вызова `curl_formfree`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C — варианты исходников:** [formdata.c:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fformdata.c&lang=ru#line-671) · [formdata.c:867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fformdata.c&lang=ru#line-867)

  Источник: [formdata.c:667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/formdata.c#L667) · [curl.h:2698](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2698)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_ca5c02049f0b8508).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_formfree](https://curl.se/libcurl/c/curl_formfree.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_formget`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_5d96da4dee86cf7b)

  curl_formget() Сериализуйте структуру curl_httppost. В случае успеха возвращает 0.

  **Форма вызова `curl_formget`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C — варианты исходников:** [formdata.c:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fformdata.c&lang=ru#line-633) · [formdata.c:858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fformdata.c&lang=ru#line-858)

  Источник: [formdata.c:626](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/formdata.c#L626) · [curl.h:2688](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2688)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_5d96da4dee86cf7b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_formget](https://curl.se/libcurl/c/curl_formget.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_mime_addpart`](../../docs/core_catalog/bindings/net.lm2#L3350)

  NAME curl_mime_addpart()

  **Форма вызова [`curl_mime_addpart`](../../docs/core_catalog/bindings/net.lm2#L3350):**

  ```lm2
  net\curl\curl_mime_addpart(input_mime)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [mime.c:1278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-1278) · [mime.c:2245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-2245)

  Источник: [mime.c:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/mime.c#L1277) · [curl.h:2482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2482)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_9b1e48e1140819a7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_mime_addpart](https://curl.se/libcurl/c/curl_mime_addpart.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_mime_data`](../../docs/core_catalog/bindings/net.lm2#L3051)

  NAME curl_mime_data()

  **Форма вызова [`curl_mime_data`](../../docs/core_catalog/bindings/net.lm2#L3051):**

  ```lm2
  net\curl\curl_mime_data(input_part input_data input_datasize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [mime.c:1337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-1337) · [mime.c:2279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-2279)

  Источник: [mime.c:1336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/mime.c#L1336) · [curl.h:2530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2530)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_6cc3058b3d13ee35).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_mime_data](https://curl.se/libcurl/c/curl_mime_data.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_mime_data_cb`](../../docs/core_catalog/bindings/net.lm2#L3072)

  NAME curl_mime_data_cb()

  **Форма вызова [`curl_mime_data_cb`](../../docs/core_catalog/bindings/net.lm2#L3072):**

  ```lm2
  net\curl\curl_mime_data_cb(input_part input_datasize input_readfunc input_seekfunc input_freefunc input_arg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [mime.c:1479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-1479) · [mime.c:2294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-2294)

  Источник: [mime.c:1478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/mime.c#L1478) · [curl.h:2550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2550)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_91ae41d0baab0760).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_mime_data_cb](https://curl.se/libcurl/c/curl_mime_data_cb.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_mime_encoder`](../../docs/core_catalog/bindings/net.lm2#L2993)

  NAME curl_mime_encoder()

  **Форма вызова [`curl_mime_encoder`](../../docs/core_catalog/bindings/net.lm2#L2993):**

  ```lm2
  net\curl\curl_mime_encoder(input_part input_encoding)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [mime.c:1438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-1438) · [mime.c:2272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-2272)

  Источник: [mime.c:1437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/mime.c#L1437) · [curl.h:2520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2520)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_930fa55d6f440a7f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_mime_encoder](https://curl.se/libcurl/c/curl_mime_encoder.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_mime_filedata`](../../docs/core_catalog/bindings/net.lm2#L3005)

  NAME curl_mime_filedata()

  **Форма вызова [`curl_mime_filedata`](../../docs/core_catalog/bindings/net.lm2#L3005):**

  ```lm2
  net\curl\curl_mime_filedata(input_part input_filename)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [mime.c:1364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-1364) · [mime.c:2287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-2287)

  Источник: [mime.c:1363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/mime.c#L1363) · [curl.h:2540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2540)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_09ee675dbb504652).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_mime_filedata](https://curl.se/libcurl/c/curl_mime_filedata.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_mime_filename`](../../docs/core_catalog/bindings/net.lm2#L3012)

  NAME curl_mime_filename()

  **Форма вызова [`curl_mime_filename`](../../docs/core_catalog/bindings/net.lm2#L3012):**

  ```lm2
  net\curl\curl_mime_filename(input_part input_filename)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [mime.c:1320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-1320) · [mime.c:2258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-2258)

  Источник: [mime.c:1319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/mime.c#L1319) · [curl.h:2501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2501)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_702a710aae35a2f4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_mime_filename](https://curl.se/libcurl/c/curl_mime_filename.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_mime_free`](../../docs/core_catalog/bindings/net.lm2#L3359)

  NAME curl_mime_free()

  **Форма вызова [`curl_mime_free`](../../docs/core_catalog/bindings/net.lm2#L3359):**

  ```lm2
  net\curl\curl_mime_free(input_mime)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [mime.c:1094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-1094) · [mime.c:2240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-2240)

  Источник: [mime.c:1093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/mime.c#L1093) · [curl.h:2473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2473)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_b481787d032f339a).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_mime_free](https://curl.se/libcurl/c/curl_mime_free.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_mime_headers`](../../docs/core_catalog/bindings/net.lm2#L3100)

  NAME curl_mime_headers()

  **Форма вызова [`curl_mime_headers`](../../docs/core_catalog/bindings/net.lm2#L3100):**

  ```lm2
  net\curl\curl_mime_headers(input_part input_headers input_take_ownership)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [mime.c:1461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-1461) · [mime.c:2316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-2316)

  Источник: [mime.c:1460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/mime.c#L1460) · [curl.h:2573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2573)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_830f31febd312f8f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_mime_headers](https://curl.se/libcurl/c/curl_mime_headers.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_mime_init`](../../docs/core_catalog/bindings/net.lm2#L3265)

  NAME curl_mime_init()

  **Форма вызова [`curl_mime_init`](../../docs/core_catalog/bindings/net.lm2#L3265):**

  ```lm2
  net\curl\curl_mime_init(input_easy)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [mime.c:1246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-1246) · [mime.c:2234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-2234)

  Источник: [mime.c:2233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/mime.c#L2233) · [curl.h:2463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2463)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_3632f1ce8af6a479).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_mime_init](https://curl.se/libcurl/c/curl_mime_init.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_mime_name`](../../docs/core_catalog/bindings/net.lm2#L3036)

  NAME curl_mime_name()

  **Форма вызова [`curl_mime_name`](../../docs/core_catalog/bindings/net.lm2#L3036):**

  ```lm2
  net\curl\curl_mime_name(input_part input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [mime.c:1303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-1303) · [mime.c:2251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-2251)

  Источник: [mime.c:1302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/mime.c#L1302) · [curl.h:2492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2492)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_e64a5792f2125256).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_mime_name](https://curl.se/libcurl/c/curl_mime_name.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_mime_subparts`](../../docs/core_catalog/bindings/net.lm2#L3085)

  NAME curl_mime_subparts()

  **Форма вызова [`curl_mime_subparts`](../../docs/core_catalog/bindings/net.lm2#L3085):**

  ```lm2
  net\curl\curl_mime_subparts(input_part input_subparts)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [mime.c:1553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-1553) · [mime.c:2309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-2309)

  Источник: [curl.h:2564](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2564) · [curl.h:2571](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2571)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_af47510b16345f1c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_mime_subparts](https://curl.se/libcurl/c/curl_mime_subparts.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_mime_type`](../../docs/core_catalog/bindings/net.lm2#L3024)

  NAME curl_mime_type()

  **Форма вызова [`curl_mime_type`](../../docs/core_catalog/bindings/net.lm2#L3024):**

  ```lm2
  net\curl\curl_mime_type(input_part input_mimetype)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [mime.c:1412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-1412) · [mime.c:2265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=ru#line-2265)

  Источник: [mime.c:1411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/mime.c#L1411) · [curl.h:2511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2511)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_09eb18e37e6575a5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_mime_type](https://curl.se/libcurl/c/curl_mime_type.html) · [Репозиторий: curl](https://github.com/curl/curl)

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

`p` — адрес памяти, которую вернула выделяющая память функция libcurl; curl_free освобождает этот участок.

- [`net\curl_free`](../../docs/core_catalog/bindings/net.lm2#L3203)

  NAME curl_free()

  **Форма вызова [`curl_free`](../../docs/core_catalog/bindings/net.lm2#L3203):**

  ```lm2
  net\curl\curl_free(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [escape.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fescape.c&lang=ru#line-339)

  Источник: [escape.c:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/escape.c#L336) · [curl.h:2756](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2756)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_570104005b07b024).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_free](https://curl.se/libcurl/c/curl_free.html) · [Репозиторий: curl](https://github.com/curl/curl)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

| Аргументы | Назначение и применение |
| --- | --- |
| `flags`, `m`, `f`, `r`, `s`, `c` | Flags выбирает глобальные подсистемы. Init_mem получает callbacks malloc/free/realloc/strdup/calloc в m/f/r/s/c. |
| `id`, `name`, `avail` | Sslset выбирает TLS backend по id или name; avail возвращает список доступных backends. |
| `config`, `stamp` | Config задаёт категории трассировки. Stamp указывает версию структуры сведений, запрашиваемой через version_info. |

- [`net\curl_global_cleanup`](../../docs/core_catalog/bindings/net.lm2#L3193)

  NAME curl_global_cleanup()

  **Фрагмент исходного примера:**

  ```c
                curl_easy_strerror(result));

      /* always cleanup */
      curl_easy_cleanup(curl);
    }
    curl_global_cleanup();
    return (int)result;
  }
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: curl; COPYING сохранён. Пример не запускался (NOT_RUN). Условия запуска: Собственный HTTP-адрес для POST: postit.example.com в исходнике является заполнителем.

  **Форма вызова [`curl_global_cleanup`](../../docs/core_catalog/bindings/net.lm2#L3193):**

  ```lm2
  net\curl\curl_global_cleanup()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [easy.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-289)

  Источник: [easy.c:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/easy.c#L286) · [curl.h:2799](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2799)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_393d7668044fb391).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_global_cleanup](https://curl.se/libcurl/c/curl_global_cleanup.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_global_init`](../../docs/core_catalog/bindings/net.lm2#L2340)

  NAME curl_global_init()

  **Фрагмент исходного примера:**

  ```c
  {
    CURL *curl;
    CURLcode result;

    /* In Windows, this inits the Winsock stuff */
    result = curl_global_init(CURL_GLOBAL_ALL);
    if(result != CURLE_OK)
      return (int)result;

    /* get a curl handle */
    curl = curl_easy_init();
    if(curl) {
      /* First set the URL that is about to receive our POST. This URL can
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: curl; COPYING сохранён. Пример не запускался (NOT_RUN). Условия запуска: Собственный HTTP-адрес для POST: postit.example.com в исходнике является заполнителем.

  **Форма вызова [`curl_global_init`](../../docs/core_catalog/bindings/net.lm2#L2340):**

  ```lm2
  net\curl\curl_global_init(input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [easy.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-233)

  Источник: [easy.c:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/easy.c#L229) · [curl.h:2766](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2766)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_0f3b55fc07f96b64).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_global_init](https://curl.se/libcurl/c/curl_global_init.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_global_init_mem`](../../docs/core_catalog/bindings/net.lm2#L2476)

  NAME curl_global_init_mem()

  **Форма вызова [`curl_global_init_mem`](../../docs/core_catalog/bindings/net.lm2#L2476):**

  ```lm2
  net\curl\curl_global_init_mem(input_flags input_m input_f input_r input_s input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [easy.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-249)

  Источник: [easy.c:245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/easy.c#L245) · [curl.h:2779](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2779)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_963668ef3b257294).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_global_init_mem](https://curl.se/libcurl/c/curl_global_init_mem.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_global_sslset`](../../docs/core_catalog/bindings/net.lm2#L2455)

  curl_global_sslset() глобально инициализирует используемый бэкэнд SSL.

  **Форма вызова [`curl_global_sslset`](../../docs/core_catalog/bindings/net.lm2#L2455):**

  ```lm2
  net\curl\curl_global_sslset(input_id input_name input_avail)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [easy.c:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-350)

  Источник: [easy.c:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/easy.c#L347) · [curl.h:2867](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2867)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_a4f0df4269109bcd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_global_sslset](https://curl.se/libcurl/c/curl_global_sslset.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_global_trace`](../../docs/core_catalog/bindings/net.lm2#L2098)

  NAME curl_global_trace()

  **Форма вызова [`curl_global_trace`](../../docs/core_catalog/bindings/net.lm2#L2098):**

  ```lm2
  net\curl\curl_global_trace(input_config)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [easy.c:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=ru#line-330)

  Источник: [easy.c:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/easy.c#L327) · [curl.h:2809](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2809)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_9b1e58ae188d4e29).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_global_trace](https://curl.se/libcurl/c/curl_global_trace.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_version`](../../docs/core_catalog/bindings/net.lm2#L3185)

  NAME curl_version()

  **Форма вызова [`curl_version`](../../docs/core_catalog/bindings/net.lm2#L3185):**

  ```lm2
  net\curl\curl_version()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [version.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fversion.c&lang=ru#line-140)

  Источник: [version.c:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/version.c#L130) · [curl.h:2710](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2710)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_73b66e32017748d9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_version](https://curl.se/libcurl/c/curl_version.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_version_info`](../../docs/core_catalog/bindings/net.lm2#L2066)

  NAME curl_version_info()

  **Форма вызова [`curl_version_info`](../../docs/core_catalog/bindings/net.lm2#L2066):**

  ```lm2
  net\curl\curl_version_info(input_stamp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [version.c:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fversion.c&lang=ru#line-574)

  Источник: [curl.h:3241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L3241) · [curl.h:3249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L3249)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_8de366afb6fc7876).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_version_info](https://curl.se/libcurl/c/curl_version_info.html) · [Репозиторий: curl](https://github.com/curl/curl)

### Несколько передач: multi

Multi объединяет передачи и сообщает, когда им требуется сокет, таймер или обработка завершения.

| Аргументы | Назначение и применение |
| --- | --- |
| `m`, `curl`, `option`, `varargs`, `info`, `pvalue`, `notification`, `error` | M управляет набором easy handles curl. Option выбирает вход setopt; info выбирает показатель, записываемый в pvalue. Notification выбирает уведомления; error — код ошибки. |
| `sockfd`, `sockp`, `s`, `ev_bitmask` | Assign связывает sockp с сокетом sockfd. Socket_action получает сокет s и маску готовности ev_bitmask. |
| `read_fd_set`, `write_fd_set`, `exc_fd_set`, `max_fd`, `running_handles`, `msgs_in_queue` | Fdset заполняет наборы ожидания и max_fd. Running_handles получает число незавершённых передач; msgs_in_queue — число оставшихся сообщений после info_read. |
| `extra_fds`, `extra_nfds`, `timeout_ms`, `ret` | Poll/wait учитывает extra_nfds дополнительных дескрипторов extra_fds, ждёт до timeout_ms миллисекунд и возвращает число готовых через ret. Multi_timeout записывает рекомендованное ожидание в timeout_ms. |
| `ufds`, `size`, `fd_count` | Waitfds заполняет массив ufds ёмкостью size элементов; fd_count сообщает число требуемых дескрипторов. |

- [`net\curl_multi_add_handle`](../../docs/core_catalog/bindings/net.lm2#L2538)

  Имя: curl_multi_add_handle()

  **Результат:** type CURLMcode, общий код нескольких ошибок.

  **Фрагмент исходного примера:**

  ```c
  /* init a multi stack */
  multi = curl_multi_init();
  if(multi) {

    /* add the individual transfers */
    curl_multi_add_handle(multi, curl);

    do {
      CURLMcode mresult = curl_multi_perform(multi, &still_running);

      if(!mresult)
        /* wait for activity, timeout or "nothing" */
        mresult = curl_multi_poll(multi, NULL, 0, 1000, NULL);
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: curl; COPYING сохранён. Пример не запускался (NOT_RUN). Условия запуска: Доступный сервер по URL, указанному в исходнике; для HTTPS — набор доверенных сертификатов CA.

  **Форма вызова [`curl_multi_add_handle`](../../docs/core_catalog/bindings/net.lm2#L2538):**

  ```lm2
  net\curl\curl_multi_add_handle(input_m input_curl)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [multi.c:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-573)

  Источник: [multi.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L128) · [multi.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L135)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_6221abd410beecac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_add_handle](https://curl.se/libcurl/c/curl_multi_add_handle.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_multi_assign`](../../docs/core_catalog/bindings/net.lm2#L2524)

  Имя: curl_multi_assign()

  **Результат:** error code CURLM.

  **Форма вызова [`curl_multi_assign`](../../docs/core_catalog/bindings/net.lm2#L2524):**

  ```lm2
  net\curl\curl_multi_assign(input_m input_sockfd input_sockp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [multi.c:3835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-3835)

  Источник: [multi.h:441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L441) · [multi.h:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L450)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_cb05bf14aa944f2f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_assign](https://curl.se/libcurl/c/curl_multi_assign.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_multi_cleanup`](../../docs/core_catalog/bindings/net.lm2#L3277)

  Имя: curl_multi_cleanup()

  **Результат:** type CURLMcode, общий код нескольких ошибок.

  **Фрагмент исходного примера:**

  ```c

      } while(still_running);

      curl_multi_remove_handle(multi, curl);

      curl_multi_cleanup(multi);
    }

    curl_easy_cleanup(curl);
  }

  curl_global_cleanup();

  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: curl; COPYING сохранён. Пример не запускался (NOT_RUN). Условия запуска: Доступный сервер по URL, указанному в исходнике; для HTTPS — набор доверенных сертификатов CA.

  **Форма вызова [`curl_multi_cleanup`](../../docs/core_catalog/bindings/net.lm2#L3277):**

  ```lm2
  net\curl\curl_multi_cleanup(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [multi.c:2984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-2984)

  Источник: [multi.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L219) · [multi.h:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L229)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_2b628589caaae459).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_cleanup](https://curl.se/libcurl/c/curl_multi_cleanup.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_multi_fdset`](../../docs/core_catalog/bindings/net.lm2#L2566)

  Имя: curl_multi_fdset()

  **Результат:** type CURLMcode, общий код нескольких ошибок.

  **Форма вызова [`curl_multi_fdset`](../../docs/core_catalog/bindings/net.lm2#L2566):**

  ```lm2
  net\curl\curl_multi_fdset(input_m input_read_fd_set input_write_fd_set input_exc_fd_set input_max_fd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [multi.c:1240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-1240)

  Источник: [multi.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L148) · [multi.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L157)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_6894d80b99b9bf51).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_fdset](https://curl.se/libcurl/c/curl_multi_fdset.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_multi_get_handles`](../../docs/core_catalog/bindings/net.lm2#L3295)

  Имя: curl_multi_get_handles()

  **Результат:** NULL при ошибке; иначе — pointer типа CURL ** на array.

  **Форма вызова [`curl_multi_get_handles`](../../docs/core_catalog/bindings/net.lm2#L3295):**

  ```lm2
  net\curl\curl_multi_get_handles(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [multi.c:3916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-3916)

  Источник: [multi.h:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L453) · [multi.h:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L463)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_8a04cab82b5f6cf5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_get_handles](https://curl.se/libcurl/c/curl_multi_get_handles.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_multi_get_offt`](../../docs/core_catalog/bindings/net.lm2#L2492)

  Имя: curl_multi_get_offt()

  **Результат:** CULRM_OK или ошибка, когда значение невозможно получить.

  **Форма вызова [`curl_multi_get_offt`](../../docs/core_catalog/bindings/net.lm2#L2492):**

  ```lm2
  net\curl\curl_multi_get_offt(input_m input_info input_pvalue)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [multi.c:3946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-3946)

  Источник: [multi.h:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L485) · [multi.h:492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L492)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_76cacf19caab702f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_get_offt](https://curl.se/libcurl/c/curl_multi_get_offt.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_multi_info_read`](../../docs/core_catalog/bindings/net.lm2#L2581)

  Имя: curl_multi_info_read()

  **Результат:** pointer на заполненную структуру или NULL, если она не удалась или структуры закончились. Он также записывает количество сообщений, оставшихся в queue (после этого чтения) в виде integer, на которое указывает второй argument.

  **Форма вызова [`curl_multi_info_read`](../../docs/core_catalog/bindings/net.lm2#L2581):**

  ```lm2
  net\curl\curl_multi_info_read(input_m input_msgs_in_queue)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [multi.c:3094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-3094)

  Источник: [multi.c:3087](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/multi.c#L3087) · [multi.h:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L231)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_4f4cb555673f7a53).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_info_read](https://curl.se/libcurl/c/curl_multi_info_read.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_multi_init`](../../docs/core_catalog/bindings/net.lm2#L3159)

  Имя: curl_multi_init()

  **Результат:** новый handle CURLM для использования во всех function 'curl_multi'.

  **Фрагмент исходного примера:**

  ```c

  /* set the options (I left out a few, you get the point anyway) */
  curl_easy_setopt(curl, CURLOPT_URL, "https://www.example.com/");

  /* init a multi stack */
  multi = curl_multi_init();
  if(multi) {

    /* add the individual transfers */
    curl_multi_add_handle(multi, curl);

    do {
      CURLMcode mresult = curl_multi_perform(multi, &still_running);
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: curl; COPYING сохранён. Пример не запускался (NOT_RUN). Условия запуска: Доступный сервер по URL, указанному в исходнике; для HTTPS — набор доверенных сертификатов CA.

  **Форма вызова [`curl_multi_init`](../../docs/core_catalog/bindings/net.lm2#L3159):**

  ```lm2
  net\curl\curl_multi_init()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [multi.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-377)

  Источник: [multi.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L119) · [multi.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L126)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_75f95689eb694736).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_init](https://curl.se/libcurl/c/curl_multi_init.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_multi_notify_disable`](../../docs/core_catalog/bindings/net.lm2#L2670)

  **Форма вызова [`curl_multi_notify_disable`](../../docs/core_catalog/bindings/net.lm2#L2670):**

  ```lm2
  net\curl\curl_multi_notify_disable(input_m input_notification)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [multi.c:4226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-4226)

  Источник: [multi.h:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L551)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_cbe9e8522921dcf7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_notify_disable](https://curl.se/libcurl/c/curl_multi_notify_disable.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_multi_notify_enable`](../../docs/core_catalog/bindings/net.lm2#L2676)

  **Форма вызова [`curl_multi_notify_enable`](../../docs/core_catalog/bindings/net.lm2#L2676):**

  ```lm2
  net\curl\curl_multi_notify_enable(input_m input_notification)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [multi.c:4214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-4214)

  Источник: [multi.h:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L554)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_c0f53e28574d6bb9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_notify_enable](https://curl.se/libcurl/c/curl_multi_notify_enable.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_multi_perform`](../../docs/core_catalog/bindings/net.lm2#L2595)

  Имя: curl_multi_perform()

  **Результат:** type CURLMcode, общий код нескольких ошибок. *обратите внимание*, что это возвращает только ошибки и т.д., касающиеся всего мультистека. Проблемы при отдельных передачах все равно могли возникнуть, даже если возвращается OK.

  **Фрагмент исходного примера:**

  ```c

  /* add the individual transfers */
  curl_multi_add_handle(multi, curl);

  do {
    CURLMcode mresult = curl_multi_perform(multi, &still_running);

    if(!mresult)
      /* wait for activity, timeout or "nothing" */
      mresult = curl_multi_poll(multi, NULL, 0, 1000, NULL);

    if(mresult) {
      fprintf(stderr, "curl_multi_poll() failed, code %d.\n",
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: curl; COPYING сохранён. Пример не запускался (NOT_RUN). Условия запуска: Доступный сервер по URL, указанному в исходнике; для HTTPS — набор доверенных сертификатов CA.

  **Форма вызова [`curl_multi_perform`](../../docs/core_catalog/bindings/net.lm2#L2595):**

  ```lm2
  net\curl\curl_multi_perform(input_m input_running_handles)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [multi.c:2972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-2972)

  Источник: [multi.h:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L200) · [multi.h:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L216)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_eaefb387b512de84).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_perform](https://curl.se/libcurl/c/curl_multi_perform.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_multi_poll`](../../docs/core_catalog/bindings/net.lm2#L2647)

  Имя: curl_multi_poll()

  **Результат:** type CURLMcode, общий код нескольких ошибок.

  **Фрагмент исходного примера:**

  ```c
  do {
    CURLMcode mresult = curl_multi_perform(multi, &still_running);

    if(!mresult)
      /* wait for activity, timeout or "nothing" */
      mresult = curl_multi_poll(multi, NULL, 0, 1000, NULL);

    if(mresult) {
      fprintf(stderr, "curl_multi_poll() failed, code %d.\n",
              (int)mresult);
      break;
    }

  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: curl; COPYING сохранён. Пример не запускался (NOT_RUN). Условия запуска: Доступный сервер по URL, указанному в исходнике; для HTTPS — набор доверенных сертификатов CA.

  **Форма вызова [`curl_multi_poll`](../../docs/core_catalog/bindings/net.lm2#L2647):**

  ```lm2
  net\curl\curl_multi_poll(input_m input_extra_fds input_extra_nfds input_timeout_ms input_ret)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [multi.c:1660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-1660)

  Источник: [multi.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L177) · [multi.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L185)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_d0627e579b718477).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_poll](https://curl.se/libcurl/c/curl_multi_poll.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_multi_remove_handle`](../../docs/core_catalog/bindings/net.lm2#L2546)

  Имя: curl_multi_remove_handle()

  **Результат:** type CURLMcode, общий код нескольких ошибок.

  **Фрагмент исходного примера:**

  ```c
          break;
        }

      } while(still_running);

      curl_multi_remove_handle(multi, curl);

      curl_multi_cleanup(multi);
    }

    curl_easy_cleanup(curl);
  }

  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: curl; COPYING сохранён. Пример не запускался (NOT_RUN). Условия запуска: Доступный сервер по URL, указанному в исходнике; для HTTPS — набор доверенных сертификатов CA.

  **Форма вызова [`curl_multi_remove_handle`](../../docs/core_catalog/bindings/net.lm2#L2546):**

  ```lm2
  net\curl\curl_multi_remove_handle(input_m input_curl)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [multi.c:884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-884)

  Источник: [multi.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L138) · [multi.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L145)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_834406933edd29b2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_remove_handle](https://curl.se/libcurl/c/curl_multi_remove_handle.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_multi_setopt`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_e68ae901e3f85f95)

  Имя: curl_multi_setopt()

  **Результат:** error code CURLM.

  **Форма вызова `curl_multi_setopt`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [multi.c:3330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-3330)

  Источник: [multi.h:431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L431) · [multi.h:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L438)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_e68ae901e3f85f95).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_setopt](https://curl.se/libcurl/c/curl_multi_setopt.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_multi_socket`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_dcd9e803d8780000)

  мы определяем curl_multi_socket() в общедоступном заголовке multi.h

  **Форма вызова `curl_multi_socket`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [multi.c:3464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-3464)

  Источник: [multi.c:3461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/multi.c#L3461) · [multi.h:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L317)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_dcd9e803d8780000).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_socket](https://curl.se/libcurl/c/curl_multi_socket.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_multi_socket_action`](../../docs/core_catalog/bindings/net.lm2#L2508)

  **Форма вызова [`curl_multi_socket_action`](../../docs/core_catalog/bindings/net.lm2#L2508):**

  ```lm2
  net\curl\curl_multi_socket_action(input_m input_s input_ev_bitmask input_running_handles)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [multi.c:3476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-3476)

  Источник: [multi.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L319)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_522636ed3c383508).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_socket_action](https://curl.se/libcurl/c/curl_multi_socket_action.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_multi_socket_all`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_2f751f4889c267db)

  **Форма вызова `curl_multi_socket_all`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [multi.c:3489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-3489)

  Источник: [multi.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L325)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_2f751f4889c267db).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_socket_all](https://curl.se/libcurl/c/curl_multi_socket_all.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_multi_strerror`](../../docs/core_catalog/bindings/net.lm2#L1881)

  Имя: curl_multi_strerror()

  **Результат:** pointer на сообщение об ошибке, завершающееся нулем.

  **Форма вызова [`curl_multi_strerror`](../../docs/core_catalog/bindings/net.lm2#L1881):**

  ```lm2
  net\curl\curl_multi_strerror(input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [strerror.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fstrerror.c&lang=ru#line-326)

  Источник: [multi.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L262) · [multi.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L271)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_27f1032fcae3c447).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_strerror](https://curl.se/libcurl/c/curl_multi_strerror.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_multi_timeout`](../../docs/core_catalog/bindings/net.lm2#L2609)

  Имя: curl_multi_timeout()

  **Результат:** error code CURLM.

  **Форма вызова [`curl_multi_timeout`](../../docs/core_catalog/bindings/net.lm2#L2609):**

  ```lm2
  net\curl\curl_multi_timeout(input_m input_timeout_ms)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [multi.c:3562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-3562)

  Источник: [multi.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L334) · [multi.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L343)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_5ce1f93c1fee37d8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_timeout](https://curl.se/libcurl/c/curl_multi_timeout.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_multi_wait`](../../docs/core_catalog/bindings/net.lm2#L2658)

  Имя: curl_multi_wait()

  **Результат:** type CURLMcode, общий код нескольких ошибок.

  **Форма вызова [`curl_multi_wait`](../../docs/core_catalog/bindings/net.lm2#L2658):**

  ```lm2
  net\curl\curl_multi_wait(input_m input_extra_fds input_extra_nfds input_timeout_ms input_ret)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [multi.c:1644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-1644)

  Источник: [multi.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L163) · [multi.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L171)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_ba9e42482d3e61cd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_wait](https://curl.se/libcurl/c/curl_multi_wait.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_multi_waitfds`](../../docs/core_catalog/bindings/net.lm2#L2627)

  Имя: curl_multi_waitfds()

  **Результат:** type CURLMcode, общий код нескольких ошибок.

  **Форма вызова [`curl_multi_waitfds`](../../docs/core_catalog/bindings/net.lm2#L2627):**

  ```lm2
  net\curl\curl_multi_waitfds(input_m input_ufds input_size input_fd_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [multi.c:1295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-1295)

  Источник: [multi.h:522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L522) · [multi.h:531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L531)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_b5834e5ab3ef66e6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_waitfds](https://curl.se/libcurl/c/curl_multi_waitfds.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_multi_wakeup`](../../docs/core_catalog/bindings/net.lm2#L3284)

  Имя: curl_multi_wakeup()

  **Результат:** type CURLMcode, общий код нескольких ошибок.

  **Форма вызова [`curl_multi_wakeup`](../../docs/core_catalog/bindings/net.lm2#L3284):**

  ```lm2
  net\curl\curl_multi_wakeup(input_m)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [multi.c:1676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=ru#line-1676)

  Источник: [multi.h:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L191) · [multi.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L198)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_469c91b150b07d33).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_multi_wakeup](https://curl.se/libcurl/c/curl_multi_wakeup.html) · [Репозиторий: curl](https://github.com/curl/curl)

### Общие данные передач

Объект share объединяет выбранные данные между передачами и задаёт обработчики их блокировки.

`sh`, `option`, `varargs`, `error` — Sh хранит общие данные передач. Option выбирает вид общих данных либо callback синхронизации и определяет дополнительный аргумент. Error задаёт код для текстового описания.

- [`net\curl_share_cleanup`](../../docs/core_catalog/bindings/net.lm2#L3305)

  **Форма вызова [`curl_share_cleanup`](../../docs/core_catalog/bindings/net.lm2#L3305):**

  ```lm2
  net\curl\curl_share_cleanup(input_sh)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [curl_share.c:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fcurl_share.c&lang=ru#line-359)

  Источник: [curl.h:3111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L3111)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_688125b227f6fc79).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_share_cleanup](https://curl.se/libcurl/c/curl_share_cleanup.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_share_init`](../../docs/core_catalog/bindings/net.lm2#L3167)

  **Форма вызова [`curl_share_init`](../../docs/core_catalog/bindings/net.lm2#L3167):**

  ```lm2
  net\curl\curl_share_init()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [curl_share.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fcurl_share.c&lang=ru#line-71)

  Источник: [curl.h:3109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L3109)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_d160282d49209f43).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_share_init](https://curl.se/libcurl/c/curl_share_init.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_share_setopt`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_81698f100422a8a8)

  **Форма вызова `curl_share_setopt`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [curl_share.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fcurl_share.c&lang=ru#line-194)

  Источник: [curl.h:3110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L3110)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_81698f100422a8a8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_share_setopt](https://curl.se/libcurl/c/curl_share_setopt.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_share_strerror`](../../docs/core_catalog/bindings/net.lm2#L1942)

  NAME curl_share_strerror()

  **Форма вызова [`curl_share_strerror`](../../docs/core_catalog/bindings/net.lm2#L1942):**

  ```lm2
  net\curl\curl_share_strerror(input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [strerror.c:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fstrerror.c&lang=ru#line-385)

  Источник: [curl.h:3262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L3262) · [curl.h:3271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L3271)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_1696662a194137b0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_share_strerror](https://curl.se/libcurl/c/curl_share_strerror.html) · [Репозиторий: curl](https://github.com/curl/curl)

### Передача и приём данных

Операции передают очередной блок или сообщают о полученных данных; результат учитывают вместе с длиной передачи.

| Аргументы | Назначение и применение |
| --- | --- |
| `curl`, `buffer`, `buffer_arg`, `buflen`, `recv`, `sent`, `metap` | Curl — соединение WebSocket. Recv заполняет buffer и возвращает число байтов через recv, метаданные frame — через metap. Send читает buflen байтов buffer_arg и возвращает sent. |
| `flags`, `fragsize`, `frame_len` | Flags задаёт тип frame и режим отправки. При CURLWS_OFFSET fragsize объявляет полный размер frame, передаваемого частями; frame_len задаёт размер payload для start_frame. Размеры измеряются в байтах. |

- [`net\curl_ws_meta`](../../docs/core_catalog/bindings/net.lm2#L3240)

  bit для bitmask CURLOPT_WS_OPTIONS:

  **Форма вызова [`curl_ws_meta`](../../docs/core_catalog/bindings/net.lm2#L3240):**

  ```lm2
  net\curl\curl_ws_meta(input_curl)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [ws.c:1948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fws.c&lang=ru#line-1948) · [ws.c:2060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fws.c&lang=ru#line-2060)

  Источник: [websockets.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/websockets.h#L88) · [websockets.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/websockets.h#L92)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_c968663621a573d8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_ws_meta](https://curl.se/libcurl/c/curl_ws_meta.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_ws_recv`](../../docs/core_catalog/bindings/net.lm2#L2855)

  NAME curl_ws_recv()

  **Форма вызова [`curl_ws_recv`](../../docs/core_catalog/bindings/net.lm2#L2855):**

  ```lm2
  net\curl\curl_ws_recv(input_curl input_buffer input_buflen input_recv input_metap)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [ws.c:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fws.c&lang=ru#line-1596) · [ws.c:2034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fws.c&lang=ru#line-2034)

  Источник: [websockets.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/websockets.h#L47) · [websockets.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/websockets.h#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_7269e28ba48a2bf5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_ws_recv](https://curl.se/libcurl/c/curl_ws_recv.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_ws_send`](../../docs/core_catalog/bindings/net.lm2#L2806)

  NAME curl_ws_send()

  **Форма вызова [`curl_ws_send`](../../docs/core_catalog/bindings/net.lm2#L2806):**

  ```lm2
  net\curl\curl_ws_send(input_curl input_buffer_arg input_buflen input_sent input_fragsize input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [ws.c:1855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fws.c&lang=ru#line-1855) · [ws.c:2046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fws.c&lang=ru#line-2046)

  Источник: [websockets.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/websockets.h#L62) · [websockets.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/websockets.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_bf206ba5de51853b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_ws_send](https://curl.se/libcurl/c/curl_ws_send.html) · [Репозиторий: curl](https://github.com/curl/curl)

- [`net\curl_ws_start_frame`](../../docs/core_catalog/bindings/net.lm2#L2885)

  NAME curl_ws_start_frame()

  **Форма вызова [`curl_ws_start_frame`](../../docs/core_catalog/bindings/net.lm2#L2885):**

  ```lm2
  net\curl\curl_ws_start_frame(input_curl input_flags input_frame_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [ws.c:1963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fws.c&lang=ru#line-1963) · [ws.c:2066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fws.c&lang=ru#line-2066)

  Источник: [websockets.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/websockets.h#L75) · [websockets.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/websockets.h#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/base_curl.ru.md#method-capi_9583a41df0c18242).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: CURL](https://ru.wikipedia.org/wiki/CURL) · [Документация: curl_ws_start_frame](https://curl.se/libcurl/c/curl_ws_start_frame.html) · [Репозиторий: curl](https://github.com/curl/curl)

[Все группы операторов](../operators.ru.md) · [Сетевые операции](net.ru.md)
