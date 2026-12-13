# Сертификаты

Сертификаты — библиотека Mbed TLS.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `crypto\certificate`.

Сертификат связывает открытый ключ с описанием владельца и подписью выдавшей стороны. Обычная последовательность: разобрать сертификаты, задать доверенные корни и проверить цепочку; создание сертификата использует отдельный контекст записи.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L526) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |

## Содержание

- [Чтение и разбор сертификатов](#purpose-parsing)
- [Проверка цепочки и подписи](#purpose-verification)
- [Создание и запись сертификатов](#purpose-writing)
- [Поля, расширения и ресурсы](#purpose-properties)

<a id="purpose-parsing"></a>
## Чтение и разбор сертификатов

Разбор превращает PEM или DER в поля сертификата и связанные записи цепочки.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `chain`, `csr`, `ctx` | Целевая цепочка сертификатов/CRL, запрос `csr` или настроенное состояние записи сертификата/`csr`. |
| `buf`, `buflen`, `size` | При parse `buf` содержит входной DER/PEM, `buflen` — его длина; для PEM учитывается завершающий NUL. При write `buf` — выход ёмкостью `size` байт; DER записывается в конец буфера. |
| `path` | Путь файла или каталога, из которого читаются сертификаты. |
| `make_copy`, `cb`, `p_ctx` | Режим копирования DER и callback расширений с пользовательским контекстом. При разборе без копии исходные байты должны жить вместе с разобранным объектом. |
| `f_rng`, `p_rng` | Генератор случайных байт и его состояние для подписи записываемого объекта. |
| `cn`, `dst` | Текст IP-адреса для `parse_cn_inet_pton`; `dst` получает 4 байта IPv4 или 16 байт IPv6 и должен вмещать 16 байт. |

- [`crypto\certificate\mbedtls_x509_crl_parse`](../../docs/core_catalog/bindings/crypto.lm2#L1037)

  Проанализируйте один или несколько CRL и добавьте их в связанный список.

  **Результат:** 0 в случае успеха или конкретный error code X509 или PEM.

  **Форма вызова [`mbedtls_x509_crl_parse`](../../docs/core_catalog/bindings/crypto.lm2#L1037):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crl_parse(input_chain input_buf input_buflen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Проанализируйте один или несколько CRL и добавьте их в связанный список.

  Примечание. Несколько CRL принимаются только при использовании format PEM.

  Примечание. Если #MBEDTLS_USE_PSA_CRYPTO включен, криптоподсистема PSA должна быть инициализирована путем вызова psa_crypto_init() перед вызовом этой function.

  </details>

  **Реализация C:** [x509_crl.c:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crl.c&lang=ru#line-505)

  Источник: [x509_crl.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crl.c&lang=ru#line-502) · [x509_crl.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crl.h&lang=ru#line-111) · [Адаптер LMX: crypto.lm2:1026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1026)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0d14d1fdf19ffc4e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_crl_parse_der`](../../docs/core_catalog/bindings/crypto.lm2#L1046)

  Разберите CRL в кодировке DER и добавьте его в связанный список.

  **Результат:** 0 в случае успеха или конкретный error code X509 или PEM.

  **Форма вызова [`mbedtls_x509_crl_parse_der`](../../docs/core_catalog/bindings/crypto.lm2#L1046):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crl_parse_der(input_chain input_buf input_buflen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Проанализируйте один CRL в format DER и добавьте его в связанный список.

  Примечание. Если #MBEDTLS_USE_PSA_CRYPTO включен, криптоподсистема PSA должна быть инициализирована путем вызова psa_crypto_init() перед вызовом этой function.

  </details>

  **Реализация C:** [x509_crl.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crl.c&lang=ru#line-283)

  Источник: [x509_crl.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crl.c&lang=ru#line-280) · [x509_crl.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crl.h&lang=ru#line-95) · [Адаптер LMX: crypto.lm2:1026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1026)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c6bc1fc6a3b6ba75).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_crl_parse_file`](../../docs/core_catalog/bindings/crypto.lm2#L1021)

  Загрузите один или несколько CRL и добавьте их в связанный список.

  **Результат:** 0 в случае успеха или конкретный error code X509 или PEM.

  **Форма вызова [`mbedtls_x509_crl_parse_file`](../../docs/core_catalog/bindings/crypto.lm2#L1021):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crl_parse_file(input_chain input_path)
  ```

  <a id="worked-capi_f0c7221f1541f815"></a>
  **Пример на LMX · `mbedtls_x509_crl_parse_file`**

  Проверим, успешно ли завершился вызов `mbedtls_x509_crl_parse_file`.

  ```lm2
  int: status := crypto\certificate\mbedtls\mbedtls_x509_crl_parse_file(chain path)
  int: succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Загрузите один или несколько CRL и добавьте их в связанный список.

  Примечание. Несколько CRL принимаются только при использовании format PEM.

  Примечание. Если #MBEDTLS_USE_PSA_CRYPTO включен, криптоподсистема PSA должна быть инициализирована путем вызова psa_crypto_init() перед вызовом этой function.

  </details>

  **Реализация C:** [x509_crl.c:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crl.c&lang=ru#line-567)

  Источник: [x509_crl.c:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crl.c&lang=ru#line-564) · [x509_crl.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crl.h&lang=ru#line-130) · [Адаптер LMX: crypto.lm2:1012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1012)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f0c7221f1541f815).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_crt_parse`](../../docs/core_catalog/bindings/crypto.lm2#L1093)

  Проанализируйте один сертификат в кодировке DER или один или несколько составных сертификатов в кодировке PEM и добавьте их в связанный список.

  **Результат:** `0`, если все сертификаты были проанализированы успешно.
  (Положительное) количество сертификатов, которые не удалось проанализировать, если анализ был частично успешным (см. выше).
  В противном случае отрицательный error code X509 или PEM.

  **Форма вызова [`mbedtls_x509_crt_parse`](../../docs/core_catalog/bindings/crypto.lm2#L1093):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_parse(input_chain input_buf input_buflen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Для CRTs в кодировке PEM function разрешает анализ:
  если хотя бы один сертификат может быть проанализирован, function возвращает количество сертификатов, анализ которых не удался (следовательно, `0`, если все сертификаты были проанализированы успешно).
  Если ни один сертификат не удалось проанализировать, function возвращает первую (отрицательную) ошибку, обнаруженную во время анализа.

  Сертификаты, закодированные PEM, могут чередоваться с другими данными, такими как удобочитаемые описания их содержимого, при условии, что сертификаты заключены в специальные для PEM разделители '-----{BEGIN/END} CERTIFICATE-----'.

  Проанализируйте один или несколько сертификатов PEM из buffer и добавьте их в связанный список.

  Примечание. Если #MBEDTLS_USE_PSA_CRYPTO включен, криптоподсистема PSA должна быть инициализирована путем вызова psa_crypto_init() перед вызовом этой function.

  </details>

  **Реализация C:** [x509_crt.c:1399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=ru#line-1399)

  Источник: [x509_crt.c:1395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=ru#line-1395) · [x509_crt.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-495) · [Адаптер LMX: crypto.lm2:1079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1079)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_46af47601ae07962).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_crt_parse_cn_inet_pton`](../../docs/core_catalog/bindings/crypto.lm2#L810)

  Эта function анализирует string CN как адрес IP.

  **Результат:** Длина двоичного адреса IP; количество byte, записанных в цель.
  `0` при невозможности проанализировать string CN как адрес IP.

  **Форма вызова [`mbedtls_x509_crt_parse_cn_inet_pton`](../../docs/core_catalog/bindings/crypto.lm2#L810):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_parse_cn_inet_pton(input_cn input_dst)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. `cn` анализируется как адрес IPv6, если string содержит ':', в противном случае `cn` анализируется как адрес IPv4.

  </details>

  **Реализация C:** [x509_crt.c:2885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=ru#line-2885)

  Источник: [x509.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509.h&lang=ru#line-470) · [Адаптер LMX: crypto.lm2:799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-799) · [x509.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509.h&lang=ru#line-485) · [Адаптер LMX: crypto.lm2:799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-799)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_24251fc87af1a86b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_crt_parse_der`](../../docs/core_catalog/bindings/crypto.lm2#L1104)

  Проанализируйте один сертификат в формате DER и добавьте его в конец предоставленного связанного списка.

  **Результат:** `0` в случае успеха.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_x509_crt_parse_der`](../../docs/core_catalog/bindings/crypto.lm2#L1104):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_parse_der(input_chain input_buf input_buflen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  буф. В частности, `buf` может быть уничтожен или повторно использован после возврата этого вызова. Чтобы избежать дублирования buffer CRT (за счет более строгих ограничений срока службы), используйте вместо него mbedtls_x509_crt_parse_der_nocopy().

  Примечание. Если #MBEDTLS_USE_PSA_CRYPTO включен, криптоподсистема PSA должна быть инициализирована путем вызова psa_crypto_init() перед вызовом этой function.

  Примечание. Эта function создает внутреннюю копию buffer CRT.

  </details>

  **Реализация C:** [x509_crt.c:1388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=ru#line-1388)

  Источник: [x509_crt.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-344) · [Адаптер LMX: crypto.lm2:1079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1079) · [x509_crt.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-368) · [Адаптер LMX: crypto.lm2:1079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1079)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0da59d2cf804a7f2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_crt_parse_der_nocopy`](../../docs/core_catalog/bindings/crypto.lm2#L1118)

  Проанализируйте один сертификат в формате DER и добавьте его в конец предоставленного связанного списка. Это вариант mbedtls_x509_crt_parse_der(), который временно владеет buffer CRT до тех пор, пока CRT не будет уничтожен.

  **Результат:** `0` в случае успеха.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_x509_crt_parse_der_nocopy`](../../docs/core_catalog/bindings/crypto.lm2#L1118):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_parse_der_nocopy(input_chain input_buf input_buflen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Если #MBEDTLS_USE_PSA_CRYPTO включен, криптоподсистема PSA должна быть инициализирована путем вызова psa_crypto_init() перед вызовом этой function.

  Примечание. Этот вызов функционально эквивалентен mbedtls_x509_crt_parse_der(), но позволяет избежать создания копии input buffer за счет более строгих ограничений срока службы. Это полезно в средах с ограниченными возможностями, где дублирование CRT недопустимо.

  </details>

  **Реализация C:** [x509_crt.c:1371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=ru#line-1371)

  Источник: [x509_crt.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-460) · [Адаптер LMX: crypto.lm2:1079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1079) · [x509_crt.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-491) · [Адаптер LMX: crypto.lm2:1079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1079)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_433306324dbb20ac).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_crt_parse_der_with_ext_cb`](../../docs/core_catalog/bindings/crypto.lm2#L1145)

  Проанализируйте один сертификат в формате DER и добавьте его в конец предоставленного связанного списка.

  **Результат:** `0` в случае успеха.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_x509_crt_parse_der_with_ext_cb`](../../docs/core_catalog/bindings/crypto.lm2#L1145):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_parse_der_with_ext_cb(input_chain input_buf input_buflen input_make_copy input_cb input_p_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Если #MBEDTLS_USE_PSA_CRYPTO включен, криптоподсистема PSA должна быть инициализирована путем вызова psa_crypto_init() перед вызовом этой function.

  Примечание. Этот вызов функционально эквивалентен mbedtls_x509_crt_parse_der() и/или mbedtls_x509_crt_parse_der_nocopy(), но он вызывает callback для каждого неподдерживаемого расширения сертификата и, кроме того, расширения "certificate policies", если оно содержит какие-либо неподдерживаемые политики сертификатов.
  callback должен вернуть отрицательный error code, если он не знает, как обработать такое расширение. Когда callback не удается проанализировать критическое расширение, mbedtls_x509_crt_parse_der_with_ext_cb() также терпит неудачу.

  Когда callback не удается проанализировать некритическое расширение, mbedtls_x509_crt_parse_der_with_ext_cb() просто пропускает расширение и продолжает анализ. Будущие версии библиотеки могут вызывать callback в других случаях, если возникнет такая необходимость.

  </details>

  **Реализация C:** [x509_crt.c:1378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=ru#line-1378)

  Источник: [x509_crt.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-409) · [Адаптер LMX: crypto.lm2:1123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1123) · [x509_crt.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-453) · [Адаптер LMX: crypto.lm2:1123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1123)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_802123720bb77952).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_crt_parse_file`](../../docs/core_catalog/bindings/crypto.lm2#L1063)

  Загрузите один или несколько сертификатов и добавьте их в связанный список. Разбор разрешено. Если некоторые сертификаты могут быть проанализированы, результатом будет количество обнаруженных неудачных сертификатов. Если ни один из них не завершен правильно, возвращается первая ошибка.

  **Результат:** 0, если все сертификаты проанализированы успешно, положительное число, если частично успешно, или конкретный error code X509 или PEM.

  **Форма вызова [`mbedtls_x509_crt_parse_file`](../../docs/core_catalog/bindings/crypto.lm2#L1063):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_parse_file(input_chain input_path)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Загрузите один или несколько сертификатов и добавьте их в связанный список.

  Примечание. Если #MBEDTLS_USE_PSA_CRYPTO включен, криптоподсистема PSA должна быть инициализирована путем вызова psa_crypto_init() перед вызовом этой function.

  </details>

  **Реализация C:** [x509_crt.c:1513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=ru#line-1513)

  Источник: [x509_crt.c:1510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=ru#line-1510) · [x509_crt.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-532) · [Адаптер LMX: crypto.lm2:1051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1051)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e8c091efbdc9a5f5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_crt_parse_path`](../../docs/core_catalog/bindings/crypto.lm2#L1074)

  Загрузите один или несколько файлов сертификатов по указанному пути и добавьте их в связанный список. Разбор разрешено. Если некоторые сертификаты могут быть проанализированы, результатом будет количество обнаруженных неудачных сертификатов. Если ни один из них не завершен правильно, возвращается первая ошибка.

  **Результат:** 0, если все сертификаты проанализированы успешно, положительное число, если частично успешно, или конкретный error code X509 или PEM.

  **Форма вызова [`mbedtls_x509_crt_parse_path`](../../docs/core_catalog/bindings/crypto.lm2#L1074):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_parse_path(input_chain input_path)
  ```

  **Реализация C:** [x509_crt.c:1530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=ru#line-1530)

  Источник: [x509_crt.h:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-551) · [Адаптер LMX: crypto.lm2:1051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1051) · [x509_crt.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-564) · [Адаптер LMX: crypto.lm2:1051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1051)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_5420826c97e8cd42).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_csr_parse`](../../docs/core_catalog/bindings/crypto.lm2#L1299)

  Загрузите запрос на подпись сертификата (format CSR), DER  или PEM).

  **Результат:** 0 в случае успеха или конкретный error code X509 или PEM.

  **Форма вызова [`mbedtls_x509_csr_parse`](../../docs/core_catalog/bindings/crypto.lm2#L1299):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_csr_parse(input_csr input_buf input_buflen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Анализ CSR, позволяющий использовать PEM или необработанную кодировку DER.

  примечание: см. примечания к `mbedtls_x509_csr_parse_der`().

  Примечание. Если #MBEDTLS_USE_PSA_CRYPTO включен, криптоподсистема PSA должна быть инициализирована путем вызова psa_crypto_init() перед вызовом этой function.

  </details>

  **Реализация C:** [x509_csr.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_csr.c&lang=ru#line-463)

  Источник: [x509_csr.c:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_csr.c&lang=ru#line-460) · [x509_csr.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=ru#line-156) · [Адаптер LMX: crypto.lm2:1288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1288)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_92df9c82198c8ad1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_csr_parse_der`](../../docs/core_catalog/bindings/crypto.lm2#L1308)

  Загрузите запрос на подпись сертификата (CSR) в format DER.

  **Результат:** 0 в случае успеха или конкретный error code X509.

  **Форма вызова [`mbedtls_x509_csr_parse_der`](../../docs/core_catalog/bindings/crypto.lm2#L1308):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_csr_parse_der(input_csr input_buf input_buflen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Разобрать CSR в format DER

  Примечание. Любые неподдерживаемые запрошенные расширения игнорируются, если только не установлен критический flag, и в этом случае CSR отклоняется.

  Примечание. Если #MBEDTLS_USE_PSA_CRYPTO включен, криптоподсистема PSA должна быть инициализирована путем вызова psa_crypto_init() перед вызовом этой function.

  </details>

  **Реализация C:** [x509_csr.c:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_csr.c&lang=ru#line-443)

  Источник: [x509_csr.c:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_csr.c&lang=ru#line-440) · [x509_csr.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=ru#line-75) · [Адаптер LMX: crypto.lm2:1288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1288)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f6ffc56bfee9c539).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_csr_parse_der_with_ext_cb`](../../docs/core_catalog/bindings/crypto.lm2#L1328)

  Загрузите запрос на подпись сертификата (CSR) в format DER.

  **Результат:** 0 в случае успеха или конкретный error code X509.

  **Форма вызова [`mbedtls_x509_csr_parse_der_with_ext_cb`](../../docs/core_catalog/bindings/crypto.lm2#L1328):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_csr_parse_der_with_ext_cb(input_csr input_buf input_buflen input_cb input_p_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Разобрать CSR в format DER с callback для неизвестных расширений.

  Примечание. Любые неподдерживаемые запрошенные расширения молча игнорируются, если только не установлен критический flag, и в этом случае результат callback решает, отклонен ли CSR.

  Примечание. Если #MBEDTLS_USE_PSA_CRYPTO включен, криптоподсистема PSA должна быть инициализирована путем вызова psa_crypto_init() перед вызовом этой function.

  </details>

  **Реализация C:** [x509_csr.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_csr.c&lang=ru#line-452)

  Источник: [x509_csr.c:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_csr.c&lang=ru#line-449) · [x509_csr.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=ru#line-130) · [Адаптер LMX: crypto.lm2:1313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1313)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_5ba4458dff67d7ee).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_csr_parse_file`](../../docs/core_catalog/bindings/crypto.lm2#L1283)

  Загрузите запрос на подпись сертификата (CSR)

  **Результат:** 0 в случае успеха или конкретный error code X509 или PEM.

  **Форма вызова [`mbedtls_x509_csr_parse_file`](../../docs/core_catalog/bindings/crypto.lm2#L1283):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_csr_parse_file(input_csr input_path)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Загрузите CSR в structure.

  примечание: см. примечания к `mbedtls_x509_csr_parse`().

  </details>

  **Реализация C:** [x509_csr.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_csr.c&lang=ru#line-513)

  Источник: [x509_csr.c:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_csr.c&lang=ru#line-510) · [x509_csr.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=ru#line-175) · [Адаптер LMX: crypto.lm2:1274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1274)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_2aab7b3a8197bbc1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_crt_der`](../../docs/core_catalog/bindings/crypto.lm2#L1538)

  Запись встроенного сертификата в structure X509 DER .

  **Результат:** длина записываемых данных в случае успеха или конкретный error code

  **Форма вызова [`mbedtls_x509write_crt_der`](../../docs/core_catalog/bindings/crypto.lm2#L1538):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_der(input_ctx input_buf input_size input_f_rng input_p_rng)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Запись встроенного сертификата в structure X509 DER .

  Примечание: данные записываются в конец buffer! Используйте return value, чтобы определить, где вам следует начать использовать buffer.

  примечание: `f_rng` используется для операции подписи.

  </details>

  **Реализация C:** [x509write_crt.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_crt.c&lang=ru#line-421)

  Источник: [x509_crt.h:1161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-1161) · [Адаптер LMX: crypto.lm2:1522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1522) · [x509_crt.h:1178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-1178) · [Адаптер LMX: crypto.lm2:1522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1522)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_14865bc8a9d3f1f7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_crt_pem`](../../docs/core_catalog/bindings/crypto.lm2#L1549)

  Запишите встроенный сертификат в string X509 PEM .

  **Результат:** 0 в случае успеха или конкретный error code.

  **Форма вызова [`mbedtls_x509write_crt_pem`](../../docs/core_catalog/bindings/crypto.lm2#L1549):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_pem(input_ctx input_buf input_size input_f_rng input_p_rng)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: `f_rng` используется для операции подписи.

  </details>

  **Реализация C:** [x509write_crt.c:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_crt.c&lang=ru#line-665)

  Источник: [x509_crt.h:1183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-1183) · [Адаптер LMX: crypto.lm2:1522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1522) · [x509_crt.h:1196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-1196) · [Адаптер LMX: crypto.lm2:1522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1522)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0a5126e6e7f715b5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_csr_der`](../../docs/core_catalog/bindings/crypto.lm2#L1673)

  Запишите CSR (запрос на подпись сертификата) в structure DER.

  **Результат:** длина записываемых данных в случае успеха или конкретный error code

  **Форма вызова [`mbedtls_x509write_csr_der`](../../docs/core_catalog/bindings/crypto.lm2#L1673):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_csr_der(input_ctx input_buf input_size input_f_rng input_p_rng)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Запишите CSR (запрос на подпись сертификата) в structure DER.

  Примечание: данные записываются в конец buffer! Используйте return value, чтобы определить, где вам следует начать использовать buffer.

  примечание: `f_rng` используется для операции подписи.

  </details>

  **Реализация C:** [x509write_csr.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_csr.c&lang=ru#line-289)

  Источник: [x509_csr.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=ru#line-333) · [Адаптер LMX: crypto.lm2:1657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1657) · [x509_csr.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=ru#line-351) · [Адаптер LMX: crypto.lm2:1657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1657)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9be479a90fcb0045).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_csr_pem`](../../docs/core_catalog/bindings/crypto.lm2#L1684)

  Запишите CSR (запрос на подпись сертификата) в string PEM.

  **Результат:** 0 в случае успеха или конкретный error code.

  **Форма вызова [`mbedtls_x509write_csr_pem`](../../docs/core_catalog/bindings/crypto.lm2#L1684):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_csr_pem(input_ctx input_buf input_size input_f_rng input_p_rng)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: `f_rng` используется для операции подписи.

  </details>

  **Реализация C:** [x509write_csr.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_csr.c&lang=ru#line-314)

  Источник: [x509_csr.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=ru#line-356) · [Адаптер LMX: crypto.lm2:1657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1657) · [x509_csr.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=ru#line-370) · [Адаптер LMX: crypto.lm2:1657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1657)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9d47edfdbcd379da).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

`san_buf` содержит одно закодированное Subject Alternative Name; `san` принимает разобранное значение.

- [`crypto\certificate\mbedtls_x509_parse_subject_alt_name`](../../docs/core_catalog/bindings/crypto.lm2#L946)

  Эта function анализирует элемент в расширении SubjectAlternativeNames. Обратите внимание, что эта function может выделить дополнительную memory для альтернативного имени субъекта, поэтому необходимо вызвать mbedtls_x509_free_subject_alt_name, чтобы впоследствии избавиться от этой дополнительной memory.

  **Результат:** `0` об успехе
  #MBEDTLS_ERR_X509_FEATURE_UNAVAILABLE для неподдерживаемого type SAN.
  Еще одно отрицательное значение для любого другого сбоя.

  **Форма вызова [`mbedtls_x509_parse_subject_alt_name`](../../docs/core_catalog/bindings/crypto.lm2#L946):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_parse_subject_alt_name(input_san_buf input_san)
  ```

  <a id="worked-capi_f6819595785594db"></a>
  **Пример на LMX · `mbedtls_x509_parse_subject_alt_name`**

  Проверим, успешно ли завершился вызов `mbedtls_x509_parse_subject_alt_name`.

  ```lm2
  int: status := crypto\certificate\mbedtls\mbedtls_x509_parse_subject_alt_name(san_buf san)
  int: succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  crt->subject_alt_names и передайте его этой function.

  Примечание. Поддерживаемые type GeneralName, как определено в RFC 5280:
  "rfc822Name", "dnsName", "directoryName",
  "uniformResourceIdentifier"  и "hardware_module_name" type "otherName", как определено в RFC 4108.

  . Примечание. Эту function следует вызывать для отдельных необработанных данных альтернативного имени субъекта. Например, после успешного анализа сертификата необходимо выполнить итерацию по каждому элементу в
  предупреждение: целевая structure содержит pointer на необработанные данные анализируемого сертификата, а ее срок действия ограничен сроком действия сертификата.

  </details>

  **Реализация C:** [x509.c:1394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509.c&lang=ru#line-1394)

  Источник: [x509.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509.h&lang=ru#line-429) · [Адаптер LMX: crypto.lm2:933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-933) · [x509.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509.h&lang=ru#line-461) · [Адаптер LMX: crypto.lm2:933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-933)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f6819595785594db).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

<a id="purpose-verification"></a>
## Проверка цепочки и подписи

Проверка сопоставляет подписи, ограничения сертификатов и выбранные доверенные корни.

| Аргументы | Назначение и применение |
| --- | --- |
| `crt`, `trust_ca`, `ca_crl`, `crl` | Проверяемая цепочка, доверенные CA и списки отзыва; `crl_init/free` создают/освобождают содержимое объекта `crl`. |
| `cn`, `profile`, `usage`, `usage_oid`, `usage_len` | Ожидаемое имя, профиль разрешённых алгоритмов, флаги использования ключа или OID назначения с длиной в байтах. |
| `flags` | Выходные флаги причин отказа у verify; входные флаги для их форматирования в `verify_info`. |
| `f_vrfy`, `p_vrfy`, `f_ca_cb`, `p_ca_cb`, `rs_ctx` | Callback проверки и поиска доверенных CA с их контекстами; `rs_ctx` сохраняет состояние возобновляемой проверки. |
| `buf`, `size`, `prefix` | Выходное описание `crl`/результата проверки, ёмкость в байтах и префикс каждой строки. |

- [`crypto\certificate\mbedtls_x509_crl_free`](../../docs/core_catalog/bindings/crypto.lm2#L1786)

  Отменить распределение всех данных CRL

  **Форма вызова [`mbedtls_x509_crl_free`](../../docs/core_catalog/bindings/crypto.lm2#L1786):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crl_free(input_crl)
  ```

  **Реализация C:** [x509_crl.c:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crl.c&lang=ru#line-672)

  Источник: [x509_crl.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crl.h&lang=ru#line-170) · [Адаптер LMX: crypto.lm2:1781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1781) · [x509_crl.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crl.h&lang=ru#line-175) · [Адаптер LMX: crypto.lm2:1781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1781)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_21b0539b97e3cbd4).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_crl_info`](../../docs/core_catalog/bindings/crypto.lm2#L842)

  Возвращает информационную string о CRL.

  **Результат:** Длина записанной string (не включая завершаемый нулевой byte) или отрицательный error code.

  **Форма вызова [`mbedtls_x509_crl_info`](../../docs/core_catalog/bindings/crypto.lm2#L842):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crl_info(input_buf input_size input_prefix input_crl)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает информационную string о CRL.

  </details>

  **Реализация C:** [x509_crl.c:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crl.c&lang=ru#line-589)

  Источник: [x509_crl.c:586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crl.c&lang=ru#line-586) · [x509_crl.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crl.h&lang=ru#line-148) · [Адаптер LMX: crypto.lm2:829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-829)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f3bd39e26a9d82a4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_crl_init`](../../docs/core_catalog/bindings/crypto.lm2#L1792)

  Инициализируйте CRL (цепочку)

  **Форма вызова [`mbedtls_x509_crl_init`](../../docs/core_catalog/bindings/crypto.lm2#L1792):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crl_init(input_crl)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Инициализируйте цепочку CRL.

  </details>

  **Реализация C:** [x509_crl.c:664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crl.c&lang=ru#line-664)

  Источник: [x509_crl.c:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crl.c&lang=ru#line-661) · [x509_crl.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crl.h&lang=ru#line-163) · [Адаптер LMX: crypto.lm2:1781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1781)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_1fc84afa09cee249).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_crt_check_extended_key_usage`](../../docs/core_catalog/bindings/crypto.lm2#L962)

  Проверьте использование сертификата по extendedKeyUsage.

  **Результат:** 0, если такое использование сертификата разрешено, MBEDTLS_ERR_X509_BAD_INPUT_DATA, если нет.

  **Форма вызова [`mbedtls_x509_crt_check_extended_key_usage`](../../docs/core_catalog/bindings/crypto.lm2#L962):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_check_extended_key_usage(input_crt input_usage_oid input_usage_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Обычно имеет смысл только для листовых сертификатов.

  </details>

  **Реализация C:** [x509_crt.c:1961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=ru#line-1961)

  Источник: [x509_crt.h:845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-845) · [Адаптер LMX: crypto.lm2:951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-951) · [x509_crt.h:858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-858) · [Адаптер LMX: crypto.lm2:951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-951)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0297778ad745001b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_crt_check_key_usage`](../../docs/core_catalog/bindings/crypto.lm2#L1007)

  Проверьте использование сертификата по расширению keyUsage.

  **Результат:** 0 — это использование сертификата разрешено, MBEDTLS_ERR_X509_BAD_INPUT_DATA — если расширение keyUsage присутствует, но не соответствует argument использования.

  **Форма вызова [`mbedtls_x509_crt_check_key_usage`](../../docs/core_catalog/bindings/crypto.lm2#L1007):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_check_key_usage(input_crt input_usage)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. За исключением decipherOnly и encipherOnly, bit, установленный в argument использования, означает, что этот bit должен быть установлен в сертификате. Для decipherOnly и encipherOnly это означает, что такой bit может быть установлен.

  Примечание. Эту function следует вызывать только для конечных сертификатов. Для (промежуточных) CA расширение keyUsage автоматически проверяется с помощью `mbedtls_x509_crt_verify`().

  </details>

  **Реализация C:** [x509_crt.c:1935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=ru#line-1935)

  Источник: [x509_crt.h:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-821) · [Адаптер LMX: crypto.lm2:996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-996) · [x509_crt.h:842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-842) · [Адаптер LMX: crypto.lm2:996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-996)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_05e0434116dbfcfc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_crt_is_revoked`](../../docs/core_catalog/bindings/crypto.lm2#L991)

  Проверьте статус отзыва сертификата

  **Результат:** 1, если сертификат отозван, 0 в противном случае.

  **Форма вызова [`mbedtls_x509_crt_is_revoked`](../../docs/core_catalog/bindings/crypto.lm2#L991):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_is_revoked(input_crt input_crl)
  ```

  <a id="worked-capi_5eb58b4ce8e2f6d4"></a>
  **Пример на LMX · `mbedtls_x509_crt_is_revoked`**

  Сохраним ответ `mbedtls_x509_crt_is_revoked` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  int: flag := crypto\certificate\mbedtls\mbedtls_x509_crt_is_revoked(crt crl)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Верните 1, если сертификат отозван, или 0 в противном случае.

  </details>

  **Реализация C:** [x509_crt.c:1995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=ru#line-1995)

  Источник: [x509_crt.c:1992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=ru#line-1992) · [x509_crt.h:863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-863) · [Адаптер LMX: crypto.lm2:982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-982)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_5eb58b4ce8e2f6d4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_crt_verify`](../../docs/core_catalog/bindings/crypto.lm2#L1269)

  Проверьте цепочку сертификатов.

  **Результат:** `0`, если цепочка действительна в отношении переданного CN, центров сертификации, списков отзыва сертификатов и профиля безопасности.
  #MBEDTLS_ERR_X509_CERT_VERIFY_FAILED в случае сбоя проверки цепочки сертификатов. В этом случае еще один отрицательный error code в случае фатальной ошибки, обнаруженной в процессе проверки.

  **Форма вызова [`mbedtls_x509_crt_verify`](../../docs/core_catalog/bindings/crypto.lm2#L1269):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_verify(input_crt input_trust_ca input_ca_crl input_cn input_flags input_f_vrfy input_p_vrfy)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  callback проверки — это callback, предоставляемый пользователем, который может очищать/изменять/добавлять flag для сертификата. Если установлено, callback проверки вызывается для каждого сертификата в цепочке (от доверительного центра до представленного crt). parameter callback:
  (void *parameter, mbedtls_x509_crt *crt, int certificate_depth,
  int *flag). flag представляют текущие flag для этого конкретного сертификата и глубину сертификата снизу (глубина однорангового сертификата = 0).

  Все flag, оставшиеся после возврата из callback, также возвращаются приложению. function должна возвращать 0 в случае любого события (включая недействительные сертификаты), кроме фатальной ошибки, поскольку ненулевой код возврата немедленно прерывает процесс проверки. Для фатальных ошибок следует использовать конкретный error code (отличный от MBEDTLS_ERR_X509_CERT_VERIFY_FAILED, который не следует возвращать на этом этапе) или можно использовать MBEDTLS_ERR_X509_FATAL_ERROR, если лучший код недоступен.

  *flag будут иметь один или несколько установленных flag MBEDTLS_X509_BADCERT_XXX или `MBEDTLS_X509_BADCRL_XXX`.

  Проверьте действительность сертификата (профиль по умолчанию, не перезапускаемый)

  Примечание. В случае неудачной проверки результаты можно отобразить с помощью `mbedtls_x509_crt_verify_info`().

  Примечание. То же, что и `mbedtls_x509_crt_verify_with_profile`() с профилем безопасности по умолчанию.

  Примечание. Вы обязаны предоставлять актуальные списки отзыва сертификатов для всех доверенных центров сертификации. Если для CA, который использовался для подписи сертификата, не указан CRL, проверка CRL пропускается автоматически, то есть *без* установки какого-либо flag.

  примечание: список `trust_ca` может содержать два type сертификатов:
  (1) сертификаты доверенных корневых центров сертификации, чтобы сертификаты, связанные с этими центрами сертификации, были доверенными, и (2) самозаверяющие сертификаты конечного объекта, которым следует доверять (для определенных одноранговых узлов, которые вы знаете) - в этом случае самозаверяющий сертификат не должен иметь установленный bit CA.

  </details>

  **Реализация C:** [x509_crt.c:3159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=ru#line-3159)

  Источник: [x509_crt.c:3156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=ru#line-3156) · [x509_crt.h:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-600) · [Адаптер LMX: crypto.lm2:1242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1242)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_1b984ac7c7a573ad).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_crt_verify_info`](../../docs/core_catalog/bindings/crypto.lm2#L896)

  Возвращает информационную string о статусе проверки сертификата.

  **Результат:** Длина записанной string (не включая завершаемый нулевой byte) или отрицательный error code.

  **Форма вызова [`mbedtls_x509_crt_verify_info`](../../docs/core_catalog/bindings/crypto.lm2#L896):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_verify_info(input_buf input_size input_prefix input_flags)
  ```

  **Реализация C:** [x509_crt.c:1907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=ru#line-1907)

  Источник: [x509_crt.h:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-584) · [Адаптер LMX: crypto.lm2:883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-883) · [x509_crt.h:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-596) · [Адаптер LMX: crypto.lm2:883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-883)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_1027134d524bac1c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_crt_verify_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L1237)

  Перезапускаемая версия `mbedtls_crt_verify_with_profile`()

  **Результат:** См. `mbedtls_crt_verify_with_profile`() или
  #MBEDTLS_ERR_ECP_IN_PROGRESS, если достигнуто максимальное количество операций: см. `mbedtls_ecp_set_max_ops`().

  **Форма вызова [`mbedtls_x509_crt_verify_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L1237):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_verify_restartable(input_crt input_trust_ca input_ca_crl input_profile input_cn input_flags input_f_vrfy input_p_vrfy input_rs_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Выполняет ту же работу, что и `mbedtls_crt_verify_with_profile`(), но может завершить работу раньше и перезапуститься в соответствии с ограничением, установленным с помощью `mbedtls_ecp_set_max_ops`(), чтобы уменьшить блокировку.

  </details>

  **Реализация C:** [x509_crt.c:3210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=ru#line-3210)

  Источник: [x509_crt.h:719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-719) · [Адаптер LMX: crypto.lm2:1210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1210) · [x509_crt.h:745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-745) · [Адаптер LMX: crypto.lm2:1210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1210)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_bf959222658cea2d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_crt_verify_with_ca_cb`](../../docs/core_catalog/bindings/crypto.lm2#L1175)

  Версия `mbedtls_x509_crt_verify_with_profile`(), которая использует callback для получения списка доверенных сертификатов CA.

  **Результат:** См. `mbedtls_crt_verify_with_profile`().

  **Форма вызова [`mbedtls_x509_crt_verify_with_ca_cb`](../../docs/core_catalog/bindings/crypto.lm2#L1175):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_verify_with_ca_cb(input_crt input_f_ca_cb input_p_ca_cb input_profile input_cn input_flags input_f_vrfy input_p_vrfy)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Проверьте действительность сертификата (профиль, выбранный пользователем, callback CA, невозможен перезапуск).

  </details>

  **Реализация C:** [x509_crt.c:3195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=ru#line-3195)

  Источник: [x509_crt.c:3191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=ru#line-3191) · [x509_crt.h:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-789) · [Адаптер LMX: crypto.lm2:1150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1150)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_acd863fb984df0ea).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_crt_verify_with_profile`](../../docs/core_catalog/bindings/crypto.lm2#L1205)

  Проверьте цепочку сертификатов на соответствие настраиваемому профилю безопасности.

  **Результат:** `0`, если цепочка действительна в отношении переданного CN, центров сертификации, списков отзыва сертификатов и профиля безопасности.
  #MBEDTLS_ERR_X509_CERT_VERIFY_FAILED в случае сбоя проверки цепочки сертификатов. В этом случае еще один отрицательный error code в случае фатальной ошибки, обнаруженной в процессе проверки.

  **Форма вызова [`mbedtls_x509_crt_verify_with_profile`](../../docs/core_catalog/bindings/crypto.lm2#L1205):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_verify_with_profile(input_crt input_trust_ca input_ca_crl input_profile input_cn input_flags input_f_vrfy input_p_vrfy)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  *flags будет иметь один или несколько установленных flag MBEDTLS_X509_BADCERT_XXX или `MBEDTLS_X509_BADCRL_XXX`.

  Проверьте действительность сертификата (профиль, выбранный пользователем, не перезапускаемый)

  Примечание. То же, что и `mbedtls_x509_crt_verify`(), но с явным профилем безопасности.

  Примечание. Ограничения на ключи (минимальный размер RSA, разрешенные кривые для ECDSA) применяются ко всем сертификатам: доверенному корневому сертификату, промежуточным CA, если таковые имеются, и сертификату конечного объекта.

  </details>

  **Реализация C:** [x509_crt.c:3176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=ru#line-3176)

  Источник: [x509_crt.c:3173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=ru#line-3173) · [x509_crt.h:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-677) · [Адаптер LMX: crypto.lm2:1180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1180)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b361e6572d506f7b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

<a id="purpose-writing"></a>
## Создание и запись сертификатов

Заполняют поля и расширения, задают ключ подписи, затем получают выходной PEM или DER.

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

`csr` — разобранный certificate request; `ctx` — writer сертификата или request. Free освобождает ресурсы объекта своего типа.

- [`crypto\certificate\mbedtls_x509_csr_free`](../../docs/core_catalog/bindings/crypto.lm2#L1836)

  Отменить распределение всех данных CSR

  **Форма вызова [`mbedtls_x509_csr_free`](../../docs/core_catalog/bindings/crypto.lm2#L1836):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_csr_free(input_csr)
  ```

  <a id="worked-capi_51658d764a5b20e8"></a>
  **Пример на LMX · `mbedtls_x509_csr_free`**

  Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

  ```lm2
  if: releasePending
      crypto\certificate\mbedtls\mbedtls_x509_csr_free(csr)
      releasePending := 0
  ```

  Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `mbedtls_x509_csr_free`.

  **Реализация C:** [x509_csr.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_csr.c&lang=ru#line-626)

  Источник: [x509_csr.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=ru#line-212) · [Адаптер LMX: crypto.lm2:1831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1831) · [x509_csr.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=ru#line-217) · [Адаптер LMX: crypto.lm2:1831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1831)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_51658d764a5b20e8).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_crt_free`](../../docs/core_catalog/bindings/crypto.lm2#L1895)

  Освободите содержимое context записи CRT.

  **Форма вызова [`mbedtls_x509write_crt_free`](../../docs/core_catalog/bindings/crypto.lm2#L1895):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_free(input_ctx)
  ```

  **Реализация C:** [x509write_crt.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_crt.c&lang=ru#line-47)

  Источник: [x509_crt.h:1154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-1154) · [Адаптер LMX: crypto.lm2:1890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1890) · [x509_crt.h:1159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-1159) · [Адаптер LMX: crypto.lm2:1890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1890)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b57c28bc8a9f0654).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_csr_free`](../../docs/core_catalog/bindings/crypto.lm2#L1911)

  Освободите содержимое context CSR.

  **Форма вызова [`mbedtls_x509write_csr_free`](../../docs/core_catalog/bindings/crypto.lm2#L1911):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_csr_free(input_ctx)
  ```

  **Реализация C:** [x509write_csr.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_csr.c&lang=ru#line-44)

  Источник: [x509_csr.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=ru#line-326) · [Адаптер LMX: crypto.lm2:1906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1906) · [x509_csr.h:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=ru#line-331) · [Адаптер LMX: crypto.lm2:1906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1906)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_129bd39656e7070d).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `csr` | Разобранный `csr`, сведения о котором выводятся. |
| `buf`, `size`, `prefix` | Выходной текст, ёмкость буфера в байтах и префикс каждой строки. |

- [`crypto\certificate\mbedtls_x509_csr_info`](../../docs/core_catalog/bindings/crypto.lm2#L878)

  Возвращает информационную string о CSR.

  **Результат:** Длина записанной string (не включая завершаемый нулевой byte) или отрицательный error code.

  **Форма вызова [`mbedtls_x509_csr_info`](../../docs/core_catalog/bindings/crypto.lm2#L878):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_csr_info(input_buf input_size input_prefix input_csr)
  ```

  <a id="worked-capi_9f6b08930795f386"></a>
  **Пример на LMX · `mbedtls_x509_csr_info`**

  Сверим ответ `mbedtls_x509_csr_info` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed := crypto\certificate\mbedtls\mbedtls_x509_csr_info(buf size prefix csr)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает информационную string о CSR.

  </details>

  **Реализация C:** [x509_csr.c:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_csr.c&lang=ru#line-537)

  Источник: [x509_csr.c:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_csr.c&lang=ru#line-534) · [x509_csr.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=ru#line-189) · [Адаптер LMX: crypto.lm2:865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-865)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9f6b08930795f386).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

`csr` или `ctx` указывает на выделенное место для request/parser/writer; init подготавливает соответствующий объект.

- [`crypto\certificate\mbedtls_x509_csr_init`](../../docs/core_catalog/bindings/crypto.lm2#L1842)

  Инициализируйте CSR.

  **Форма вызова [`mbedtls_x509_csr_init`](../../docs/core_catalog/bindings/crypto.lm2#L1842):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_csr_init(input_csr)
  ```

  <a id="worked-capi_29b7bbdb871e3583"></a>
  **Пример на LMX · `mbedtls_x509_csr_init`**

  Вызовем `mbedtls_x509_csr_init` только при изменении настроек.

  ```lm2
  if: settingsChanged
      crypto\certificate\mbedtls\mbedtls_x509_csr_init(csr)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  **Реализация C:** [x509_csr.c:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_csr.c&lang=ru#line-618)

  Источник: [x509_csr.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=ru#line-205) · [Адаптер LMX: crypto.lm2:1831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1831) · [x509_csr.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=ru#line-210) · [Адаптер LMX: crypto.lm2:1831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1831)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_29b7bbdb871e3583).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_crt_init`](../../docs/core_catalog/bindings/crypto.lm2#L1901)

  Инициализируйте context записи CRT.

  **Форма вызова [`mbedtls_x509write_crt_init`](../../docs/core_catalog/bindings/crypto.lm2#L1901):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_init(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ссылки:
  - сертификаты: RFC 5280, обновлено RFC 6818
  - CSR: PKCS#10 v1.7 aka RFC 2986
  - атрибуты: PKCS#9 v2.0 он же RFC 2985

  </details>

  **Реализация C:** [x509write_crt.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_crt.c&lang=ru#line-40)

  Источник: [x509write_crt.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_crt.c&lang=ru#line-7) · [x509_crt.h:934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-934) · [Адаптер LMX: crypto.lm2:1890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1890)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b3bbf422f5ac1ae8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_csr_init`](../../docs/core_catalog/bindings/crypto.lm2#L1917)

  Инициализируйте context CSR.

  **Форма вызова [`mbedtls_x509write_csr_init`](../../docs/core_catalog/bindings/crypto.lm2#L1917):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_csr_init(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ссылки:
  - CSR: PKCS#10 v1.7 aka RFC 2986
  - attributes: PKCS#9 v2.0 aka RFC 2985

  </details>

  **Реализация C:** [x509write_csr.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_csr.c&lang=ru#line-39)

  Источник: [x509write_csr.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_csr.c&lang=ru#line-7) · [x509_csr.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=ru#line-223) · [Адаптер LMX: crypto.lm2:1906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1906)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_746b5949d70f3de1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx` | Настраиваемый объект записи сертификата или CSR. |
| `key`, `md_alg` | Ключ и алгоритм хеша подписи. `set_issuer_key` задаёт ключ подписи издателя, `set_subject_key` — открытый ключ субъекта; CSR использует ключ заявителя. |
| `oid`, `oid_len`, `val`, `val_len`, `critical`, `exts` | `oid` расширения и его DER-значение с длинами в байтах, признак `critical`; `exts` — последовательность `oid` расширенного использования ключа. |
| `is_ca`, `max_pathlen`, `key_usage`, `ns_cert_type` | Признак CA, максимальная длина цепочки подчинённых CA и битовые флаги назначения ключа/сертификата. |
| `serial`, `serial_len` | Серийный номер как MPI либо массив big-endian байтов; `serial_len` — длина массива. |
| `not_before`, `not_after` | Границы срока действия в UTC, строки формата `YYYYMMDDhhmmss`. |

- [`crypto\certificate\mbedtls_x509write_crt_set_authority_key_identifier`](../../docs/core_catalog/bindings/crypto.lm2#L1878)

  Установите расширение authorityKeyIdentifier для CRT. Требуется, чтобы mbedtls_x509write_crt_set_issuer_key() был вызван ранее.

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_X509_ALLOC_FAILED.

  **Форма вызова [`mbedtls_x509write_crt_set_authority_key_identifier`](../../docs/core_catalog/bindings/crypto.lm2#L1878):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_set_authority_key_identifier(input_ctx)
  ```

  **Реализация C:** [x509write_crt.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_crt.c&lang=ru#line-279)

  Источник: [x509_crt.h:1105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-1105) · [Адаптер LMX: crypto.lm2:1870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1870) · [x509_crt.h:1114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-1114) · [Адаптер LMX: crypto.lm2:1870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1870)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_03e6724b606f7383).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_crt_set_basic_constraints`](../../docs/core_catalog/bindings/crypto.lm2#L1426)

  Установите расширение basicConstraints для CRT.

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_X509_ALLOC_FAILED.

  **Форма вызова [`mbedtls_x509write_crt_set_basic_constraints`](../../docs/core_catalog/bindings/crypto.lm2#L1426):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_set_basic_constraints(input_ctx input_is_ca input_max_pathlen)
  ```

  **Реализация C:** [x509write_crt.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_crt.c&lang=ru#line-167)

  Источник: [x509_crt.h:1079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-1079) · [Адаптер LMX: crypto.lm2:1414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1414) · [x509_crt.h:1090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-1090) · [Адаптер LMX: crypto.lm2:1414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1414)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3247c7e90639ebc3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_crt_set_ext_key_usage`](../../docs/core_catalog/bindings/crypto.lm2#L1453)

  Установите расширение расширенного использования ключа (например, MBEDTLS_OID_SERVER_AUTH).

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_X509_ALLOC_FAILED.

  **Форма вызова [`mbedtls_x509write_crt_set_ext_key_usage`](../../docs/core_catalog/bindings/crypto.lm2#L1453):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_set_ext_key_usage(input_ctx input_exts)
  ```

  **Реализация C:** [x509write_crt.c:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_crt.c&lang=ru#line-328)

  Источник: [x509_crt.h:1129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-1129) · [Адаптер LMX: crypto.lm2:1443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1443) · [x509_crt.h:1139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-1139) · [Адаптер LMX: crypto.lm2:1443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1443)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c504870534cd20f1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_crt_set_extension`](../../docs/core_catalog/bindings/crypto.lm2#L1396)

  Общая function для добавления или замены расширения в CRT.

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_X509_ALLOC_FAILED.

  **Форма вызова [`mbedtls_x509write_crt_set_extension`](../../docs/core_catalog/bindings/crypto.lm2#L1396):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_set_extension(input_ctx input_oid input_oid_len input_critical input_val input_val_len)
  ```

  **Реализация C:** [x509write_crt.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_crt.c&lang=ru#line-158)

  Источник: [x509_crt.h:1061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-1061) · [Адаптер LMX: crypto.lm2:1379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1379) · [x509_crt.h:1074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-1074) · [Адаптер LMX: crypto.lm2:1379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1379)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ee2b3155101d06dc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_crt_set_issuer_key`](../../docs/core_catalog/bindings/crypto.lm2#L1493)

  Установите ключ эмитента, используемый для подписи сертификата.

  **Форма вызова [`mbedtls_x509write_crt_set_issuer_key`](../../docs/core_catalog/bindings/crypto.lm2#L1493):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_set_issuer_key(input_ctx input_key)
  ```

  **Реализация C:** [x509write_crt.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_crt.c&lang=ru#line-78)

  Источник: [x509_crt.h:1044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-1044) · [Адаптер LMX: crypto.lm2:1486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1486) · [x509_crt.h:1050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-1050) · [Адаптер LMX: crypto.lm2:1486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1486)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9b843348583e6a46).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_crt_set_key_usage`](../../docs/core_catalog/bindings/crypto.lm2#L1577)

  Установите flag расширения использования ключа (например, MBEDTLS_X509_KU_DIGITAL_SIGNATURE | MBEDTLS_X509_KU_KEY_CERT_SIGN)

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_X509_ALLOC_FAILED.

  **Форма вызова [`mbedtls_x509write_crt_set_key_usage`](../../docs/core_catalog/bindings/crypto.lm2#L1577):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_set_key_usage(input_ctx input_key_usage)
  ```

  **Реализация C:** [x509write_crt.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_crt.c&lang=ru#line-287)

  Источник: [x509_crt.h:1117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-1117) · [Адаптер LMX: crypto.lm2:1568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1568) · [x509_crt.h:1126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-1126) · [Адаптер LMX: crypto.lm2:1568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1568)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_948b26ce13043c87).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_crt_set_md_alg`](../../docs/core_catalog/bindings/crypto.lm2#L1438)

  Установите алгоритм MD, который будет использоваться для подписи (например, MBEDTLS_MD_SHA1).

  **Форма вызова [`mbedtls_x509write_crt_set_md_alg`](../../docs/core_catalog/bindings/crypto.lm2#L1438):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_set_md_alg(input_ctx input_md_alg)
  ```

  **Реализация C:** [x509write_crt.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_crt.c&lang=ru#line-66)

  Источник: [x509_crt.h:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-1052) · [Адаптер LMX: crypto.lm2:1431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1431) · [x509_crt.h:1059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-1059) · [Адаптер LMX: crypto.lm2:1431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1431)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_476b90a269518701).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_crt_set_ns_cert_type`](../../docs/core_catalog/bindings/crypto.lm2#L1563)

  Установите flag type сертификата Netscape (например, MBEDTLS_X509_NS_CERT_TYPE_SSL_CLIENT | MBEDTLS_X509_NS_CERT_TYPE_EMAIL)

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_X509_ALLOC_FAILED.

  **Форма вызова [`mbedtls_x509write_crt_set_ns_cert_type`](../../docs/core_catalog/bindings/crypto.lm2#L1563):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_set_ns_cert_type(input_ctx input_ns_cert_type)
  ```

  **Реализация C:** [x509write_crt.c:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_crt.c&lang=ru#line-369)

  Источник: [x509_crt.h:1142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-1142) · [Адаптер LMX: crypto.lm2:1554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1554) · [x509_crt.h:1151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-1151) · [Адаптер LMX: crypto.lm2:1554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1554)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_534527cac3f2b72e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_crt_set_serial`](../../docs/core_catalog/bindings/crypto.lm2#L1467)

  Установите серийный номер сертификата.

  **Результат:** 0 в случае успеха

  **Форма вызова [`mbedtls_x509write_crt_set_serial`](../../docs/core_catalog/bindings/crypto.lm2#L1467):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_set_serial(input_ctx input_serial)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарела: эта function устарела и будет удалена в будущей версии библиотеки. Вместо этого используйте mbedtls_x509write_crt_set_serial_raw().

  Примечание. Несмотря на то, что защита MBEDTLS_BIGNUM_C выглядит избыточной, поскольку X509 зависит от PK, а PK зависит от BIGNUM, это подчеркивает прямую зависимость между X509 и BIGNUM, которая в будущем будет прекращена.

  </details>

  **Реализация C:** [x509write_crt.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_crt.c&lang=ru#line-99)

  Источник: [x509_crt.h:952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-952) · [Адаптер LMX: crypto.lm2:1458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1458) · [x509_crt.h:969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-969) · [Адаптер LMX: crypto.lm2:1458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1458)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_55fa5ddbe796efab).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_crt_set_serial_raw`](../../docs/core_catalog/bindings/crypto.lm2#L1517)

  Установите серийный номер сертификата.

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_X509_BAD_INPUT_DATA, если предоставленный input buffer слишком велик (длиннее, чем MBEDTLS_X509_RFC5280_MAX_SERIAL_LEN).

  **Форма вызова [`mbedtls_x509write_crt_set_serial_raw`](../../docs/core_catalog/bindings/crypto.lm2#L1517):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_set_serial_raw(input_ctx input_serial input_serial_len)
  ```

  **Реализация C:** [x509write_crt.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_crt.c&lang=ru#line-122)

  Источник: [x509_crt.h:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-973) · [Адаптер LMX: crypto.lm2:1505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1505) · [x509_crt.h:986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-986) · [Адаптер LMX: crypto.lm2:1505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1505)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d10d8293e34a0524).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_crt_set_subject_key`](../../docs/core_catalog/bindings/crypto.lm2#L1500)

  Установите public key субъекта для сертификата

  **Форма вызова [`mbedtls_x509write_crt_set_subject_key`](../../docs/core_catalog/bindings/crypto.lm2#L1500):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_set_subject_key(input_ctx input_key)
  ```

  **Реализация C:** [x509write_crt.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_crt.c&lang=ru#line-72)

  Источник: [x509_crt.h:1036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-1036) · [Адаптер LMX: crypto.lm2:1486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1486) · [x509_crt.h:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-1042) · [Адаптер LMX: crypto.lm2:1486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1486)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_4495b8b088474909).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_crt_set_subject_key_identifier`](../../docs/core_catalog/bindings/crypto.lm2#L1886)

  Установите расширение subjectKeyIdentifier для CRT. Требуется, чтобы mbedtls_x509write_crt_set_subject_key() был вызван ранее.

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_X509_ALLOC_FAILED.

  **Форма вызова [`mbedtls_x509write_crt_set_subject_key_identifier`](../../docs/core_catalog/bindings/crypto.lm2#L1886):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_set_subject_key_identifier(input_ctx)
  ```

  <a id="worked-capi_ddab7ee83b58725f"></a>
  **Пример на LMX · `mbedtls_x509write_crt_set_subject_key_identifier`**

  Проверим, успешно ли завершился вызов `mbedtls_x509write_crt_set_subject_key_identifier`.

  ```lm2
  int: status := crypto\certificate\mbedtls\mbedtls_x509write_crt_set_subject_key_identifier(ctx)
  int: succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  **Реализация C:** [x509write_crt.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_crt.c&lang=ru#line-272)

  Источник: [x509_crt.h:1094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-1094) · [Адаптер LMX: crypto.lm2:1870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1870) · [x509_crt.h:1103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-1103) · [Адаптер LMX: crypto.lm2:1870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1870)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ddab7ee83b58725f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_crt_set_validity`](../../docs/core_catalog/bindings/crypto.lm2#L1374)

  Установите период действия сертификата. timestamp должны быть в строковом format для часового пояса UTC, т. е. "YYYYMMDDhhmmss", например. "20131231235959" на 31 декабря 2013 на 23:59:59

  **Результат:** 0, если timestamp была проанализирована успешно, или конкретный error code.

  **Форма вызова [`mbedtls_x509write_crt_set_validity`](../../docs/core_catalog/bindings/crypto.lm2#L1374):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_set_validity(input_ctx input_not_before input_not_after)
  ```

  **Реализация C:** [x509write_crt.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_crt.c&lang=ru#line-135)

  Источник: [x509_crt.h:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-989) · [Адаптер LMX: crypto.lm2:1362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1362) · [x509_crt.h:1003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-1003) · [Адаптер LMX: crypto.lm2:1362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1362)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9b9e3543540394c6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_csr_set_extension`](../../docs/core_catalog/bindings/crypto.lm2#L1614)

  Общая function для добавления или замены расширения в CSR.

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_X509_ALLOC_FAILED.

  **Форма вызова [`mbedtls_x509write_csr_set_extension`](../../docs/core_catalog/bindings/crypto.lm2#L1614):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_csr_set_extension(input_ctx input_oid input_oid_len input_critical input_val input_val_len)
  ```

  **Реализация C:** [x509write_csr.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_csr.c&lang=ru#line-73)

  Источник: [x509_csr.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=ru#line-308) · [Адаптер LMX: crypto.lm2:1597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1597) · [x509_csr.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=ru#line-321) · [Адаптер LMX: crypto.lm2:1597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1597)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_a97c6f41e8353990).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_csr_set_key`](../../docs/core_catalog/bindings/crypto.lm2#L1652)

  Установите ключ для CSR (public key будет включен, private key используется для подписи CSR при его записи)

  **Форма вызова [`mbedtls_x509write_csr_set_key`](../../docs/core_catalog/bindings/crypto.lm2#L1652):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_csr_set_key(input_ctx input_key)
  ```

  **Реализация C:** [x509write_csr.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_csr.c&lang=ru#line-61)

  Источник: [x509_csr.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=ru#line-245) · [Адаптер LMX: crypto.lm2:1645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1645) · [x509_csr.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=ru#line-252) · [Адаптер LMX: crypto.lm2:1645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1645)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0933532e21e7f696).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_csr_set_key_usage`](../../docs/core_catalog/bindings/crypto.lm2#L1698)

  Установите flag расширения использования ключа (например, MBEDTLS_X509_KU_DIGITAL_SIGNATURE | MBEDTLS_X509_KU_KEY_CERT_SIGN)

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_X509_ALLOC_FAILED.

  **Форма вызова [`mbedtls_x509write_csr_set_key_usage`](../../docs/core_catalog/bindings/crypto.lm2#L1698):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_csr_set_key_usage(input_ctx input_key_usage)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. flag decipherOnly из расширения использования ключа представлен bit 8 (т. е.
  0x8000 ), который обычно не может быть представлен в виде unsigned char. Поэтому flag decipherOnly (т.е.
  #MBEDTLS_X509_KU_DECIPHER_ONLY) невозможно установить с помощью этой function.

  </details>

  **Реализация C:** [x509write_csr.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_csr.c&lang=ru#line-88)

  Источник: [x509_csr.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=ru#line-263) · [Адаптер LMX: crypto.lm2:1689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1689) · [x509_csr.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=ru#line-280) · [Адаптер LMX: crypto.lm2:1689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1689)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9bc2077bfa830330).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_csr_set_md_alg`](../../docs/core_catalog/bindings/crypto.lm2#L1626)

  Установите алгоритм MD, который будет использоваться для подписи (например, MBEDTLS_MD_SHA1).

  **Форма вызова [`mbedtls_x509write_csr_set_md_alg`](../../docs/core_catalog/bindings/crypto.lm2#L1626):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_csr_set_md_alg(input_ctx input_md_alg)
  ```

  **Реализация C:** [x509write_csr.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_csr.c&lang=ru#line-56)

  Источник: [x509_csr.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=ru#line-254) · [Адаптер LMX: crypto.lm2:1619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1619) · [x509_csr.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=ru#line-261) · [Адаптер LMX: crypto.lm2:1619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1619)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_70e7080c35764806).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_csr_set_ns_cert_type`](../../docs/core_catalog/bindings/crypto.lm2#L1711)

  Установите flag type сертификата Netscape (например, MBEDTLS_X509_NS_CERT_TYPE_SSL_CLIENT | MBEDTLS_X509_NS_CERT_TYPE_EMAIL)

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_X509_ALLOC_FAILED.

  **Форма вызова [`mbedtls_x509write_csr_set_ns_cert_type`](../../docs/core_catalog/bindings/crypto.lm2#L1711):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_csr_set_ns_cert_type(input_ctx input_ns_cert_type)
  ```

  **Реализация C:** [x509write_csr.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_csr.c&lang=ru#line-111)

  Источник: [x509_csr.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=ru#line-296) · [Адаптер LMX: crypto.lm2:1702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1702) · [x509_csr.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=ru#line-305) · [Адаптер LMX: crypto.lm2:1702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1702)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_cb91089e7589546b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx` | Объект записи сертификата/CSR, в который заносятся поля. |
| `issuer_name`, `subject_name` | Имя издателя/субъекта в виде строки атрибутов DN, например `CN=example,O=Example`. |
| `san_list` | Список альтернативных имён субъекта для расширения SAN. |
| `version` | Код версии `MBEDTLS_X509_CRT_VERSION_*`. |

- [`crypto\certificate\mbedtls_x509write_crt_set_issuer_name`](../../docs/core_catalog/bindings/crypto.lm2#L1343)

  Установите имя эмитента для сертификата. Имена эмитентов должны содержать разделенный запятыми список type и значений OID: например. "C=UK,O=ARM,CN=Mbed TLS CA"

  **Результат:** 0, если имя издателя было проанализировано успешно, или конкретный error code.

  **Форма вызова [`mbedtls_x509write_crt_set_issuer_name`](../../docs/core_catalog/bindings/crypto.lm2#L1343):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_set_issuer_name(input_ctx input_issuer_name)
  ```

  **Реализация C:** [x509write_crt.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_crt.c&lang=ru#line-91)

  Источник: [x509_crt.h:1006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-1006) · [Адаптер LMX: crypto.lm2:1333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1333) · [x509_crt.h:1018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-1018) · [Адаптер LMX: crypto.lm2:1333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1333)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ff5f2ca2b133055e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_crt_set_subject_alternative_name`](../../docs/core_catalog/bindings/crypto.lm2#L1481)

  Установить альтернативное имя субъекта

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_X509_ALLOC_FAILED.

  **Форма вызова [`mbedtls_x509write_crt_set_subject_alternative_name`](../../docs/core_catalog/bindings/crypto.lm2#L1481):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_set_subject_alternative_name(input_ctx input_san_list)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: "dnsName", "uniformResourceIdentifier", "IP address",
  "otherName",  и "DirectoryName", как определено в RFC 5280,
  a, поддерживаются.

  </details>

  **Реализация C:** [x509write_crt.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_crt.c&lang=ru#line-151)

  Источник: [x509_crt.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-232) · [Адаптер LMX: crypto.lm2:1472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1472) · [x509_crt.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-244) · [Адаптер LMX: crypto.lm2:1472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1472)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_407dcc0b3988c4e7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_crt_set_subject_name`](../../docs/core_catalog/bindings/crypto.lm2#L1357)

  Установите имя субъекта для сертификата. Имена субъектов должны содержать разделенный запятыми список type и значений OID: например. "C=UK,O=ARM,CN=Mbed TLS Server 1"

  **Результат:** 0, если имя субъекта было проанализировано успешно, или конкретный error code.

  **Форма вызова [`mbedtls_x509write_crt_set_subject_name`](../../docs/core_catalog/bindings/crypto.lm2#L1357):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_set_subject_name(input_ctx input_subject_name)
  ```

  **Реализация C:** [x509write_crt.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_crt.c&lang=ru#line-84)

  Источник: [x509_crt.h:1021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-1021) · [Адаптер LMX: crypto.lm2:1347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1347) · [x509_crt.h:1033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-1033) · [Адаптер LMX: crypto.lm2:1347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1347)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e1ea0f1e05ce5e0e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_crt_set_version`](../../docs/core_catalog/bindings/crypto.lm2#L1409)

  Установите версию сертификата по умолчанию: MBEDTLS_X509_CRT_VERSION_3.

  **Форма вызова [`mbedtls_x509write_crt_set_version`](../../docs/core_catalog/bindings/crypto.lm2#L1409):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_set_version(input_ctx input_version)
  ```

  <a id="worked-capi_b62a65e226a8b98a"></a>
  **Пример на LMX · `mbedtls_x509write_crt_set_version`**

  Вызовем `mbedtls_x509write_crt_set_version` только при изменении настроек.

  ```lm2
  if: settingsChanged
      crypto\certificate\mbedtls\mbedtls_x509write_crt_set_version(ctx version)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  **Реализация C:** [x509write_crt.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_crt.c&lang=ru#line-60)

  Источник: [x509_crt.h:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-941) · [Адаптер LMX: crypto.lm2:1401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1401) · [x509_crt.h:949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-949) · [Адаптер LMX: crypto.lm2:1401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1401)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b62a65e226a8b98a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_csr_set_subject_alternative_name`](../../docs/core_catalog/bindings/crypto.lm2#L1640)

  Установить альтернативное имя субъекта

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_X509_ALLOC_FAILED.

  **Форма вызова [`mbedtls_x509write_csr_set_subject_alternative_name`](../../docs/core_catalog/bindings/crypto.lm2#L1640):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_csr_set_subject_alternative_name(input_ctx input_san_list)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Поддерживаются только "dnsName", "uniformResourceIdentifier"  и "otherName", как определено в RFC 5280, a.

  </details>

  **Реализация C:** [x509write_csr.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_csr.c&lang=ru#line-82)

  Источник: [x509_csr.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=ru#line-282) · [Адаптер LMX: crypto.lm2:1631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1631) · [x509_csr.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=ru#line-293) · [Адаптер LMX: crypto.lm2:1631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1631)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_cafe7e3533775b2d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_csr_set_subject_name`](../../docs/core_catalog/bindings/crypto.lm2#L1592)

  Установите имя субъекта для CSR. Имена субъектов должны содержать разделенный запятыми список type и значений OID: например. "C=UK,O=ARM,CN=Mbed TLS Server 1"

  **Результат:** 0, если имя субъекта было проанализировано успешно, или конкретный error code.

  **Форма вызова [`mbedtls_x509write_csr_set_subject_name`](../../docs/core_catalog/bindings/crypto.lm2#L1592):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_csr_set_subject_name(input_ctx input_subject_name)
  ```

  **Реализация C:** [x509write_csr.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_csr.c&lang=ru#line-66)

  Источник: [x509_csr.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=ru#line-230) · [Адаптер LMX: crypto.lm2:1582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1582) · [x509_csr.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=ru#line-242) · [Адаптер LMX: crypto.lm2:1582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1582)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_fe6f42099d19971a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

<a id="purpose-properties"></a>
## Поля, расширения и ресурсы

Запросы читают поля сертификата; подготовка и освобождение управляют временем жизни его контекста.

| Аргументы | Назначение и применение |
| --- | --- |
| `crt`, `ctx`, `ext_type` | Сертификат или состояние возобновляемой проверки; `ext_type` — битовая маска проверяемых расширений. |
| `buf`, `size`, `prefix` | Выходное текстовое представление, ёмкость в байтах и префикс строк. |
| `dn`, `serial`, `san` | Узел `dn`, серийный номер или разобранное `san`. `dn_get_next` переходит к следующему RDN, `free_subject_alt_name` освобождает `san`. |
| `head`, `name` | Выходной список имён и входная строка `dn` для `string_to_names`. |
| `t1`, `t2`, `from`, `to` | Календарные значения для сравнения; `from/to` сравниваются с текущим системным временем в проверках будущего/прошлого. |
| `tt`, `now` | Входное время `mbedtls_time_t` и выходные календарные поля UTC. |

- [`crypto\certificate\mbedtls_x509_crt_free`](../../docs/core_catalog/bindings/crypto.lm2#L1802)

  Отменить распределение всех данных сертификата

  **Форма вызова [`mbedtls_x509_crt_free`](../../docs/core_catalog/bindings/crypto.lm2#L1802):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_free(input_crt)
  ```

  **Реализация C:** [x509_crt.c:3237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=ru#line-3237)

  Источник: [x509_crt.h:882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-882) · [Адаптер LMX: crypto.lm2:1797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1797) · [x509_crt.h:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-887) · [Адаптер LMX: crypto.lm2:1797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1797)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_cbf9b5f159d97c14).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_crt_get_ca_istrue`](../../docs/core_catalog/bindings/crypto.lm2#L1740)

  Доступ к field ca_istrue.

  **Результат:** `1`, если это сертификат CA, `0` в противном случае.
  MBEDTLS_ERR_X509_INVALID_EXTENSIONS, если сертификат не содержит расширения необязательного базового ограничения.

  **Форма вызова [`mbedtls_x509_crt_get_ca_istrue`](../../docs/core_catalog/bindings/crypto.lm2#L1740):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_get_ca_istrue(input_crt)
  ```

  **Реализация C:** [x509_crt.c:3303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=ru#line-3303)

  Источник: [x509_crt.h:919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-919) · [Адаптер LMX: crypto.lm2:1732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1732) · [x509_crt.h:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-929) · [Адаптер LMX: crypto.lm2:1732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1732)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6c78e4f53ccd0681).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_crt_has_ext_type`](../../docs/core_catalog/bindings/crypto.lm2#L977)

  Сертификат запроса для данного type расширения

  **Результат:** 0, если данный type расширения отсутствует, в противном случае ненулевое значение.

  **Форма вызова [`mbedtls_x509_crt_has_ext_type`](../../docs/core_catalog/bindings/crypto.lm2#L977):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_has_ext_type(input_ctx input_ext_type)
  ```

  **Реализация в заголовке:** [x509_crt.h:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-913) · [Адаптер LMX: crypto.lm2:967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-967)

  Источник: [x509_crt.h:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-902) · [Адаптер LMX: crypto.lm2:967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-967) · [x509_crt.h:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-913) · [Адаптер LMX: crypto.lm2:967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-967)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_699000f2ea9b5340).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_crt_info`](../../docs/core_catalog/bindings/crypto.lm2#L860)

  Возвращает информационную string о сертификате.

  **Результат:** Длина записанной string (не включая завершаемый нулевой byte) или отрицательный error code.

  **Форма вызова [`mbedtls_x509_crt_info`](../../docs/core_catalog/bindings/crypto.lm2#L860):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_info(input_buf input_size input_prefix input_crt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает информационную string о сертификате.

  </details>

  **Реализация C:** [x509_crt.c:1756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=ru#line-1756)

  Источник: [x509_crt.c:1751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=ru#line-1751) · [x509_crt.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-569) · [Адаптер LMX: crypto.lm2:847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-847)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_309f97a65d8aeffd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_crt_init`](../../docs/core_catalog/bindings/crypto.lm2#L1808)

  Инициализировать сертификат (цепочку)

  **Форма вызова [`mbedtls_x509_crt_init`](../../docs/core_catalog/bindings/crypto.lm2#L1808):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_init(input_crt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Инициализация цепочки сертификатов

  </details>

  **Реализация C:** [x509_crt.c:3229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=ru#line-3229)

  Источник: [x509_crt.c:3226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=ru#line-3226) · [x509_crt.h:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-875) · [Адаптер LMX: crypto.lm2:1797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1797)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b15720dcc292eb34).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_crt_restart_free`](../../docs/core_catalog/bindings/crypto.lm2#L1819)

  Освободите компоненты context перезапуска.

  **Форма вызова [`mbedtls_x509_crt_restart_free`](../../docs/core_catalog/bindings/crypto.lm2#L1819):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_restart_free(input_ctx)
  ```

  **Реализация C:** [x509_crt.c:3292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=ru#line-3292)

  Источник: [x509_crt.c:3289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=ru#line-3289) · [x509_crt.h:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-895) · [Адаптер LMX: crypto.lm2:1813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1813)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_4db2f6af0d8766e5).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_crt_restart_init`](../../docs/core_catalog/bindings/crypto.lm2#L1826)

  Инициализировать context перезапуска

  **Форма вызова [`mbedtls_x509_crt_restart_init`](../../docs/core_catalog/bindings/crypto.lm2#L1826):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_restart_init(input_ctx)
  ```

  **Реализация C:** [x509_crt.c:3274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=ru#line-3274)

  Источник: [x509_crt.c:3271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=ru#line-3271) · [x509_crt.h:890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=ru#line-890) · [Адаптер LMX: crypto.lm2:1813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1813)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_57086e73b16227bf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_dn_get_next`](../../docs/core_catalog/bindings/crypto.lm2#L1854)

  Верните следующий относительный DN в имени X509.

  **Результат:** pointer на первую пару атрибут-значение следующего RDN в последовательности или NULL, если достигнут конец.

  **Форма вызова [`mbedtls_x509_dn_get_next`](../../docs/core_catalog/bindings/crypto.lm2#L1854):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_dn_get_next(input_dn)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Предполагаемое использование — сравнение результата function с dn->next для обнаружения границ многозначных RDN.

  </details>

  **Реализация в заголовке:** [x509.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509.h&lang=ru#line-354) · [Адаптер LMX: crypto.lm2:1847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1847)

  Источник: [x509.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509.h&lang=ru#line-343) · [Адаптер LMX: crypto.lm2:1847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1847) · [x509.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509.h&lang=ru#line-354) · [Адаптер LMX: crypto.lm2:1847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1847)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_4ce3df3163a60619).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_dn_gets`](../../docs/core_catalog/bindings/crypto.lm2#L928)

  Сохраните сертификат DN в печатной форме в buf; будет записано не более размера символов.

  **Результат:** Длина записанной string (не включая завершаемый нулевой byte) или отрицательный error code.

  **Форма вызова [`mbedtls_x509_dn_gets`](../../docs/core_catalog/bindings/crypto.lm2#L928):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_dn_gets(input_buf input_size input_dn)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Сохраните имя в печатной форме в buf; будет записано не более размера символов

  </details>

  **Реализация C:** [x509.c:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509.c&lang=ru#line-812)

  Источник: [x509.c:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509.c&lang=ru#line-808) · [x509.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509.h&lang=ru#line-312) · [Адаптер LMX: crypto.lm2:917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-917)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6a1ea28e36e0ccf3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_free_subject_alt_name`](../../docs/core_catalog/bindings/crypto.lm2#L1865)

  Отменить распределение всех данных, связанных с альтернативным именем субъекта.

  **Форма вызова [`mbedtls_x509_free_subject_alt_name`](../../docs/core_catalog/bindings/crypto.lm2#L1865):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_free_subject_alt_name(input_san)
  ```

  **Реализация C:** [x509.c:1503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509.c&lang=ru#line-1503)

  Источник: [x509.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509.h&lang=ru#line-463) · [Адаптер LMX: crypto.lm2:1859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1859) · [x509.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509.h&lang=ru#line-468) · [Адаптер LMX: crypto.lm2:1859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1859)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_15e87e1e93d600a1).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_serial_gets`](../../docs/core_catalog/bindings/crypto.lm2#L912)

  Сохраните серийный номер сертификата в печатной форме в buf; будет записано не более размера символов.

  **Результат:** Длина записанной string (не включая завершаемый нулевой byte) или отрицательный error code.

  **Форма вызова [`mbedtls_x509_serial_gets`](../../docs/core_catalog/bindings/crypto.lm2#L912):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_serial_gets(input_buf input_size input_serial)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Сохраните серийный номер в печатном виде в buf; будет записано не более размера символов

  </details>

  **Реализация C:** [x509.c:945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509.c&lang=ru#line-945)

  Источник: [x509.c:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509.c&lang=ru#line-941) · [x509.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509.h&lang=ru#line-363) · [Адаптер LMX: crypto.lm2:901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-901)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_27d7fb2f92d9ceea).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_string_to_names`](../../docs/core_catalog/bindings/crypto.lm2#L1727)

  Преобразуйте string сертификата DN `name` в связанный список mbedtls_x509_name (эквивалент mbedtls_asn1_named_data).

  **Результат:** 0 в случае успеха или отрицательный error code.

  **Форма вызова [`mbedtls_x509_string_to_names`](../../docs/core_catalog/bindings/crypto.lm2#L1727):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_string_to_names(input_head input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Эта function выделяет связанный список и помещает pointer заголовка в `head.`. Этот список позже необходимо освободить вызовом mbedtls_asn1_free_named_data_list().

  </details>

  **Реализация C:** [x509_create.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_create.c&lang=ru#line-281)

  Источник: [x509.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509.h&lang=ru#line-325) · [Адаптер LMX: crypto.lm2:1716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1716) · [x509.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509.h&lang=ru#line-341) · [Адаптер LMX: crypto.lm2:1716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1716)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9e93f22eaaacad15).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_time_cmp`](../../docs/core_catalog/bindings/crypto.lm2#L1765)

  Сравнить пару mbedtls_x509_time.

  **Результат:** < 0, если t1 предшествует t2, 0, если t1 равно t2
  > 0, если t1 после t2

  **Форма вызова [`mbedtls_x509_time_cmp`](../../docs/core_catalog/bindings/crypto.lm2#L1765):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_time_cmp(input_t1 input_t2)
  ```

  **Реализация C:** [x509.c:1036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509.c&lang=ru#line-1036)

  Источник: [x509.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509.h&lang=ru#line-376) · [Адаптер LMX: crypto.lm2:1756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1756) · [x509.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509.h&lang=ru#line-386) · [Адаптер LMX: crypto.lm2:1756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1756)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_5fdf193c11a623cd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_time_gmtime`](../../docs/core_catalog/bindings/crypto.lm2#L824)

  Заполните mbedtls_x509_time предоставленным mbedtls_time_t.

  **Результат:** `0` в случае успеха Ненулевое return value в случае неудачи.

  **Форма вызова [`mbedtls_x509_time_gmtime`](../../docs/core_catalog/bindings/crypto.lm2#L824):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_time_gmtime(input_tt input_now)
  ```

  **Реализация C:** [x509.c:1053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509.c&lang=ru#line-1053)

  Источник: [x509.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509.h&lang=ru#line-389) · [Адаптер LMX: crypto.lm2:815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-815) · [x509.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509.h&lang=ru#line-398) · [Адаптер LMX: crypto.lm2:815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-815)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_a90eb9fb7a2677e7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_time_is_future`](../../docs/core_catalog/bindings/crypto.lm2#L1752)

  Сравните данный mbedtls_x509_time с системным временем и определите, произойдет ли это в будущем.

  **Результат:** 1, если указанное время находится в будущем или произошла ошибка, 0 в противном случае.

  **Форма вызова [`mbedtls_x509_time_is_future`](../../docs/core_catalog/bindings/crypto.lm2#L1752):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_time_is_future(input_from)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Предполагаемое использование — "if( is_future( valid_from ) ) ERROR".
  Следовательно, return value 1 при внутренних ошибках.

  </details>

  **Реализация C — варианты исходников:** [x509.c:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509.c&lang=ru#line-1086) · [x509.c:1105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509.c&lang=ru#line-1105)

  Источник: [x509.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509.h&lang=ru#line-415) · [Адаптер LMX: crypto.lm2:1745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1745) · [x509.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509.h&lang=ru#line-427) · [Адаптер LMX: crypto.lm2:1745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1745)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_2db30f68c895ef4f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_time_is_past`](../../docs/core_catalog/bindings/crypto.lm2#L1776)

  Сравните данный mbedtls_x509_time с системным временем и определите, осталось ли оно в прошлом.

  **Результат:** 1, если заданное время прошло или произошла ошибка, 0 в противном случае.

  **Форма вызова [`mbedtls_x509_time_is_past`](../../docs/core_catalog/bindings/crypto.lm2#L1776):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_time_is_past(input_to)
  ```

  <a id="worked-capi_101ccdbd31d66311"></a>
  **Пример на LMX · `mbedtls_x509_time_is_past`**

  Сохраним ответ `mbedtls_x509_time_is_past` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  int: flag := crypto\certificate\mbedtls\mbedtls_x509_time_is_past(to)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Предполагаемое использование — "if( is_past( valid_to ) ) ERROR".
  Следовательно, return value 1 при внутренних ошибках.

  </details>

  **Реализация C — варианты исходников:** [x509.c:1075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509.c&lang=ru#line-1075) · [x509.c:1099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509.c&lang=ru#line-1099)

  Источник: [x509.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509.h&lang=ru#line-401) · [Адаптер LMX: crypto.lm2:1769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1769) · [x509.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509.h&lang=ru#line-413) · [Адаптер LMX: crypto.lm2:1769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-1769)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_101ccdbd31d66311).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

[Все группы операторов](../operators.ru.md)
