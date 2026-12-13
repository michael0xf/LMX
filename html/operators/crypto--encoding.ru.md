# Кодирование и разбор

Кодирование и разбор — библиотеки libsodium и Mbed TLS.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `crypto`.

Эти методы преобразуют представление ключей и двоичных данных: ASN.1 задаёт структуру, PEM добавляет текстовую оболочку, Base64 и hex кодируют байты. При декодировании проверяют длину результата и ошибку разбора.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L2219) | Аутентифицированное шифрование, хеширование и защищённая память. |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L10101) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |

<a id="purpose-encoding"></a>
## Кодирование и разбор

### Разбор ASN.1

Разбор читает тег и длину, затем значение соответствующего элемента.

| Аргументы | Назначение и применение |
| --- | --- |
| `p`, `end` | Текущая позиция разбора и конец входного диапазона. При успехе `*p` сдвигается за разобранную часть. |
| `alg`, `params`, `bs`, `X`, `cur` | Выходные описания алгоритма, его параметров, битовой строки, большого числа или последовательности. |
| `val`, `len` | У `get_*` — выходное значение или длина содержимого; у поиска `len` — длина `oid`, у `store_named_data` `val` — входные байты. |
| `list`, `head`, `entry`, `name`, `seq` | Список или узел ASN.1. `store_named_data` обновляет голову `list`; функции `free_*` освобождают соответствующие узлы. `name` здесь — узел списка, а не строка. |
| `oid`, `oid_len`, `val_len` | Искомый/добавляемый `oid` и его длина; `val_len` задаёт длину сохраняемого значения в байтах. |
| `tag`, `tag_must_mask`, `tag_must_val`, `tag_may_mask`, `tag_may_val` | Ожидаемый тег; маски и значения задают обязательные и допускаемые теги при обходе последовательности. |
| `cb`, `ctx` | Callback для найденных элементов и передаваемые ему пользовательские данные. |

- [`crypto\mbedtls_asn1_find_named_data`](../../docs/core_catalog/bindings/crypto.lm2#L13646)

  Найдите конкретную запись named_data в последовательности или списке на основе OID.

  **Результат:** NULL, если не найден, или pointer на существующую запись.

  **Форма вызова [`mbedtls_asn1_find_named_data`](../../docs/core_catalog/bindings/crypto.lm2#L13646):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_find_named_data(input_list input_oid input_len)
  ```

  **Реализация C:** [asn1parse.c:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=ru#line-453)

  Источник: [asn1.h:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=ru#line-585) · [Адаптер LMX: crypto.lm2:13635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13635) · [asn1.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=ru#line-595) · [Адаптер LMX: crypto.lm2:13635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13635)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_a8fa03a87f232825).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_free_named_data`](../../docs/core_catalog/bindings/crypto.lm2#L23556)

  Бесплатная запись mbedtls_asn1_named_data

  **Форма вызова [`mbedtls_asn1_free_named_data`](../../docs/core_catalog/bindings/crypto.lm2#L23556):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_free_named_data(input_entry)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарела: эта function устарела и будет удалена в будущей версии библиотеки.
  Пожалуйста, используйте mbedtls_asn1_free_named_data_list() или mbedtls_asn1_free_named_data_list_shallow().

  </details>

  **Реализация C:** [asn1parse.c:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=ru#line-420)

  Источник: [asn1.h:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=ru#line-599) · [Адаптер LMX: crypto.lm2:23549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23549) · [asn1.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=ru#line-611) · [Адаптер LMX: crypto.lm2:23549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23549)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6d5bea8b242b2231).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_free_named_data_list`](../../docs/core_catalog/bindings/crypto.lm2#L24519)

  Освободите все записи в списке mbedtls_asn1_named_data.

  **Форма вызова [`mbedtls_asn1_free_named_data_list`](../../docs/core_catalog/bindings/crypto.lm2#L24519):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_free_named_data_list(input_head)
  ```

  **Реализация C:** [asn1parse.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=ru#line-433)

  Источник: [asn1.h:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=ru#line-614) · [Адаптер LMX: crypto.lm2:24512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-24512) · [asn1.h:622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=ru#line-622) · [Адаптер LMX: crypto.lm2:24512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-24512)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8c9b7fd7edc29831).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_free_named_data_list_shallow`](../../docs/core_catalog/bindings/crypto.lm2#L23566)

  Освободите все мелкие записи в списке mbedtls_asn1_named_data, но не освобождайте внутренние целевые pointer.

  **Форма вызова [`mbedtls_asn1_free_named_data_list_shallow`](../../docs/core_catalog/bindings/crypto.lm2#L23566):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_free_named_data_list_shallow(input_name)
  ```

  **Реализация C:** [asn1parse.c:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=ru#line-445)

  Источник: [asn1.h:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=ru#line-624) · [Адаптер LMX: crypto.lm2:23560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23560) · [asn1.h:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=ru#line-631) · [Адаптер LMX: crypto.lm2:23560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23560)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_314a74a07d10da9f).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_get_alg`](../../docs/core_catalog/bindings/crypto.lm2#L21738)

  Получите последовательность AlgorithmIdentifier ASN.1 . Обновляет pointer сразу за полным AlgorithmIdentifier.

  **Результат:** 0 в случае успеха или конкретный error code ASN.1  или MPI.

  **Форма вызова [`mbedtls_asn1_get_alg`](../../docs/core_catalog/bindings/crypto.lm2#L21738):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_get_alg(input_p input_end input_alg input_params)
  ```

  **Реализация C:** [asn1parse.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=ru#line-351)

  Источник: [asn1.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=ru#line-546) · [Адаптер LMX: crypto.lm2:21723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21723) · [asn1.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=ru#line-562) · [Адаптер LMX: crypto.lm2:21723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21723)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d28b87d7ef15a641).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_get_alg_null`](../../docs/core_catalog/bindings/crypto.lm2#L21718)

  Получите последовательность AlgorithmIdentifier ASN.1  с NULL или без параметров. Обновляет pointer сразу за полным AlgorithmIdentifier.

  **Результат:** 0 в случае успеха или конкретный error code ASN.1  или MPI.

  **Форма вызова [`mbedtls_asn1_get_alg_null`](../../docs/core_catalog/bindings/crypto.lm2#L21718):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_get_alg_null(input_p input_end input_alg)
  ```

  **Реализация C:** [asn1parse.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=ru#line-399)

  Источник: [asn1.h:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=ru#line-566) · [Адаптер LMX: crypto.lm2:21705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21705) · [asn1.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=ru#line-581) · [Адаптер LMX: crypto.lm2:21705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21705)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7df1da18cc68ac4f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_get_bitstring`](../../docs/core_catalog/bindings/crypto.lm2#L21700)

  Получите битовую строку ASN.1 tag и ее значение. Обновляет pointer сразу за полным тегом.

  **Результат:** 0 в случае успеха.
  #MBEDTLS_ERR_ASN1_LENGTH_MISMATCH, если входные данные содержат дополнительные данные после действительного BIT STRING.
  An ASN.1 , error code, если входные данные не начинаются с действительного ASN.1 BIT STRING.

  **Форма вызова [`mbedtls_asn1_get_bitstring`](../../docs/core_catalog/bindings/crypto.lm2#L21700):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_get_bitstring(input_p input_end input_bs)
  ```

  **Реализация C:** [asn1parse.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=ru#line-182)

  Источник: [asn1.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=ru#line-312) · [Адаптер LMX: crypto.lm2:21687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21687) · [asn1.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=ru#line-329) · [Адаптер LMX: crypto.lm2:21687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21687)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d5bef2acae08c78a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_get_bitstring_null`](../../docs/core_catalog/bindings/crypto.lm2#L21820)

  Получите битовую string ASN.1 tag без неиспользуемых bit и ее значения. Обновляет pointer на начало string bit/октетов.

  **Результат:** 0 в случае успеха.
  #MBEDTLS_ERR_ASN1_INVALID_DATA, если ввод начинается с действительного BIT STRING  с ненулевым количеством неиспользуемых bit.
  error code ASN.1 , если ввод не начинается с действительного ASN.1 BIT STRING..

  **Форма вызова [`mbedtls_asn1_get_bitstring_null`](../../docs/core_catalog/bindings/crypto.lm2#L21820):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_get_bitstring_null(input_p input_end input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получить битовую string без неиспользуемых bit

  </details>

  **Реализация C:** [asn1parse.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=ru#line-271)

  Источник: [asn1parse.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=ru#line-268) · [asn1.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=ru#line-332) · [Адаптер LMX: crypto.lm2:21806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21806)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_26dcec48bcc7861b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_get_bool`](../../docs/core_catalog/bindings/crypto.lm2#L21660)

  Получите boolean ASN.1 tag и его значение. Обновляет pointer сразу за полным тегом.

  **Результат:** 0 в случае успеха.
  error code ASN.1 , если ввод не начинается с действительного ASN.1 BOOLEAN..

  **Форма вызова [`mbedtls_asn1_get_bool`](../../docs/core_catalog/bindings/crypto.lm2#L21660):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_get_bool(input_p input_end input_val)
  ```

  **Реализация C:** [asn1parse.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=ru#line-80)

  Источник: [asn1.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=ru#line-251) · [Адаптер LMX: crypto.lm2:21648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21648) · [asn1.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=ru#line-266) · [Адаптер LMX: crypto.lm2:21648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21648)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ec2361df68e763cb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_get_enum`](../../docs/core_catalog/bindings/crypto.lm2#L21671)

  Получите нумерованный тег ASN.1 tag и его значение. Обновляет pointer сразу за полным тегом.

  **Результат:** 0 в случае успеха.
  error code ASN.1 , если ввод не начинается с допустимого ASN.1 ENUMERATED.
  #MBEDTLS_ERR_ASN1_INVALID_LENGTH, если проанализированное значение не помещается в `int.`.

  **Форма вызова [`mbedtls_asn1_get_enum`](../../docs/core_catalog/bindings/crypto.lm2#L21671):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_get_enum(input_p input_end input_val)
  ```

  **Реализация C:** [asn1parse.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=ru#line-155)

  Источник: [asn1.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=ru#line-291) · [Адаптер LMX: crypto.lm2:21648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21648) · [asn1.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=ru#line-308) · [Адаптер LMX: crypto.lm2:21648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21648)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_52b2099bf364df6c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_get_int`](../../docs/core_catalog/bindings/crypto.lm2#L21682)

  Получите integer ASN.1 tag и его значение. Обновляет pointer сразу за полным тегом.

  **Результат:** 0 в случае успеха.
  error code ASN.1 , если ввод не начинается с допустимого ASN.1 INTEGER.
  #MBEDTLS_ERR_ASN1_INVALID_LENGTH, если проанализированное значение не помещается в `int.`.

  **Форма вызова [`mbedtls_asn1_get_int`](../../docs/core_catalog/bindings/crypto.lm2#L21682):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_get_int(input_p input_end input_val)
  ```

  **Реализация C:** [asn1parse.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=ru#line-148)

  Источник: [asn1.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=ru#line-270) · [Адаптер LMX: crypto.lm2:21648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21648) · [asn1.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=ru#line-287) · [Адаптер LMX: crypto.lm2:21648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21648)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_a9de755443b8945e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_get_len`](../../docs/core_catalog/bindings/crypto.lm2#L21832)

  Получите длину ASN.1 element. Обновляет pointer сразу за длиной.

  **Результат:** 0 в случае успеха.
  #MBEDTLS_ERR_ASN1_OUT_OF_DATA, если элемент ASN.1 element заканчивается за пределами `end.`.
  #MBEDTLS_ERR_ASN1_INVALID_LENGTH, если длина не поддается анализу.

  **Форма вызова [`mbedtls_asn1_get_len`](../../docs/core_catalog/bindings/crypto.lm2#L21832):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_get_len(input_p input_end input_len)
  ```

  <a id="worked-capi_e01732b891deb179"></a>
  **Пример на LMX · `mbedtls_asn1_get_len`**

  Проверим, успешно ли завершился вызов `mbedtls_asn1_get_len`.

  ```lm2
  int: status := crypto\mbedtls\mbedtls_asn1_get_len(p end len), succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ASN.1 DER  процедуры декодирования

  </details>

  **Реализация C:** [asn1parse.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=ru#line-28)

  Источник: [asn1parse.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=ru#line-25) · [asn1.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=ru#line-202) · [Адаптер LMX: crypto.lm2:21806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21806)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e01732b891deb179).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_get_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L21785)

  Получите integer ASN.1 tag и его значение. Обновляет pointer сразу за полным тегом.

  **Результат:** 0 в случае успеха.
  error code ASN.1 , если ввод не начинается с допустимого ASN.1 INTEGER.
  #MBEDTLS_ERR_ASN1_INVALID_LENGTH, если анализируемое значение не помещается в `int.`. error code MPI, если анализируемое значение слишком велико.

  **Форма вызова [`mbedtls_asn1_get_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L21785):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_get_mpi(input_p input_end input_X)
  ```

  **Реализация C:** [asn1parse.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=ru#line-163)

  Источник: [asn1.h:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=ru#line-523) · [Адаптер LMX: crypto.lm2:21771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21771) · [asn1.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=ru#line-541) · [Адаптер LMX: crypto.lm2:21771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21771)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d9b893ab901685d9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_get_sequence_of`](../../docs/core_catalog/bindings/crypto.lm2#L21766)

  Анализирует и разделяет ASN.1 "SEQUENCE OF <tag>". Обновляет pointer сразу за тегом полной последовательности.

  **Результат:** 0 в случае успеха.
  #MBEDTLS_ERR_ASN1_LENGTH_MISMATCH, если входные данные содержат дополнительные данные после действительного SEQUENCE OF `tag.`
  #MBEDTLS_ERR_ASN1_UNEXPECTED_TAG, если входные данные начинаются с ASN.1 SEQUENCE , в котором элемент имеет тег, отличный от `tag.`
  #MBEDTLS_ERR_ASN1_ALLOC_FAILED, если не удалось выделить memory.
  error code ASN.1 , если ввод не начинается с действительного ASN.1 SEQUENCE..

  **Форма вызова [`mbedtls_asn1_get_sequence_of`](../../docs/core_catalog/bindings/crypto.lm2#L21766):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_get_sequence_of(input_p input_end input_cur input_tag)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function выделяет memory для элементов последовательности. Вы можете освободить выделенную memory с помощью mbedtls_asn1_sequence_free().

  *кур. Если последовательность действительна и непуста, эта function устанавливает для `cur->buf.tag` значение `tag.`. Это позволяет вызывающим сторонам различать пустую последовательность и последовательность из одного элемента.

  Разбирает и разбивает ASN.1 "SEQUENCE OF <tag>"

  примечание: в случае ошибки эта function может вернуть частичный список в `cur.`. Перед вызовом этой function необходимо установить `cur->next = NULL`!
  В противном случае невозможно отличить ранее ненулевой pointer от pointer на object, выделенный этой function.

  Примечание. Если последовательность пуста, эта function не изменяет

  </details>

  **Реализация C:** [asn1parse.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=ru#line-339)

  Источник: [asn1parse.c:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=ru#line-336) · [asn1.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=ru#line-354) · [Адаптер LMX: crypto.lm2:21743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21743)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_a0161113dae0d593).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_get_tag`](../../docs/core_catalog/bindings/crypto.lm2#L21855)

  Получите тег и длину элемента. Проверьте наличие запрошенного тега. Обновляет pointer сразу за тегом и длиной.

  **Результат:** 0 в случае успеха.
  #MBEDTLS_ERR_ASN1_UNEXPECTED_TAG, если данные не начинаются с запрошенного тега.
  #MBEDTLS_ERR_ASN1_OUT_OF_DATA, если ASN.1 element заканчивается за пределами `end.`
  #MBEDTLS_ERR_ASN1_INVALID_LENGTH, если длина не поддается анализу.

  **Форма вызова [`mbedtls_asn1_get_tag`](../../docs/core_catalog/bindings/crypto.lm2#L21855):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_get_tag(input_p input_end input_len input_tag)
  ```

  **Реализация C:** [asn1parse.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=ru#line-61)

  Источник: [asn1.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=ru#line-224) · [Адаптер LMX: crypto.lm2:21837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21837) · [asn1.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=ru#line-245) · [Адаптер LMX: crypto.lm2:21837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21837)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_abd6a5a53c27d32c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_sequence_free`](../../docs/core_catalog/bindings/crypto.lm2#L23577)

  Освободите представление связанного списка, выделенного в heap, для последовательности ASN.1 , включая первый элемент.

  **Форма вызова [`mbedtls_asn1_sequence_free`](../../docs/core_catalog/bindings/crypto.lm2#L23577):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_sequence_free(input_seq)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Существует два распространенных способа управления memory, используемой для представления анализируемой последовательности ASN.1 :
  - Выделите головной узел `mbedtls_asn1_sequence *head` с помощью mbedtls_calloc().
  Передайте этот узел в качестве argument `cur` в mbedtls_asn1_get_sequence_of().
  Когда вы закончите обработку последовательности, вызовите mbedtls_asn1_sequence_free() для `head`.
  — Выделите головной узел `mbedtls_asn1_sequence *head` любым способом, например в stack. Убедитесь, что `head->next == NULL`.
  Передайте `head` в качестве argument `cur` в mbedtls_asn1_get_sequence_of().
  Когда вы закончите обработку последовательности, вызовите mbedtls_asn1_sequence_free() для `head->cur`, а затем освободите `head` соответствующим образом.

  </details>

  **Реализация C:** [asn1parse.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=ru#line-293)

  Источник: [asn1.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=ru#line-405) · [Адаптер LMX: crypto.lm2:23571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23571) · [asn1.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=ru#line-426) · [Адаптер LMX: crypto.lm2:23571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23571)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_1b5ccad93a494b8b).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_store_named_data`](../../docs/core_catalog/bindings/crypto.lm2#L21400)

  Создайте или найдите конкретную запись named_data для записи в последовательность или список на основе OID. Если его там еще нет, в начало списка добавляется новая запись.

  **Результат:** pointer на новую/существующую запись об успехе.
  `NULL`, если произошла ошибка memory allocation.

  **Форма вызова [`mbedtls_asn1_store_named_data`](../../docs/core_catalog/bindings/crypto.lm2#L21400):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_store_named_data(input_list input_oid input_oid_len input_val input_val_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создайте или найдите конкретную запись named_data для записи в последовательность или список на основе OID. Если его там еще нет, в начало списка добавляется новая запись.

  Внимание: разрушительное поведение для данных val!

  </details>

  **Реализация C:** [asn1write.c:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=ru#line-376)

  Источник: [asn1write.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=ru#line-358) · [Адаптер LMX: crypto.lm2:21381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21381) · [asn1write.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=ru#line-379) · [Адаптер LMX: crypto.lm2:21381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21381)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_019bd70f1832308e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_traverse_sequence_of`](../../docs/core_catalog/bindings/crypto.lm2#L21925)

  Пройдите через контейнер ASN.1 SEQUENCE  и вызовите callback для каждой записи.

  **Результат:** `0` в случае успеха весь ASN.1 SEQUENCE
   был пройден без ошибок синтаксического анализа или callback.
  #MBEDTLS_ERR_ASN1_LENGTH_MISMATCH, если входные данные содержат дополнительные данные после допустимого SEQUENCE элементов с принятым тегом.
  #MBEDTLS_ERR_ASN1_UNEXPECTED_TAG, если ввод начинается с ASN.1 SEQUENCE , в котором элемент имеет недопустимый тег.
  error code ASN.1 , если ввод не начинается с действительного ненулевого error code ASN.1 SEQUENCE.
  A, перенаправленного из callback.

  **Форма вызова [`mbedtls_asn1_traverse_sequence_of`](../../docs/core_catalog/bindings/crypto.lm2#L21925):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_traverse_sequence_of(input_p input_end input_tag_must_mask input_tag_must_val input_tag_may_mask input_tag_may_val input_cb input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function проверяет, что входные данные представляют собой SEQUENCE элементов, каждый из которых имеет тег "must", и вызывает callback для элементов, имеющих тег "may".

  Например, чтобы проверить, что входные данные являются SEQUENCE из `tag1`, и вызвать `cb` для каждого элемента, используйте

  ```
  mbedtls_asn1_traverse_sequence_of(&p, end, 0xff, tag1, 0, 0, cb, ctx);
  ```

  Чтобы проверить, что входные данные являются SEQUENCE из ANY, и вызвать `cb` для каждого элемента, используйте

  ```
  mbedtls_asn1_traverse_sequence_of(&p, end, 0, 0, 0, 0, cb, ctx);
  ```

  Чтобы проверить, что входные данные являются SEQUENCE CHOICE {NULL, OCTET STRING}, и вызвать `cb` для каждого элемента, который является OCTET STRING, используйте

  ```
  mbedtls_asn1_traverse_sequence_of(&p, end, 0xfe, 0x04, 0xff, 0x04, cb, ctx);
  ```

  callback вызывается для элементов с тегом "may" слева направо. Если ввод не является допустимым SEQUENCE элементов с тегом "must", callback вызывается для элементов до крайней левой точки, где ввод недействителен.

  tag_may_val означает, что будет учитываться любой тег, а значение `0xFF` для `tag_may_mask` означает, что все теги со значением, отличным от `tag_may_val`, будут игнорироваться.
  cb в случае, если последний возвращает ненулевое значение.

  Перейдите по ASN.1 "SEQUENCE OF <tag>"
   и вызовите callback для каждой найденной записи.

  предупреждение: эта function все еще является экспериментальной и может измениться в любое время.

  </details>

  **Реализация C:** [asn1parse.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=ru#line-220)

  Источник: [asn1parse.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=ru#line-216) · [asn1.h:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=ru#line-428) · [Адаптер LMX: crypto.lm2:21892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21892)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_bf390e65ba85e87c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Запись ASN.1

Запись кодирует значения с их тегами и длинами в выходной буфер.

| Аргументы | Назначение и применение |
| --- | --- |
| `p`, `start` | `p` указывает на текущую позицию в выходном буфере и сдвигается к его началу при записи. `start` задаёт нижнюю границу; первый `p` устанавливают за концом доступного буфера. |
| `buf`, `size`, `text`, `text_len`, `oid`, `oid_len` | Это входные байты, текст или двоичный `oid`, которые требуется записать. `size`/`text_len`/`oid_len` задают длину источника в байтах. |
| `bits`, `tag`, `len` | `bits` задаёт длину входной bit string в битах. `tag` и `len` — записываемые значения ASN.1 `tag` и length. |
| `X`, `val`, `boolean` | `X` — неотрицательное MPI; `val` — целое, `boolean` — 0 или 1. Значение кодируется в выходной буфер. |
| `par_len`, `has_par` | `par_len` — длина уже записанных параметров AlgorithmIdentifier. В ext-форме `has_par` = 0 требует `par_len` = 0; `has_par` = 1 при нулевой длине записывает NULL. |

Результат — число записанных байтов либо отрицательный код ошибки. Следующий вызов продолжает запись с обновлённого `p`.

- [`crypto\mbedtls_asn1_write_algorithm_identifier`](../../docs/core_catalog/bindings/crypto.lm2#L21491)

  Запишите последовательность AlgorithmIdentifier в format ASN.1 .

  **Результат:** Количество byte, записанных в `p` в случае успеха.
  Отрицательный error code `MBEDTLS_ERR_ASN1_XXX` при сбое.

  **Форма вызова [`mbedtls_asn1_write_algorithm_identifier`](../../docs/core_catalog/bindings/crypto.lm2#L21491):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_algorithm_identifier(input_p input_start input_oid input_oid_len input_par_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Эта function работает в buffer данных в обратном направлении.

  </details>

  **Реализация C:** [asn1write.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=ru#line-160)

  Источник: [asn1write.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=ru#line-138) · [Адаптер LMX: crypto.lm2:21477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21477) · [asn1write.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=ru#line-153) · [Адаптер LMX: crypto.lm2:21477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21477)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_209ce75bffb2db15).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_algorithm_identifier_ext`](../../docs/core_catalog/bindings/crypto.lm2#L21513)

  Запишите последовательность AlgorithmIdentifier в format ASN.1 .

  **Результат:** Количество byte, записанных в `p` в случае успеха.
  Отрицательный error code `MBEDTLS_ERR_ASN1_XXX` при сбое.

  **Форма вызова [`mbedtls_asn1_write_algorithm_identifier_ext`](../../docs/core_catalog/bindings/crypto.lm2#L21513):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_algorithm_identifier_ext(input_p input_start input_oid input_oid_len input_par_len input_has_par)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Эта function работает в buffer данных в обратном направлении.

  </details>

  **Реализация C:** [asn1write.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=ru#line-167)

  Источник: [asn1write.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=ru#line-158) · [Адаптер LMX: crypto.lm2:21496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21496) · [asn1write.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=ru#line-174) · [Адаптер LMX: crypto.lm2:21496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21496)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_1dd86e00f0e62aa6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_bitstring`](../../docs/core_catalog/bindings/crypto.lm2#L21530)

  Запишите тег битовой строки (#MBEDTLS_ASN1_BIT_STRING) и значение в format ASN.1 .

  **Результат:** Количество byte, записанных в `p` в случае успеха.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_asn1_write_bitstring`](../../docs/core_catalog/bindings/crypto.lm2#L21530):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_bitstring(input_p input_start input_buf input_bits)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Эта function работает в buffer данных в обратном направлении.

  </details>

  **Реализация C:** [asn1write.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=ru#line-312)

  Источник: [asn1write.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=ru#line-302) · [Адаптер LMX: crypto.lm2:21518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21518) · [asn1write.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=ru#line-316) · [Адаптер LMX: crypto.lm2:21518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21518)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_049f00d9df764666).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_bool`](../../docs/core_catalog/bindings/crypto.lm2#L21582)

  Запишите boolean тег (#MBEDTLS_ASN1_BOOLEAN) и значение в format ASN.1 .

  **Результат:** Количество byte, записанных в `p` в случае успеха.
  Отрицательный error code `MBEDTLS_ERR_ASN1_XXX` при сбое.

  **Форма вызова [`mbedtls_asn1_write_bool`](../../docs/core_catalog/bindings/crypto.lm2#L21582):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_bool(input_p input_start input_boolean)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Эта function работает в buffer данных в обратном направлении.

  </details>

  **Реализация C:** [asn1write.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=ru#line-188)

  Источник: [asn1write.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=ru#line-179) · [Адаптер LMX: crypto.lm2:21571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21571) · [asn1write.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=ru#line-192) · [Адаптер LMX: crypto.lm2:21571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21571)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_2a42ad638c5939c7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_enum`](../../docs/core_catalog/bindings/crypto.lm2#L21597)

  Напишите тег перечисления (#MBEDTLS_ASN1_ENUMERATED) и значение в format ASN.1 .

  **Результат:** Количество byte, записанных в `p` в случае успеха.
  Отрицательный error code `MBEDTLS_ERR_ASN1_XXX` при сбое.

  **Форма вызова [`mbedtls_asn1_write_enum`](../../docs/core_catalog/bindings/crypto.lm2#L21597):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_enum(input_p input_start input_val)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Эта function работает в buffer данных в обратном направлении.

  </details>

  **Реализация C:** [asn1write.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=ru#line-231)

  Источник: [asn1write.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=ru#line-211) · [Адаптер LMX: crypto.lm2:21586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21586) · [asn1write.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=ru#line-224) · [Адаптер LMX: crypto.lm2:21586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21586)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8d7b893fdf773e2e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_ia5_string`](../../docs/core_catalog/bindings/crypto.lm2#L21450)

  Запишите string в format ASN.1 , используя тег кодирования string IA5String (#MBEDTLS_ASN1_IA5_STRING).

  **Результат:** Количество byte, записанных в `p` в случае успеха.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_asn1_write_ia5_string`](../../docs/core_catalog/bindings/crypto.lm2#L21450):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_ia5_string(input_p input_start input_text input_text_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Эта function работает в buffer данных в обратном направлении.

  </details>

  **Реализация C:** [asn1write.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=ru#line-262)

  Источник: [asn1write.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=ru#line-284) · [Адаптер LMX: crypto.lm2:21436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21436) · [asn1write.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=ru#line-299) · [Адаптер LMX: crypto.lm2:21436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21436)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_bc81f94eac8ec4fa).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_int`](../../docs/core_catalog/bindings/crypto.lm2#L21606)

  Напишите тег int (#MBEDTLS_ASN1_INTEGER) и значение в format ASN.1 .

  **Результат:** Количество byte, записанных в `p` в случае успеха.
  Отрицательный error code `MBEDTLS_ERR_ASN1_XXX` при сбое.

  **Форма вызова [`mbedtls_asn1_write_int`](../../docs/core_catalog/bindings/crypto.lm2#L21606):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_int(input_p input_start input_val)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Эта function работает в buffer данных в обратном направлении.

  </details>

  **Реализация C:** [asn1write.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=ru#line-226)

  Источник: [asn1write.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=ru#line-195) · [Адаптер LMX: crypto.lm2:21586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21586) · [asn1write.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=ru#line-209) · [Адаптер LMX: crypto.lm2:21586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21586)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7fe02abff3278861).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_len`](../../docs/core_catalog/bindings/crypto.lm2#L21871)

  Запишите field длины в format ASN.1 .

  **Результат:** Количество byte, записанных в `p` в случае успеха.
  Отрицательный error code `MBEDTLS_ERR_ASN1_XXX` при сбое.

  **Форма вызова [`mbedtls_asn1_write_len`](../../docs/core_catalog/bindings/crypto.lm2#L21871):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_len(input_p input_start input_len)
  ```

  <a id="worked-capi_b433f1b00a1f97c1"></a>
  **Пример на LMX · `mbedtls_asn1_write_len`**

  Сверим ответ `mbedtls_asn1_write_len` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := crypto\mbedtls\mbedtls_asn1_write_len(p start len)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Эта function работает в buffer данных в обратном направлении.

  </details>

  **Реализация C:** [asn1write.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=ru#line-24)

  Источник: [asn1write.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=ru#line-41) · [Адаптер LMX: crypto.lm2:21860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21860) · [asn1write.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=ru#line-53) · [Адаптер LMX: crypto.lm2:21860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21860)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b433f1b00a1f97c1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L21643)

  Запишите число произвольной точности (#MBEDTLS_ASN1_INTEGER) в format ASN.1 .

  **Результат:** Количество byte, записанных в `p` в случае успеха.
  Отрицательный error code `MBEDTLS_ERR_ASN1_XXX` при сбое.

  **Форма вызова [`mbedtls_asn1_write_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L21643):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_mpi(input_p input_start input_X)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Эта function работает в buffer данных в обратном направлении.

  </details>

  **Реализация C:** [asn1write.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=ru#line-101)

  Источник: [asn1write.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=ru#line-89) · [Адаптер LMX: crypto.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21632) · [asn1write.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=ru#line-103) · [Адаптер LMX: crypto.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21632)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_74b5929925d2d9f2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_named_bitstring`](../../docs/core_catalog/bindings/crypto.lm2#L21540)

  Эта function записывает именованный тег битовой строки (#MBEDTLS_ASN1_BIT_STRING) и значение в format ASN.1 .

  **Результат:** Количество byte, записанных в `p` в случае успеха.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_asn1_write_named_bitstring`](../../docs/core_catalog/bindings/crypto.lm2#L21540):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_named_bitstring(input_p input_start input_buf input_bits)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Как указано в RFC 5280 Приложении B, конечные нули опускаются при кодировании именованных битовых строк в DER.

  Примечание. Эта function работает в обратном направлении внутри buffer данных.

  </details>

  **Реализация C:** [asn1write.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=ru#line-268)

  Источник: [asn1write.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=ru#line-319) · [Адаптер LMX: crypto.lm2:21518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21518) · [asn1write.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=ru#line-336) · [Адаптер LMX: crypto.lm2:21518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21518)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6367514b60f3be5b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_null`](../../docs/core_catalog/bindings/crypto.lm2#L21414)

  Запишите тег NULL (#MBEDTLS_ASN1_NULL) с нулевыми данными в format ASN.1 .

  **Результат:** Количество byte, записанных в `p` в случае успеха.
  Отрицательный error code `MBEDTLS_ERR_ASN1_XXX` при сбое.

  **Форма вызова [`mbedtls_asn1_write_null`](../../docs/core_catalog/bindings/crypto.lm2#L21414):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_null(input_p input_start)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Эта function работает в buffer данных в обратном направлении.

  </details>

  **Реализация C:** [asn1write.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=ru#line-142)

  Источник: [asn1write.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=ru#line-107) · [Адаптер LMX: crypto.lm2:21405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21405) · [asn1write.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=ru#line-119) · [Адаптер LMX: crypto.lm2:21405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21405)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_02463a0423024ea2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_octet_string`](../../docs/core_catalog/bindings/crypto.lm2#L21556)

  Запишите тег октетной string (#MBEDTLS_ASN1_OCTET_STRING) и значение в format ASN.1 .

  **Результат:** Количество byte, записанных в `p` в случае успеха.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_asn1_write_octet_string`](../../docs/core_catalog/bindings/crypto.lm2#L21556):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_octet_string(input_p input_start input_buf input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Эта function работает в buffer данных в обратном направлении.

  </details>

  **Реализация C:** [asn1write.c:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=ru#line-341)

  Источник: [asn1write.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=ru#line-341) · [Адаптер LMX: crypto.lm2:21544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21544) · [asn1write.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=ru#line-355) · [Адаптер LMX: crypto.lm2:21544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21544)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_1ad0aa28cd5ed4d8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_oid`](../../docs/core_catalog/bindings/crypto.lm2#L21432)

  Запишите тег OID (#MBEDTLS_ASN1_OID) и данные в format ASN.1 .

  **Результат:** Количество byte, записанных в `p` в случае успеха.
  Отрицательный error code `MBEDTLS_ERR_ASN1_XXX` при сбое.

  **Форма вызова [`mbedtls_asn1_write_oid`](../../docs/core_catalog/bindings/crypto.lm2#L21432):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_oid(input_p input_start input_oid input_oid_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Эта function работает в buffer данных в обратном направлении.

  </details>

  **Реализация C:** [asn1write.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=ru#line-149)

  Источник: [asn1write.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=ru#line-121) · [Адаптер LMX: crypto.lm2:21419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21419) · [asn1write.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=ru#line-135) · [Адаптер LMX: crypto.lm2:21419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21419)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7d5ac4e3b7fb8c0e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_printable_string`](../../docs/core_catalog/bindings/crypto.lm2#L21461)

  Запишите string в format ASN.1 , используя тег кодирования string PrintableString (#MBEDTLS_ASN1_PRINTABLE_STRING).

  **Результат:** Количество byte, записанных в `p` в случае успеха.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_asn1_write_printable_string`](../../docs/core_catalog/bindings/crypto.lm2#L21461):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_printable_string(input_p input_start input_text input_text_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Эта function работает в buffer данных в обратном направлении.

  </details>

  **Реализация C:** [asn1write.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=ru#line-255)

  Источник: [asn1write.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=ru#line-247) · [Адаптер LMX: crypto.lm2:21436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21436) · [asn1write.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=ru#line-262) · [Адаптер LMX: crypto.lm2:21436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21436)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8ed550740c13c556).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_raw_buffer`](../../docs/core_catalog/bindings/crypto.lm2#L21566)

  Запишите необработанные данные buffer.

  **Результат:** Количество byte, записанных в `p` в случае успеха.
  Отрицательный error code `MBEDTLS_ERR_ASN1_XXX` при сбое.

  **Форма вызова [`mbedtls_asn1_write_raw_buffer`](../../docs/core_catalog/bindings/crypto.lm2#L21566):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_raw_buffer(input_p input_start input_buf input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Эта function работает в buffer данных в обратном направлении.

  </details>

  **Реализация C:** [asn1write.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=ru#line-82)

  Источник: [asn1write.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=ru#line-72) · [Адаптер LMX: crypto.lm2:21544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21544) · [asn1write.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=ru#line-85) · [Адаптер LMX: crypto.lm2:21544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21544)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b970276e9e5e49fc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_tag`](../../docs/core_catalog/bindings/crypto.lm2#L21887)

  Напишите тег ASN.1  в format ASN.1 .

  **Результат:** Количество byte, записанных в `p` в случае успеха.
  Отрицательный error code `MBEDTLS_ERR_ASN1_XXX` при сбое.

  **Форма вызова [`mbedtls_asn1_write_tag`](../../docs/core_catalog/bindings/crypto.lm2#L21887):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_tag(input_p input_start input_tag)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Эта function работает в buffer данных в обратном направлении.

  </details>

  **Реализация C:** [asn1write.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=ru#line-56)

  Источник: [asn1write.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=ru#line-55) · [Адаптер LMX: crypto.lm2:21876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21876) · [asn1write.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=ru#line-67) · [Адаптер LMX: crypto.lm2:21876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21876)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d8682c79d2e058ea).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_tagged_string`](../../docs/core_catalog/bindings/crypto.lm2#L21627)

  Запишите string в format ASN.1 , используя определенный тег кодировки string.

  **Результат:** Количество byte, записанных в `p` в случае успеха.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_asn1_write_tagged_string`](../../docs/core_catalog/bindings/crypto.lm2#L21627):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_tagged_string(input_p input_start input_tag input_text input_text_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Эта function работает в buffer данных в обратном направлении.

  </details>

  **Реализация C:** [asn1write.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=ru#line-236)

  Источник: [asn1write.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=ru#line-226) · [Адаптер LMX: crypto.lm2:21611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21611) · [asn1write.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=ru#line-243) · [Адаптер LMX: crypto.lm2:21611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21611)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ac3214a2165f23fc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_utf8_string`](../../docs/core_catalog/bindings/crypto.lm2#L21472)

  Запишите string UTF8 в format ASN.1 , используя тег кодировки string UTF8String (#MBEDTLS_ASN1_UTF8_STRING).

  **Результат:** Количество byte, записанных в `p` в случае успеха.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_asn1_write_utf8_string`](../../docs/core_catalog/bindings/crypto.lm2#L21472):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_utf8_string(input_p input_start input_text input_text_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Эта function работает в buffer данных в обратном направлении.

  </details>

  **Реализация C:** [asn1write.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=ru#line-249)

  Источник: [asn1write.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=ru#line-266) · [Адаптер LMX: crypto.lm2:21436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21436) · [asn1write.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=ru#line-281) · [Адаптер LMX: crypto.lm2:21436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21436)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9aa234c4e33397a8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Текстовые и двоичные представления

Преобразования меняют представление байтов; выходной буфер должен вмещать закодированное значение.

| Аргументы | Назначение и применение |
| --- | --- |
| `src`, `slen`, `dst`, `dlen`, `olen` | Входные байты и длина; выходной буфер, его ёмкость и записанная/требуемая длина для Base64 Mbed TLS. В `get_oid_by_*` `olen` получает длину возвращённого `oid`. |
| `bin`, `bin_len`, `bin_maxlen`, `hex`, `hex_len`, `hex_maxlen`, `b64`, `b64_len`, `b64_maxlen` | Двоичное и текстовое представления: encode читает `bin`, decode записывает `bin`. Длины и ёмкости заданы в байтах; при decode `bin_len` получает число записанных байт. |
| `ignore`, `hex_end`, `b64_end`, `variant` | `ignore` перечисляет пропускаемые символы; `*_end` получает позицию окончания разбора. `variant` выбирает алфавит Base64 и наличие padding. |
| `ip`, `ip_len_`, `ip_maxlen` | `ip2bin` читает до `ip_len_` байт `ip`-адреса и записывает 16 байт в `bin`; IPv4 получает IPv4-mapped представление. `bin2ip` читает 16 байт и пишет строку в `ip` ёмкостью `ip_maxlen`. |
| `oid`, `oid_str`, `short_name`, `desc`, `grp_id`, `md_alg`, `pk_alg`, `ext_type`, `size` | `oid` и числовая строка `oid`; функции `get_*` возвращают имя/описание или идентификатор алгоритма. `get_oid_by_*` выполняют обратное преобразование. `size` — ёмкость выходного текста либо длина входного `oid_str` в `from_numeric_string`. |
| `ctx`, `header`, `footer`, `data`, `pwd`, `pwdlen`, `use_len` | Состояние PEM, граничные строки и входной текст; `pwd`/`pwdlen` задают пароль. `use_len` получает число использованных входных байт. |
| `der_data`, `der_len`, `buf`, `buf_len`, `buflen` | DER-вход и длина для записи PEM; `buf` — выход, `buf_len` — ёмкость. `pem_get_buffer` возвращает внутренний буфер, а `buflen` получает его длину. Для вывода `oid` `buf` — текстовый выход. |
| `verbose` | Включает вывод результатов самопроверки. |

- [`crypto\mbedtls_base64_decode`](../../docs/core_catalog/bindings/crypto.lm2#L22041)

  Декодировать buffer в формате base64

  **Результат:** 0 в случае успеха, MBEDTLS_ERR_BASE64_BUFFER_TOO_SMALL или MBEDTLS_ERR_BASE64_INVALID_CHARACTER, если входные данные неверны. *olen всегда обновляется, чтобы отразить объем данных, которые были (или были бы) записаны.

  **Форма вызова [`mbedtls_base64_decode`](../../docs/core_catalog/bindings/crypto.lm2#L22041):**

  ```lm2
  crypto\mbedtls\mbedtls_base64_decode(input_dst input_dlen input_olen input_src input_slen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Вызовите эту function с помощью *dst = NULL или dlen = 0, чтобы получить требуемый размер buffer в *olen.

  </details>

  **Реализация C:** [base64.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbase64.c&lang=ru#line-128)

  Источник: [base64.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbase64.h&lang=ru#line-48) · [Адаптер LMX: crypto.lm2:22024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22024) · [base64.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbase64.h&lang=ru#line-65) · [Адаптер LMX: crypto.lm2:22024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22024)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_64f8e213c87f1545).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_base64_encode`](../../docs/core_catalog/bindings/crypto.lm2#L22054)

  Закодировать buffer в format base64

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_BASE64_BUFFER_TOO_SMALL.
  *olen всегда обновляется, чтобы отразить объем данных, которые были (или были бы) записаны.
  Если эту длину невозможно представить, данные в buffer не записываются, и для *olen устанавливается максимальная длина, которую можно представить как size_t.

  **Форма вызова [`mbedtls_base64_encode`](../../docs/core_catalog/bindings/crypto.lm2#L22054):**

  ```lm2
  crypto\mbedtls\mbedtls_base64_encode(input_dst input_dlen input_olen input_src input_slen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Вызовите эту function с dlen = 0, чтобы получить требуемый размер buffer в *olen.

  </details>

  **Реализация C:** [base64.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbase64.c&lang=ru#line-61)

  Источник: [base64.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbase64.h&lang=ru#line-26) · [Адаптер LMX: crypto.lm2:22024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22024) · [base64.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbase64.h&lang=ru#line-45) · [Адаптер LMX: crypto.lm2:22024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22024)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_55baa4e72d26a738).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

  <a id="scenario-more_systems_mbedtls_base64"></a>
  **Передать двоичные байты в тексте Base64**

  Закодируем байты 00 FF 41 в Base64. Сначала спросим требуемую ёмкость, включая место для завершающего нуля.

  ```lm3
  include: "../bindings/crypto.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/base_mbedtls.lm2"

  MoreSystemsMbedtlsBase64:
      return: int
      run:
          []uchar: binary := [0 255 65]
          [5]uchar: encoded
          [3]uchar: restored
          size_t:
              required := 0
              written := 0
          Standard\assert(crypto\mbedtls\mbedtls_base64_encode(0 0 @required @binary[0] 3) = MbedtlsNative\MBEDTLS_ERR_BASE64_BUFFER_TOO_SMALL())
          Standard\assert(required = 5)
          Standard\assert(crypto\mbedtls\mbedtls_base64_encode(@encoded[0] 5 @written @binary[0] 3) = 0)
          Standard\assert(written = 4 && Standard\memcmp(@encoded[0] "AP9B" 5) = 0)
          Standard\assert(crypto\mbedtls\mbedtls_base64_decode(@restored[0] 3 @written @encoded[0] 4) = 0)
          Standard\assert(written = 3 && Standard\memcmp(@restored[0] @binary[0] 3) = 0)
          []uchar: invalid := [65 36 57 66]
          Standard\assert(crypto\mbedtls\mbedtls_base64_decode(@restored[0] 3 @written @invalid[0] 4) = MbedtlsNative\MBEDTLS_ERR_BASE64_INVALID_CHARACTER())
          Standard\puts("Base64: 00 FF 41 -> AP9B -> 00 FF 41")
          return: 0
  ```

  Получится текст AP9B; обратное преобразование восстанавливает три байта, включая нулевой. Недопустимый символ $ вызывает ошибку декодирования.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mbedtls_base64.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mbedtls_base64.lm3&lang=ru&ref=main#line-1)

- [`crypto\mbedtls_base64_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10277)

  План осмотра

  **Результат:** 0 в случае успеха или 1, если тест не пройден.

  **Форма вызова [`mbedtls_base64_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10277):**

  ```lm2
  crypto\mbedtls\mbedtls_base64_self_test(input_verbose)
  ```

  **Реализация C:** [base64.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbase64.c&lang=ru#line-277)

  Источник: [base64.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbase64.c&lang=ru#line-274) · [base64.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbase64.h&lang=ru#line-69) · [Адаптер LMX: crypto.lm2:10263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10263)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8a9257ac33190176).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_from_numeric_string`](../../docs/core_catalog/bindings/crypto.lm2#L15330)

  Переведите string, содержащую десятичное представление ASN.1 OID  в его закодированную форму (например, "1.2.840.113549" в "\x2A\x86\x48\x86\xF7\x0D"). В случае успеха эта function выделяет oid->buf из heap. Он должен быть освобожден вызывающей стороной с помощью mbedtls_free().

  **Результат:** 0 в случае успеха
  #MBEDTLS_ERR_ASN1_INVALID_DATA, если `oid_str` не представляет собой действительный OID.
  #MBEDTLS_ERR_ASN1_ALLOC_FAILED, если function не удалось выделить oid->buf

  **Форма вызова [`mbedtls_oid_from_numeric_string`](../../docs/core_catalog/bindings/crypto.lm2#L15330):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_from_numeric_string(input_oid input_oid_str input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает OID для заданной числовой string стиля x.y.z....

  </details>

  **Реализация C:** [oid.c:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-1042)

  Источник: [oid.c:1041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-1041) · [oid.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=ru#line-498) · [Адаптер LMX: crypto.lm2:15316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15316)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6364a6c70bd7babd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_attr_short_name`](../../docs/core_catalog/bindings/crypto.lm2#L13449)

  Преобразуйте type атрибута X.509 OID в короткое имя (например, OID для общего имени X520 в "CN").

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_OID_NOT_FOUND.

  **Форма вызова [`mbedtls_oid_get_attr_short_name`](../../docs/core_catalog/bindings/crypto.lm2#L13449):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_attr_short_name(input_oid input_short_name)
  ```

  **Реализация через макрос:** [oid.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-259) · [тело макроса: oid.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-82)

  Источник: [oid.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=ru#line-527) · [Адаптер LMX: crypto.lm2:13440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13440) · [oid.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=ru#line-536) · [Адаптер LMX: crypto.lm2:13440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13440)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f77a47511e6dec68).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_certificate_policies`](../../docs/core_catalog/bindings/crypto.lm2#L13420)

  Перевести политики сертификатов OID в описание.

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_OID_NOT_FOUND.

  **Форма вызова [`mbedtls_oid_get_certificate_policies`](../../docs/core_catalog/bindings/crypto.lm2#L13420):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_certificate_policies(input_oid input_desc)
  ```

  **Реализация через макрос:** [oid.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-363) · [тело макроса: oid.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-82)

  Источник: [oid.h:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=ru#line-675) · [Адаптер LMX: crypto.lm2:13411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13411) · [oid.h:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=ru#line-683) · [Адаптер LMX: crypto.lm2:13411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13411)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_552f12b1117706bb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_ec_grp`](../../docs/core_catalog/bindings/crypto.lm2#L13548)

  Перевести NamedCurve OID в идентификатор группы EC.

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_OID_NOT_FOUND.

  **Форма вызова [`mbedtls_oid_get_ec_grp`](../../docs/core_catalog/bindings/crypto.lm2#L13548):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_ec_grp(input_oid input_grp_id)
  ```

  **Реализация через макрос:** [oid.c:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-618) · [тело макроса: oid.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-82)

  Источник: [oid.h:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=ru#line-561) · [Адаптер LMX: crypto.lm2:13539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13539) · [oid.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=ru#line-569) · [Адаптер LMX: crypto.lm2:13539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13539)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_84c1ec87d474201e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_ec_grp_algid`](../../docs/core_catalog/bindings/crypto.lm2#L13557)

  Перевести AlgorithmIdentifier OID в идентификатор группы EC для кривых, которые непосредственно закодированы на этом уровне.

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_OID_NOT_FOUND.

  **Форма вызова [`mbedtls_oid_get_ec_grp_algid`](../../docs/core_catalog/bindings/crypto.lm2#L13557):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_ec_grp_algid(input_oid input_grp_id)
  ```

  **Реализация через макрос:** [oid.c:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-655) · [тело макроса: oid.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-82)

  Источник: [oid.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=ru#line-583) · [Адаптер LMX: crypto.lm2:13539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13539) · [oid.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=ru#line-592) · [Адаптер LMX: crypto.lm2:13539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13539)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c112fb61b8a173cc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_md_alg`](../../docs/core_catalog/bindings/crypto.lm2#L13571)

  Перевести хэш-алгоритм OID в md_type

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_OID_NOT_FOUND.

  **Форма вызова [`mbedtls_oid_get_md_alg`](../../docs/core_catalog/bindings/crypto.lm2#L13571):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_md_alg(input_oid input_md_alg)
  ```

  **Реализация через макрос:** [oid.c:795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-795) · [тело макроса: oid.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-82)

  Источник: [oid.h:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=ru#line-653) · [Адаптер LMX: crypto.lm2:13562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13562) · [oid.h:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=ru#line-661) · [Адаптер LMX: crypto.lm2:13562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13562)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9aa8dd7ed681759c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_numeric_string`](../../docs/core_catalog/bindings/crypto.lm2#L13406)

  Переведите ASN.1 OID  в его числовое представление (например, "\x2A\x86\x48\x86\xF7\x0D" в "1.2.840.113549").

  **Результат:** Длина записываемой string (исключая финальный NULL) или MBEDTLS_ERR_OID_BUF_TOO_SMALL в случае ошибки.

  **Форма вызова [`mbedtls_oid_get_numeric_string`](../../docs/core_catalog/bindings/crypto.lm2#L13406):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_numeric_string(input_buf input_size input_oid)
  ```

  <a id="worked-capi_24e946bc69923319"></a>
  **Пример на LMX · `mbedtls_oid_get_numeric_string`**

  Сверим ответ `mbedtls_oid_get_numeric_string` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := crypto\mbedtls\mbedtls_oid_get_numeric_string(buf size oid)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает числовую string стиля x.y.z.... для заданного OID.

  </details>

  **Реализация C:** [oid.c:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-922)

  Источник: [oid.c:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-921) · [oid.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=ru#line-485) · [Адаптер LMX: crypto.lm2:13395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13395)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_24e946bc69923319).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_oid_by_ec_grp`](../../docs/core_catalog/bindings/crypto.lm2#L12224)

  Перевести идентификатор группы EC в NamedCurve OID

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_OID_NOT_FOUND.

  **Форма вызова [`mbedtls_oid_get_oid_by_ec_grp`](../../docs/core_catalog/bindings/crypto.lm2#L12224):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_oid_by_ec_grp(input_grp_id input_oid input_olen)
  ```

  **Реализация через макрос:** [oid.c:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-619) · [тело макроса: oid.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-111)

  Источник: [oid.h:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=ru#line-571) · [Адаптер LMX: crypto.lm2:12213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12213) · [oid.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=ru#line-580) · [Адаптер LMX: crypto.lm2:12213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12213)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_bba7b195d54f33b3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_oid_by_ec_grp_algid`](../../docs/core_catalog/bindings/crypto.lm2#L12233)

  Перевести идентификатор группы EC в AlgorithmIdentifier OID для кривых, которые непосредственно закодированы на этом уровне.

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_OID_NOT_FOUND.

  **Форма вызова [`mbedtls_oid_get_oid_by_ec_grp_algid`](../../docs/core_catalog/bindings/crypto.lm2#L12233):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_oid_by_ec_grp_algid(input_grp_id input_oid input_olen)
  ```

  **Реализация через макрос:** [oid.c:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-660) · [тело макроса: oid.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-111)

  Источник: [oid.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=ru#line-594) · [Адаптер LMX: crypto.lm2:12213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12213) · [oid.h:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=ru#line-604) · [Адаптер LMX: crypto.lm2:12213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12213)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_823b45cb8a8dc5d8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_oid_by_md`](../../docs/core_catalog/bindings/crypto.lm2#L12327)

  Перевести md_type в хэш-алгоритм OID

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_OID_NOT_FOUND.

  **Форма вызова [`mbedtls_oid_get_oid_by_md`](../../docs/core_catalog/bindings/crypto.lm2#L12327):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_oid_by_md(input_md_alg input_oid input_olen)
  ```

  **Реализация через макрос:** [oid.c:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-796) · [тело макроса: oid.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-111)

  Источник: [oid.h:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=ru#line-685) · [Адаптер LMX: crypto.lm2:12316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12316) · [oid.h:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=ru#line-694) · [Адаптер LMX: crypto.lm2:12316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12316)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7245eba0c6310acc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_oid_by_pk_alg`](../../docs/core_catalog/bindings/crypto.lm2#L12369)

  Перевести pk_type в алгоритм PublicKeyAlgorithm OID

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_OID_NOT_FOUND.

  **Форма вызова [`mbedtls_oid_get_oid_by_pk_alg`](../../docs/core_catalog/bindings/crypto.lm2#L12369):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_oid_by_pk_alg(input_pk_alg input_oid input_olen)
  ```

  **Реализация через макрос:** [oid.c:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-528) · [тело макроса: oid.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-111)

  Источник: [oid.h:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=ru#line-548) · [Адаптер LMX: crypto.lm2:12358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12358) · [oid.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=ru#line-557) · [Адаптер LMX: crypto.lm2:12358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12358)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b6ff0a4e7c60f98d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_oid_by_sig_alg`](../../docs/core_catalog/bindings/crypto.lm2#L12415)

  Переведите md_type и pk_type в SignatureAlgorithm OID.

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_OID_NOT_FOUND.

  **Форма вызова [`mbedtls_oid_get_oid_by_sig_alg`](../../docs/core_catalog/bindings/crypto.lm2#L12415):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_oid_by_sig_alg(input_pk_alg input_md_alg input_oid input_olen)
  ```

  **Реализация через макрос:** [oid.c:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-490) · [тело макроса: oid.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-130)

  Источник: [oid.h:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=ru#line-630) · [Адаптер LMX: crypto.lm2:12402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12402) · [oid.h:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=ru#line-640) · [Адаптер LMX: crypto.lm2:12402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12402)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6cacabb1ef3a6150).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_pk_alg`](../../docs/core_catalog/bindings/crypto.lm2#L13630)

  Перевести PublicKeyAlgorithm OID в pk_type

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_OID_NOT_FOUND.

  **Форма вызова [`mbedtls_oid_get_pk_alg`](../../docs/core_catalog/bindings/crypto.lm2#L13630):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_pk_alg(input_oid input_pk_alg)
  ```

  **Реализация через макрос:** [oid.c:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-527) · [тело макроса: oid.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-82)

  Источник: [oid.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=ru#line-538) · [Адаптер LMX: crypto.lm2:13621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13621) · [oid.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=ru#line-546) · [Адаптер LMX: crypto.lm2:13621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13621)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_1029407d261dba81).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_sig_alg`](../../docs/core_catalog/bindings/crypto.lm2#L13616)

  Перевести SignatureAlgorithm OID в md_type и pk_type.

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_OID_NOT_FOUND.

  **Форма вызова [`mbedtls_oid_get_sig_alg`](../../docs/core_catalog/bindings/crypto.lm2#L13616):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_sig_alg(input_oid input_md_alg input_pk_alg)
  ```

  **Реализация через макрос:** [oid.c:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-483) · [тело макроса: oid.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-95)

  Источник: [oid.h:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=ru#line-608) · [Адаптер LMX: crypto.lm2:13605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13605) · [oid.h:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=ru#line-617) · [Адаптер LMX: crypto.lm2:13605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13605)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_313c34db2456f6d7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_sig_alg_desc`](../../docs/core_catalog/bindings/crypto.lm2#L13436)

  Перевести SignatureAlgorithm OID в описание

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_OID_NOT_FOUND.

  **Форма вызова [`mbedtls_oid_get_sig_alg_desc`](../../docs/core_catalog/bindings/crypto.lm2#L13436):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_sig_alg_desc(input_oid input_desc)
  ```

  **Реализация через макрос:** [oid.c:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-476) · [тело макроса: oid.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-68)

  Источник: [oid.h:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=ru#line-620) · [Адаптер LMX: crypto.lm2:13411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13411) · [oid.h:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=ru#line-628) · [Адаптер LMX: crypto.lm2:13411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13411)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_78797d337e9797a4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_x509_ext_type`](../../docs/core_catalog/bindings/crypto.lm2#L13520)

  Преобразование расширения X.509 OID в локальные значения.

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_OID_NOT_FOUND.

  **Форма вызова [`mbedtls_oid_get_x509_ext_type`](../../docs/core_catalog/bindings/crypto.lm2#L13520):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_x509_ext_type(input_oid input_ext_type)
  ```

  **Реализация через макрос:** [oid.c:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-328) · [тело макроса: oid.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-82)

  Источник: [oid.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=ru#line-517) · [Адаптер LMX: crypto.lm2:13511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13511) · [oid.h:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=ru#line-525) · [Адаптер LMX: crypto.lm2:13511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13511)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_93f804da50dfeef5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pem_free`](../../docs/core_catalog/bindings/crypto.lm2#L24103)

  PEM освобождение контекстной memory

  **Форма вызова [`mbedtls_pem_free`](../../docs/core_catalog/bindings/crypto.lm2#L24103):**

  ```lm2
  crypto\mbedtls\mbedtls_pem_free(input_ctx)
  ```

  **Реализация C:** [pem.c:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpem.c&lang=ru#line-485)

  Источник: [pem.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpem.h&lang=ru#line-116) · [Адаптер LMX: crypto.lm2:24098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-24098) · [pem.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpem.h&lang=ru#line-121) · [Адаптер LMX: crypto.lm2:24098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-24098)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_73f196956a5fb40e).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pem_get_buffer`](../../docs/core_catalog/bindings/crypto.lm2#L18910)

  Получите pointer на декодированные двоичные данные в context PEM.

  **Результат:** pointer на декодированные двоичные данные.

  **Форма вызова [`mbedtls_pem_get_buffer`](../../docs/core_catalog/bindings/crypto.lm2#L18910):**

  ```lm2
  crypto\mbedtls\mbedtls_pem_get_buffer(input_ctx input_buflen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Возвращенный pointer остается действительным только до тех пор, пока `ctx` не будет изменен или освобожден.

  </details>

  **Реализация в заголовке:** [pem.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpem.h&lang=ru#line-109) · [Адаптер LMX: crypto.lm2:18900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18900)

  Источник: [pem.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpem.h&lang=ru#line-97) · [Адаптер LMX: crypto.lm2:18900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18900) · [pem.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpem.h&lang=ru#line-109) · [Адаптер LMX: crypto.lm2:18900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18900)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_91ea9cf608d93a84).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pem_init`](../../docs/core_catalog/bindings/crypto.lm2#L24109)

  PEM Настройка context

  **Форма вызова [`mbedtls_pem_init`](../../docs/core_catalog/bindings/crypto.lm2#L24109):**

  ```lm2
  crypto\mbedtls\mbedtls_pem_init(input_ctx)
  ```

  **Реализация C:** [pem.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpem.c&lang=ru#line-38)

  Источник: [pem.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpem.h&lang=ru#line-59) · [Адаптер LMX: crypto.lm2:24098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-24098) · [pem.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpem.h&lang=ru#line-64) · [Адаптер LMX: crypto.lm2:24098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-24098)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_a6b3b118aa44d6e0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pem_read_buffer`](../../docs/core_catalog/bindings/crypto.lm2#L18895)

  Считайте buffer для информации PEM и сохраните полученные данные в указанные контекстные buffer.

  **Результат:** 0 в случае успеха или конкретный error code PEM.

  **Форма вызова [`mbedtls_pem_read_buffer`](../../docs/core_catalog/bindings/crypto.lm2#L18895):**

  ```lm2
  crypto\mbedtls\mbedtls_pem_read_buffer(input_ctx input_header input_footer input_data input_pwd input_pwdlen input_use_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mbedtls_pem_read_buffer

  Примечание. Пытается проверить правильность пароля, проверяя, начинается ли расшифрованный текст с последовательности ASN.1  соответствующей длины.

  примечание: `mbedtls_pem_free` должен быть вызван в context PEM, прежде чем context PEM можно будет повторно использовать в другом вызове

  </details>

  **Реализация C:** [pem.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpem.c&lang=ru#line-271)

  Источник: [pem.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpem.h&lang=ru#line-66) · [Адаптер LMX: crypto.lm2:18876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18876) · [pem.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpem.h&lang=ru#line-92) · [Адаптер LMX: crypto.lm2:18876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18876)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e9563e1b47771793).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pem_write_buffer`](../../docs/core_catalog/bindings/crypto.lm2#L11941)

  Запишите buffer информации PEM из buffer, закодированного DER.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_BASE64_BUFFER_TOO_SMALL, если размер `buf` недостаточно велик для хранения buffer PEM. В этом случае `*olen` содержит требуемый минимальный размер `buf.`. Другой error code PEM или BASE64 при других видах сбоев.

  **Форма вызова [`mbedtls_pem_write_buffer`](../../docs/core_catalog/bindings/crypto.lm2#L11941):**

  ```lm2
  crypto\mbedtls\mbedtls_pem_write_buffer(input_header input_footer input_der_data input_der_len input_buf input_buf_len input_olen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Вы можете передать `NULL` для `buf` и `0` для `buf_len`, чтобы запросить длину результирующего buffer PEM в `*olen`.

  Примечание. Эту function можно вызывать с перекрывающимися buffer `der_data` и `buf`.

  </details>

  **Реализация C:** [pem.c:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpem.c&lang=ru#line-501)

  Источник: [pem.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpem.h&lang=ru#line-125) · [Адаптер LMX: crypto.lm2:11920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11920) · [pem.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpem.h&lang=ru#line-151) · [Адаптер LMX: crypto.lm2:11920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11920)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_71fd5396efe61912).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\base642bin`](../../docs/core_catalog/bindings/crypto.lm2#L6136)

  **Форма вызова [`sodium_base642bin`](../../docs/core_catalog/bindings/crypto.lm2#L6136):**

  ```lm2
  crypto\libsodium\base642bin(input_bin input_bin_maxlen input_b64 input_b64_len input_ignore input_bin_len input_b64_end input_variant)
  ```

  **Реализация C:** [codecs.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fcodecs.c&lang=ru#line-276)

  Источник: [utils.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Futils.h&lang=ru#line-98) · [Адаптер LMX: crypto.lm2:6117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6117)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_c6f8421c3e9b7cc4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Base64](https://ru.wikipedia.org/wiki/Base64) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\base64_encoded_len`](../../docs/core_catalog/bindings/crypto.lm2#L2759)

  **Форма вызова [`sodium_base64_encoded_len`](../../docs/core_catalog/bindings/crypto.lm2#L2759):**

  ```lm2
  crypto\libsodium\base64_encoded_len(input_bin_len input_variant)
  ```

  **Реализация C:** [codecs.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fcodecs.c&lang=ru#line-174)

  Источник: [utils.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Futils.h&lang=ru#line-91) · [Адаптер LMX: crypto.lm2:2752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2752)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_877015e106ee25e7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Base64](https://ru.wikipedia.org/wiki/Base64) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\bin2base64`](../../docs/core_catalog/bindings/crypto.lm2#L2678)

  **Форма вызова [`sodium_bin2base64`](../../docs/core_catalog/bindings/crypto.lm2#L2678):**

  ```lm2
  crypto\libsodium\bin2base64(input_b64 input_b64_maxlen input_bin input_bin_len input_variant)
  ```

  **Реализация C:** [codecs.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fcodecs.c&lang=ru#line-185)

  Источник: [utils.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Futils.h&lang=ru#line-94) · [Адаптер LMX: crypto.lm2:2665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2665)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_81e4990d27c77c73).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Base64](https://ru.wikipedia.org/wiki/Base64) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\bin2hex`](../../docs/core_catalog/bindings/crypto.lm2#L2660)

  Получено из исходного кода CodesInChaos.

  **Форма вызова [`sodium_bin2hex`](../../docs/core_catalog/bindings/crypto.lm2#L2660):**

  ```lm2
  crypto\libsodium\bin2hex(input_hex input_hex_maxlen input_bin input_bin_len)
  ```

  **Реализация C:** [codecs.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fcodecs.c&lang=ru#line-15)

  Источник: [codecs.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fcodecs.c&lang=ru#line-13) · [utils.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Futils.h&lang=ru#line-62) · [Адаптер LMX: crypto.lm2:2648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2648)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7ee23b0a0163d6d9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\bin2ip`](../../docs/core_catalog/bindings/crypto.lm2#L2929)

  **Форма вызова [`sodium_bin2ip`](../../docs/core_catalog/bindings/crypto.lm2#L2929):**

  ```lm2
  crypto\libsodium\bin2ip(input_ip input_ip_maxlen input_bin)
  ```

  **Реализация C:** [codecs.c:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fcodecs.c&lang=ru#line-551)

  Источник: [utils.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Futils.h&lang=ru#line-107) · [Адаптер LMX: crypto.lm2:2920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2920)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_67d48b9107110418).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\hex2bin`](../../docs/core_catalog/bindings/crypto.lm2#L6112)

  **Форма вызова [`sodium_hex2bin`](../../docs/core_catalog/bindings/crypto.lm2#L6112):**

  ```lm2
  crypto\libsodium\hex2bin(input_bin input_bin_maxlen input_hex input_hex_len input_ignore input_bin_len input_hex_end)
  ```

  **Реализация C:** [codecs.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fcodecs.c&lang=ru#line-42)

  Источник: [utils.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Futils.h&lang=ru#line-66) · [Адаптер LMX: crypto.lm2:6095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6095)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_c902136004ea86d1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\ip2bin`](../../docs/core_catalog/bindings/crypto.lm2#L6090)

  **Форма вызова [`sodium_ip2bin`](../../docs/core_catalog/bindings/crypto.lm2#L6090):**

  ```lm2
  crypto\libsodium\ip2bin(input_bin input_ip input_ip_len_)
  ```

  **Реализация C:** [codecs.c:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fcodecs.c&lang=ru#line-485)

  Источник: [utils.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Futils.h&lang=ru#line-103) · [Адаптер LMX: crypto.lm2:6081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6081)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_2d54bcb671634013).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
