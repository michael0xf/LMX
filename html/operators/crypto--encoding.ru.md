# Кодирование и разбор

Кодирование и разбор — библиотеки libsodium и Mbed TLS.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `crypto`.

Эти методы преобразуют представление ключей и двоичных данных: ASN.1 задаёт структуру, PEM добавляет текстовую оболочку, Base64 и hex кодируют байты. При декодировании проверяют длину результата и ошибку разбора.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L2204) | Аутентифицированное шифрование, хеширование и защищённая память. |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L10863) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |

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

- [`crypto\mbedtls_asn1_find_named_data`](../../docs/core_catalog/bindings/crypto.lm2#L14608)

  Найдите конкретную запись named_data в последовательности или списке на основе OID.

  **Результат:** NULL, если не найден, или pointer на существующую запись.

  **Форма вызова [`mbedtls_asn1_find_named_data`](../../docs/core_catalog/bindings/crypto.lm2#L14608):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_find_named_data(input_list input_oid input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [asn1parse.c:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=ru#line-453)

  Источник: [asn1.h:585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L585) · [asn1.h:595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L595)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_a8fa03a87f232825).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_free_named_data`](../../docs/core_catalog/bindings/crypto.lm2#L24472)

  Бесплатная запись mbedtls_asn1_named_data

  **Форма вызова [`mbedtls_asn1_free_named_data`](../../docs/core_catalog/bindings/crypto.lm2#L24472):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_free_named_data(input_entry)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [asn1parse.c:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=ru#line-420)

  Источник: [asn1.h:599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L599) · [asn1.h:611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L611)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6d5bea8b242b2231).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_free_named_data_list`](../../docs/core_catalog/bindings/crypto.lm2#L25432)

  Освободите все записи в списке mbedtls_asn1_named_data.

  **Форма вызова [`mbedtls_asn1_free_named_data_list`](../../docs/core_catalog/bindings/crypto.lm2#L25432):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_free_named_data_list(input_head)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [asn1parse.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=ru#line-433)

  Источник: [asn1.h:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L614) · [asn1.h:622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L622)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8c9b7fd7edc29831).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_free_named_data_list_shallow`](../../docs/core_catalog/bindings/crypto.lm2#L24482)

  Освободите все мелкие записи в списке mbedtls_asn1_named_data, но не освобождайте внутренние целевые pointer.

  **Форма вызова [`mbedtls_asn1_free_named_data_list_shallow`](../../docs/core_catalog/bindings/crypto.lm2#L24482):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_free_named_data_list_shallow(input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [asn1parse.c:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=ru#line-445)

  Источник: [asn1.h:624](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L624) · [asn1.h:631](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L631)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_314a74a07d10da9f).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_get_alg`](../../docs/core_catalog/bindings/crypto.lm2#L22749)

  Получите последовательность AlgorithmIdentifier ASN.1 . Обновляет pointer сразу за полным AlgorithmIdentifier.

  **Результат:** 0 в случае успеха или конкретный error code ASN.1  или MPI.

  **Форма вызова [`mbedtls_asn1_get_alg`](../../docs/core_catalog/bindings/crypto.lm2#L22749):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_get_alg(input_p input_end input_alg input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [asn1parse.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=ru#line-351)

  Источник: [asn1.h:546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L546) · [asn1.h:562](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L562)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d28b87d7ef15a641).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_get_alg_null`](../../docs/core_catalog/bindings/crypto.lm2#L22728)

  Получите последовательность AlgorithmIdentifier ASN.1  с NULL или без параметров. Обновляет pointer сразу за полным AlgorithmIdentifier.

  **Результат:** 0 в случае успеха или конкретный error code ASN.1  или MPI.

  **Форма вызова [`mbedtls_asn1_get_alg_null`](../../docs/core_catalog/bindings/crypto.lm2#L22728):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_get_alg_null(input_p input_end input_alg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [asn1parse.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=ru#line-399)

  Источник: [asn1.h:566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L566) · [asn1.h:581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L581)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7df1da18cc68ac4f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_get_bitstring`](../../docs/core_catalog/bindings/crypto.lm2#L22710)

  Получите битовую строку ASN.1 tag и ее значение. Обновляет pointer сразу за полным тегом.

  **Результат:** 0 в случае успеха.
  #MBEDTLS_ERR_ASN1_LENGTH_MISMATCH, если входные данные содержат дополнительные данные после действительного BIT STRING.
  An ASN.1 , error code, если входные данные не начинаются с действительного ASN.1 BIT STRING.

  **Форма вызова [`mbedtls_asn1_get_bitstring`](../../docs/core_catalog/bindings/crypto.lm2#L22710):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_get_bitstring(input_p input_end input_bs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [asn1parse.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=ru#line-182)

  Источник: [asn1.h:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L312) · [asn1.h:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L329)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d5bef2acae08c78a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_get_bitstring_null`](../../docs/core_catalog/bindings/crypto.lm2#L22831)

  Получите битовую string ASN.1 tag без неиспользуемых bit и ее значения. Обновляет pointer на начало string bit/октетов.

  **Результат:** 0 в случае успеха.
  #MBEDTLS_ERR_ASN1_INVALID_DATA, если ввод начинается с действительного BIT STRING  с ненулевым количеством неиспользуемых bit.
  error code ASN.1 , если ввод не начинается с действительного ASN.1 BIT STRING..

  **Форма вызова [`mbedtls_asn1_get_bitstring_null`](../../docs/core_catalog/bindings/crypto.lm2#L22831):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_get_bitstring_null(input_p input_end input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [asn1parse.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=ru#line-271)

  Источник: [asn1parse.c:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/asn1parse.c#L268) · [asn1.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L332)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_26dcec48bcc7861b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_get_bool`](../../docs/core_catalog/bindings/crypto.lm2#L22670)

  Получите boolean ASN.1 tag и его значение. Обновляет pointer сразу за полным тегом.

  **Результат:** 0 в случае успеха.
  error code ASN.1 , если ввод не начинается с действительного ASN.1 BOOLEAN..

  **Форма вызова [`mbedtls_asn1_get_bool`](../../docs/core_catalog/bindings/crypto.lm2#L22670):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_get_bool(input_p input_end input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [asn1parse.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=ru#line-80)

  Источник: [asn1.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L251) · [asn1.h:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L266)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ec2361df68e763cb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_get_enum`](../../docs/core_catalog/bindings/crypto.lm2#L22681)

  Получите нумерованный тег ASN.1 tag и его значение. Обновляет pointer сразу за полным тегом.

  **Результат:** 0 в случае успеха.
  error code ASN.1 , если ввод не начинается с допустимого ASN.1 ENUMERATED.
  #MBEDTLS_ERR_ASN1_INVALID_LENGTH, если проанализированное значение не помещается в `int.`.

  **Форма вызова [`mbedtls_asn1_get_enum`](../../docs/core_catalog/bindings/crypto.lm2#L22681):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_get_enum(input_p input_end input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [asn1parse.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=ru#line-155)

  Источник: [asn1.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L291) · [asn1.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L308)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_52b2099bf364df6c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_get_int`](../../docs/core_catalog/bindings/crypto.lm2#L22692)

  Получите integer ASN.1 tag и его значение. Обновляет pointer сразу за полным тегом.

  **Результат:** 0 в случае успеха.
  error code ASN.1 , если ввод не начинается с допустимого ASN.1 INTEGER.
  #MBEDTLS_ERR_ASN1_INVALID_LENGTH, если проанализированное значение не помещается в `int.`.

  **Форма вызова [`mbedtls_asn1_get_int`](../../docs/core_catalog/bindings/crypto.lm2#L22692):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_get_int(input_p input_end input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [asn1parse.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=ru#line-148)

  Источник: [asn1.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L270) · [asn1.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L287)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_a9de755443b8945e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_get_len`](../../docs/core_catalog/bindings/crypto.lm2#L22843)

  Получите длину ASN.1 element. Обновляет pointer сразу за длиной.

  **Результат:** 0 в случае успеха.
  #MBEDTLS_ERR_ASN1_OUT_OF_DATA, если элемент ASN.1 element заканчивается за пределами `end.`.
  #MBEDTLS_ERR_ASN1_INVALID_LENGTH, если длина не поддается анализу.

  **Форма вызова [`mbedtls_asn1_get_len`](../../docs/core_catalog/bindings/crypto.lm2#L22843):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_get_len(input_p input_end input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [asn1parse.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=ru#line-28)

  Источник: [asn1parse.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/asn1parse.c#L25) · [asn1.h:202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L202)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e01732b891deb179).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_get_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L22796)

  Получите integer ASN.1 tag и его значение. Обновляет pointer сразу за полным тегом.

  **Результат:** 0 в случае успеха.
  error code ASN.1 , если ввод не начинается с допустимого ASN.1 INTEGER.
  #MBEDTLS_ERR_ASN1_INVALID_LENGTH, если анализируемое значение не помещается в `int.`. error code MPI, если анализируемое значение слишком велико.

  **Форма вызова [`mbedtls_asn1_get_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L22796):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_get_mpi(input_p input_end input_X)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [asn1parse.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=ru#line-163)

  Источник: [asn1.h:523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L523) · [asn1.h:541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L541)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d9b893ab901685d9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_get_sequence_of`](../../docs/core_catalog/bindings/crypto.lm2#L22777)

  Анализирует и разделяет ASN.1 "SEQUENCE OF <tag>". Обновляет pointer сразу за тегом полной последовательности.

  **Результат:** 0 в случае успеха.
  #MBEDTLS_ERR_ASN1_LENGTH_MISMATCH, если входные данные содержат дополнительные данные после действительного SEQUENCE OF `tag.`
  #MBEDTLS_ERR_ASN1_UNEXPECTED_TAG, если входные данные начинаются с ASN.1 SEQUENCE , в котором элемент имеет тег, отличный от `tag.`
  #MBEDTLS_ERR_ASN1_ALLOC_FAILED, если не удалось выделить memory.
  error code ASN.1 , если ввод не начинается с действительного ASN.1 SEQUENCE..

  **Форма вызова [`mbedtls_asn1_get_sequence_of`](../../docs/core_catalog/bindings/crypto.lm2#L22777):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_get_sequence_of(input_p input_end input_cur input_tag)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [asn1parse.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=ru#line-339)

  Источник: [asn1parse.c:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/asn1parse.c#L336) · [asn1.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L354)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_a0161113dae0d593).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_get_tag`](../../docs/core_catalog/bindings/crypto.lm2#L22866)

  Получите тег и длину элемента. Проверьте наличие запрошенного тега. Обновляет pointer сразу за тегом и длиной.

  **Результат:** 0 в случае успеха.
  #MBEDTLS_ERR_ASN1_UNEXPECTED_TAG, если данные не начинаются с запрошенного тега.
  #MBEDTLS_ERR_ASN1_OUT_OF_DATA, если ASN.1 element заканчивается за пределами `end.`
  #MBEDTLS_ERR_ASN1_INVALID_LENGTH, если длина не поддается анализу.

  **Форма вызова [`mbedtls_asn1_get_tag`](../../docs/core_catalog/bindings/crypto.lm2#L22866):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_get_tag(input_p input_end input_len input_tag)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [asn1parse.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=ru#line-61)

  Источник: [asn1.h:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L224) · [asn1.h:245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L245)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_abd6a5a53c27d32c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_sequence_free`](../../docs/core_catalog/bindings/crypto.lm2#L24493)

  Освободите представление связанного списка, выделенного в heap, для последовательности ASN.1 , включая первый элемент.

  **Форма вызова [`mbedtls_asn1_sequence_free`](../../docs/core_catalog/bindings/crypto.lm2#L24493):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_sequence_free(input_seq)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [asn1parse.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=ru#line-293)

  Источник: [asn1.h:405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L405) · [asn1.h:426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L426)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_1b5ccad93a494b8b).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_store_named_data`](../../docs/core_catalog/bindings/crypto.lm2#L22406)

  Создайте или найдите конкретную запись named_data для записи в последовательность или список на основе OID. Если его там еще нет, в начало списка добавляется новая запись. Внимание: разрушительное поведение для данных val!

  **Результат:** pointer на новую/существующую запись об успехе.
  `NULL`, если произошла ошибка memory allocation.

  **Форма вызова [`mbedtls_asn1_store_named_data`](../../docs/core_catalog/bindings/crypto.lm2#L22406):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_store_named_data(input_list input_oid input_oid_len input_val input_val_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [asn1write.c:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=ru#line-376)

  Источник: [asn1write.h:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L358) · [asn1write.h:379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L379)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_019bd70f1832308e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_traverse_sequence_of`](../../docs/core_catalog/bindings/crypto.lm2#L22939)

  Пройдите через контейнер ASN.1 SEQUENCE  и вызовите callback для каждой записи.

  **Результат:** `0` в случае успеха весь ASN.1 SEQUENCE
   был пройден без ошибок синтаксического анализа или callback.
  #MBEDTLS_ERR_ASN1_LENGTH_MISMATCH, если входные данные содержат дополнительные данные после допустимого SEQUENCE элементов с принятым тегом.
  #MBEDTLS_ERR_ASN1_UNEXPECTED_TAG, если ввод начинается с ASN.1 SEQUENCE , в котором элемент имеет недопустимый тег.
  error code ASN.1 , если ввод не начинается с действительного ненулевого error code ASN.1 SEQUENCE.
  A, перенаправленного из callback.

  **Форма вызова [`mbedtls_asn1_traverse_sequence_of`](../../docs/core_catalog/bindings/crypto.lm2#L22939):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_traverse_sequence_of(input_p input_end input_tag_must_mask input_tag_must_val input_tag_may_mask input_tag_may_val input_cb input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [asn1parse.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=ru#line-220)

  Источник: [asn1parse.c:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/asn1parse.c#L216) · [asn1.h:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L428)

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

- [`crypto\mbedtls_asn1_write_algorithm_identifier`](../../docs/core_catalog/bindings/crypto.lm2#L22498)

  Запишите последовательность AlgorithmIdentifier в format ASN.1 .

  **Результат:** Количество byte, записанных в `p` в случае успеха.
  Отрицательный error code `MBEDTLS_ERR_ASN1_XXX` при сбое.

  **Форма вызова [`mbedtls_asn1_write_algorithm_identifier`](../../docs/core_catalog/bindings/crypto.lm2#L22498):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_algorithm_identifier(input_p input_start input_oid input_oid_len input_par_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [asn1write.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=ru#line-160)

  Источник: [asn1write.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L138) · [asn1write.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L153)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_209ce75bffb2db15).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_algorithm_identifier_ext`](../../docs/core_catalog/bindings/crypto.lm2#L22521)

  Запишите последовательность AlgorithmIdentifier в format ASN.1 .

  **Результат:** Количество byte, записанных в `p` в случае успеха.
  Отрицательный error code `MBEDTLS_ERR_ASN1_XXX` при сбое.

  **Форма вызова [`mbedtls_asn1_write_algorithm_identifier_ext`](../../docs/core_catalog/bindings/crypto.lm2#L22521):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_algorithm_identifier_ext(input_p input_start input_oid input_oid_len input_par_len input_has_par)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [asn1write.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=ru#line-167)

  Источник: [asn1write.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L158) · [asn1write.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L174)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_1dd86e00f0e62aa6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_bitstring`](../../docs/core_catalog/bindings/crypto.lm2#L22539)

  Запишите тег битовой строки (#MBEDTLS_ASN1_BIT_STRING) и значение в format ASN.1 .

  **Результат:** Количество byte, записанных в `p` в случае успеха.
  Отрицательный error code в случае сбоя.

  **Форма вызова [`mbedtls_asn1_write_bitstring`](../../docs/core_catalog/bindings/crypto.lm2#L22539):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_bitstring(input_p input_start input_buf input_bits)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [asn1write.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=ru#line-312)

  Источник: [asn1write.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L302) · [asn1write.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L316)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_049f00d9df764666).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_bool`](../../docs/core_catalog/bindings/crypto.lm2#L22592)

  Запишите boolean тег (#MBEDTLS_ASN1_BOOLEAN) и значение в format ASN.1 .

  **Результат:** Количество byte, записанных в `p` в случае успеха.
  Отрицательный error code `MBEDTLS_ERR_ASN1_XXX` при сбое.

  **Форма вызова [`mbedtls_asn1_write_bool`](../../docs/core_catalog/bindings/crypto.lm2#L22592):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_bool(input_p input_start input_boolean)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [asn1write.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=ru#line-188)

  Источник: [asn1write.h:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L179) · [asn1write.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L192)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_2a42ad638c5939c7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_enum`](../../docs/core_catalog/bindings/crypto.lm2#L22607)

  Напишите тег перечисления (#MBEDTLS_ASN1_ENUMERATED) и значение в format ASN.1 .

  **Результат:** Количество byte, записанных в `p` в случае успеха.
  Отрицательный error code `MBEDTLS_ERR_ASN1_XXX` при сбое.

  **Форма вызова [`mbedtls_asn1_write_enum`](../../docs/core_catalog/bindings/crypto.lm2#L22607):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_enum(input_p input_start input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [asn1write.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=ru#line-231)

  Источник: [asn1write.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L211) · [asn1write.h:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L224)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8d7b893fdf773e2e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_ia5_string`](../../docs/core_catalog/bindings/crypto.lm2#L22456)

  Запишите string в format ASN.1 , используя тег кодирования string IA5String (#MBEDTLS_ASN1_IA5_STRING).

  **Результат:** Количество byte, записанных в `p` в случае успеха.
  Отрицательный error code в случае сбоя.

  **Форма вызова [`mbedtls_asn1_write_ia5_string`](../../docs/core_catalog/bindings/crypto.lm2#L22456):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_ia5_string(input_p input_start input_text input_text_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [asn1write.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=ru#line-262)

  Источник: [asn1write.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L284) · [asn1write.h:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L299)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_bc81f94eac8ec4fa).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_int`](../../docs/core_catalog/bindings/crypto.lm2#L22616)

  Напишите тег int (#MBEDTLS_ASN1_INTEGER) и значение в format ASN.1 .

  **Результат:** Количество byte, записанных в `p` в случае успеха.
  Отрицательный error code `MBEDTLS_ERR_ASN1_XXX` при сбое.

  **Форма вызова [`mbedtls_asn1_write_int`](../../docs/core_catalog/bindings/crypto.lm2#L22616):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_int(input_p input_start input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [asn1write.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=ru#line-226)

  Источник: [asn1write.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L195) · [asn1write.h:209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L209)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7fe02abff3278861).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_len`](../../docs/core_catalog/bindings/crypto.lm2#L22882)

  Запишите field длины в format ASN.1 .

  **Результат:** Количество byte, записанных в `p` в случае успеха.
  Отрицательный error code `MBEDTLS_ERR_ASN1_XXX` при сбое.

  **Форма вызова [`mbedtls_asn1_write_len`](../../docs/core_catalog/bindings/crypto.lm2#L22882):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_len(input_p input_start input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [asn1write.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=ru#line-24)

  Источник: [asn1write.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L41) · [asn1write.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b433f1b00a1f97c1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L22653)

  Запишите число произвольной точности (#MBEDTLS_ASN1_INTEGER) в format ASN.1 .

  **Результат:** Количество byte, записанных в `p` в случае успеха.
  Отрицательный error code `MBEDTLS_ERR_ASN1_XXX` при сбое.

  **Форма вызова [`mbedtls_asn1_write_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L22653):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_mpi(input_p input_start input_X)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [asn1write.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=ru#line-101)

  Источник: [asn1write.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L89) · [asn1write.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L103)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_74b5929925d2d9f2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_named_bitstring`](../../docs/core_catalog/bindings/crypto.lm2#L22549)

  Эта function записывает именованный тег битовой строки (#MBEDTLS_ASN1_BIT_STRING) и значение в format ASN.1 .

  **Результат:** Количество byte, записанных в `p` в случае успеха.
  Отрицательный error code в случае сбоя.

  **Форма вызова [`mbedtls_asn1_write_named_bitstring`](../../docs/core_catalog/bindings/crypto.lm2#L22549):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_named_bitstring(input_p input_start input_buf input_bits)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [asn1write.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=ru#line-268)

  Источник: [asn1write.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L319) · [asn1write.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L336)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6367514b60f3be5b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_null`](../../docs/core_catalog/bindings/crypto.lm2#L22420)

  Запишите тег NULL (#MBEDTLS_ASN1_NULL) с нулевыми данными в format ASN.1 .

  **Результат:** Количество byte, записанных в `p` в случае успеха.
  Отрицательный error code `MBEDTLS_ERR_ASN1_XXX` при сбое.

  **Форма вызова [`mbedtls_asn1_write_null`](../../docs/core_catalog/bindings/crypto.lm2#L22420):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_null(input_p input_start)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [asn1write.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=ru#line-142)

  Источник: [asn1write.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L107) · [asn1write.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L119)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_02463a0423024ea2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_octet_string`](../../docs/core_catalog/bindings/crypto.lm2#L22566)

  Запишите тег октетной string (#MBEDTLS_ASN1_OCTET_STRING) и значение в format ASN.1 .

  **Результат:** Количество byte, записанных в `p` в случае успеха.
  Отрицательный error code в случае сбоя.

  **Форма вызова [`mbedtls_asn1_write_octet_string`](../../docs/core_catalog/bindings/crypto.lm2#L22566):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_octet_string(input_p input_start input_buf input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [asn1write.c:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=ru#line-341)

  Источник: [asn1write.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L341) · [asn1write.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L355)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_1ad0aa28cd5ed4d8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_oid`](../../docs/core_catalog/bindings/crypto.lm2#L22438)

  Запишите тег OID (#MBEDTLS_ASN1_OID) и данные в format ASN.1 .

  **Результат:** Количество byte, записанных в `p` в случае успеха.
  Отрицательный error code `MBEDTLS_ERR_ASN1_XXX` при сбое.

  **Форма вызова [`mbedtls_asn1_write_oid`](../../docs/core_catalog/bindings/crypto.lm2#L22438):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_oid(input_p input_start input_oid input_oid_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [asn1write.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=ru#line-149)

  Источник: [asn1write.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L121) · [asn1write.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L135)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7d5ac4e3b7fb8c0e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_printable_string`](../../docs/core_catalog/bindings/crypto.lm2#L22467)

  Запишите string в format ASN.1 , используя тег кодирования string PrintableString (#MBEDTLS_ASN1_PRINTABLE_STRING).

  **Результат:** Количество byte, записанных в `p` в случае успеха.
  Отрицательный error code в случае сбоя.

  **Форма вызова [`mbedtls_asn1_write_printable_string`](../../docs/core_catalog/bindings/crypto.lm2#L22467):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_printable_string(input_p input_start input_text input_text_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [asn1write.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=ru#line-255)

  Источник: [asn1write.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L247) · [asn1write.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L262)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8ed550740c13c556).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_raw_buffer`](../../docs/core_catalog/bindings/crypto.lm2#L22576)

  Запишите необработанные данные buffer.

  **Результат:** Количество byte, записанных в `p` в случае успеха.
  Отрицательный error code `MBEDTLS_ERR_ASN1_XXX` при сбое.

  **Форма вызова [`mbedtls_asn1_write_raw_buffer`](../../docs/core_catalog/bindings/crypto.lm2#L22576):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_raw_buffer(input_p input_start input_buf input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [asn1write.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=ru#line-82)

  Источник: [asn1write.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L72) · [asn1write.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L85)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b970276e9e5e49fc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_tag`](../../docs/core_catalog/bindings/crypto.lm2#L22898)

  Напишите тег ASN.1  в format ASN.1 .

  **Результат:** Количество byte, записанных в `p` в случае успеха.
  Отрицательный error code `MBEDTLS_ERR_ASN1_XXX` при сбое.

  **Форма вызова [`mbedtls_asn1_write_tag`](../../docs/core_catalog/bindings/crypto.lm2#L22898):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_tag(input_p input_start input_tag)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [asn1write.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=ru#line-56)

  Источник: [asn1write.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L55) · [asn1write.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d8682c79d2e058ea).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_tagged_string`](../../docs/core_catalog/bindings/crypto.lm2#L22637)

  Запишите string в format ASN.1 , используя определенный тег кодировки string.

  **Результат:** Количество byte, записанных в `p` в случае успеха.
  Отрицательный error code в случае сбоя.

  **Форма вызова [`mbedtls_asn1_write_tagged_string`](../../docs/core_catalog/bindings/crypto.lm2#L22637):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_tagged_string(input_p input_start input_tag input_text input_text_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [asn1write.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=ru#line-236)

  Источник: [asn1write.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L226) · [asn1write.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L243)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ac3214a2165f23fc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_utf8_string`](../../docs/core_catalog/bindings/crypto.lm2#L22478)

  Запишите string UTF8 в format ASN.1 , используя тег кодировки string UTF8String (#MBEDTLS_ASN1_UTF8_STRING).

  **Результат:** Количество byte, записанных в `p` в случае успеха.
  Отрицательный error code в случае сбоя.

  **Форма вызова [`mbedtls_asn1_write_utf8_string`](../../docs/core_catalog/bindings/crypto.lm2#L22478):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_utf8_string(input_p input_start input_text input_text_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [asn1write.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=ru#line-249)

  Источник: [asn1write.h:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L266) · [asn1write.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L281)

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

- [`crypto\mbedtls_base64_decode`](../../docs/core_catalog/bindings/crypto.lm2#L23056)

  Декодировать buffer в формате base64

  **Результат:** 0 в случае успеха, MBEDTLS_ERR_BASE64_BUFFER_TOO_SMALL или MBEDTLS_ERR_BASE64_INVALID_CHARACTER, если входные данные неверны. *olen всегда обновляется, чтобы отразить объем данных, которые были (или были бы) записаны.

  **Форма вызова [`mbedtls_base64_decode`](../../docs/core_catalog/bindings/crypto.lm2#L23056):**

  ```lm2
  crypto\mbedtls\mbedtls_base64_decode(input_dst input_dlen input_olen input_src input_slen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [base64.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbase64.c&lang=ru#line-128)

  Источник: [base64.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/base64.h#L48) · [base64.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/base64.h#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_64f8e213c87f1545).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_base64_encode`](../../docs/core_catalog/bindings/crypto.lm2#L23069)

  Закодировать buffer в format base64

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_BASE64_BUFFER_TOO_SMALL.
  *olen всегда обновляется, чтобы отразить объем данных, которые были (или были бы) записаны.
  Если эту длину невозможно представить, данные в buffer не записываются, и для *olen устанавливается максимальная длина, которую можно представить как size_t.

  **Форма вызова [`mbedtls_base64_encode`](../../docs/core_catalog/bindings/crypto.lm2#L23069):**

  ```lm2
  crypto\mbedtls\mbedtls_base64_encode(input_dst input_dlen input_olen input_src input_slen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [base64.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbase64.c&lang=ru#line-61)

  Источник: [base64.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/base64.h#L26) · [base64.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/base64.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_55baa4e72d26a738).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_base64_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L11513)

  План осмотра

  **Результат:** 0 в случае успеха или 1, если тест не пройден.

  **Форма вызова [`mbedtls_base64_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L11513):**

  ```lm2
  crypto\mbedtls\mbedtls_base64_self_test(input_verbose)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [base64.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbase64.c&lang=ru#line-277)

  Источник: [base64.c:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/base64.c#L274) · [base64.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/base64.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8a9257ac33190176).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_from_numeric_string`](../../docs/core_catalog/bindings/crypto.lm2#L16303)

  Переведите string, содержащую десятичное представление ASN.1 OID  в его закодированную форму (например, "1.2.840.113549" в "\x2A\x86\x48\x86\xF7\x0D"). В случае успеха эта function выделяет oid->buf из heap. Он должен быть освобожден вызывающей стороной с помощью mbedtls_free().

  **Результат:** 0 в случае успеха
  #MBEDTLS_ERR_ASN1_INVALID_DATA, если `oid_str` не представляет собой действительный OID.
  #MBEDTLS_ERR_ASN1_ALLOC_FAILED, если function не удалось выделить oid->buf

  **Форма вызова [`mbedtls_oid_from_numeric_string`](../../docs/core_catalog/bindings/crypto.lm2#L16303):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_from_numeric_string(input_oid input_oid_str input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [oid.c:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-1042)

  Источник: [oid.c:1041](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/oid.c#L1041) · [oid.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L498)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6364a6c70bd7babd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_attr_short_name`](../../docs/core_catalog/bindings/crypto.lm2#L14411)

  Преобразуйте type атрибута X.509 OID в короткое имя (например, OID для общего имени X520 в "CN").

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_OID_NOT_FOUND.

  **Форма вызова [`mbedtls_oid_get_attr_short_name`](../../docs/core_catalog/bindings/crypto.lm2#L14411):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_attr_short_name(input_oid input_short_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [oid.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-259) · [тело макроса: oid.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-82)

  Источник: [oid.h:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L527) · [oid.h:536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L536)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f77a47511e6dec68).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_certificate_policies`](../../docs/core_catalog/bindings/crypto.lm2#L14382)

  Перевести политики сертификатов OID в описание.

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_OID_NOT_FOUND.

  **Форма вызова [`mbedtls_oid_get_certificate_policies`](../../docs/core_catalog/bindings/crypto.lm2#L14382):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_certificate_policies(input_oid input_desc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [oid.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-363) · [тело макроса: oid.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-82)

  Источник: [oid.h:675](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L675) · [oid.h:683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L683)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_552f12b1117706bb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_ec_grp`](../../docs/core_catalog/bindings/crypto.lm2#L14510)

  Перевести NamedCurve OID в идентификатор группы EC.

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_OID_NOT_FOUND.

  **Форма вызова [`mbedtls_oid_get_ec_grp`](../../docs/core_catalog/bindings/crypto.lm2#L14510):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_ec_grp(input_oid input_grp_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [oid.c:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-618) · [тело макроса: oid.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-82)

  Источник: [oid.h:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L561) · [oid.h:569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L569)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_84c1ec87d474201e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_ec_grp_algid`](../../docs/core_catalog/bindings/crypto.lm2#L14519)

  Перевести AlgorithmIdentifier OID в идентификатор группы EC для кривых, которые непосредственно закодированы на этом уровне.

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_OID_NOT_FOUND.

  **Форма вызова [`mbedtls_oid_get_ec_grp_algid`](../../docs/core_catalog/bindings/crypto.lm2#L14519):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_ec_grp_algid(input_oid input_grp_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [oid.c:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-655) · [тело макроса: oid.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-82)

  Источник: [oid.h:583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L583) · [oid.h:592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L592)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c112fb61b8a173cc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_md_alg`](../../docs/core_catalog/bindings/crypto.lm2#L14533)

  Перевести хэш-алгоритм OID в md_type

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_OID_NOT_FOUND.

  **Форма вызова [`mbedtls_oid_get_md_alg`](../../docs/core_catalog/bindings/crypto.lm2#L14533):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_md_alg(input_oid input_md_alg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [oid.c:795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-795) · [тело макроса: oid.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-82)

  Источник: [oid.h:653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L653) · [oid.h:661](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L661)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9aa8dd7ed681759c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_numeric_string`](../../docs/core_catalog/bindings/crypto.lm2#L14368)

  Переведите ASN.1 OID  в его числовое представление (например, "\x2A\x86\x48\x86\xF7\x0D" в "1.2.840.113549").

  **Результат:** Длина записываемой string (исключая финальный NULL) или MBEDTLS_ERR_OID_BUF_TOO_SMALL в случае ошибки.

  **Форма вызова [`mbedtls_oid_get_numeric_string`](../../docs/core_catalog/bindings/crypto.lm2#L14368):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_numeric_string(input_buf input_size input_oid)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [oid.c:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-922)

  Источник: [oid.c:921](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/oid.c#L921) · [oid.h:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L485)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_24e946bc69923319).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_oid_by_ec_grp`](../../docs/core_catalog/bindings/crypto.lm2#L13186)

  Перевести идентификатор группы EC в NamedCurve OID

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_OID_NOT_FOUND.

  **Форма вызова [`mbedtls_oid_get_oid_by_ec_grp`](../../docs/core_catalog/bindings/crypto.lm2#L13186):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_oid_by_ec_grp(input_grp_id input_oid input_olen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [oid.c:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-619) · [тело макроса: oid.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-111)

  Источник: [oid.h:571](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L571) · [oid.h:580](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L580)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_bba7b195d54f33b3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_oid_by_ec_grp_algid`](../../docs/core_catalog/bindings/crypto.lm2#L13195)

  Перевести идентификатор группы EC в AlgorithmIdentifier OID для кривых, которые непосредственно закодированы на этом уровне.

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_OID_NOT_FOUND.

  **Форма вызова [`mbedtls_oid_get_oid_by_ec_grp_algid`](../../docs/core_catalog/bindings/crypto.lm2#L13195):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_oid_by_ec_grp_algid(input_grp_id input_oid input_olen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [oid.c:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-660) · [тело макроса: oid.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-111)

  Источник: [oid.h:594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L594) · [oid.h:604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L604)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_823b45cb8a8dc5d8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_oid_by_md`](../../docs/core_catalog/bindings/crypto.lm2#L13289)

  Перевести md_type в хэш-алгоритм OID

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_OID_NOT_FOUND.

  **Форма вызова [`mbedtls_oid_get_oid_by_md`](../../docs/core_catalog/bindings/crypto.lm2#L13289):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_oid_by_md(input_md_alg input_oid input_olen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [oid.c:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-796) · [тело макроса: oid.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-111)

  Источник: [oid.h:685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L685) · [oid.h:694](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L694)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7245eba0c6310acc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_oid_by_pk_alg`](../../docs/core_catalog/bindings/crypto.lm2#L13331)

  Перевести pk_type в алгоритм PublicKeyAlgorithm OID

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_OID_NOT_FOUND.

  **Форма вызова [`mbedtls_oid_get_oid_by_pk_alg`](../../docs/core_catalog/bindings/crypto.lm2#L13331):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_oid_by_pk_alg(input_pk_alg input_oid input_olen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [oid.c:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-528) · [тело макроса: oid.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-111)

  Источник: [oid.h:548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L548) · [oid.h:557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L557)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b6ff0a4e7c60f98d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_oid_by_sig_alg`](../../docs/core_catalog/bindings/crypto.lm2#L13377)

  Переведите md_type и pk_type в SignatureAlgorithm OID.

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_OID_NOT_FOUND.

  **Форма вызова [`mbedtls_oid_get_oid_by_sig_alg`](../../docs/core_catalog/bindings/crypto.lm2#L13377):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_oid_by_sig_alg(input_pk_alg input_md_alg input_oid input_olen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [oid.c:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-490) · [тело макроса: oid.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-130)

  Источник: [oid.h:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L630) · [oid.h:640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L640)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6cacabb1ef3a6150).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_pk_alg`](../../docs/core_catalog/bindings/crypto.lm2#L14592)

  Перевести PublicKeyAlgorithm OID в pk_type

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_OID_NOT_FOUND.

  **Форма вызова [`mbedtls_oid_get_pk_alg`](../../docs/core_catalog/bindings/crypto.lm2#L14592):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_pk_alg(input_oid input_pk_alg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [oid.c:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-527) · [тело макроса: oid.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-82)

  Источник: [oid.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L538) · [oid.h:546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L546)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_1029407d261dba81).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_sig_alg`](../../docs/core_catalog/bindings/crypto.lm2#L14578)

  Перевести SignatureAlgorithm OID в md_type и pk_type.

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_OID_NOT_FOUND.

  **Форма вызова [`mbedtls_oid_get_sig_alg`](../../docs/core_catalog/bindings/crypto.lm2#L14578):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_sig_alg(input_oid input_md_alg input_pk_alg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [oid.c:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-483) · [тело макроса: oid.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-95)

  Источник: [oid.h:608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L608) · [oid.h:617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L617)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_313c34db2456f6d7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_sig_alg_desc`](../../docs/core_catalog/bindings/crypto.lm2#L14398)

  Перевести SignatureAlgorithm OID в описание

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_OID_NOT_FOUND.

  **Форма вызова [`mbedtls_oid_get_sig_alg_desc`](../../docs/core_catalog/bindings/crypto.lm2#L14398):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_sig_alg_desc(input_oid input_desc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [oid.c:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-476) · [тело макроса: oid.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-68)

  Источник: [oid.h:620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L620) · [oid.h:628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L628)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_78797d337e9797a4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_x509_ext_type`](../../docs/core_catalog/bindings/crypto.lm2#L14482)

  Преобразование расширения X.509 OID в локальные значения.

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_OID_NOT_FOUND.

  **Форма вызова [`mbedtls_oid_get_x509_ext_type`](../../docs/core_catalog/bindings/crypto.lm2#L14482):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_x509_ext_type(input_oid input_ext_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация через макрос:** [oid.c:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-328) · [тело макроса: oid.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-82)

  Источник: [oid.h:517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L517) · [oid.h:525](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L525)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_93f804da50dfeef5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: X.509](https://ru.wikipedia.org/wiki/X.509) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pem_free`](../../docs/core_catalog/bindings/crypto.lm2#L25018)

  PEM освобождение контекстной memory

  **Форма вызова [`mbedtls_pem_free`](../../docs/core_catalog/bindings/crypto.lm2#L25018):**

  ```lm2
  crypto\mbedtls\mbedtls_pem_free(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pem.c:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpem.c&lang=ru#line-485)

  Источник: [pem.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pem.h#L116) · [pem.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pem.h#L121)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_73f196956a5fb40e).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pem_get_buffer`](../../docs/core_catalog/bindings/crypto.lm2#L19908)

  Получите pointer на декодированные двоичные данные в context PEM.

  **Результат:** pointer на декодированные двоичные данные.

  **Форма вызова [`mbedtls_pem_get_buffer`](../../docs/core_catalog/bindings/crypto.lm2#L19908):**

  ```lm2
  crypto\mbedtls\mbedtls_pem_get_buffer(input_ctx input_buflen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [pem.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpem.h&lang=ru#line-109)

  Источник: [pem.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pem.h#L97) · [pem.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pem.h#L109)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_91ea9cf608d93a84).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pem_init`](../../docs/core_catalog/bindings/crypto.lm2#L25024)

  PEM Настройка context

  **Форма вызова [`mbedtls_pem_init`](../../docs/core_catalog/bindings/crypto.lm2#L25024):**

  ```lm2
  crypto\mbedtls\mbedtls_pem_init(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pem.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpem.c&lang=ru#line-38)

  Источник: [pem.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pem.h#L59) · [pem.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pem.h#L64)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_a6b3b118aa44d6e0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pem_read_buffer`](../../docs/core_catalog/bindings/crypto.lm2#L19893)

  Считайте buffer для информации PEM и сохраните полученные данные в указанные контекстные buffer.

  **Результат:** 0 в случае успеха или конкретный error code PEM.

  **Форма вызова [`mbedtls_pem_read_buffer`](../../docs/core_catalog/bindings/crypto.lm2#L19893):**

  ```lm2
  crypto\mbedtls\mbedtls_pem_read_buffer(input_ctx input_header input_footer input_data input_pwd input_pwdlen input_use_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pem.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpem.c&lang=ru#line-271)

  Источник: [pem.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pem.h#L66) · [pem.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pem.h#L92)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e9563e1b47771793).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pem_write_buffer`](../../docs/core_catalog/bindings/crypto.lm2#L12900)

  Запишите buffer информации PEM из buffer, закодированного DER.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_BASE64_BUFFER_TOO_SMALL, если размер `buf` недостаточно велик для хранения buffer PEM. В этом случае `*olen` содержит требуемый минимальный размер `buf.`. Другой error code PEM или BASE64 при других видах сбоев.

  **Форма вызова [`mbedtls_pem_write_buffer`](../../docs/core_catalog/bindings/crypto.lm2#L12900):**

  ```lm2
  crypto\mbedtls\mbedtls_pem_write_buffer(input_header input_footer input_der_data input_der_len input_buf input_buf_len input_olen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pem.c:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpem.c&lang=ru#line-501)

  Источник: [pem.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pem.h#L125) · [pem.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pem.h#L151)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_71fd5396efe61912).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\base642bin`](../../docs/core_catalog/bindings/crypto.lm2#L6493)

  **Форма вызова [`sodium_base642bin`](../../docs/core_catalog/bindings/crypto.lm2#L6493):**

  ```lm2
  crypto\libsodium\base642bin(input_bin input_bin_maxlen input_b64 input_b64_len input_ignore input_bin_len input_b64_end input_variant)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [codecs.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fcodecs.c&lang=ru#line-276)

  Источник: [utils.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L98)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_c6f8421c3e9b7cc4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Base64](https://ru.wikipedia.org/wiki/Base64) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\base64_encoded_len`](../../docs/core_catalog/bindings/crypto.lm2#L3070)

  **Форма вызова [`sodium_base64_encoded_len`](../../docs/core_catalog/bindings/crypto.lm2#L3070):**

  ```lm2
  crypto\libsodium\base64_encoded_len(input_bin_len input_variant)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [codecs.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fcodecs.c&lang=ru#line-174)

  Источник: [utils.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_877015e106ee25e7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Base64](https://ru.wikipedia.org/wiki/Base64) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\bin2base64`](../../docs/core_catalog/bindings/crypto.lm2#L2988)

  **Форма вызова [`sodium_bin2base64`](../../docs/core_catalog/bindings/crypto.lm2#L2988):**

  ```lm2
  crypto\libsodium\bin2base64(input_b64 input_b64_maxlen input_bin input_bin_len input_variant)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [codecs.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fcodecs.c&lang=ru#line-185)

  Источник: [utils.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L94)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_81e4990d27c77c73).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Base64](https://ru.wikipedia.org/wiki/Base64) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\bin2hex`](../../docs/core_catalog/bindings/crypto.lm2#L2970)

  Получено из исходного кода CodesInChaos.

  **Форма вызова [`sodium_bin2hex`](../../docs/core_catalog/bindings/crypto.lm2#L2970):**

  ```lm2
  crypto\libsodium\bin2hex(input_hex input_hex_maxlen input_bin input_bin_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [codecs.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fcodecs.c&lang=ru#line-15)

  Источник: [codecs.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/sodium/codecs.c#L13) · [utils.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7ee23b0a0163d6d9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\bin2ip`](../../docs/core_catalog/bindings/crypto.lm2#L3245)

  **Форма вызова [`sodium_bin2ip`](../../docs/core_catalog/bindings/crypto.lm2#L3245):**

  ```lm2
  crypto\libsodium\bin2ip(input_ip input_ip_maxlen input_bin)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [codecs.c:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fcodecs.c&lang=ru#line-551)

  Источник: [utils.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L107)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_67d48b9107110418).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\hex2bin`](../../docs/core_catalog/bindings/crypto.lm2#L6469)

  **Форма вызова [`sodium_hex2bin`](../../docs/core_catalog/bindings/crypto.lm2#L6469):**

  ```lm2
  crypto\libsodium\hex2bin(input_bin input_bin_maxlen input_hex input_hex_len input_ignore input_bin_len input_hex_end)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [codecs.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fcodecs.c&lang=ru#line-42)

  Источник: [utils.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_c902136004ea86d1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\ip2bin`](../../docs/core_catalog/bindings/crypto.lm2#L6447)

  **Форма вызова [`sodium_ip2bin`](../../docs/core_catalog/bindings/crypto.lm2#L6447):**

  ```lm2
  crypto\libsodium\ip2bin(input_bin input_ip input_ip_len_)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [codecs.c:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fcodecs.c&lang=ru#line-485)

  Источник: [utils.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L103)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_2d54bcb671634013).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
