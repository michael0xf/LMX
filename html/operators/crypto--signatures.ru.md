# Цифровые подписи

Цифровые подписи — библиотеки libsodium, Mbed TLS и Monocypher.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `crypto`.

Подпись создают закрытым ключом, а проверяют открытым. Варианты detached передают подпись отдельно от сообщения. Операции над точками и скалярами вынесены в отдельные семейства: это составляющие криптографических алгоритмов.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L2204) | Аутентифицированное шифрование, хеширование и защищённая память. |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L10863) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |
| Monocypher | [Справка](../../docs/core_catalog/bindings/systems_monocypher.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L27024) | Шифрование, хеширование, обмен ключами и цифровые подписи. |

<a id="purpose-signatures"></a>
## Цифровые подписи

### Точки и скаляры Ed25519

Эти операции выполняют арифметику группы и проверяют представление её элементов.

| Аргументы | Назначение и применение |
| --- | --- |
| `p`, `q`, `r`, `h` | Add/sub читает кодированные точки `p`/`q` и записывает `r`; from_hash/from_uniform отображает вход `h` в точку. Размеры возвращают байты/hashbytes/uniformbytes. |
| `x`, `y`, `z`, `s`, `comp`, `recip`, `neg` | Scalar-операции используют 32-байтовые скаляры. Reduce читает 64 байта и записывает 32; random создаёт скаляр, complement/invert/negate записывает отдельный результат. |

- [`crypto\crypto_core_ed25519_add`](../../docs/core_catalog/bindings/crypto.lm2#L4460)

  **Форма вызова [`crypto_core_ed25519_add`](../../docs/core_catalog/bindings/crypto.lm2#L4460):**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_add(input_r input_p input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_ed25519.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=ru#line-26)

  Источник: [crypto_core_ed25519.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_1edd54cdf12b2223).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ed25519_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7481)

  **Форма вызова [`crypto_core_ed25519_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7481):**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_bytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [core_ed25519.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=ru#line-200)

  Источник: [crypto_core_ed25519.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_4e7670a67d0de050).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ed25519_from_hash`](../../docs/core_catalog/bindings/crypto.lm2#L4233)

  LCOV_EXCL_START

  **Форма вызова [`crypto_core_ed25519_from_hash`](../../docs/core_catalog/bindings/crypto.lm2#L4233):**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_from_hash(input_p input_h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_ed25519.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=ru#line-75)

  Источник: [core_ed25519.c:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_core/ed25519/core_ed25519.c#L73) · [crypto_core_ed25519.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_6e339f142f3fe12b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ed25519_from_uniform`](../../docs/core_catalog/bindings/crypto.lm2#L4257)

  Уведомление об удалении: эта function недокументирована и помечена как устаревшая начиная с 2019. Оно будет удалено. binding не должны ссылаться на него.

  **Форма вызова [`crypto_core_ed25519_from_uniform`](../../docs/core_catalog/bindings/crypto.lm2#L4257):**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_from_uniform(input_p input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_ed25519.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=ru#line-66)

  Источник: [crypto_core_ed25519.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L45) · [crypto_core_ed25519.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L50)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_9566338db6c46a1d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ed25519_hashbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7486)

  **Форма вызова [`crypto_core_ed25519_hashbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7486):**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_hashbytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [core_ed25519.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=ru#line-218)

  Источник: [crypto_core_ed25519.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_32908c08ebb373fc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ed25519_is_valid_point`](../../docs/core_catalog/bindings/crypto.lm2#L2321)

  **Форма вызова [`crypto_core_ed25519_is_valid_point`](../../docs/core_catalog/bindings/crypto.lm2#L2321):**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_is_valid_point(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_ed25519.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=ru#line-11)

  Источник: [crypto_core_ed25519.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_28b967732bb4b42f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ed25519_nonreducedscalarbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7491)

  **Форма вызова [`crypto_core_ed25519_nonreducedscalarbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7491):**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_nonreducedscalarbytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [core_ed25519.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=ru#line-206)

  Источник: [crypto_core_ed25519.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b9cb3e7a9eaa5191).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ed25519_random`](../../docs/core_catalog/bindings/crypto.lm2#L8961)

  LCOV_EXCL_STOP

  **Форма вызова [`crypto_core_ed25519_random`](../../docs/core_catalog/bindings/crypto.lm2#L8961):**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_random(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_ed25519.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=ru#line-84)

  Источник: [core_ed25519.c:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_core/ed25519/core_ed25519.c#L81) · [crypto_core_ed25519.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L58)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_8985f5e5fc4263ad).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ed25519_scalar_add`](../../docs/core_catalog/bindings/crypto.lm2#L4506)

  **Форма вызова [`crypto_core_ed25519_scalar_add`](../../docs/core_catalog/bindings/crypto.lm2#L4506):**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_scalar_add(input_z input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_ed25519.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=ru#line-156)

  Источник: [crypto_core_ed25519.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_fa38461222462ad6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ed25519_scalar_complement`](../../docs/core_catalog/bindings/crypto.lm2#L4177)

  **Форма вызова [`crypto_core_ed25519_scalar_complement`](../../docs/core_catalog/bindings/crypto.lm2#L4177):**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_scalar_complement(input_comp input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_ed25519.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=ru#line-136)

  Источник: [crypto_core_ed25519.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b4ce162dd678d5ff).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ed25519_scalar_invert`](../../docs/core_catalog/bindings/crypto.lm2#L4309)

  **Форма вызова [`crypto_core_ed25519_scalar_invert`](../../docs/core_catalog/bindings/crypto.lm2#L4309):**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_scalar_invert(input_recip input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_ed25519.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=ru#line-103)

  Источник: [crypto_core_ed25519.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_76421f214fef5522).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ed25519_scalar_mul`](../../docs/core_catalog/bindings/crypto.lm2#L4513)

  **Форма вызова [`crypto_core_ed25519_scalar_mul`](../../docs/core_catalog/bindings/crypto.lm2#L4513):**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_scalar_mul(input_z input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_ed25519.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=ru#line-181)

  Источник: [crypto_core_ed25519.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L88)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_6cf363b04ce9f88d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ed25519_scalar_negate`](../../docs/core_catalog/bindings/crypto.lm2#L4215)

  **Форма вызова [`crypto_core_ed25519_scalar_negate`](../../docs/core_catalog/bindings/crypto.lm2#L4215):**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_scalar_negate(input_neg input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_ed25519.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=ru#line-118)

  Источник: [crypto_core_ed25519.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_efd1119ea003e1cf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ed25519_scalar_random`](../../docs/core_catalog/bindings/crypto.lm2#L9028)

  **Форма вызова [`crypto_core_ed25519_scalar_random`](../../docs/core_catalog/bindings/crypto.lm2#L9028):**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_scalar_random(input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_ed25519.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=ru#line-93)

  Источник: [crypto_core_ed25519.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_defca0679ddc5cc2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ed25519_scalar_reduce`](../../docs/core_catalog/bindings/crypto.lm2#L4326)

  Интервал `s`, из которого производится выборка, должен содержать не менее 317 bit, чтобы обеспечить почти единообразие `r` по сравнению с `L`.

  **Форма вызова [`crypto_core_ed25519_scalar_reduce`](../../docs/core_catalog/bindings/crypto.lm2#L4326):**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_scalar_reduce(input_r input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_ed25519.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=ru#line-188)

  Источник: [crypto_core_ed25519.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L92) · [crypto_core_ed25519.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L97)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_00db3485b0d7759e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ed25519_scalar_sub`](../../docs/core_catalog/bindings/crypto.lm2#L4520)

  **Форма вызова [`crypto_core_ed25519_scalar_sub`](../../docs/core_catalog/bindings/crypto.lm2#L4520):**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_scalar_sub(input_z input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_ed25519.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=ru#line-171)

  Источник: [crypto_core_ed25519.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L83)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_a67842aa64e5e04b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ed25519_scalarbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7496)

  **Форма вызова [`crypto_core_ed25519_scalarbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7496):**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_scalarbytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [core_ed25519.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=ru#line-224)

  Источник: [crypto_core_ed25519.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_68eab4eb1d113d81).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ed25519_sub`](../../docs/core_catalog/bindings/crypto.lm2#L4467)

  **Форма вызова [`crypto_core_ed25519_sub`](../../docs/core_catalog/bindings/crypto.lm2#L4467):**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_sub(input_r input_p input_q)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [core_ed25519.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=ru#line-46)

  Источник: [crypto_core_ed25519.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_067129486c90a05a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ed25519_uniformbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7501)

  **Форма вызова [`crypto_core_ed25519_uniformbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7501):**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_uniformbytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [core_ed25519.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=ru#line-212)

  Источник: [crypto_core_ed25519.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_373b222e083552bf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

### Подписи Ed25519 и EdDSA

Подготовка ключа, подпись и проверка используют согласованный вариант и формат сообщения.

| Аргументы | Назначение и применение |
| --- | --- |
| `secret_key`, `sk`, `public_key`, `pk`, `seed` | Keypair записывает секретный ключ[64] и открытый ключ[32] из `seed`[32]. Sign получает секретный ключ, check/verify — открытый ключ. |
| `message`, `message_size`, `m`, `mlen`, `message_hash`, `state` | Обычная форма читает байты сообщения; ph-форма Monocypher получает 64-байтовый prehash. Пошаговая libsodium ph-форма хранит hashing в `state`. |
| `signature`, `sig`, `siglen_p`, `sm`, `smlen_p`, `smlen`, `mlen_p` | Detached `signature` имеет 64 байта; signed-`message` форма объединяет подпись и сообщение. Sign пишет результат, open восстанавливает `m` и его длину. |
| `h_ram`, `r`, `a`, `b`, `c`, `reduced`, `expanded`, `point`, `scalar`, `in`, `out` | Низкоуровневые `eddsa` операции работают с точками и скалярами. Reduce преобразует `expanded`[64] в `reduced`[32]; mul_add вычисляет `r` = `a` × `b` + `c` для 32-байтовых скаляров. |
| `x25519`, `eddsa`, `curve25519_pk`, `ed25519_pk`, `curve25519_sk`, `ed25519_sk` | Преобразование получает ключ исходной схемы и записывает представление целевой; public/private варианты имеют разные функции. |

- [`crypto\crypto_ed25519_check`](../../docs/core_catalog/bindings/crypto.lm2#L27182)

  **Форма вызова [`crypto_ed25519_check`](../../docs/core_catalog/bindings/crypto.lm2#L27182):**

  ```lm2
  crypto\monocypher\crypto_ed25519_check(input_signature input_public_key input_message input_message_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [monocypher-ed25519.c:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=ru#line-475)

  Источник: [monocypher-ed25519.h:124](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L124)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_6149a30314b9161b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_ed25519_check](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L124)

- [`crypto\crypto_ed25519_key_pair`](../../docs/core_catalog/bindings/crypto.lm2#L27911)

  **Форма вызова [`crypto_ed25519_key_pair`](../../docs/core_catalog/bindings/crypto.lm2#L27911):**

  ```lm2
  crypto\monocypher\crypto_ed25519_key_pair(input_secret_key input_public_key input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [monocypher-ed25519.c:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=ru#line-417)

  Источник: [monocypher-ed25519.h:118](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L118)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_4b0dd7136ba9083e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_ed25519_key_pair](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L118)

- [`crypto\crypto_ed25519_ph_check`](../../docs/core_catalog/bindings/crypto.lm2#L27152)

  **Форма вызова [`crypto_ed25519_ph_check`](../../docs/core_catalog/bindings/crypto.lm2#L27152):**

  ```lm2
  crypto\monocypher\crypto_ed25519_ph_check(input_signature input_public_key input_message_hash)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [monocypher-ed25519.c:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=ru#line-492)

  Источник: [monocypher-ed25519.h:132](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L132)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_a78da4aa22380e2d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_ed25519_ph_check](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L132)

- [`crypto\crypto_ed25519_ph_sign`](../../docs/core_catalog/bindings/crypto.lm2#L27868)

  Варианты предварительного хеширования

  **Форма вызова [`crypto_ed25519_ph_sign`](../../docs/core_catalog/bindings/crypto.lm2#L27868):**

  ```lm2
  crypto\monocypher\crypto_ed25519_ph_sign(input_signature input_secret_key input_message_hash)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [monocypher-ed25519.c:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=ru#line-485)

  Источник: [monocypher-ed25519.h:128](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L128) · [monocypher-ed25519.h:129](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L129)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_a587bd3d7d067776).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_ed25519_ph_sign](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L129)

- [`crypto\crypto_ed25519_sign`](../../docs/core_catalog/bindings/crypto.lm2#L27846)

  **Форма вызова [`crypto_ed25519_sign`](../../docs/core_catalog/bindings/crypto.lm2#L27846):**

  ```lm2
  crypto\monocypher\crypto_ed25519_sign(input_signature input_secret_key input_message input_message_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [monocypher-ed25519.c:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=ru#line-469)

  Источник: [monocypher-ed25519.h:121](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L121)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_01844052d53afd94).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_ed25519_sign](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L121)

- [`crypto\crypto_eddsa_check`](../../docs/core_catalog/bindings/crypto.lm2#L27190)

  **Форма вызова [`crypto_eddsa_check`](../../docs/core_catalog/bindings/crypto.lm2#L27190):**

  ```lm2
  crypto\monocypher\crypto_eddsa_check(input_signature input_public_key input_message input_message_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [monocypher.c:2363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2363)

  Источник: [monocypher.h:225](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L225)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_b2fea0e053aea5d6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_eddsa_check](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L225)

- [`crypto\crypto_eddsa_check_equation`](../../docs/core_catalog/bindings/crypto.lm2#L27166)

  **Форма вызова [`crypto_eddsa_check_equation`](../../docs/core_catalog/bindings/crypto.lm2#L27166):**

  ```lm2
  crypto\monocypher\crypto_eddsa_check_equation(input_signature input_public_key input_h_ram)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [monocypher.c:2000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2000)

  Источник: [monocypher.h:240](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L240)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_dae24583143a317a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_eddsa_check_equation](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L240)

- [`crypto\crypto_eddsa_key_pair`](../../docs/core_catalog/bindings/crypto.lm2#L27918)

  **Форма вызова [`crypto_eddsa_key_pair`](../../docs/core_catalog/bindings/crypto.lm2#L27918):**

  ```lm2
  crypto\monocypher\crypto_eddsa_key_pair(input_secret_key input_public_key input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [monocypher.c:2248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2248)

  Источник: [monocypher.h:219](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L219)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_8b14b575f514e503).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_eddsa_key_pair](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L219)

- [`crypto\crypto_eddsa_mul_add`](../../docs/core_catalog/bindings/crypto.lm2#L27790)

  **Форма вызова [`crypto_eddsa_mul_add`](../../docs/core_catalog/bindings/crypto.lm2#L27790):**

  ```lm2
  crypto\monocypher\crypto_eddsa_mul_add(input_r input_a input_b input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [monocypher.c:1699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-1699)

  Источник: [monocypher.h:235](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L235)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_00f4586875e3d90b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_eddsa_mul_add](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L235)

- [`crypto\crypto_eddsa_reduce`](../../docs/core_catalog/bindings/crypto.lm2#L27831)

  **Форма вызова [`crypto_eddsa_reduce`](../../docs/core_catalog/bindings/crypto.lm2#L27831):**

  ```lm2
  crypto\monocypher\crypto_eddsa_reduce(input_reduced input_expanded)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [monocypher.c:1690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-1690)

  Источник: [monocypher.h:234](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L234)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_4be0922f97fad5d2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_eddsa_reduce](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L234)

- [`crypto\crypto_eddsa_scalarbase`](../../docs/core_catalog/bindings/crypto.lm2#L27726)

  **Форма вызова [`crypto_eddsa_scalarbase`](../../docs/core_catalog/bindings/crypto.lm2#L27726):**

  ```lm2
  crypto\monocypher\crypto_eddsa_scalarbase(input_point input_scalar)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [monocypher.c:2240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2240)

  Источник: [monocypher.h:239](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L239)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_b08c4fc83c8e243d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_eddsa_scalarbase](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L239)

- [`crypto\crypto_eddsa_sign`](../../docs/core_catalog/bindings/crypto.lm2#L27854)

  **Форма вызова [`crypto_eddsa_sign`](../../docs/core_catalog/bindings/crypto.lm2#L27854):**

  ```lm2
  crypto\monocypher\crypto_eddsa_sign(input_signature input_secret_key input_message input_message_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [monocypher.c:2335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2335)

  Источник: [monocypher.h:222](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L222)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_b38ee4947a17e7c4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_eddsa_sign](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L222)

- [`crypto\crypto_eddsa_to_x25519`](../../docs/core_catalog/bindings/crypto.lm2#L27748)

  Конвертация в X25519

  **Форма вызова [`crypto_eddsa_to_x25519`](../../docs/core_catalog/bindings/crypto.lm2#L27748):**

  ```lm2
  crypto\monocypher\crypto_eddsa_to_x25519(input_x25519 input_eddsa)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [monocypher.c:2374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2374)

  Источник: [monocypher.h:229](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L229) · [monocypher.h:230](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L230)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_1a96c4d4019746d8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_eddsa_to_x25519](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L230)

- [`crypto\crypto_eddsa_trim_scalar`](../../docs/core_catalog/bindings/crypto.lm2#L27699)

  Строительные блоки EdDSA

  **Форма вызова [`crypto_eddsa_trim_scalar`](../../docs/core_catalog/bindings/crypto.lm2#L27699):**

  ```lm2
  crypto\monocypher\crypto_eddsa_trim_scalar(input_out input_in)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [monocypher.c:1501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-1501)

  Источник: [monocypher.h:232](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L232) · [monocypher.h:233](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L233)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_afb124e58d90502c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_eddsa_trim_scalar](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L233)

- [`crypto\crypto_sign`](../../docs/core_catalog/bindings/crypto.lm2#L6028)

  **Форма вызова [`crypto_sign`](../../docs/core_catalog/bindings/crypto.lm2#L6028):**

  ```lm2
  crypto\libsodium\crypto_sign(input_sm input_smlen_p input_m input_mlen input_sk)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [crypto_sign.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fcrypto_sign.c&lang=ru#line-60)

  Источник: [crypto_sign.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_cf6466e23bdff68b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L8510)

  **Форма вызова [`crypto_sign_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L8510):**

  ```lm2
  crypto\libsodium\crypto_sign_bytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [crypto_sign.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fcrypto_sign.c&lang=ru#line-11)

  Источник: [crypto_sign.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L30)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_8a501c1cdc87c9eb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_detached`](../../docs/core_catalog/bindings/crypto.lm2#L6002)

  **Форма вызова [`crypto_sign_detached`](../../docs/core_catalog/bindings/crypto.lm2#L6002):**

  ```lm2
  crypto\libsodium\crypto_sign_detached(input_sig input_siglen_p input_m input_mlen input_sk)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [crypto_sign.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fcrypto_sign.c&lang=ru#line-76)

  Источник: [crypto_sign.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_62635e0dd688d303).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519`](../../docs/core_catalog/bindings/crypto.lm2#L6037)

  **Форма вызова [`crypto_sign_ed25519`](../../docs/core_catalog/bindings/crypto.lm2#L6037):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519(input_sm input_smlen_p input_m input_mlen input_sk)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sign.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fref10%2Fsign.c&lang=ru#line-105)

  Источник: [crypto_sign_ed25519.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_afb45f8c4158ed9d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L8515)

  **Форма вызова [`crypto_sign_ed25519_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L8515):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519_bytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [sign_ed25519.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fsign_ed25519.c&lang=ru#line-15)

  Источник: [crypto_sign_ed25519.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L24)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_794507d2d698b7fa).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519_detached`](../../docs/core_catalog/bindings/crypto.lm2#L6011)

  **Форма вызова [`crypto_sign_ed25519_detached`](../../docs/core_catalog/bindings/crypto.lm2#L6011):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519_detached(input_sig input_siglen_p input_m input_mlen input_sk)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sign.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fref10%2Fsign.c&lang=ru#line-97)

  Источник: [crypto_sign_ed25519.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_c4242ee3164ed2ec).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L9007)

  **Форма вызова [`crypto_sign_ed25519_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L9007):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519_keypair(input_pk input_sk)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [keypair.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fref10%2Fkeypair.c&lang=ru#line-33)

  Источник: [crypto_sign_ed25519.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_453ab15a2dc30db0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8520)

  **Форма вызова [`crypto_sign_ed25519_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8520):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519_messagebytes_max()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [sign_ed25519.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fsign_ed25519.c&lang=ru#line-39)

  Источник: [crypto_sign_ed25519.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L40)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b60dd59bd05c47fc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519_open`](../../docs/core_catalog/bindings/crypto.lm2#L5967)

  **Форма вызова [`crypto_sign_ed25519_open`](../../docs/core_catalog/bindings/crypto.lm2#L5967):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519_open(input_m input_mlen_p input_sm input_smlen input_pk)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [open.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fref10%2Fopen.c&lang=ru#line-69)

  Источник: [crypto_sign_ed25519.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_98819c66a57a5d7d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519_pk_to_curve25519`](../../docs/core_catalog/bindings/crypto.lm2#L4194)

  **Форма вызова [`crypto_sign_ed25519_pk_to_curve25519`](../../docs/core_catalog/bindings/crypto.lm2#L4194):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519_pk_to_curve25519(input_curve25519_pk input_ed25519_pk)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [keypair.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fref10%2Fkeypair.c&lang=ru#line-46)

  Источник: [crypto_sign_ed25519.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L79)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_67897461798d4aa7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8525)

  **Форма вызова [`crypto_sign_ed25519_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8525):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519_publickeybytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [sign_ed25519.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fsign_ed25519.c&lang=ru#line-27)

  Источник: [crypto_sign_ed25519.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f65d935006711180).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8530)

  **Форма вызова [`crypto_sign_ed25519_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8530):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519_secretkeybytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [sign_ed25519.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fsign_ed25519.c&lang=ru#line-33)

  Источник: [crypto_sign_ed25519.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ff03864e6c86360f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L5417)

  **Форма вызова [`crypto_sign_ed25519_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L5417):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519_seed_keypair(input_pk input_sk input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [keypair.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fref10%2Fkeypair.c&lang=ru#line-13)

  Источник: [crypto_sign_ed25519.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_8a66c83e5362cc0e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8535)

  **Форма вызова [`crypto_sign_ed25519_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8535):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519_seedbytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [sign_ed25519.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fsign_ed25519.c&lang=ru#line-21)

  Источник: [crypto_sign_ed25519.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L28)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d2a5d48b54ba8861).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519_sk_to_curve25519`](../../docs/core_catalog/bindings/crypto.lm2#L4205)

  **Форма вызова [`crypto_sign_ed25519_sk_to_curve25519`](../../docs/core_catalog/bindings/crypto.lm2#L4205):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519_sk_to_curve25519(input_curve25519_sk input_ed25519_sk)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [keypair.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fref10%2Fkeypair.c&lang=ru#line-71)

  Источник: [crypto_sign_ed25519.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_56d8d936ef8e13f7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519_sk_to_pk`](../../docs/core_catalog/bindings/crypto.lm2#L4244)

  **Форма вызова [`crypto_sign_ed25519_sk_to_pk`](../../docs/core_catalog/bindings/crypto.lm2#L4244):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519_sk_to_pk(input_pk input_sk)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sign_ed25519.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fsign_ed25519.c&lang=ru#line-53)

  Источник: [crypto_sign_ed25519.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L94)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d0425c29ebd86f96).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519_sk_to_seed`](../../docs/core_catalog/bindings/crypto.lm2#L4344)

  **Форма вызова [`crypto_sign_ed25519_sk_to_seed`](../../docs/core_catalog/bindings/crypto.lm2#L4344):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519_sk_to_seed(input_seed input_sk)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sign_ed25519.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fsign_ed25519.c&lang=ru#line-45)

  Источник: [crypto_sign_ed25519.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L89)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_18ded24660b15fb5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519_verify_detached`](../../docs/core_catalog/bindings/crypto.lm2#L3181)

  **Форма вызова [`crypto_sign_ed25519_verify_detached`](../../docs/core_catalog/bindings/crypto.lm2#L3181):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519_verify_detached(input_sig input_m input_mlen input_pk)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [open.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fref10%2Fopen.c&lang=ru#line-60)

  Источник: [crypto_sign_ed25519.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L63)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f0787149371a62cf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519ph_final_create`](../../docs/core_catalog/bindings/crypto.lm2#L3914)

  **Форма вызова [`crypto_sign_ed25519ph_final_create`](../../docs/core_catalog/bindings/crypto.lm2#L3914):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519ph_final_create(input_state input_sig input_siglen_p input_sk)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sign_ed25519.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fsign_ed25519.c&lang=ru#line-75)

  Источник: [crypto_sign_ed25519.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L108)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_e28b01c0acb6ee09).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519ph_final_verify`](../../docs/core_catalog/bindings/crypto.lm2#L3884)

  **Форма вызова [`crypto_sign_ed25519ph_final_verify`](../../docs/core_catalog/bindings/crypto.lm2#L3884):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519ph_final_verify(input_state input_sig input_pk)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sign_ed25519.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fsign_ed25519.c&lang=ru#line-88)

  Источник: [crypto_sign_ed25519.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L115)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_30034df8d6261474).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519ph_init`](../../docs/core_catalog/bindings/crypto.lm2#L8898)

  **Форма вызова [`crypto_sign_ed25519ph_init`](../../docs/core_catalog/bindings/crypto.lm2#L8898):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519ph_init(input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sign_ed25519.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fsign_ed25519.c&lang=ru#line-61)

  Источник: [crypto_sign_ed25519.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L98)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_5a7161a5250e1262).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519ph_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8540)

  **Форма вызова [`crypto_sign_ed25519ph_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8540):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519ph_statebytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [sign_ed25519.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fsign_ed25519.c&lang=ru#line-9)

  Источник: [crypto_sign_ed25519.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_55c5e740b23b148d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519ph_update`](../../docs/core_catalog/bindings/crypto.lm2#L3898)

  **Форма вызова [`crypto_sign_ed25519ph_update`](../../docs/core_catalog/bindings/crypto.lm2#L3898):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519ph_update(input_state input_m input_mlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sign_ed25519.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fsign_ed25519.c&lang=ru#line-68)

  Источник: [crypto_sign_ed25519.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_dbde8dc087dfe443).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_edwards25519sha512batch`](../../docs/core_catalog/bindings/crypto.lm2#L6046)

  **Форма вызова [`crypto_sign_edwards25519sha512batch`](../../docs/core_catalog/bindings/crypto.lm2#L6046):**

  ```lm2
  crypto\libsodium\crypto_sign_edwards25519sha512batch(input_sm input_smlen_p input_m input_mlen input_sk)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [obsolete.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fref10%2Fobsolete.c&lang=ru#line-32)

  Источник: [crypto_sign_edwards25519sha512batch.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_edwards25519sha512batch.h#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_bd9152bd04129abf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_edwards25519sha512batch_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L9014)

  LCOV_EXCL_START

  **Форма вызова [`crypto_sign_edwards25519sha512batch_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L9014):**

  ```lm2
  crypto\libsodium\crypto_sign_edwards25519sha512batch_keypair(input_pk input_sk)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [obsolete.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fref10%2Fobsolete.c&lang=ru#line-15)

  Источник: [obsolete.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_sign/ed25519/ref10/obsolete.c#L13) · [crypto_sign_edwards25519sha512batch.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_edwards25519sha512batch.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_809d4cb687597562).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_edwards25519sha512batch_open`](../../docs/core_catalog/bindings/crypto.lm2#L5976)

  **Форма вызова [`crypto_sign_edwards25519sha512batch_open`](../../docs/core_catalog/bindings/crypto.lm2#L5976):**

  ```lm2
  crypto\libsodium\crypto_sign_edwards25519sha512batch_open(input_m input_mlen_p input_sm input_smlen input_pk)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [obsolete.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fref10%2Fobsolete.c&lang=ru#line-70)

  Источник: [crypto_sign_edwards25519sha512batch.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_edwards25519sha512batch.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_067601e59ab7bcf8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_final_create`](../../docs/core_catalog/bindings/crypto.lm2#L3958)

  **Форма вызова [`crypto_sign_final_create`](../../docs/core_catalog/bindings/crypto.lm2#L3958):**

  ```lm2
  crypto\libsodium\crypto_sign_final_create(input_state input_sig input_siglen_p input_sk)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [crypto_sign.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fcrypto_sign.c&lang=ru#line-104)

  Источник: [crypto_sign.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L93)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_c811036db2bdf5d0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_final_verify`](../../docs/core_catalog/bindings/crypto.lm2#L3928)

  **Форма вызова [`crypto_sign_final_verify`](../../docs/core_catalog/bindings/crypto.lm2#L3928):**

  ```lm2
  crypto\libsodium\crypto_sign_final_verify(input_state input_sig input_pk)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [crypto_sign.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fcrypto_sign.c&lang=ru#line-111)

  Источник: [crypto_sign.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L99)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_acab75be5cc25759).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_init`](../../docs/core_catalog/bindings/crypto.lm2#L8908)

  **Форма вызова [`crypto_sign_init`](../../docs/core_catalog/bindings/crypto.lm2#L8908):**

  ```lm2
  crypto\libsodium\crypto_sign_init(input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [crypto_sign.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fcrypto_sign.c&lang=ru#line-91)

  Источник: [crypto_sign.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L85)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d47244f4a9a9459c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L9020)

  **Форма вызова [`crypto_sign_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L9020):**

  ```lm2
  crypto\libsodium\crypto_sign_keypair(input_pk input_sk)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [crypto_sign.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fcrypto_sign.c&lang=ru#line-54)

  Источник: [crypto_sign.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L58)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ec4aa024b096adb7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8545)

  **Форма вызова [`crypto_sign_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8545):**

  ```lm2
  crypto\libsodium\crypto_sign_messagebytes_max()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [crypto_sign.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fcrypto_sign.c&lang=ru#line-35)

  Источник: [crypto_sign.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_353e847bfb09d589).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_open`](../../docs/core_catalog/bindings/crypto.lm2#L5985)

  **Форма вызова [`crypto_sign_open`](../../docs/core_catalog/bindings/crypto.lm2#L5985):**

  ```lm2
  crypto\libsodium\crypto_sign_open(input_m input_mlen_p input_sm input_smlen input_pk)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [crypto_sign.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fcrypto_sign.c&lang=ru#line-68)

  Источник: [crypto_sign.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_2f2eec9bf3d88508).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L7079)

  **Форма вызова [`crypto_sign_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L7079):**

  ```lm2
  crypto\libsodium\crypto_sign_primitive()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [crypto_sign.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fcrypto_sign.c&lang=ru#line-41)

  Источник: [crypto_sign.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L50)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_75239c7e6dfd8d2b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8550)

  **Форма вызова [`crypto_sign_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8550):**

  ```lm2
  crypto\libsodium\crypto_sign_publickeybytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [crypto_sign.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fcrypto_sign.c&lang=ru#line-23)

  Источник: [crypto_sign.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_c9d638df1f19722b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8555)

  **Форма вызова [`crypto_sign_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8555):**

  ```lm2
  crypto\libsodium\crypto_sign_secretkeybytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [crypto_sign.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fcrypto_sign.c&lang=ru#line-29)

  Источник: [crypto_sign.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_93cae8478e61b619).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L5424)

  **Форма вызова [`crypto_sign_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L5424):**

  ```lm2
  crypto\libsodium\crypto_sign_seed_keypair(input_pk input_sk input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [crypto_sign.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fcrypto_sign.c&lang=ru#line-47)

  Источник: [crypto_sign.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_8e08f7d33e339091).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8560)

  **Форма вызова [`crypto_sign_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8560):**

  ```lm2
  crypto\libsodium\crypto_sign_seedbytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [crypto_sign.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fcrypto_sign.c&lang=ru#line-17)

  Источник: [crypto_sign.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_8e0dbffbcb135965).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8565)

  **Форма вызова [`crypto_sign_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8565):**

  ```lm2
  crypto\libsodium\crypto_sign_statebytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [crypto_sign.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fcrypto_sign.c&lang=ru#line-5)

  Источник: [crypto_sign.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L26)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_534ff95bdb5404a6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_update`](../../docs/core_catalog/bindings/crypto.lm2#L3942)

  **Форма вызова [`crypto_sign_update`](../../docs/core_catalog/bindings/crypto.lm2#L3942):**

  ```lm2
  crypto\libsodium\crypto_sign_update(input_state input_m input_mlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [crypto_sign.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fcrypto_sign.c&lang=ru#line-97)

  Источник: [crypto_sign.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L88)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_0baf56c99e9c5675).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_verify_detached`](../../docs/core_catalog/bindings/crypto.lm2#L3189)

  **Форма вызова [`crypto_sign_verify_detached`](../../docs/core_catalog/bindings/crypto.lm2#L3189):**

  ```lm2
  crypto\libsodium\crypto_sign_verify_detached(input_sig input_m input_mlen input_pk)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [crypto_sign.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fcrypto_sign.c&lang=ru#line-84)

  Источник: [crypto_sign.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_070adc1cf1742d75).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

### Создание и проверка подписи

Выберите ключ и формат сообщения или хеша; проверка возвращает результат проверки подписи.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `priv_ctx`, `key`, `pk_type`, `type`, `otstype`, `rs_ctx` | PK/RSA/LMS context задаёт ключ и схему подписи; LMS `type`/`otstype` выбирают параметры дерева и одноразовой подписи, restart context хранит промежуточную работу. |
| `message`, `message_size`, `msg`, `msg_size`, `hash`, `hash_len`, `hashlen`, `md_alg` | `message`-формы получают исходные байты; `hash`-формы — готовый digest и его алгоритм. Длины — байты. |
| `sig`, `sig_size`, `sig_len`, `saltlen` | Sign записывает подпись в буфер с ёмкостью `sig_size`; `sig_len` принимает её длину. RSA-PSS `saltlen` задаёт длину salt. |
| `seed`, `seed_size`, `f_rng`, `p_rng` | LMS generation получает `seed` и его длину; операции, требующие randomness, получают RNG со своим состоянием. |
| `n`, `p`, `q`, `eddsa`, `x25519`, `X`, `Y`, `assign` | Ed25519 scalarmult читает `n`/`p` и пишет `q`; конверсия пишет `eddsa` `key` из `x25519`. MPI conditional `assign` копирует `Y` в `X` при выбранном `assign`. |
| `hmac`, `key_size`, `data`, `datalen`, `pkcs7`, `cert` | Вспомогательный SHA-512/`hmac` получает ключ и данные; PKCS#7 verification получает signed-`data` объект, сертификат и внешнее сообщение или `hash`. |
| `key_len` | Выход `lms_export_public_key`: число байтов, записанных в буфер открытого ключа. |

- [`crypto\crypto_scalarmult_ed25519`](../../docs/core_catalog/bindings/crypto.lm2#L4432)

  Примечание. Не используйте результат этой function непосредственно для key exchange.

  **Форма вызова [`crypto_scalarmult_ed25519`](../../docs/core_catalog/bindings/crypto.lm2#L4432):**

  ```lm2
  crypto\libsodium\crypto_scalarmult_ed25519(input_q input_n input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [scalarmult_ed25519_ref10.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_scalarmult%2Fed25519%2Fref10%2Fscalarmult_ed25519_ref10.c&lang=ru#line-60)

  Источник: [crypto_scalarmult_ed25519.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult_ed25519.h#L21) · [crypto_scalarmult_ed25519.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult_ed25519.h#L30)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_a8be56e6988ce8d9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_scalarmult_ed25519_base`](../../docs/core_catalog/bindings/crypto.lm2#L4286)

  **Форма вызова [`crypto_scalarmult_ed25519_base`](../../docs/core_catalog/bindings/crypto.lm2#L4286):**

  ```lm2
  crypto\libsodium\crypto_scalarmult_ed25519_base(input_q input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [scalarmult_ed25519_ref10.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_scalarmult%2Fed25519%2Fref10%2Fscalarmult_ed25519_ref10.c&lang=ru#line-98)

  Источник: [crypto_scalarmult_ed25519.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult_ed25519.h#L40)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b524a891e1e09077).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_scalarmult_ed25519_base_noclamp`](../../docs/core_catalog/bindings/crypto.lm2#L4292)

  **Форма вызова [`crypto_scalarmult_ed25519_base_noclamp`](../../docs/core_catalog/bindings/crypto.lm2#L4292):**

  ```lm2
  crypto\libsodium\crypto_scalarmult_ed25519_base_noclamp(input_q input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [scalarmult_ed25519_ref10.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_scalarmult%2Fed25519%2Fref10%2Fscalarmult_ed25519_ref10.c&lang=ru#line-105)

  Источник: [crypto_scalarmult_ed25519.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult_ed25519.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f8893937c329d29f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_scalarmult_ed25519_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L8346)

  **Форма вызова [`crypto_scalarmult_ed25519_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L8346):**

  ```lm2
  crypto\libsodium\crypto_scalarmult_ed25519_bytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [scalarmult_ed25519_ref10.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_scalarmult%2Fed25519%2Fref10%2Fscalarmult_ed25519_ref10.c&lang=ru#line-112)

  Источник: [crypto_scalarmult_ed25519.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult_ed25519.h#L15)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_775d9a54866f5668).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_scalarmult_ed25519_noclamp`](../../docs/core_catalog/bindings/crypto.lm2#L4439)

  **Форма вызова [`crypto_scalarmult_ed25519_noclamp`](../../docs/core_catalog/bindings/crypto.lm2#L4439):**

  ```lm2
  crypto\libsodium\crypto_scalarmult_ed25519_noclamp(input_q input_n input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [scalarmult_ed25519_ref10.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_scalarmult%2Fed25519%2Fref10%2Fscalarmult_ed25519_ref10.c&lang=ru#line-67)

  Источник: [crypto_scalarmult_ed25519.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult_ed25519.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_173817948c980ff9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_scalarmult_ed25519_scalarbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8351)

  **Форма вызова [`crypto_scalarmult_ed25519_scalarbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8351):**

  ```lm2
  crypto\libsodium\crypto_scalarmult_ed25519_scalarbytes()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [scalarmult_ed25519_ref10.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_scalarmult%2Fed25519%2Fref10%2Fscalarmult_ed25519_ref10.c&lang=ru#line-118)

  Источник: [crypto_scalarmult_ed25519.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult_ed25519.h#L19)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_1bb96ad1865c21c7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sha512`](../../docs/core_catalog/bindings/crypto.lm2#L27881)

  **Форма вызова [`crypto_sha512`](../../docs/core_catalog/bindings/crypto.lm2#L27881):**

  ```lm2
  crypto\monocypher\crypto_sha512(input_hash input_message input_message_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [monocypher-ed25519.c:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=ru#line-304)

  Источник: [monocypher-ed25519.h:90](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L90)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_e861f9254ba496e9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_sha512](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L90)

- [`crypto\crypto_sha512_final`](../../docs/core_catalog/bindings/crypto.lm2#L27392)

  **Форма вызова [`crypto_sha512_final`](../../docs/core_catalog/bindings/crypto.lm2#L27392):**

  ```lm2
  crypto\monocypher\crypto_sha512_final(input_ctx input_hash)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [monocypher-ed25519.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=ru#line-275)

  Источник: [monocypher-ed25519.h:89](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L89)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_a027cc20a641bf6a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_sha512_final](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L89)

- [`crypto\crypto_sha512_hmac`](../../docs/core_catalog/bindings/crypto.lm2#L27898)

  **Форма вызова [`crypto_sha512_hmac`](../../docs/core_catalog/bindings/crypto.lm2#L27898):**

  ```lm2
  crypto\monocypher\crypto_sha512_hmac(input_hmac input_key input_key_size input_message input_message_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [monocypher-ed25519.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=ru#line-354)

  Источник: [monocypher-ed25519.h:100](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_cf86fd4fb260b8f1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_sha512_hmac](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L100)

- [`crypto\crypto_sha512_hmac_final`](../../docs/core_catalog/bindings/crypto.lm2#L27428)

  **Форма вызова [`crypto_sha512_hmac_final`](../../docs/core_catalog/bindings/crypto.lm2#L27428):**

  ```lm2
  crypto\monocypher\crypto_sha512_hmac_final(input_ctx input_hmac)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [monocypher-ed25519.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=ru#line-338)

  Источник: [monocypher-ed25519.h:99](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L99)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_05e5221c2744eeae).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_sha512_hmac_final](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L99)

- [`crypto\crypto_sha512_hmac_init`](../../docs/core_catalog/bindings/crypto.lm2#L27405)

  **Форма вызова [`crypto_sha512_hmac_init`](../../docs/core_catalog/bindings/crypto.lm2#L27405):**

  ```lm2
  crypto\monocypher\crypto_sha512_hmac_init(input_ctx input_key input_key_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [monocypher-ed25519.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=ru#line-315)

  Источник: [monocypher-ed25519.h:95](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L95)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_0feee801d7e96315).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_sha512_hmac_init](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L95)

- [`crypto\crypto_sha512_hmac_update`](../../docs/core_catalog/bindings/crypto.lm2#L27417)

  **Форма вызова [`crypto_sha512_hmac_update`](../../docs/core_catalog/bindings/crypto.lm2#L27417):**

  ```lm2
  crypto\monocypher\crypto_sha512_hmac_update(input_ctx input_message input_message_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [monocypher-ed25519.c:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=ru#line-332)

  Источник: [monocypher-ed25519.h:97](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L97)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_9d7fec1b59857b41).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_sha512_hmac_update](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L97)

- [`crypto\crypto_sha512_init`](../../docs/core_catalog/bindings/crypto.lm2#L27928)

  SHA 512 -------

  **Форма вызова [`crypto_sha512_init`](../../docs/core_catalog/bindings/crypto.lm2#L27928):**

  ```lm2
  crypto\monocypher\crypto_sha512_init(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [monocypher-ed25519.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=ru#line-196)

  Источник: [monocypher-ed25519.h:84](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L84) · [monocypher-ed25519.h:86](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L86)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_485f062d722ec821).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_sha512_init](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L86)

- [`crypto\crypto_sha512_update`](../../docs/core_catalog/bindings/crypto.lm2#L27381)

  **Форма вызова [`crypto_sha512_update`](../../docs/core_catalog/bindings/crypto.lm2#L27381):**

  ```lm2
  crypto\monocypher\crypto_sha512_update(input_ctx input_message input_message_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [monocypher-ed25519.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=ru#line-212)

  Источник: [monocypher-ed25519.h:87](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L87)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_6533ea3b35cd76ef).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_sha512_update](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L87)

- [`crypto\crypto_x25519_to_eddsa`](../../docs/core_catalog/bindings/crypto.lm2#L27688)

  Преобразование в EdDSA

  **Форма вызова [`crypto_x25519_to_eddsa`](../../docs/core_catalog/bindings/crypto.lm2#L27688):**

  ```lm2
  crypto\monocypher\crypto_x25519_to_eddsa(input_eddsa input_x25519)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [monocypher.c:2389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2389)

  Источник: [monocypher.h:198](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L198) · [monocypher.h:199](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L199)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_5ded4ce4c812af2e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_x25519_to_eddsa](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L199)

- [`crypto\mbedtls_lms_calculate_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L19119)

  Эта function вычисляет public key LMS из context LMS, который уже содержит private key.

  **Результат:** `0` об успехе.
  Ненулевой error code при сбое.

  **Форма вызова [`mbedtls_lms_calculate_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L19119):**

  ```lm2
  crypto\mbedtls\mbedtls_lms_calculate_public_key(input_ctx input_priv_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lms.c:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Flms.c&lang=ru#line-654)

  Источник: [lms.h:371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/lms.h#L371) · [lms.h:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/lms.h#L389)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b8b4c0116dbc9f6c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_lms_export_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L14957)

  Эта function экспортирует public key LMS из открытого context LMS, который уже содержит public key.

  **Результат:** `0` об успехе.
  Ненулевой error code при сбое.

  **Форма вызова [`mbedtls_lms_export_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L14957):**

  ```lm2
  crypto\mbedtls\mbedtls_lms_export_public_key(input_ctx input_key input_key_size input_key_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lms.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Flms.c&lang=ru#line-276)

  Источник: [lms.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/lms.h#L273) · [lms.h:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/lms.h#L296)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7e6cdaf59064ac3f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_lms_generate_private_key`](../../docs/core_catalog/bindings/crypto.lm2#L19060)

  Эта function генерирует private key LMS и сохраняет его в частном context LMS.

  **Результат:** `0` об успехе.
  Ненулевой error code при сбое.

  **Форма вызова [`mbedtls_lms_generate_private_key`](../../docs/core_catalog/bindings/crypto.lm2#L19060):**

  ```lm2
  crypto\mbedtls\mbedtls_lms_generate_private_key(input_ctx input_type input_otstype input_f_rng input_p_rng input_seed input_seed_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lms.c:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Flms.c&lang=ru#line-571)

  Источник: [lms.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/lms.h#L340) · [lms.h:364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/lms.h#L364)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_25c5ee8003093d28).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_lms_import_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L19104)

  Эта function импортирует public key LMS в открытый context LMS.

  **Результат:** `0` об успехе.
  Ненулевой error code при сбое.

  **Форма вызова [`mbedtls_lms_import_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L19104):**

  ```lm2
  crypto\mbedtls\mbedtls_lms_import_public_key(input_ctx input_key input_key_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lms.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Flms.c&lang=ru#line-242)

  Источник: [lms.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/lms.h#L251) · [lms.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/lms.h#L270)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_1dc953e8d87dd72f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_lms_private_free`](../../docs/core_catalog/bindings/crypto.lm2#L24879)

  Эта function деинициализирует частный context LMS.

  **Форма вызова [`mbedtls_lms_private_free`](../../docs/core_catalog/bindings/crypto.lm2#L24879):**

  ```lm2
  crypto\mbedtls\mbedtls_lms_private_free(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lms.c:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Flms.c&lang=ru#line-542)

  Источник: [lms.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/lms.h#L332) · [lms.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/lms.h#L338)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_77b463137e368745).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_lms_private_init`](../../docs/core_catalog/bindings/crypto.lm2#L24885)

  Эта function инициализирует частный context LMS.

  **Форма вызова [`mbedtls_lms_private_init`](../../docs/core_catalog/bindings/crypto.lm2#L24885):**

  ```lm2
  crypto\mbedtls\mbedtls_lms_private_init(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lms.c:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Flms.c&lang=ru#line-537)

  Источник: [lms.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/lms.h#L325) · [lms.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/lms.h#L330)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_1a5997beae8ef7a3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_lms_public_free`](../../docs/core_catalog/bindings/crypto.lm2#L24895)

  Эта function деинициализирует публичный context LMS.

  **Форма вызова [`mbedtls_lms_public_free`](../../docs/core_catalog/bindings/crypto.lm2#L24895):**

  ```lm2
  crypto\mbedtls\mbedtls_lms_public_free(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lms.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Flms.c&lang=ru#line-233)

  Источник: [lms.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/lms.h#L243) · [lms.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/lms.h#L249)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b8ea7de770932be1).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_lms_public_init`](../../docs/core_catalog/bindings/crypto.lm2#L24901)

  Эта function инициализирует публичный context LMS.

  **Форма вызова [`mbedtls_lms_public_init`](../../docs/core_catalog/bindings/crypto.lm2#L24901):**

  ```lm2
  crypto\mbedtls\mbedtls_lms_public_init(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lms.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Flms.c&lang=ru#line-228)

  Источник: [lms.h:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/lms.h#L235) · [lms.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/lms.h#L241)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f36194e9291824a1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_lms_sign`](../../docs/core_catalog/bindings/crypto.lm2#L19087)

  Эта function создает подпись LMS, используя context LMS, который содержит неиспользуемые private key.

  **Результат:** `0` об успехе.
  Ненулевой error code при сбое.

  **Форма вызова [`mbedtls_lms_sign`](../../docs/core_catalog/bindings/crypto.lm2#L19087):**

  ```lm2
  crypto\mbedtls\mbedtls_lms_sign(input_ctx input_f_rng input_p_rng input_msg input_msg_size input_sig input_sig_size input_sig_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lms.c:704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Flms.c&lang=ru#line-704)

  Источник: [lms.h:392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/lms.h#L392) · [lms.h:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/lms.h#L429)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_edd338d36a379db5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_lms_verify`](../../docs/core_catalog/bindings/crypto.lm2#L14938)

  Эта function проверяет подпись LMS, используя context LMS, содержащий public key.

  **Результат:** `0` при успешной проверке.
  Ненулевой error code при сбое.

  **Форма вызова [`mbedtls_lms_verify`](../../docs/core_catalog/bindings/crypto.lm2#L14938):**

  ```lm2
  crypto\mbedtls\mbedtls_lms_verify(input_ctx input_msg input_msg_size input_sig input_sig_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lms.c:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Flms.c&lang=ru#line-304)

  Источник: [lms.h:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/lms.h#L300) · [lms.h:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/lms.h#L320)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_20a46d5fbf27924b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_safe_cond_assign`](../../docs/core_catalog/bindings/crypto.lm2#L19612)

  Выполните безопасное условное копирование MPI, которое не покажет, было ли условие истинным или нет.

  **Результат:** `0` в случае успеха.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED, если не удалось выделить memory.
  Еще один отрицательный error code при других видах сбоев.

  **Форма вызова [`mbedtls_mpi_safe_cond_assign`](../../docs/core_catalog/bindings/crypto.lm2#L19612):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_safe_cond_assign(input_X input_Y input_assign)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [bignum.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L316) · [bignum.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L344)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f9591b3d5804a1a8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_sign`](../../docs/core_catalog/bindings/crypto.lm2#L20159)

  Сделайте подпись, включая дополнения, если это необходимо.

  **Результат:** 0 в случае успеха или конкретный error code.

  **Форма вызова [`mbedtls_pk_sign`](../../docs/core_catalog/bindings/crypto.lm2#L20159):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_sign(input_ctx input_md_alg input_hash input_hash_len input_sig input_sig_size input_sig_len input_f_rng input_p_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pk.c:1382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-1382)

  Источник: [pk.h:820](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L820) · [pk.h:852](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L852)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ce172ca14aa133e4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_sign_ext`](../../docs/core_catalog/bindings/crypto.lm2#L13409)

  Создать подпись с учетом type подписи.

  **Результат:** 0 в случае успеха или конкретный error code.

  **Форма вызова [`mbedtls_pk_sign_ext`](../../docs/core_catalog/bindings/crypto.lm2#L13409):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_sign_ext(input_pk_type input_ctx input_md_alg input_hash input_hash_len input_sig input_sig_size input_sig_len input_f_rng input_p_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pk.c:1395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-1395)

  Источник: [pk.h:857](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L857) · [pk.h:886](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L886)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0bf3a46353a49e4c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_sign_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L20129)

  Перезапускаемая версия `mbedtls_pk_sign`()

  **Результат:** См. `mbedtls_pk_sign`().
  #MBEDTLS_ERR_ECP_IN_PROGRESS, если достигнуто максимальное количество операций: см. `mbedtls_ecp_set_max_ops`().

  **Форма вызова [`mbedtls_pk_sign_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L20129):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_sign_restartable(input_ctx input_md_alg input_hash input_hash_len input_sig input_sig_size input_sig_len input_f_rng input_p_rng input_rs_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pk.c:1328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-1328)

  Источник: [pk.h:894](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L894) · [pk.h:923](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L923)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b8a45646325302d2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pkcs7_signed_data_verify`](../../docs/core_catalog/bindings/crypto.lm2#L20229)

  Проверка подписи PKCS #7 по сертификату, предоставленному вызывающим абонентом.

  **Результат:** 0, если подпись проверена, или отрицательный error code в случае сбоя.

  **Форма вызова [`mbedtls_pkcs7_signed_data_verify`](../../docs/core_catalog/bindings/crypto.lm2#L20229):**

  ```lm2
  crypto\mbedtls\mbedtls_pkcs7_signed_data_verify(input_pkcs7 input_cert input_data input_datalen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pkcs7.c:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkcs7.c&lang=ru#line-736)

  Источник: [pkcs7.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs7.h#L176) · [pkcs7.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs7.h#L204)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b646b5b8b994f287).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pkcs7_signed_hash_verify`](../../docs/core_catalog/bindings/crypto.lm2#L20246)

  Проверка подписи PKCS #7 по сертификату, предоставленному вызывающим абонентом.

  **Результат:** 0, если подпись проверена, или отрицательный error code в случае сбоя.

  **Форма вызова [`mbedtls_pkcs7_signed_hash_verify`](../../docs/core_catalog/bindings/crypto.lm2#L20246):**

  ```lm2
  crypto\mbedtls\mbedtls_pkcs7_signed_hash_verify(input_pkcs7 input_cert input_hash input_hashlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [pkcs7.c:747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkcs7.c&lang=ru#line-747)

  Источник: [pkcs7.h:209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs7.h#L209) · [pkcs7.h:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs7.h#L236)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_165ef04735ac06a9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_pkcs1_sign`](../../docs/core_catalog/bindings/crypto.lm2#L20678)

  Эта function выполняет частную операцию RSA для подписания дайджеста сообщения с помощью PKCS#1.

  **Результат:** `0`, если операция подписи прошла успешно.
  error code `MBEDTLS_ERR_RSA_XXX` при сбое.

  **Форма вызова [`mbedtls_rsa_pkcs1_sign`](../../docs/core_catalog/bindings/crypto.lm2#L20678):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_pkcs1_sign(input_ctx input_f_rng input_p_rng input_md_alg input_hashlen input_hash input_sig)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [rsa.c:2551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-2551)

  Источник: [rsa.h:823](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L823) · [rsa.h:857](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L857)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3b0e3359c402079f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_rsassa_pkcs1_v15_sign`](../../docs/core_catalog/bindings/crypto.lm2#L20698)

  Эта function выполняет операцию подписи PKCS#1 v1.5 (RSASSA-PKCS1-v1_5-SIGN).

  **Результат:** `0`, если операция подписи прошла успешно.
  error code `MBEDTLS_ERR_RSA_XXX` при сбое.

  **Форма вызова [`mbedtls_rsa_rsassa_pkcs1_v15_sign`](../../docs/core_catalog/bindings/crypto.lm2#L20698):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_rsassa_pkcs1_v15_sign(input_ctx input_f_rng input_p_rng input_md_alg input_hashlen input_hash input_sig)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [rsa.c:2482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-2482)

  Источник: [rsa.h:865](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L865) · [rsa.h:889](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L889)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_77c46faeda6c458b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_rsassa_pss_sign`](../../docs/core_catalog/bindings/crypto.lm2#L20717)

  Эта function выполняет операцию подписи PKCS#1 v2.1 PSS  (RSASSA-PSS-SIGN).

  **Результат:** `0`, если операция подписи прошла успешно.
  error code `MBEDTLS_ERR_RSA_XXX` при сбое.

  **Форма вызова [`mbedtls_rsa_rsassa_pss_sign`](../../docs/core_catalog/bindings/crypto.lm2#L20717):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_rsassa_pss_sign(input_ctx input_f_rng input_p_rng input_md_alg input_hashlen input_hash input_sig)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [rsa.c:2329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-2329)

  Источник: [rsa.h:950](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L950) · [rsa.h:991](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L991)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8760e18315731946).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_rsassa_pss_sign_ext`](../../docs/core_catalog/bindings/crypto.lm2#L20751)

  Эта function выполняет операцию подписи PKCS#1 v2.1 PSS  (RSASSA-PSS-SIGN).

  **Результат:** `0`, если операция подписи прошла успешно.
  error code `MBEDTLS_ERR_RSA_XXX` при сбое.

  **Форма вызова [`mbedtls_rsa_rsassa_pss_sign_ext`](../../docs/core_catalog/bindings/crypto.lm2#L20751):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_rsassa_pss_sign_ext(input_ctx input_f_rng input_p_rng input_md_alg input_hashlen input_hash input_saltlen input_sig)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [rsa.c:2313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-2313)

  Источник: [rsa.h:898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L898) · [rsa.h:941](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L941)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8a23a8823579791a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Подписи ECDSA

Контекст ECDSA связывает параметры кривой, ключ и хеш подписываемого сообщения.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `key`, `grp`, `gid`, `bits`, `d`, `Q`, `rs_ctx` | ECDSA context/group задаёт кривую; `d` — секретный скаляр для sign, `Q` — public point для verify. Restart context сохраняет вычисление между шагами. |
| `hash`, `hlen`, `buf`, `blen`, `md_alg`, `f_rng`, `p_rng`, `f_rng_blind`, `p_rng_blind` | Подпись вычисляется для готового `hash`; `md_alg` выбирает `hash` в deterministic-схеме. RNG и blinding RNG получают соответствующие состояния. |
| `r`, `s`, `sig`, `slen`, `sig_size` | Low-level sign/verify использует пару MPI `r`/`s`; read/write_signature — кодированную подпись с длиной/ёмкостью. |
| `der`, `der_len`, `der_size`, `raw`, `raw_size`, `raw_len` | `der`/`raw` conversion читает исходное представление и пишет целевое, получая отдельные размер входа, ёмкость выхода и фактическую длину. |

- [`crypto\mbedtls_ecdsa_can_do`](../../docs/core_catalog/bindings/crypto.lm2#L12076)

  Эта function проверяет, может ли данная группа использоваться для ECDSA.

  **Результат:** `1`, если группу можно использовать, `0` в противном случае.

  **Форма вызова [`mbedtls_ecdsa_can_do`](../../docs/core_catalog/bindings/crypto.lm2#L12076):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_can_do(input_gid)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ecdsa.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=ru#line-226)

  Источник: [ecdsa.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecdsa.h#L115) · [ecdsa.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecdsa.h#L123)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0b17f78b1f5992b4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ECDSA](https://ru.wikipedia.org/wiki/ECDSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdsa_der_to_raw`](../../docs/core_catalog/bindings/crypto.lm2#L23114)

  Преобразуйте подпись ECDSA из format DER ASN.1  в необработанный format.

  **Результат:** 0 в случае успеха.
  #MBEDTLS_ERR_ASN1_BUF_TOO_SMALL, если `raw_size` слишком мал или если `bits` больше наибольшей поддерживаемой кривой.
  #MBEDTLS_ERR_ASN1_INVALID_DATA, если данные в error code `MBEDTLS_ERR_ASN1_xxx`, если

  **Форма вызова [`mbedtls_ecdsa_der_to_raw`](../../docs/core_catalog/bindings/crypto.lm2#L23114):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_der_to_raw(input_bits input_der input_der_len input_raw input_raw_size input_raw_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [psa_util.c:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_util.c&lang=ru#line-556)

  Источник: [psa_util.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/psa_util.h#L178) · [psa_util.h:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/psa_util.h#L200)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_db77b32522c81716).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ECDSA](https://ru.wikipedia.org/wiki/ECDSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdsa_free`](../../docs/core_catalog/bindings/crypto.lm2#L24709)

  Эта function освобождает context ECDSA.

  **Фрагмент исходного примера:**

  ```c

      exit_code = MBEDTLS_EXIT_SUCCESS;

  exit:

      mbedtls_ecdsa_free(&ctx_verify);
      mbedtls_ecdsa_free(&ctx_sign);
      mbedtls_ecp_point_free(&Q);
      mbedtls_ctr_drbg_free(&ctr_drbg);
      mbedtls_entropy_free(&entropy);

      mbedtls_exit(exit_code);
  }
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Apache-2.0. Пример не запускался (NOT_RUN).

  **Форма вызова [`mbedtls_ecdsa_free`](../../docs/core_catalog/bindings/crypto.lm2#L24709):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_free(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ecdsa.c:807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=ru#line-807)

  Источник: [ecdsa.c:804](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecdsa.c#L804) · [ecdsa.h:642](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecdsa.h#L642)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8f853deb2e8076cf).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: ECDSA](https://ru.wikipedia.org/wiki/ECDSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdsa_from_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L18035)

  Эта function устанавливает context ECDSA из key pair EC.

  **Результат:** `0` об успехе.
  Код `MBEDTLS_ERR_ECP_XXX` в случае сбоя.

  **Форма вызова [`mbedtls_ecdsa_from_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L18035):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_from_keypair(input_ctx input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ecdsa.c:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=ru#line-784)

  Источник: [ecdsa.c:781](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecdsa.c#L781) · [ecdsa.h:616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecdsa.h#L616)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_a1adb12e3ba678f7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ECDSA](https://ru.wikipedia.org/wiki/ECDSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdsa_genkey`](../../docs/core_catalog/bindings/crypto.lm2#L17948)

  Эта function генерирует пару ключей ECDSA по заданной кривой.

  **Результат:** `0` об успехе.
  Код `MBEDTLS_ERR_ECP_XXX` в случае сбоя.

  **Фрагмент исходного примера:**

  ```c
  }

  mbedtls_printf(" ok\n  . Generating key pair...");
  fflush(stdout);

  if ((ret = mbedtls_ecdsa_genkey(&ctx_sign, ECPARAMS,
                                  mbedtls_ctr_drbg_random, &ctr_drbg)) != 0) {
      mbedtls_printf(" failed\n  ! mbedtls_ecdsa_genkey returned %d\n", ret);
      goto exit;
  }

  mbedtls_ecp_group_id grp_id = mbedtls_ecp_keypair_get_group_id(&ctx_sign);
  const mbedtls_ecp_curve_info *curve_info =
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Apache-2.0. Пример не запускался (NOT_RUN).

  **Форма вызова [`mbedtls_ecdsa_genkey`](../../docs/core_catalog/bindings/crypto.lm2#L17948):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_genkey(input_ctx input_gid input_f_rng input_p_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ecdsa.c:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=ru#line-767)

  Источник: [ecdsa.h:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecdsa.h#L597) · [ecdsa.h:613](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecdsa.h#L613)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_141e1902bb439490).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ECDSA](https://ru.wikipedia.org/wiki/ECDSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdsa_init`](../../docs/core_catalog/bindings/crypto.lm2#L24715)

  Эта function инициализирует context ECDSA.

  **Фрагмент исходного примера:**

  ```c
  unsigned char sig[MBEDTLS_ECDSA_MAX_LEN];
  size_t sig_len;
  const char *pers = "ecdsa";
  ((void) argv);

  mbedtls_ecdsa_init(&ctx_sign);
  mbedtls_ecdsa_init(&ctx_verify);
  mbedtls_ctr_drbg_init(&ctr_drbg);

  memset(sig, 0, sizeof(sig));
  memset(message, 0x25, sizeof(message));

  if (argc != 1) {
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Apache-2.0. Пример не запускался (NOT_RUN).

  **Форма вызова [`mbedtls_ecdsa_init`](../../docs/core_catalog/bindings/crypto.lm2#L24715):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_init(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ecdsa.c:799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=ru#line-799)

  Источник: [ecdsa.c:796](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecdsa.c#L796) · [ecdsa.h:634](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecdsa.h#L634)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0959a065d2bc5b94).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ECDSA](https://ru.wikipedia.org/wiki/ECDSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdsa_raw_to_der`](../../docs/core_catalog/bindings/crypto.lm2#L23141)

  Преобразуйте подпись ECDSA из необработанного format в format DER ASN.1 .

  **Результат:** 0 в случае успеха.
  #MBEDTLS_ERR_ASN1_BUF_TOO_SMALL, если `der_size` слишком мал или если `bits` больше наибольшей поддерживаемой кривой.
  #MBEDTLS_ERR_ASN1_INVALID_DATA, если одно из чисел в подписи — 0.

  **Форма вызова [`mbedtls_ecdsa_raw_to_der`](../../docs/core_catalog/bindings/crypto.lm2#L23141):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_raw_to_der(input_bits input_raw input_raw_len input_der input_der_size input_der_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [psa_util.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_util.c&lang=ru#line-433)

  Источник: [psa_util.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/psa_util.h#L146) · [psa_util.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/psa_util.h#L175)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0a1fbed4e22ae1dd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ECDSA](https://ru.wikipedia.org/wiki/ECDSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdsa_read_signature`](../../docs/core_catalog/bindings/crypto.lm2#L17930)

  Эта function считывает и проверяет подпись ECDSA.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_ECP_BAD_INPUT_DATA, если подпись недействительна.
  #MBEDTLS_ERR_ECP_SIG_LEN_MISMATCH, если в `sig` имеется действительная подпись, но ее длина меньше `siglen.`. error code `MBEDTLS_ERR_ECP_XXX` или `MBEDTLS_ERR_MPI_XXX` при сбое по любой другой причине.

  **Фрагмент исходного примера:**

  ```c
   * Verify signature
   */
  mbedtls_printf(" ok\n  . Verifying signature...");
  fflush(stdout);

  if ((ret = mbedtls_ecdsa_read_signature(&ctx_verify,
                                          hash, sizeof(hash),
                                          sig, sig_len)) != 0) {
      mbedtls_printf(" failed\n  ! mbedtls_ecdsa_read_signature returned %d\n", ret);
      goto exit;
  }

  mbedtls_printf(" ok\n");
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Apache-2.0. Пример не запускался (NOT_RUN).

  **Форма вызова [`mbedtls_ecdsa_read_signature`](../../docs/core_catalog/bindings/crypto.lm2#L17930):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_read_signature(input_ctx input_hash input_hlen input_sig input_slen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ecdsa.c:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=ru#line-694)

  Источник: [ecdsa.c:691](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecdsa.c#L691) · [ecdsa.h:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecdsa.h#L530)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9c3c5b0aadc4e2ca).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ECDSA](https://ru.wikipedia.org/wiki/ECDSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdsa_read_signature_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L17905)

  Эта function считывает и проверяет подпись ECDSA с возможностью перезапуска.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_ECP_BAD_INPUT_DATA, если подпись недействительна.
  #MBEDTLS_ERR_ECP_SIG_LEN_MISMATCH, если в `sig` есть действительная подпись, но ее длина меньше `siglen.`.
  #MBEDTLS_ERR_ECP_IN_PROGRESS, если достигнуто максимальное количество операций: см. `mbedtls_ecp_set_max_ops`().
  Другой error code `MBEDTLS_ERR_ECP_XXX` или `MBEDTLS_ERR_MPI_XXX` при сбое по любой другой причине.

  **Форма вызова [`mbedtls_ecdsa_read_signature_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L17905):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_read_signature_restartable(input_ctx input_hash input_hlen input_sig input_slen input_rs_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ecdsa.c:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=ru#line-705)

  Источник: [ecdsa.c:702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecdsa.c#L702) · [ecdsa.h:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecdsa.h#L561)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_efa19559292f285b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ECDSA](https://ru.wikipedia.org/wiki/ECDSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdsa_restart_free`](../../docs/core_catalog/bindings/crypto.lm2#L24726)

  Освободите компоненты context перезапуска.

  **Форма вызова [`mbedtls_ecdsa_restart_free`](../../docs/core_catalog/bindings/crypto.lm2#L24726):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_restart_free(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ecdsa.c:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=ru#line-834)

  Источник: [ecdsa.c:831](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecdsa.c#L831) · [ecdsa.h:660](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecdsa.h#L660)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d54335d9d5f6c8a7).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: ECDSA](https://ru.wikipedia.org/wiki/ECDSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdsa_restart_init`](../../docs/core_catalog/bindings/crypto.lm2#L24732)

  Инициализируйте context перезапуска.

  **Форма вызова [`mbedtls_ecdsa_restart_init`](../../docs/core_catalog/bindings/crypto.lm2#L24732):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_restart_init(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ecdsa.c:820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=ru#line-820)

  Источник: [ecdsa.c:817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecdsa.c#L817) · [ecdsa.h:652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecdsa.h#L652)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6e75b8ceb002aafd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ECDSA](https://ru.wikipedia.org/wiki/ECDSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdsa_sign`](../../docs/core_catalog/bindings/crypto.lm2#L18551)

  Эта function вычисляет подпись ECDSA ранее хешированного сообщения.

  **Результат:** `0` об успехе.
  error code `MBEDTLS_ERR_ECP_XXX` или `MBEDTLS_MPI_XXX` при сбое.

  **Форма вызова [`mbedtls_ecdsa_sign`](../../docs/core_catalog/bindings/crypto.lm2#L18551):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_sign(input_grp input_r input_s input_d input_buf input_blen input_f_rng input_p_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ecdsa.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=ru#line-371)

  Источник: [ecdsa.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecdsa.h#L125) · [ecdsa.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecdsa.h#L162)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_70bab30f4955b1d8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ECDSA](https://ru.wikipedia.org/wiki/ECDSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdsa_sign_det_ext`](../../docs/core_catalog/bindings/crypto.lm2#L18522)

  Эта function вычисляет подпись ECDSA ранее хешированного сообщения, детерминированной версии.

  **Результат:** `0` об успехе.
  error code `MBEDTLS_ERR_ECP_XXX` или `MBEDTLS_MPI_XXX` при сбое.

  **Форма вызова [`mbedtls_ecdsa_sign_det_ext`](../../docs/core_catalog/bindings/crypto.lm2#L18522):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_sign_det_ext(input_grp input_r input_s input_d input_buf input_blen input_md_alg input_f_rng_blind input_p_rng_blind)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ecdsa.c:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=ru#line-461)

  Источник: [ecdsa.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecdsa.h#L167) · [ecdsa.h:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecdsa.h#L207)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_df5e2bc4f6055e11).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ECDSA](https://ru.wikipedia.org/wiki/ECDSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdsa_sign_det_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L18625)

  Эта function вычисляет подпись ECDSA ранее хешированного сообщения перезапускаемым способом.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_ECP_IN_PROGRESS, если достигнуто максимальное количество операций: см. \c mbedtls_ecp_set_max_ops().
  Другой error code `MBEDTLS_ERR_ECP_XXX`, \c MBEDTLS_ERR_MPI_XXX или `MBEDTLS_ERR_ASN1_XXX` при сбое.

  **Форма вызова [`mbedtls_ecdsa_sign_det_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L18625):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_sign_det_restartable(input_grp input_r input_s input_d input_buf input_blen input_md_alg input_f_rng_blind input_p_rng_blind input_rs_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ecdsa.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=ru#line-388)

  Источник: [ecdsa.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecdsa.h#L286) · [ecdsa.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecdsa.h#L334)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8410853f69de36e7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ECDSA](https://ru.wikipedia.org/wiki/ECDSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdsa_sign_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L18589)

  Эта function вычисляет подпись ECDSA ранее хешированного сообщения перезапускаемым способом.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_ECP_IN_PROGRESS, если достигнуто максимальное количество операций: см. \c mbedtls_ecp_set_max_ops().
  Другой error code `MBEDTLS_ERR_ECP_XXX`, \c MBEDTLS_ERR_MPI_XXX или `MBEDTLS_ERR_ASN1_XXX` при сбое.

  **Форма вызова [`mbedtls_ecdsa_sign_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L18589):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_sign_restartable(input_grp input_r input_s input_d input_buf input_blen input_f_rng input_p_rng input_f_rng_blind input_p_rng_blind input_rs_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ecdsa.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=ru#line-244)

  Источник: [ecdsa.h:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecdsa.h#L216) · [ecdsa.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecdsa.h#L271)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e093ad92f6da291c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ECDSA](https://ru.wikipedia.org/wiki/ECDSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdsa_verify`](../../docs/core_catalog/bindings/crypto.lm2#L18220)

  Эта function проверяет подпись ECDSA ранее хешированного сообщения.

  **Результат:** `0` об успехе.
  error code `MBEDTLS_ERR_ECP_XXX` или `MBEDTLS_MPI_XXX` при сбое.

  **Форма вызова [`mbedtls_ecdsa_verify`](../../docs/core_catalog/bindings/crypto.lm2#L18220):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_verify(input_grp input_buf input_blen input_Q input_r input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ecdsa.c:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=ru#line-587)

  Источник: [ecdsa.c:584](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecdsa.c#L584) · [ecdsa.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecdsa.h#L345)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_aafd7febd64749d5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ECDSA](https://ru.wikipedia.org/wiki/ECDSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdsa_verify_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L18248)

  Эта function проверяет подпись ECDSA ранее хешированного сообщения перезапускаемым способом.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_ECP_IN_PROGRESS, если достигнуто максимальное количество операций: см. `mbedtls_ecp_set_max_ops`().
  error code `MBEDTLS_ERR_ECP_XXX` или `MBEDTLS_MPI_XXX` при сбое.

  **Форма вызова [`mbedtls_ecdsa_verify_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L18248):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_verify_restartable(input_grp input_buf input_blen input_Q input_r input_s input_rs_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ecdsa.c:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=ru#line-479)

  Источник: [ecdsa.c:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecdsa.c#L475) · [ecdsa.h:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecdsa.h#L381)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_2d9cc34047b48395).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ECDSA](https://ru.wikipedia.org/wiki/ECDSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdsa_write_signature`](../../docs/core_catalog/bindings/crypto.lm2#L17982)

  Эта function вычисляет подпись ECDSA и записывает ее в buffer, сериализованный, как определено в RFC-4492: Elliptic Curve Cryptography (ECC) Cipher Suites for Transport Layer Security (TLS).

  **Результат:** `0` об успехе.
  `MBEDTLS_ERR_ECP_XXX`, `MBEDTLS_ERR_MPI_XXX` or

  **Фрагмент исходного примера:**

  ```c
   * Sign message hash
   */
  mbedtls_printf("  . Signing message hash...");
  fflush(stdout);

  if ((ret = mbedtls_ecdsa_write_signature(&ctx_sign, MBEDTLS_MD_SHA256,
                                           hash, sizeof(hash),
                                           sig, sizeof(sig), &sig_len,
                                           mbedtls_ctr_drbg_random, &ctr_drbg)) != 0) {
      mbedtls_printf(" failed\n  ! mbedtls_ecdsa_write_signature returned %d\n", ret);
      goto exit;
  }
  mbedtls_printf(" ok (signature length = %u)\n", (unsigned int) sig_len);
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Apache-2.0. Пример не запускался (NOT_RUN).

  **Форма вызова [`mbedtls_ecdsa_write_signature`](../../docs/core_catalog/bindings/crypto.lm2#L17982):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_write_signature(input_ctx input_md_alg input_hash input_hlen input_sig input_sig_size input_slen input_f_rng input_p_rng)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ecdsa.c:679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=ru#line-679)

  Источник: [ecdsa.h:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecdsa.h#L425) · [ecdsa.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecdsa.h#L474)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_fb7b3ec2a8d82e19).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ECDSA](https://ru.wikipedia.org/wiki/ECDSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdsa_write_signature_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L18019)

  Эта function вычисляет подпись ECDSA и записывает ее в buffer с возможностью перезапуска.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_ECP_IN_PROGRESS, если достигнуто максимальное количество операций: см. `mbedtls_ecp_set_max_ops`().
  Еще один `MBEDTLS_ERR_ECP_XXX`, `MBEDTLS_ERR_MPI_XXX` or

  **Форма вызова [`mbedtls_ecdsa_write_signature_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L18019):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_write_signature_restartable(input_ctx input_md_alg input_hash input_hlen input_sig input_sig_size input_slen input_f_rng input_p_rng input_rs_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ecdsa.c:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=ru#line-630)

  Источник: [ecdsa.h:481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecdsa.h#L481) · [ecdsa.h:522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecdsa.h#L522)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_fce0a87b317b5a9c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ECDSA](https://ru.wikipedia.org/wiki/ECDSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Подписи сообщений и готовых хешей

Разные формы принимают целое сообщение или уже вычисленный хеш; алгоритм задаётся явно.

| Аргументы | Назначение и применение |
| --- | --- |
| `key`, `alg`, `operation` | `key` — PSA ID ключа; `alg` выбирает схему. `operation` хранит interruptible sign/verify либо пошаговый `mac` в соответствующих функциях. |
| `input`, `input_length`, `hash`, `hash_length` | Sign/verify_message получает байты сообщения; sign/verify_hash — готовый `hash`. Длины — байты. |
| `signature`, `signature_size`, `signature_length`, `mac`, `mac_size`, `mac_length` | Sign/finish записывает результат с заданной ёмкостью; verify читает `signature`. Выходные указатели длины принимают фактический размер. |

- [`crypto\psa_mac_sign_finish`](../../docs/core_catalog/bindings/crypto.lm2#L22043)

  Завершите расчет MAC сообщения.

  **Результат:** #PSA_SUCCESS Успех.
  #PSA_ERROR_BUFFER_TOO_SMALL Размер buffer `mac` слишком мал. Вы можете определить достаточный размер buffer, вызвав PSA_MAC_LENGTH().
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE Недопустимое состояние операции (это должна быть активная операция подписи Mac), или библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Приведет ли ошибка инициализации к появлению этого error code, зависит от реализации.

  **Фрагмент исходного примера:**

  ```c

  /* compute HMAC(key, msg1_part1 | msg1_part2) */
  PSA_CHECK(psa_mac_sign_setup(&op, key, alg));
  PSA_CHECK(psa_mac_update(&op, msg1_part1, sizeof(msg1_part1)));
  PSA_CHECK(psa_mac_update(&op, msg1_part2, sizeof(msg1_part2)));
  PSA_CHECK(psa_mac_sign_finish(&op, out, sizeof(out), &out_len));
  print_buf("msg1", out, out_len);

  /* compute HMAC(key, msg2_part1 | msg2_part2) */
  PSA_CHECK(psa_mac_sign_setup(&op, key, alg));
  PSA_CHECK(psa_mac_update(&op, msg2_part1, sizeof(msg2_part1)));
  PSA_CHECK(psa_mac_update(&op, msg2_part2, sizeof(msg2_part2)));
  PSA_CHECK(psa_mac_sign_finish(&op, out, sizeof(out), &out_len));
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Apache-2.0. Пример не запускался (NOT_RUN).

  **Форма вызова [`psa_mac_sign_finish`](../../docs/core_catalog/bindings/crypto.lm2#L22043):**

  ```lm2
  crypto\mbedtls\psa_mac_sign_finish(input_operation input_mac input_mac_size input_mac_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [psa_crypto.c:2805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-2805)

  Источник: [crypto.h:1469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1469) · [crypto.h:1514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1514)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_302d9355181427fb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_mac_sign_setup`](../../docs/core_catalog/bindings/crypto.lm2#L21999)

  Настройте составную операцию вычисления MAC.

  **Результат:** #PSA_SUCCESS Успех.
  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_NOT_PERMITTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_NOT_SUPPORTED
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE Не удалось получить ключ из storage.
  #PSA_ERROR_BAD_STATE Недопустимое состояние операции (оно должно быть неактивным), или библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Приведет ли ошибка инициализации к появлению этого error code, зависит от реализации.

  **Фрагмент исходного примера:**

  ```c
  /* prepare operation */
  psa_mac_operation_t op = PSA_MAC_OPERATION_INIT;
  size_t out_len = 0;

  /* compute HMAC(key, msg1_part1 | msg1_part2) */
  PSA_CHECK(psa_mac_sign_setup(&op, key, alg));
  PSA_CHECK(psa_mac_update(&op, msg1_part1, sizeof(msg1_part1)));
  PSA_CHECK(psa_mac_update(&op, msg1_part2, sizeof(msg1_part2)));
  PSA_CHECK(psa_mac_sign_finish(&op, out, sizeof(out), &out_len));
  print_buf("msg1", out, out_len);

  /* compute HMAC(key, msg2_part1 | msg2_part2) */
  PSA_CHECK(psa_mac_sign_setup(&op, key, alg));
  ```

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Apache-2.0. Пример не запускался (NOT_RUN).

  **Форма вызова [`psa_mac_sign_setup`](../../docs/core_catalog/bindings/crypto.lm2#L21999):**

  ```lm2
  crypto\mbedtls\psa_mac_sign_setup(input_operation input_key input_alg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [psa_crypto.c:2757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-2757)

  Источник: [crypto.h:1315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1315) · [crypto.h:1373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1373)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6ae960f8bc813cac).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_sign_hash`](../../docs/core_catalog/bindings/crypto.lm2#L13741)

  Подпишите хэш или короткое сообщение private key.

  **Результат:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_NOT_PERMITTED \emptydescription
  #PSA_ERROR_BUFFER_TOO_SMALL Размер buffer `signature` слишком мал. Вы можете определить достаточный размер buffer, вызвав
  #PSA_SIGN_OUTPUT_SIZE(`key_type`, `key_bits`, `alg`)
  , где `key_type` и `key_bits` — это type и разрядность `key.` соответственно.
  #PSA_ERROR_NOT_SUPPORTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT \emptydescription
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_INSUFFICIENT_ENTROPY \emptydescription
  #PSA_ERROR_BAD_STATE Библиотека ранее не инициализировалась функцией psa_crypto_init().
  Приведет ли ошибка инициализации к появлению этого error code, зависит от реализации.

  **Форма вызова [`psa_sign_hash`](../../docs/core_catalog/bindings/crypto.lm2#L13741):**

  ```lm2
  crypto\mbedtls\psa_sign_hash(input_key input_alg input_hash input_hash_length input_signature input_signature_size input_signature_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [psa_crypto.c:3358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-3358)

  Источник: [crypto.h:2971](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2971) · [crypto.h:3017](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3017)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8bb76f84ec6d30e9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_sign_hash_abort`](../../docs/core_catalog/bindings/crypto.lm2#L25385)

  Прервать операцию хеширования знака.

  **Результат:** #PSA_SUCCESS Операция успешно прервана.

  #PSA_ERROR_NOT_SUPPORTED \emptydescription
  #PSA_ERROR_BAD_STATE Библиотека ранее не инициализировалась функцией psa_crypto_init().
  Приведет ли ошибка инициализации к появлению этого error code, зависит от реализации.

  **Форма вызова [`psa_sign_hash_abort`](../../docs/core_catalog/bindings/crypto.lm2#L25385):**

  ```lm2
  crypto\mbedtls\psa_sign_hash_abort(input_operation)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [psa_crypto.c:3755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-3755)

  Источник: [crypto.h:4753](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4753) · [crypto.h:4790](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4790)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_69c49da692b31613).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_sign_hash_complete`](../../docs/core_catalog/bindings/crypto.lm2#L22346)

  Продолжите и, в конечном итоге, завершите действие по подписанию хэша или короткого сообщения private key в прерываемом режиме.

  **Результат:** #PSA_SUCCESS Операция успешно завершена.

  #PSA_OPERATION_INCOMPLETE Операция была прервана из-за настройки \c psa_interruptible_set_max_ops(). Еще есть над чем поработать.
  Вызовите эту function еще раз с тем же object операции.

  #PSA_ERROR_BUFFER_TOO_SMALL Размер buffer `signature` слишком мал. Вы можете определить достаточный размер buffer, вызвав
  #PSA_SIGN_OUTPUT_SIZE(`key_type`, `key_bits`, `alg`)
  , где `key_type` и `key_bits` — это type и разрядность `key.` соответственно.

  #PSA_ERROR_BAD_STATE Операция ранее не запускалась в этом context через
  #PSA_ERROR_NOT_SUPPORTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT \emptydescription
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_DATA_CORRUPT \emptydescription
  #PSA_ERROR_DATA_INVALID \emptydescription
  #PSA_ERROR_INSUFFICIENT_ENTROPY \emptydescription
  #PSA_ERROR_BAD_STATE Библиотека либо не была ранее инициализирована с помощью psa_crypto_init(), либо вы ранее не вызывали psa_sign_hash_start() с этим object операции. Приведет ли ошибка инициализации к появлению этого error code, зависит от реализации.

  **Форма вызова [`psa_sign_hash_complete`](../../docs/core_catalog/bindings/crypto.lm2#L22346):**

  ```lm2
  crypto\mbedtls\psa_sign_hash_complete(input_operation input_signature input_signature_size input_signature_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [psa_crypto.c:3701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-3701)

  Источник: [crypto.h:4660](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4660) · [crypto.h:4748](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4748)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f7b6fdd6c2f64a8c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_sign_hash_get_num_ops`](../../docs/core_catalog/bindings/crypto.lm2#L24394)

  Получите количество операций, выполненных на данный момент для операции подписания хеша. Если операция завершена, это будет означать количество операций, необходимых для всей операции. После инициализации или вызова psa_sign_hash_interruptible_abort() в операции будет возвращено значение 0.

  **Результат:** Количество операций, выполненных операцией на данный момент.

  **Форма вызова [`psa_sign_hash_get_num_ops`](../../docs/core_catalog/bindings/crypto.lm2#L24394):**

  ```lm2
  crypto\mbedtls\psa_sign_hash_get_num_ops(input_operation)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [psa_crypto.c:3595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-3595)

  Источник: [crypto.h:4528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4528) · [crypto.h:4554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4554)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c39097a504378de3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_sign_hash_interruptible_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L23345)

  **Форма вызова [`psa_sign_hash_interruptible_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L23345):**

  ```lm2
  crypto\mbedtls\psa_sign_hash_interruptible_operation_init()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [crypto_struct.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=ru#line-477)

  Источник: [crypto_struct.h:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_struct.h#L477)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3a560acf0821d733).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_sign_hash_start`](../../docs/core_catalog/bindings/crypto.lm2#L22311)

  Начните подписывать хэш или короткое сообщение private key в прерываемом режиме.

  **Результат:** #PSA_SUCCESS Операция началась успешно. Для завершения операции вызовите `psa_sign_hash_complete`() с тем же context.

  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_NOT_PERMITTED Ключ не имеет flag #PSA_KEY_USAGE_SIGN_HASH или не поддерживает запрошенный алгоритм.
  #PSA_ERROR_BAD_STATE В этом context ранее была начата операция, которая все еще выполняется.
  #PSA_ERROR_NOT_SUPPORTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT \emptydescription
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_DATA_CORRUPT \emptydescription
  #PSA_ERROR_DATA_INVALID \emptydescription
  #PSA_ERROR_INSUFFICIENT_ENTROPY \emptydescription
  #PSA_ERROR_BAD_STATE Библиотека ранее не инициализировалась функцией psa_crypto_init().
  Приведет ли ошибка инициализации к появлению этого error code, зависит от реализации.

  **Форма вызова [`psa_sign_hash_start`](../../docs/core_catalog/bindings/crypto.lm2#L22311):**

  ```lm2
  crypto\mbedtls\psa_sign_hash_start(input_operation input_key input_alg input_hash input_hash_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [psa_crypto.c:3630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-3630)

  Источник: [crypto.h:4584](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4584) · [crypto.h:4655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4655)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_867ffa6e3de19643).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_sign_message`](../../docs/core_catalog/bindings/crypto.lm2#L13865)

  Подпишите сообщение private key. Для алгоритмов хеширования и знака это включает этап хеширования.

  **Результат:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_NOT_PERMITTED Ключ не имеет flag #PSA_KEY_USAGE_SIGN_MESSAGE или не поддерживает запрошенный алгоритм.
  #PSA_ERROR_BUFFER_TOO_SMALL Размер buffer `signature` слишком мал. Вы можете определить достаточный размер buffer, вызвав
  #PSA_SIGN_OUTPUT_SIZE(`key_type`, `key_bits`, `alg`)
  где `key_type` и `key_bits` — это type и разрядность `key.` соответственно.
  #PSA_ERROR_NOT_SUPPORTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT \emptydescription
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_DATA_CORRUPT \emptydescription
  #PSA_ERROR_DATA_INVALID \emptydescription
  #PSA_ERROR_INSUFFICIENT_ENTROPY \emptydescription
  #PSA_ERROR_BAD_STATE Библиотека ранее не инициализировалась функцией psa_crypto_init().
  Приведет ли ошибка инициализации к появлению этого error code, зависит от реализации.

  **Форма вызова [`psa_sign_message`](../../docs/core_catalog/bindings/crypto.lm2#L13865):**

  ```lm2
  crypto\mbedtls\psa_sign_message(input_key input_alg input_input input_input_length input_signature input_signature_size input_signature_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [psa_crypto.c:3226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-3226)

  Источник: [crypto.h:2854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2854) · [crypto.h:2912](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2912)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_a8e8c0e9c81efc16).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_verify_message`](../../docs/core_catalog/bindings/crypto.lm2#L13706)

  Проверьте подпись сообщения с помощью public key, используя алгоритм проверки хеш-подписи.

  **Результат:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_NOT_PERMITTED Ключ не имеет flag #PSA_KEY_USAGE_SIGN_MESSAGE или не поддерживает запрошенный алгоритм.
  #PSA_ERROR_INVALID_SIGNATURE Расчет выполнен успешно, но переданная подпись не является действительной подписью.
  #PSA_ERROR_NOT_SUPPORTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT \emptydescription
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_DATA_CORRUPT \emptydescription
  #PSA_ERROR_DATA_INVALID \emptydescription
  #PSA_ERROR_BAD_STATE Библиотека ранее не инициализировалась функцией psa_crypto_init().
  Приведет ли ошибка инициализации к появлению этого error code, зависит от реализации.

  **Форма вызова [`psa_verify_message`](../../docs/core_catalog/bindings/crypto.lm2#L13706):**

  ```lm2
  crypto\mbedtls\psa_verify_message(input_key input_alg input_input input_input_length input_signature input_signature_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [psa_crypto.c:3285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-3285)

  Источник: [crypto.h:2920](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2920) · [crypto.h:2964](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2964)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3a28758fc64492e6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_verify_hash`](../../docs/core_catalog/bindings/crypto.lm2#L13645)

  Проверьте подпись хеша или короткого сообщения с помощью public key.

  **Результат:** #PSA_SUCCESS Подпись действительна.
  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_NOT_PERMITTED \emptydescription
  #PSA_ERROR_INVALID_SIGNATURE Расчет выполнен успешно, но переданная подпись не является действительной подписью.
  #PSA_ERROR_NOT_SUPPORTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT \emptydescription
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE Библиотека ранее не инициализировалась функцией psa_crypto_init().
  Приведет ли ошибка инициализации к появлению этого error code, зависит от реализации.

  **Форма вызова [`psa_verify_hash`](../../docs/core_catalog/bindings/crypto.lm2#L13645):**

  ```lm2
  crypto\mbedtls\psa_verify_hash(input_key input_alg input_hash input_hash_length input_signature input_signature_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [psa_crypto.c:3431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-3431)

  Источник: [crypto.h:3025](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3025) · [crypto.h:3068](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3068)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c7817cb9c14792d5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_verify_hash_abort`](../../docs/core_catalog/bindings/crypto.lm2#L25399)

  Прервите операцию проверки хэша.

  **Результат:** #PSA_SUCCESS Операция успешно прервана.

  #PSA_ERROR_NOT_SUPPORTED \emptydescription
  #PSA_ERROR_BAD_STATE Библиотека ранее не инициализировалась функцией psa_crypto_init().
  Приведет ли ошибка инициализации к появлению этого error code, зависит от реализации.

  **Форма вызова [`psa_verify_hash_abort`](../../docs/core_catalog/bindings/crypto.lm2#L25399):**

  ```lm2
  crypto\mbedtls\psa_verify_hash_abort(input_operation)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [psa_crypto.c:3899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-3899)

  Источник: [crypto.h:4947](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4947) · [crypto.h:4984](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4984)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_76191315bae09984).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_verify_hash_complete`](../../docs/core_catalog/bindings/crypto.lm2#L25420)

  Продолжите и, в конечном итоге, завершите действие по чтению и проверке хэша или короткого сообщения, подписанного private key, в прерываемом режиме.

  **Результат:** #PSA_SUCCESS Операция завершена успешно, переданная подпись действительна.

  #PSA_OPERATION_INCOMPLETE Операция была прервана из-за настройки \c psa_interruptible_set_max_ops(). Еще есть над чем поработать.
  Вызовите эту function еще раз с тем же object операции.

  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_INVALID_SIGNATURE Расчет выполнен успешно, но переданная подпись не является действительной подписью.
  #PSA_ERROR_BAD_STATE Операция ранее не запускалась в этом context через
  #PSA_ERROR_NOT_SUPPORTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT \emptydescription
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_DATA_CORRUPT \emptydescription
  #PSA_ERROR_DATA_INVALID \emptydescription
  #PSA_ERROR_INSUFFICIENT_ENTROPY \emptydescription
  #PSA_ERROR_BAD_STATE Библиотека либо не была ранее инициализирована function psa_crypto_init(), либо вы ранее не вызывали psa_verify_hash_start() для этого object. Приведет ли ошибка инициализации к появлению этого error code, зависит от реализации.

  **Форма вызова [`psa_verify_hash_complete`](../../docs/core_catalog/bindings/crypto.lm2#L25420):**

  ```lm2
  crypto\mbedtls\psa_verify_hash_complete(input_operation)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [psa_crypto.c:3868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-3868)

  Источник: [crypto.h:4873](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4873) · [crypto.h:4944](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4944)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_a907a2382f559583).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_verify_hash_get_num_ops`](../../docs/core_catalog/bindings/crypto.lm2#L24409)

  Получите количество операций, выполненных на данный момент операцией проверки хеша. Если операция завершена, это будет означать количество операций, необходимых для всей операции. После инициализации или вызова \c psa_verify_hash_interruptible_abort() в операции будет возвращено значение 0.

  **Результат:** Количество операций, выполненных операцией на данный момент.

  **Форма вызова [`psa_verify_hash_get_num_ops`](../../docs/core_catalog/bindings/crypto.lm2#L24409):**

  ```lm2
  crypto\mbedtls\psa_verify_hash_get_num_ops(input_operation)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [psa_crypto.c:3601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-3601)

  Источник: [crypto.h:4557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4557) · [crypto.h:4581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4581)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9e821459eab8605d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_verify_hash_interruptible_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L23353)

  **Форма вызова [`psa_verify_hash_interruptible_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L23353):**

  ```lm2
  crypto\mbedtls\psa_verify_hash_interruptible_operation_init()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [crypto_struct.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=ru#line-515)

  Источник: [crypto_struct.h:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_struct.h#L515)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b9ae587a4f4d3b72).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_verify_hash_start`](../../docs/core_catalog/bindings/crypto.lm2#L22382)

  Начните читать и проверять хэш или короткое сообщение в прерываемом режиме.

  **Результат:** #PSA_SUCCESS Операция началась успешно. Для завершения операции вызовите \c psa_verify_hash_complete() с тем же context.

  #PSA_ERROR_BAD_STATE В этом context уже запущена другая операция, которая все еще выполняется.

  #PSA_ERROR_NOT_PERMITTED Ключ не имеет flag #PSA_KEY_USAGE_VERIFY_HASH или не поддерживает запрошенный алгоритм.

  #PSA_ERROR_NOT_SUPPORTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT \emptydescription
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription PSA_ERROR_DATA_CORRUPT \emptydescription PSA_ERROR_DATA_INVALID \emptydescription
  #PSA_ERROR_BAD_STATE Библиотека ранее не инициализировалась функцией psa_crypto_init().
  Приведет ли ошибка инициализации к появлению этого error code, зависит от реализации.

  **Форма вызова [`psa_verify_hash_start`](../../docs/core_catalog/bindings/crypto.lm2#L22382):**

  ```lm2
  crypto\mbedtls\psa_verify_hash_start(input_operation input_key input_alg input_hash input_hash_length input_signature input_signature_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [psa_crypto.c:3795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-3795)

  Источник: [crypto.h:4793](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4793) · [crypto.h:4867](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4867)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f7137050c5fcab21).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
