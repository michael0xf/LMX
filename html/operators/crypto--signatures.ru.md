# Цифровые подписи

Цифровые подписи — библиотеки libsodium, Mbed TLS и Monocypher.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `crypto`.

Подпись создают закрытым ключом, а проверяют открытым. Варианты detached передают подпись отдельно от сообщения. Операции над точками и скалярами вынесены в отдельные семейства: это составляющие криптографических алгоритмов.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L2136) | Аутентифицированное шифрование, хеширование и защищённая память. |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L9986) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |
| Monocypher | [Справка](../../docs/core_catalog/bindings/systems_monocypher.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L25774) | Шифрование, хеширование, обмен ключами и цифровые подписи. |

<a id="purpose-signatures"></a>
## Цифровые подписи

### Точки и скаляры Ed25519

Эти операции выполняют арифметику группы и проверяют представление её элементов.

| Аргументы | Назначение и применение |
| --- | --- |
| `p`, `q`, `r`, `h` | Add/sub читает кодированные точки `p`/`q` и записывает `r`; from_hash/from_uniform отображает вход `h` в точку. Размеры возвращают байты/hashbytes/uniformbytes. |
| `x`, `y`, `z`, `s`, `comp`, `recip`, `neg` | Scalar-операции используют 32-байтовые скаляры. Reduce читает 64 байта и записывает 32; random создаёт скаляр, complement/invert/negate записывает отдельный результат. |

- [`crypto\crypto_core_ed25519_add`](../../docs/core_catalog/bindings/crypto.lm2#L4034)

  **Форма вызова [`crypto_core_ed25519_add`](../../docs/core_catalog/bindings/crypto.lm2#L4034):**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_add(input_r input_p input_q)
  ```

  **Реализация C:** [core_ed25519.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=ru#line-26)

  Источник: [crypto_core_ed25519.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ed25519.h&lang=ru#line-36) · [Адаптер LMX: crypto.lm2:4025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4025)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_1edd54cdf12b2223).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ed25519_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7110)

  **Форма вызова [`crypto_core_ed25519_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7110):**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_bytes()
  ```

  **Реализация C:** [core_ed25519.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=ru#line-200)

  Источник: [crypto_core_ed25519.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ed25519.h&lang=ru#line-13) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_4e7670a67d0de050).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ed25519_from_hash`](../../docs/core_catalog/bindings/crypto.lm2#L3807)

  LCOV_EXCL_START

  **Форма вызова [`crypto_core_ed25519_from_hash`](../../docs/core_catalog/bindings/crypto.lm2#L3807):**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_from_hash(input_p input_h)
  ```

  **Реализация C:** [core_ed25519.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=ru#line-75)

  Источник: [core_ed25519.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=ru#line-73) · [crypto_core_ed25519.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ed25519.h&lang=ru#line-54) · [Адаптер LMX: crypto.lm2:3799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3799)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_6e339f142f3fe12b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ed25519_from_uniform`](../../docs/core_catalog/bindings/crypto.lm2#L3831)

  Уведомление об удалении: эта function недокументирована и помечена как устаревшая начиная с 2019. Оно будет удалено. binding не должны ссылаться на него.

  **Форма вызова [`crypto_core_ed25519_from_uniform`](../../docs/core_catalog/bindings/crypto.lm2#L3831):**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_from_uniform(input_p input_r)
  ```

  **Реализация C:** [core_ed25519.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=ru#line-66)

  Источник: [crypto_core_ed25519.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ed25519.h&lang=ru#line-45) · [Адаптер LMX: crypto.lm2:3822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3822) · [crypto_core_ed25519.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ed25519.h&lang=ru#line-50) · [Адаптер LMX: crypto.lm2:3822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3822)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_9566338db6c46a1d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ed25519_hashbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7115)

  **Форма вызова [`crypto_core_ed25519_hashbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7115):**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_hashbytes()
  ```

  **Реализация C:** [core_ed25519.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=ru#line-218)

  Источник: [crypto_core_ed25519.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ed25519.h&lang=ru#line-21) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_32908c08ebb373fc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ed25519_is_valid_point`](../../docs/core_catalog/bindings/crypto.lm2#L2173)

  **Форма вызова [`crypto_core_ed25519_is_valid_point`](../../docs/core_catalog/bindings/crypto.lm2#L2173):**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_is_valid_point(input_p)
  ```

  <a id="worked-capi_28b967732bb4b42f"></a>
  **Пример на LMX · `crypto_core_ed25519_is_valid_point`**

  Сохраним ответ `crypto_core_ed25519_is_valid_point` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  int: flag := crypto\libsodium\crypto_core_ed25519_is_valid_point(p)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [core_ed25519.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=ru#line-11)

  Источник: [crypto_core_ed25519.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ed25519.h&lang=ru#line-32) · [Адаптер LMX: crypto.lm2:2168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2168)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_28b967732bb4b42f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ed25519_nonreducedscalarbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7120)

  **Форма вызова [`crypto_core_ed25519_nonreducedscalarbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7120):**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_nonreducedscalarbytes()
  ```

  **Реализация C:** [core_ed25519.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=ru#line-206)

  Источник: [crypto_core_ed25519.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ed25519.h&lang=ru#line-29) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b9cb3e7a9eaa5191).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ed25519_random`](../../docs/core_catalog/bindings/crypto.lm2#L8590)

  LCOV_EXCL_STOP

  **Форма вызова [`crypto_core_ed25519_random`](../../docs/core_catalog/bindings/crypto.lm2#L8590):**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_random(input_p)
  ```

  **Реализация C:** [core_ed25519.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=ru#line-84)

  Источник: [core_ed25519.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=ru#line-81) · [crypto_core_ed25519.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ed25519.h&lang=ru#line-58) · [Адаптер LMX: crypto.lm2:8585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8585)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_8985f5e5fc4263ad).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ed25519_scalar_add`](../../docs/core_catalog/bindings/crypto.lm2#L4081)

  **Форма вызова [`crypto_core_ed25519_scalar_add`](../../docs/core_catalog/bindings/crypto.lm2#L4081):**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_scalar_add(input_z input_x input_y)
  ```

  **Реализация C:** [core_ed25519.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=ru#line-156)

  Источник: [crypto_core_ed25519.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ed25519.h&lang=ru#line-78) · [Адаптер LMX: crypto.lm2:4073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4073)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_fa38461222462ad6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ed25519_scalar_complement`](../../docs/core_catalog/bindings/crypto.lm2#L3751)

  **Форма вызова [`crypto_core_ed25519_scalar_complement`](../../docs/core_catalog/bindings/crypto.lm2#L3751):**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_scalar_complement(input_comp input_s)
  ```

  **Реализация C:** [core_ed25519.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=ru#line-136)

  Источник: [crypto_core_ed25519.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ed25519.h&lang=ru#line-74) · [Адаптер LMX: crypto.lm2:3745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3745)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b4ce162dd678d5ff).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ed25519_scalar_invert`](../../docs/core_catalog/bindings/crypto.lm2#L3883)

  **Форма вызова [`crypto_core_ed25519_scalar_invert`](../../docs/core_catalog/bindings/crypto.lm2#L3883):**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_scalar_invert(input_recip input_s)
  ```

  **Реализация C:** [core_ed25519.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=ru#line-103)

  Источник: [crypto_core_ed25519.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ed25519.h&lang=ru#line-66) · [Адаптер LMX: crypto.lm2:3876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3876)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_76421f214fef5522).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ed25519_scalar_mul`](../../docs/core_catalog/bindings/crypto.lm2#L4088)

  **Форма вызова [`crypto_core_ed25519_scalar_mul`](../../docs/core_catalog/bindings/crypto.lm2#L4088):**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_scalar_mul(input_z input_x input_y)
  ```

  **Реализация C:** [core_ed25519.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=ru#line-181)

  Источник: [crypto_core_ed25519.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ed25519.h&lang=ru#line-88) · [Адаптер LMX: crypto.lm2:4073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4073)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_6cf363b04ce9f88d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ed25519_scalar_negate`](../../docs/core_catalog/bindings/crypto.lm2#L3789)

  **Форма вызова [`crypto_core_ed25519_scalar_negate`](../../docs/core_catalog/bindings/crypto.lm2#L3789):**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_scalar_negate(input_neg input_s)
  ```

  **Реализация C:** [core_ed25519.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=ru#line-118)

  Источник: [crypto_core_ed25519.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ed25519.h&lang=ru#line-70) · [Адаптер LMX: crypto.lm2:3783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3783)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_efd1119ea003e1cf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ed25519_scalar_random`](../../docs/core_catalog/bindings/crypto.lm2#L8657)

  **Форма вызова [`crypto_core_ed25519_scalar_random`](../../docs/core_catalog/bindings/crypto.lm2#L8657):**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_scalar_random(input_r)
  ```

  **Реализация C:** [core_ed25519.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=ru#line-93)

  Источник: [crypto_core_ed25519.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ed25519.h&lang=ru#line-62) · [Адаптер LMX: crypto.lm2:8653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8653)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_defca0679ddc5cc2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ed25519_scalar_reduce`](../../docs/core_catalog/bindings/crypto.lm2#L3900)

  Интервал `s`, из которого производится выборка, должен содержать не менее 317 bit, чтобы обеспечить почти единообразие `r` по сравнению с `L`.

  **Форма вызова [`crypto_core_ed25519_scalar_reduce`](../../docs/core_catalog/bindings/crypto.lm2#L3900):**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_scalar_reduce(input_r input_s)
  ```

  **Реализация C:** [core_ed25519.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=ru#line-188)

  Источник: [crypto_core_ed25519.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ed25519.h&lang=ru#line-92) · [Адаптер LMX: crypto.lm2:3893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3893) · [crypto_core_ed25519.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ed25519.h&lang=ru#line-97) · [Адаптер LMX: crypto.lm2:3893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3893)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_00db3485b0d7759e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ed25519_scalar_sub`](../../docs/core_catalog/bindings/crypto.lm2#L4095)

  **Форма вызова [`crypto_core_ed25519_scalar_sub`](../../docs/core_catalog/bindings/crypto.lm2#L4095):**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_scalar_sub(input_z input_x input_y)
  ```

  **Реализация C:** [core_ed25519.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=ru#line-171)

  Источник: [crypto_core_ed25519.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ed25519.h&lang=ru#line-83) · [Адаптер LMX: crypto.lm2:4073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4073)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_a67842aa64e5e04b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ed25519_scalarbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7125)

  **Форма вызова [`crypto_core_ed25519_scalarbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7125):**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_scalarbytes()
  ```

  **Реализация C:** [core_ed25519.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=ru#line-224)

  Источник: [crypto_core_ed25519.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ed25519.h&lang=ru#line-25) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_68eab4eb1d113d81).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ed25519_sub`](../../docs/core_catalog/bindings/crypto.lm2#L4041)

  **Форма вызова [`crypto_core_ed25519_sub`](../../docs/core_catalog/bindings/crypto.lm2#L4041):**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_sub(input_r input_p input_q)
  ```

  **Реализация C:** [core_ed25519.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=ru#line-46)

  Источник: [crypto_core_ed25519.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ed25519.h&lang=ru#line-41) · [Адаптер LMX: crypto.lm2:4025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4025)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_067129486c90a05a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ed25519_uniformbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7130)

  **Форма вызова [`crypto_core_ed25519_uniformbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7130):**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_uniformbytes()
  ```

  **Реализация C:** [core_ed25519.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=ru#line-212)

  Источник: [crypto_core_ed25519.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ed25519.h&lang=ru#line-17) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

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

- [`crypto\crypto_ed25519_check`](../../docs/core_catalog/bindings/crypto.lm2#L25934)

  **Форма вызова [`crypto_ed25519_check`](../../docs/core_catalog/bindings/crypto.lm2#L25934):**

  ```lm2
  crypto\monocypher\crypto_ed25519_check(input_signature input_public_key input_message input_message_size)
  ```

  **Реализация C:** [monocypher-ed25519.c:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=ru#line-475)

  Источник: [monocypher-ed25519.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-124) · [Адаптер LMX: crypto.lm2:25923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-25923)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_6149a30314b9161b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher-ed25519.h:124 (monocypher: crypto_ed25519_check)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-124) · [Адаптер LMX: crypto.lm2:25923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-25923)

- [`crypto\crypto_ed25519_key_pair`](../../docs/core_catalog/bindings/crypto.lm2#L26687)

  **Форма вызова [`crypto_ed25519_key_pair`](../../docs/core_catalog/bindings/crypto.lm2#L26687):**

  ```lm2
  crypto\monocypher\crypto_ed25519_key_pair(input_secret_key input_public_key input_seed)
  ```

  **Реализация C:** [monocypher-ed25519.c:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=ru#line-417)

  Источник: [monocypher-ed25519.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-118) · [Адаптер LMX: crypto.lm2:26679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26679)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_4b0dd7136ba9083e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher-ed25519.h:118 (monocypher: crypto_ed25519_key_pair)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-118) · [Адаптер LMX: crypto.lm2:26679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26679)

- [`crypto\crypto_ed25519_ph_check`](../../docs/core_catalog/bindings/crypto.lm2#L25903)

  **Форма вызова [`crypto_ed25519_ph_check`](../../docs/core_catalog/bindings/crypto.lm2#L25903):**

  ```lm2
  crypto\monocypher\crypto_ed25519_ph_check(input_signature input_public_key input_message_hash)
  ```

  **Реализация C:** [monocypher-ed25519.c:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=ru#line-492)

  Источник: [monocypher-ed25519.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-132) · [Адаптер LMX: crypto.lm2:25893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-25893)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_a78da4aa22380e2d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher-ed25519.h:132 (monocypher: crypto_ed25519_ph_check)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-132) · [Адаптер LMX: crypto.lm2:25893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-25893)

- [`crypto\crypto_ed25519_ph_sign`](../../docs/core_catalog/bindings/crypto.lm2#L26642)

  Варианты предварительного хеширования

  **Форма вызова [`crypto_ed25519_ph_sign`](../../docs/core_catalog/bindings/crypto.lm2#L26642):**

  ```lm2
  crypto\monocypher\crypto_ed25519_ph_sign(input_signature input_secret_key input_message_hash)
  ```

  **Реализация C:** [monocypher-ed25519.c:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=ru#line-485)

  Источник: [monocypher-ed25519.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-128) · [Адаптер LMX: crypto.lm2:26632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26632) · [monocypher-ed25519.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-129) · [Адаптер LMX: crypto.lm2:26632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26632)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_a587bd3d7d067776).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher-ed25519.h:129 (monocypher: crypto_ed25519_ph_sign)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-129) · [Адаптер LMX: crypto.lm2:26632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26632)

- [`crypto\crypto_ed25519_sign`](../../docs/core_catalog/bindings/crypto.lm2#L26619)

  **Форма вызова [`crypto_ed25519_sign`](../../docs/core_catalog/bindings/crypto.lm2#L26619):**

  ```lm2
  crypto\monocypher\crypto_ed25519_sign(input_signature input_secret_key input_message input_message_size)
  ```

  **Реализация C:** [monocypher-ed25519.c:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=ru#line-469)

  Источник: [monocypher-ed25519.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-121) · [Адаптер LMX: crypto.lm2:26609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26609)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_01844052d53afd94).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher-ed25519.h:121 (monocypher: crypto_ed25519_sign)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-121) · [Адаптер LMX: crypto.lm2:26609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26609)

- [`crypto\crypto_eddsa_check`](../../docs/core_catalog/bindings/crypto.lm2#L25942)

  **Форма вызова [`crypto_eddsa_check`](../../docs/core_catalog/bindings/crypto.lm2#L25942):**

  ```lm2
  crypto\monocypher\crypto_eddsa_check(input_signature input_public_key input_message input_message_size)
  ```

  **Реализация C:** [monocypher.c:2363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2363)

  Источник: [monocypher.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-225) · [Адаптер LMX: crypto.lm2:25923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-25923)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_b2fea0e053aea5d6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:225 (monocypher: crypto_eddsa_check)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-225) · [Адаптер LMX: crypto.lm2:25923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-25923)

  <a id="scenario-monocypher-signed-message"></a>
  **Проверить подпись и обнаружить подмену сообщения**

  Из заданного seed получим пару ключей Monocypher EdDSA и подпишем четыре байта «pay:». Проверка использует только открытый ключ.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/crypto.lm2"

  MonocypherSignedMessage:
      return: int
      run:
          [32]uint8_t: seed
          [64]uint8_t: secret
          [32]uint8_t: publicKey
          [64]uint8_t: signature
          []uint8_t: message := [112 97 121 58]
          size_t: i := 0
          while: i < 32
              seed[i] := i + 7
              i += 1
          crypto\crypto_eddsa_key_pair(@secret[0] @publicKey[0] @seed[0])
          crypto\crypto_eddsa_sign(@signature[0] @secret[0] @message[0] 4)
          int: ok := crypto\crypto_eddsa_check(@signature[0] @publicKey[0] @message[0] 4) = 0
          message[0] ^= 1
          if: crypto\crypto_eddsa_check(@signature[0] @publicKey[0] @message[0] 4) = 0
              ok := 0
          message[0] ^= 1
          signature[12] ^= 1
          if: crypto\crypto_eddsa_check(@signature[0] @publicKey[0] @message[0] 4) = 0
              ok := 0
          crypto\crypto_wipe(@secret[0] 64)
          crypto\crypto_wipe(@seed[0] 32)
          if: ok = 0
              return: 1
          Standard\puts("monocypher-signed-message: ok")
          return: 0
  ```

  Исходное сообщение принимается, а изменение сообщения или подписи отвергается. Секретный ключ удаляется из временного буфера после работы.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmonocypher-signed-message.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmonocypher-signed-message.lm3&lang=ru&ref=main#line-1)

- [`crypto\crypto_eddsa_check_equation`](../../docs/core_catalog/bindings/crypto.lm2#L25918)

  **Форма вызова [`crypto_eddsa_check_equation`](../../docs/core_catalog/bindings/crypto.lm2#L25918):**

  ```lm2
  crypto\monocypher\crypto_eddsa_check_equation(input_signature input_public_key input_h_ram)
  ```

  **Реализация C:** [monocypher.c:2000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2000)

  Источник: [monocypher.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-240) · [Адаптер LMX: crypto.lm2:25908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-25908)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_dae24583143a317a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:240 (monocypher: crypto_eddsa_check_equation)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-240) · [Адаптер LMX: crypto.lm2:25908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-25908)

- [`crypto\crypto_eddsa_key_pair`](../../docs/core_catalog/bindings/crypto.lm2#L26694)

  **Форма вызова [`crypto_eddsa_key_pair`](../../docs/core_catalog/bindings/crypto.lm2#L26694):**

  ```lm2
  crypto\monocypher\crypto_eddsa_key_pair(input_secret_key input_public_key input_seed)
  ```

  **Реализация C:** [monocypher.c:2248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2248)

  Источник: [monocypher.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-219) · [Адаптер LMX: crypto.lm2:26679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26679)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_8b14b575f514e503).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:219 (monocypher: crypto_eddsa_key_pair)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-219) · [Адаптер LMX: crypto.lm2:26679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26679)

- [`crypto\crypto_eddsa_mul_add`](../../docs/core_catalog/bindings/crypto.lm2#L26563)

  **Форма вызова [`crypto_eddsa_mul_add`](../../docs/core_catalog/bindings/crypto.lm2#L26563):**

  ```lm2
  crypto\monocypher\crypto_eddsa_mul_add(input_r input_a input_b input_c)
  ```

  **Реализация C:** [monocypher.c:1699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-1699)

  Источник: [monocypher.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-235) · [Адаптер LMX: crypto.lm2:26553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26553)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_00f4586875e3d90b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:235 (monocypher: crypto_eddsa_mul_add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-235) · [Адаптер LMX: crypto.lm2:26553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26553)

- [`crypto\crypto_eddsa_reduce`](../../docs/core_catalog/bindings/crypto.lm2#L26604)

  **Форма вызова [`crypto_eddsa_reduce`](../../docs/core_catalog/bindings/crypto.lm2#L26604):**

  ```lm2
  crypto\monocypher\crypto_eddsa_reduce(input_reduced input_expanded)
  ```

  **Реализация C:** [monocypher.c:1690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-1690)

  Источник: [monocypher.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-234) · [Адаптер LMX: crypto.lm2:26598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26598)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_4be0922f97fad5d2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:234 (monocypher: crypto_eddsa_reduce)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-234) · [Адаптер LMX: crypto.lm2:26598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26598)

- [`crypto\crypto_eddsa_scalarbase`](../../docs/core_catalog/bindings/crypto.lm2#L26499)

  **Форма вызова [`crypto_eddsa_scalarbase`](../../docs/core_catalog/bindings/crypto.lm2#L26499):**

  ```lm2
  crypto\monocypher\crypto_eddsa_scalarbase(input_point input_scalar)
  ```

  **Реализация C:** [monocypher.c:2240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2240)

  Источник: [monocypher.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-239) · [Адаптер LMX: crypto.lm2:26492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26492)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_b08c4fc83c8e243d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:239 (monocypher: crypto_eddsa_scalarbase)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-239) · [Адаптер LMX: crypto.lm2:26492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26492)

- [`crypto\crypto_eddsa_sign`](../../docs/core_catalog/bindings/crypto.lm2#L26627)

  **Форма вызова [`crypto_eddsa_sign`](../../docs/core_catalog/bindings/crypto.lm2#L26627):**

  ```lm2
  crypto\monocypher\crypto_eddsa_sign(input_signature input_secret_key input_message input_message_size)
  ```

  **Реализация C:** [monocypher.c:2335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2335)

  Источник: [monocypher.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-222) · [Адаптер LMX: crypto.lm2:26609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26609)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_b38ee4947a17e7c4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:222 (monocypher: crypto_eddsa_sign)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-222) · [Адаптер LMX: crypto.lm2:26609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26609)

- [`crypto\crypto_eddsa_to_x25519`](../../docs/core_catalog/bindings/crypto.lm2#L26521)

  Конвертация в X25519

  **Форма вызова [`crypto_eddsa_to_x25519`](../../docs/core_catalog/bindings/crypto.lm2#L26521):**

  ```lm2
  crypto\monocypher\crypto_eddsa_to_x25519(input_x25519 input_eddsa)
  ```

  **Реализация C:** [monocypher.c:2374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2374)

  Источник: [monocypher.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-229) · [Адаптер LMX: crypto.lm2:26514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26514) · [monocypher.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-230) · [Адаптер LMX: crypto.lm2:26514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26514)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_1a96c4d4019746d8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:230 (monocypher: crypto_eddsa_to_x25519)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-230) · [Адаптер LMX: crypto.lm2:26514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26514)

- [`crypto\crypto_eddsa_trim_scalar`](../../docs/core_catalog/bindings/crypto.lm2#L26471)

  Строительные блоки EdDSA

  **Форма вызова [`crypto_eddsa_trim_scalar`](../../docs/core_catalog/bindings/crypto.lm2#L26471):**

  ```lm2
  crypto\monocypher\crypto_eddsa_trim_scalar(input_out input_in)
  ```

  **Реализация C:** [monocypher.c:1501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-1501)

  Источник: [monocypher.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-232) · [Адаптер LMX: crypto.lm2:26464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26464) · [monocypher.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-233) · [Адаптер LMX: crypto.lm2:26464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26464)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_afb124e58d90502c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:233 (monocypher: crypto_eddsa_trim_scalar)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-233) · [Адаптер LMX: crypto.lm2:26464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26464)

- [`crypto\crypto_sign`](../../docs/core_catalog/bindings/crypto.lm2#L5604)

  **Форма вызова [`crypto_sign`](../../docs/core_catalog/bindings/crypto.lm2#L5604):**

  ```lm2
  crypto\libsodium\crypto_sign(input_sm input_smlen_p input_m input_mlen input_sk)
  ```

  **Реализация C:** [crypto_sign.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fcrypto_sign.c&lang=ru#line-60)

  Источник: [crypto_sign.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign.h&lang=ru#line-62) · [Адаптер LMX: crypto.lm2:5591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5591)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_cf6466e23bdff68b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L8139)

  **Форма вызова [`crypto_sign_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L8139):**

  ```lm2
  crypto\libsodium\crypto_sign_bytes()
  ```

  <a id="worked-capi_8a501c1cdc87c9eb"></a>
  **Пример на LMX · `crypto_sign_bytes`**

  Сколько знаков займёт шестнадцатеричная запись блока из `crypto_sign_bytes()` байтов?

  ```lm2
  size_t: bytes := crypto\libsodium\crypto_sign_bytes()
  size_t: hexDigits := bytes * 2
  ```

  Один байт даёт два знака. Например, для 32 байтов понадобится 64 позиции.

  **Реализация C:** [crypto_sign.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fcrypto_sign.c&lang=ru#line-11)

  Источник: [crypto_sign.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign.h&lang=ru#line-30) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_8a501c1cdc87c9eb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5578)

  **Форма вызова [`crypto_sign_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5578):**

  ```lm2
  crypto\libsodium\crypto_sign_detached(input_sig input_siglen_p input_m input_mlen input_sk)
  ```

  **Реализация C:** [crypto_sign.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fcrypto_sign.c&lang=ru#line-76)

  Источник: [crypto_sign.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign.h&lang=ru#line-73) · [Адаптер LMX: crypto.lm2:5565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5565)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_62635e0dd688d303).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519`](../../docs/core_catalog/bindings/crypto.lm2#L5613)

  **Форма вызова [`crypto_sign_ed25519`](../../docs/core_catalog/bindings/crypto.lm2#L5613):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519(input_sm input_smlen_p input_m input_mlen input_sk)
  ```

  **Реализация C:** [sign.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fref10%2Fsign.c&lang=ru#line-105)

  Источник: [crypto_sign_ed25519.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign_ed25519.h&lang=ru#line-43) · [Адаптер LMX: crypto.lm2:5591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5591)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_afb45f8c4158ed9d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L8144)

  **Форма вызова [`crypto_sign_ed25519_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L8144):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519_bytes()
  ```

  **Реализация C:** [sign_ed25519.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fsign_ed25519.c&lang=ru#line-15)

  Источник: [crypto_sign_ed25519.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign_ed25519.h&lang=ru#line-24) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_794507d2d698b7fa).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5587)

  **Форма вызова [`crypto_sign_ed25519_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5587):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519_detached(input_sig input_siglen_p input_m input_mlen input_sk)
  ```

  **Реализация C:** [sign.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fref10%2Fsign.c&lang=ru#line-97)

  Источник: [crypto_sign_ed25519.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign_ed25519.h&lang=ru#line-55) · [Адаптер LMX: crypto.lm2:5565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5565)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_c4242ee3164ed2ec).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L8636)

  **Форма вызова [`crypto_sign_ed25519_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L8636):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519_keypair(input_pk input_sk)
  ```

  **Реализация C:** [keypair.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fref10%2Fkeypair.c&lang=ru#line-33)

  Источник: [crypto_sign_ed25519.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign_ed25519.h&lang=ru#line-70) · [Адаптер LMX: crypto.lm2:8599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8599)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_453ab15a2dc30db0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8149)

  **Форма вызова [`crypto_sign_ed25519_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8149):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519_messagebytes_max()
  ```

  **Реализация C:** [sign_ed25519.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fsign_ed25519.c&lang=ru#line-39)

  Источник: [crypto_sign_ed25519.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign_ed25519.h&lang=ru#line-40) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b60dd59bd05c47fc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519_open`](../../docs/core_catalog/bindings/crypto.lm2#L5543)

  **Форма вызова [`crypto_sign_ed25519_open`](../../docs/core_catalog/bindings/crypto.lm2#L5543):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519_open(input_m input_mlen_p input_sm input_smlen input_pk)
  ```

  **Реализация C:** [open.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fref10%2Fopen.c&lang=ru#line-69)

  Источник: [crypto_sign_ed25519.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign_ed25519.h&lang=ru#line-49) · [Адаптер LMX: crypto.lm2:5530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5530)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_98819c66a57a5d7d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519_pk_to_curve25519`](../../docs/core_catalog/bindings/crypto.lm2#L3768)

  **Форма вызова [`crypto_sign_ed25519_pk_to_curve25519`](../../docs/core_catalog/bindings/crypto.lm2#L3768):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519_pk_to_curve25519(input_curve25519_pk input_ed25519_pk)
  ```

  **Реализация C:** [keypair.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fref10%2Fkeypair.c&lang=ru#line-46)

  Источник: [crypto_sign_ed25519.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign_ed25519.h&lang=ru#line-79) · [Адаптер LMX: crypto.lm2:3761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3761)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_67897461798d4aa7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8154)

  **Форма вызова [`crypto_sign_ed25519_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8154):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519_publickeybytes()
  ```

  **Реализация C:** [sign_ed25519.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fsign_ed25519.c&lang=ru#line-27)

  Источник: [crypto_sign_ed25519.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign_ed25519.h&lang=ru#line-32) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f65d935006711180).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8159)

  **Форма вызова [`crypto_sign_ed25519_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8159):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519_secretkeybytes()
  ```

  **Реализация C:** [sign_ed25519.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fsign_ed25519.c&lang=ru#line-33)

  Источник: [crypto_sign_ed25519.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign_ed25519.h&lang=ru#line-36) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ff03864e6c86360f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L4993)

  **Форма вызова [`crypto_sign_ed25519_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L4993):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519_seed_keypair(input_pk input_sk input_seed)
  ```

  **Реализация C:** [keypair.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fref10%2Fkeypair.c&lang=ru#line-13)

  Источник: [crypto_sign_ed25519.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign_ed25519.h&lang=ru#line-74) · [Адаптер LMX: crypto.lm2:4947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4947)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_8a66c83e5362cc0e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8164)

  **Форма вызова [`crypto_sign_ed25519_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8164):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519_seedbytes()
  ```

  **Реализация C:** [sign_ed25519.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fsign_ed25519.c&lang=ru#line-21)

  Источник: [crypto_sign_ed25519.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign_ed25519.h&lang=ru#line-28) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d2a5d48b54ba8861).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519_sk_to_curve25519`](../../docs/core_catalog/bindings/crypto.lm2#L3779)

  **Форма вызова [`crypto_sign_ed25519_sk_to_curve25519`](../../docs/core_catalog/bindings/crypto.lm2#L3779):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519_sk_to_curve25519(input_curve25519_sk input_ed25519_sk)
  ```

  **Реализация C:** [keypair.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fref10%2Fkeypair.c&lang=ru#line-71)

  Источник: [crypto_sign_ed25519.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign_ed25519.h&lang=ru#line-84) · [Адаптер LMX: crypto.lm2:3772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3772)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_56d8d936ef8e13f7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519_sk_to_pk`](../../docs/core_catalog/bindings/crypto.lm2#L3818)

  **Форма вызова [`crypto_sign_ed25519_sk_to_pk`](../../docs/core_catalog/bindings/crypto.lm2#L3818):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519_sk_to_pk(input_pk input_sk)
  ```

  **Реализация C:** [sign_ed25519.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fsign_ed25519.c&lang=ru#line-53)

  Источник: [crypto_sign_ed25519.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign_ed25519.h&lang=ru#line-94) · [Адаптер LMX: crypto.lm2:3811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3811)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d0425c29ebd86f96).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519_sk_to_seed`](../../docs/core_catalog/bindings/crypto.lm2#L3918)

  **Форма вызова [`crypto_sign_ed25519_sk_to_seed`](../../docs/core_catalog/bindings/crypto.lm2#L3918):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519_sk_to_seed(input_seed input_sk)
  ```

  **Реализация C:** [sign_ed25519.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fsign_ed25519.c&lang=ru#line-45)

  Источник: [crypto_sign_ed25519.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign_ed25519.h&lang=ru#line-89) · [Адаптер LMX: crypto.lm2:3911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3911)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_18ded24660b15fb5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519_verify_detached`](../../docs/core_catalog/bindings/crypto.lm2#L2748)

  **Форма вызова [`crypto_sign_ed25519_verify_detached`](../../docs/core_catalog/bindings/crypto.lm2#L2748):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519_verify_detached(input_sig input_m input_mlen input_pk)
  ```

  **Реализация C:** [open.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fref10%2Fopen.c&lang=ru#line-60)

  Источник: [crypto_sign_ed25519.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign_ed25519.h&lang=ru#line-63) · [Адаптер LMX: crypto.lm2:2737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2737)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f0787149371a62cf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519ph_final_create`](../../docs/core_catalog/bindings/crypto.lm2#L3488)

  **Форма вызова [`crypto_sign_ed25519ph_final_create`](../../docs/core_catalog/bindings/crypto.lm2#L3488):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519ph_final_create(input_state input_sig input_siglen_p input_sk)
  ```

  **Реализация C:** [sign_ed25519.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fsign_ed25519.c&lang=ru#line-75)

  Источник: [crypto_sign_ed25519.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign_ed25519.h&lang=ru#line-108) · [Адаптер LMX: crypto.lm2:3477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3477)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_e28b01c0acb6ee09).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519ph_final_verify`](../../docs/core_catalog/bindings/crypto.lm2#L3458)

  **Форма вызова [`crypto_sign_ed25519ph_final_verify`](../../docs/core_catalog/bindings/crypto.lm2#L3458):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519ph_final_verify(input_state input_sig input_pk)
  ```

  **Реализация C:** [sign_ed25519.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fsign_ed25519.c&lang=ru#line-88)

  Источник: [crypto_sign_ed25519.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign_ed25519.h&lang=ru#line-115) · [Адаптер LMX: crypto.lm2:3449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3449)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_30034df8d6261474).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519ph_init`](../../docs/core_catalog/bindings/crypto.lm2#L8527)

  **Форма вызова [`crypto_sign_ed25519ph_init`](../../docs/core_catalog/bindings/crypto.lm2#L8527):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519ph_init(input_state)
  ```

  **Реализация C:** [sign_ed25519.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fsign_ed25519.c&lang=ru#line-61)

  Источник: [crypto_sign_ed25519.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign_ed25519.h&lang=ru#line-98) · [Адаптер LMX: crypto.lm2:8522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8522)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_5a7161a5250e1262).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519ph_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8169)

  **Форма вызова [`crypto_sign_ed25519ph_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8169):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519ph_statebytes()
  ```

  **Реализация C:** [sign_ed25519.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fsign_ed25519.c&lang=ru#line-9)

  Источник: [crypto_sign_ed25519.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign_ed25519.h&lang=ru#line-20) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_55c5e740b23b148d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519ph_update`](../../docs/core_catalog/bindings/crypto.lm2#L3472)

  **Форма вызова [`crypto_sign_ed25519ph_update`](../../docs/core_catalog/bindings/crypto.lm2#L3472):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519ph_update(input_state input_m input_mlen)
  ```

  **Реализация C:** [sign_ed25519.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fsign_ed25519.c&lang=ru#line-68)

  Источник: [crypto_sign_ed25519.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign_ed25519.h&lang=ru#line-102) · [Адаптер LMX: crypto.lm2:3463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3463)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_dbde8dc087dfe443).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_edwards25519sha512batch`](../../docs/core_catalog/bindings/crypto.lm2#L5622)

  **Форма вызова [`crypto_sign_edwards25519sha512batch`](../../docs/core_catalog/bindings/crypto.lm2#L5622):**

  ```lm2
  crypto\libsodium\crypto_sign_edwards25519sha512batch(input_sm input_smlen_p input_m input_mlen input_sk)
  ```

  **Реализация C:** [obsolete.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fref10%2Fobsolete.c&lang=ru#line-32)

  Источник: [crypto_sign_edwards25519sha512batch.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign_edwards25519sha512batch.h&lang=ru#line-31) · [Адаптер LMX: crypto.lm2:5591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5591)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_bd9152bd04129abf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_edwards25519sha512batch_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L8643)

  LCOV_EXCL_START

  **Форма вызова [`crypto_sign_edwards25519sha512batch_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L8643):**

  ```lm2
  crypto\libsodium\crypto_sign_edwards25519sha512batch_keypair(input_pk input_sk)
  ```

  **Реализация C:** [obsolete.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fref10%2Fobsolete.c&lang=ru#line-15)

  Источник: [obsolete.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fref10%2Fobsolete.c&lang=ru#line-13) · [crypto_sign_edwards25519sha512batch.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign_edwards25519sha512batch.h&lang=ru#line-47) · [Адаптер LMX: crypto.lm2:8599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8599)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_809d4cb687597562).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_edwards25519sha512batch_open`](../../docs/core_catalog/bindings/crypto.lm2#L5552)

  **Форма вызова [`crypto_sign_edwards25519sha512batch_open`](../../docs/core_catalog/bindings/crypto.lm2#L5552):**

  ```lm2
  crypto\libsodium\crypto_sign_edwards25519sha512batch_open(input_m input_mlen_p input_sm input_smlen input_pk)
  ```

  **Реализация C:** [obsolete.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fref10%2Fobsolete.c&lang=ru#line-70)

  Источник: [crypto_sign_edwards25519sha512batch.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign_edwards25519sha512batch.h&lang=ru#line-39) · [Адаптер LMX: crypto.lm2:5530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5530)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_067601e59ab7bcf8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_final_create`](../../docs/core_catalog/bindings/crypto.lm2#L3532)

  **Форма вызова [`crypto_sign_final_create`](../../docs/core_catalog/bindings/crypto.lm2#L3532):**

  ```lm2
  crypto\libsodium\crypto_sign_final_create(input_state input_sig input_siglen_p input_sk)
  ```

  **Реализация C:** [crypto_sign.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fcrypto_sign.c&lang=ru#line-104)

  Источник: [crypto_sign.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign.h&lang=ru#line-93) · [Адаптер LMX: crypto.lm2:3521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3521)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_c811036db2bdf5d0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_final_verify`](../../docs/core_catalog/bindings/crypto.lm2#L3502)

  **Форма вызова [`crypto_sign_final_verify`](../../docs/core_catalog/bindings/crypto.lm2#L3502):**

  ```lm2
  crypto\libsodium\crypto_sign_final_verify(input_state input_sig input_pk)
  ```

  **Реализация C:** [crypto_sign.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fcrypto_sign.c&lang=ru#line-111)

  Источник: [crypto_sign.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign.h&lang=ru#line-99) · [Адаптер LMX: crypto.lm2:3493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3493)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_acab75be5cc25759).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_init`](../../docs/core_catalog/bindings/crypto.lm2#L8537)

  **Форма вызова [`crypto_sign_init`](../../docs/core_catalog/bindings/crypto.lm2#L8537):**

  ```lm2
  crypto\libsodium\crypto_sign_init(input_state)
  ```

  **Реализация C:** [crypto_sign.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fcrypto_sign.c&lang=ru#line-91)

  Источник: [crypto_sign.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign.h&lang=ru#line-85) · [Адаптер LMX: crypto.lm2:8532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8532)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d47244f4a9a9459c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L8649)

  **Форма вызова [`crypto_sign_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L8649):**

  ```lm2
  crypto\libsodium\crypto_sign_keypair(input_pk input_sk)
  ```

  **Реализация C:** [crypto_sign.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fcrypto_sign.c&lang=ru#line-54)

  Источник: [crypto_sign.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign.h&lang=ru#line-58) · [Адаптер LMX: crypto.lm2:8599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8599)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ec4aa024b096adb7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8174)

  **Форма вызова [`crypto_sign_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8174):**

  ```lm2
  crypto\libsodium\crypto_sign_messagebytes_max()
  ```

  **Реализация C:** [crypto_sign.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fcrypto_sign.c&lang=ru#line-35)

  Источник: [crypto_sign.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign.h&lang=ru#line-46) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_353e847bfb09d589).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_open`](../../docs/core_catalog/bindings/crypto.lm2#L5561)

  **Форма вызова [`crypto_sign_open`](../../docs/core_catalog/bindings/crypto.lm2#L5561):**

  ```lm2
  crypto\libsodium\crypto_sign_open(input_m input_mlen_p input_sm input_smlen input_pk)
  ```

  **Реализация C:** [crypto_sign.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fcrypto_sign.c&lang=ru#line-68)

  Источник: [crypto_sign.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign.h&lang=ru#line-67) · [Адаптер LMX: crypto.lm2:5530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5530)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_2f2eec9bf3d88508).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6708)

  **Форма вызова [`crypto_sign_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6708):**

  ```lm2
  crypto\libsodium\crypto_sign_primitive()
  ```

  **Реализация C:** [crypto_sign.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fcrypto_sign.c&lang=ru#line-41)

  Источник: [crypto_sign.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign.h&lang=ru#line-50) · [Адаптер LMX: crypto.lm2:6623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6623)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_75239c7e6dfd8d2b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8179)

  **Форма вызова [`crypto_sign_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8179):**

  ```lm2
  crypto\libsodium\crypto_sign_publickeybytes()
  ```

  **Реализация C:** [crypto_sign.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fcrypto_sign.c&lang=ru#line-23)

  Источник: [crypto_sign.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign.h&lang=ru#line-38) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_c9d638df1f19722b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8184)

  **Форма вызова [`crypto_sign_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8184):**

  ```lm2
  crypto\libsodium\crypto_sign_secretkeybytes()
  ```

  **Реализация C:** [crypto_sign.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fcrypto_sign.c&lang=ru#line-29)

  Источник: [crypto_sign.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign.h&lang=ru#line-42) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_93cae8478e61b619).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L5000)

  **Форма вызова [`crypto_sign_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L5000):**

  ```lm2
  crypto\libsodium\crypto_sign_seed_keypair(input_pk input_sk input_seed)
  ```

  **Реализация C:** [crypto_sign.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fcrypto_sign.c&lang=ru#line-47)

  Источник: [crypto_sign.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign.h&lang=ru#line-53) · [Адаптер LMX: crypto.lm2:4947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4947)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_8e08f7d33e339091).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8189)

  **Форма вызова [`crypto_sign_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8189):**

  ```lm2
  crypto\libsodium\crypto_sign_seedbytes()
  ```

  **Реализация C:** [crypto_sign.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fcrypto_sign.c&lang=ru#line-17)

  Источник: [crypto_sign.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign.h&lang=ru#line-34) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_8e0dbffbcb135965).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8194)

  **Форма вызова [`crypto_sign_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8194):**

  ```lm2
  crypto\libsodium\crypto_sign_statebytes()
  ```

  **Реализация C:** [crypto_sign.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fcrypto_sign.c&lang=ru#line-5)

  Источник: [crypto_sign.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign.h&lang=ru#line-26) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_534ff95bdb5404a6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_update`](../../docs/core_catalog/bindings/crypto.lm2#L3516)

  **Форма вызова [`crypto_sign_update`](../../docs/core_catalog/bindings/crypto.lm2#L3516):**

  ```lm2
  crypto\libsodium\crypto_sign_update(input_state input_m input_mlen)
  ```

  **Реализация C:** [crypto_sign.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fcrypto_sign.c&lang=ru#line-97)

  Источник: [crypto_sign.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign.h&lang=ru#line-88) · [Адаптер LMX: crypto.lm2:3507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3507)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_0baf56c99e9c5675).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_verify_detached`](../../docs/core_catalog/bindings/crypto.lm2#L2756)

  **Форма вызова [`crypto_sign_verify_detached`](../../docs/core_catalog/bindings/crypto.lm2#L2756):**

  ```lm2
  crypto\libsodium\crypto_sign_verify_detached(input_sig input_m input_mlen input_pk)
  ```

  **Реализация C:** [crypto_sign.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fcrypto_sign.c&lang=ru#line-84)

  Источник: [crypto_sign.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign.h&lang=ru#line-78) · [Адаптер LMX: crypto.lm2:2737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2737)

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

- [`crypto\crypto_scalarmult_ed25519`](../../docs/core_catalog/bindings/crypto.lm2#L4006)

  Примечание. Не используйте результат этой function непосредственно для key exchange.

  **Форма вызова [`crypto_scalarmult_ed25519`](../../docs/core_catalog/bindings/crypto.lm2#L4006):**

  ```lm2
  crypto\libsodium\crypto_scalarmult_ed25519(input_q input_n input_p)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Хешируйте результат с public key, чтобы вычислить общий secret key: H(q || client_pk || server_pk)

  Или, если это не вариант, вместо этого используйте crypto_kx() API .

  </details>

  **Реализация C:** [scalarmult_ed25519_ref10.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_scalarmult%2Fed25519%2Fref10%2Fscalarmult_ed25519_ref10.c&lang=ru#line-60)

  Источник: [crypto_scalarmult_ed25519.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult_ed25519.h&lang=ru#line-21) · [Адаптер LMX: crypto.lm2:3980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3980) · [crypto_scalarmult_ed25519.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult_ed25519.h&lang=ru#line-30) · [Адаптер LMX: crypto.lm2:3980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3980)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_a8be56e6988ce8d9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_scalarmult_ed25519_base`](../../docs/core_catalog/bindings/crypto.lm2#L3860)

  **Форма вызова [`crypto_scalarmult_ed25519_base`](../../docs/core_catalog/bindings/crypto.lm2#L3860):**

  ```lm2
  crypto\libsodium\crypto_scalarmult_ed25519_base(input_q input_n)
  ```

  **Реализация C:** [scalarmult_ed25519_ref10.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_scalarmult%2Fed25519%2Fref10%2Fscalarmult_ed25519_ref10.c&lang=ru#line-98)

  Источник: [crypto_scalarmult_ed25519.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult_ed25519.h&lang=ru#line-40) · [Адаптер LMX: crypto.lm2:3841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3841)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b524a891e1e09077).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_scalarmult_ed25519_base_noclamp`](../../docs/core_catalog/bindings/crypto.lm2#L3866)

  **Форма вызова [`crypto_scalarmult_ed25519_base_noclamp`](../../docs/core_catalog/bindings/crypto.lm2#L3866):**

  ```lm2
  crypto\libsodium\crypto_scalarmult_ed25519_base_noclamp(input_q input_n)
  ```

  **Реализация C:** [scalarmult_ed25519_ref10.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_scalarmult%2Fed25519%2Fref10%2Fscalarmult_ed25519_ref10.c&lang=ru#line-105)

  Источник: [crypto_scalarmult_ed25519.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult_ed25519.h&lang=ru#line-44) · [Адаптер LMX: crypto.lm2:3841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3841)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f8893937c329d29f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_scalarmult_ed25519_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7975)

  **Форма вызова [`crypto_scalarmult_ed25519_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7975):**

  ```lm2
  crypto\libsodium\crypto_scalarmult_ed25519_bytes()
  ```

  <a id="worked-capi_775d9a54866f5668"></a>
  **Пример на LMX · `crypto_scalarmult_ed25519_bytes`**

  Сколько знаков займёт шестнадцатеричная запись блока из `crypto_scalarmult_ed25519_bytes()` байтов?

  ```lm2
  size_t: bytes := crypto\libsodium\crypto_scalarmult_ed25519_bytes()
  size_t: hexDigits := bytes * 2
  ```

  Один байт даёт два знака. Например, для 32 байтов понадобится 64 позиции.

  **Реализация C:** [scalarmult_ed25519_ref10.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_scalarmult%2Fed25519%2Fref10%2Fscalarmult_ed25519_ref10.c&lang=ru#line-112)

  Источник: [crypto_scalarmult_ed25519.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult_ed25519.h&lang=ru#line-15) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_775d9a54866f5668).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_scalarmult_ed25519_noclamp`](../../docs/core_catalog/bindings/crypto.lm2#L4013)

  **Форма вызова [`crypto_scalarmult_ed25519_noclamp`](../../docs/core_catalog/bindings/crypto.lm2#L4013):**

  ```lm2
  crypto\libsodium\crypto_scalarmult_ed25519_noclamp(input_q input_n input_p)
  ```

  **Реализация C:** [scalarmult_ed25519_ref10.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_scalarmult%2Fed25519%2Fref10%2Fscalarmult_ed25519_ref10.c&lang=ru#line-67)

  Источник: [crypto_scalarmult_ed25519.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult_ed25519.h&lang=ru#line-35) · [Адаптер LMX: crypto.lm2:3980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3980)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_173817948c980ff9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_scalarmult_ed25519_scalarbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7980)

  **Форма вызова [`crypto_scalarmult_ed25519_scalarbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7980):**

  ```lm2
  crypto\libsodium\crypto_scalarmult_ed25519_scalarbytes()
  ```

  **Реализация C:** [scalarmult_ed25519_ref10.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_scalarmult%2Fed25519%2Fref10%2Fscalarmult_ed25519_ref10.c&lang=ru#line-118)

  Источник: [crypto_scalarmult_ed25519.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult_ed25519.h&lang=ru#line-19) · [Адаптер LMX: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6754)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_1bb96ad1865c21c7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sha512`](../../docs/core_catalog/bindings/crypto.lm2#L26656)

  **Форма вызова [`crypto_sha512`](../../docs/core_catalog/bindings/crypto.lm2#L26656):**

  ```lm2
  crypto\monocypher\crypto_sha512(input_hash input_message input_message_size)
  ```

  **Реализация C:** [monocypher-ed25519.c:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=ru#line-304)

  Источник: [monocypher-ed25519.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-90) · [Адаптер LMX: crypto.lm2:26647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26647)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_e861f9254ba496e9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher-ed25519.h:90 (monocypher: crypto_sha512)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-90) · [Адаптер LMX: crypto.lm2:26647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26647)

- [`crypto\crypto_sha512_final`](../../docs/core_catalog/bindings/crypto.lm2#L26158)

  **Форма вызова [`crypto_sha512_final`](../../docs/core_catalog/bindings/crypto.lm2#L26158):**

  ```lm2
  crypto\monocypher\crypto_sha512_final(input_ctx input_hash)
  ```

  **Реализация C:** [monocypher-ed25519.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=ru#line-275)

  Источник: [monocypher-ed25519.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-89) · [Адаптер LMX: crypto.lm2:26151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26151)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_a027cc20a641bf6a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher-ed25519.h:89 (monocypher: crypto_sha512_final)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-89) · [Адаптер LMX: crypto.lm2:26151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26151)

- [`crypto\crypto_sha512_hmac`](../../docs/core_catalog/bindings/crypto.lm2#L26674)

  **Форма вызова [`crypto_sha512_hmac`](../../docs/core_catalog/bindings/crypto.lm2#L26674):**

  ```lm2
  crypto\monocypher\crypto_sha512_hmac(input_hmac input_key input_key_size input_message input_message_size)
  ```

  **Реализация C:** [monocypher-ed25519.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=ru#line-354)

  Источник: [monocypher-ed25519.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-100) · [Адаптер LMX: crypto.lm2:26661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26661)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_cf86fd4fb260b8f1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher-ed25519.h:100 (monocypher: crypto_sha512_hmac)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-100) · [Адаптер LMX: crypto.lm2:26661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26661)

- [`crypto\crypto_sha512_hmac_final`](../../docs/core_catalog/bindings/crypto.lm2#L26195)

  **Форма вызова [`crypto_sha512_hmac_final`](../../docs/core_catalog/bindings/crypto.lm2#L26195):**

  ```lm2
  crypto\monocypher\crypto_sha512_hmac_final(input_ctx input_hmac)
  ```

  **Реализация C:** [monocypher-ed25519.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=ru#line-338)

  Источник: [monocypher-ed25519.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-99) · [Адаптер LMX: crypto.lm2:26189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26189)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_05e5221c2744eeae).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher-ed25519.h:99 (monocypher: crypto_sha512_hmac_final)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-99) · [Адаптер LMX: crypto.lm2:26189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26189)

- [`crypto\crypto_sha512_hmac_init`](../../docs/core_catalog/bindings/crypto.lm2#L26171)

  **Форма вызова [`crypto_sha512_hmac_init`](../../docs/core_catalog/bindings/crypto.lm2#L26171):**

  ```lm2
  crypto\monocypher\crypto_sha512_hmac_init(input_ctx input_key input_key_size)
  ```

  **Реализация C:** [monocypher-ed25519.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=ru#line-315)

  Источник: [monocypher-ed25519.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-95) · [Адаптер LMX: crypto.lm2:26163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26163)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_0feee801d7e96315).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher-ed25519.h:95 (monocypher: crypto_sha512_hmac_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-95) · [Адаптер LMX: crypto.lm2:26163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26163)

- [`crypto\crypto_sha512_hmac_update`](../../docs/core_catalog/bindings/crypto.lm2#L26184)

  **Форма вызова [`crypto_sha512_hmac_update`](../../docs/core_catalog/bindings/crypto.lm2#L26184):**

  ```lm2
  crypto\monocypher\crypto_sha512_hmac_update(input_ctx input_message input_message_size)
  ```

  **Реализация C:** [monocypher-ed25519.c:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=ru#line-332)

  Источник: [monocypher-ed25519.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-97) · [Адаптер LMX: crypto.lm2:26175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26175)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_9d7fec1b59857b41).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HMAC](https://ru.wikipedia.org/wiki/HMAC) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher-ed25519.h:97 (monocypher: crypto_sha512_hmac_update)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-97) · [Адаптер LMX: crypto.lm2:26175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26175)

- [`crypto\crypto_sha512_init`](../../docs/core_catalog/bindings/crypto.lm2#L26705)

  SHA 512 -------

  **Форма вызова [`crypto_sha512_init`](../../docs/core_catalog/bindings/crypto.lm2#L26705):**

  ```lm2
  crypto\monocypher\crypto_sha512_init(input_ctx)
  ```

  **Реализация C:** [monocypher-ed25519.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=ru#line-196)

  Источник: [monocypher-ed25519.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-84) · [Адаптер LMX: crypto.lm2:26699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26699) · [monocypher-ed25519.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-86) · [Адаптер LMX: crypto.lm2:26699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26699)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_485f062d722ec821).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher-ed25519.h:86 (monocypher: crypto_sha512_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-86) · [Адаптер LMX: crypto.lm2:26699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26699)

- [`crypto\crypto_sha512_update`](../../docs/core_catalog/bindings/crypto.lm2#L26146)

  **Форма вызова [`crypto_sha512_update`](../../docs/core_catalog/bindings/crypto.lm2#L26146):**

  ```lm2
  crypto\monocypher\crypto_sha512_update(input_ctx input_message input_message_size)
  ```

  **Реализация C:** [monocypher-ed25519.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=ru#line-212)

  Источник: [monocypher-ed25519.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-87) · [Адаптер LMX: crypto.lm2:26136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26136)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_6533ea3b35cd76ef).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher-ed25519.h:87 (monocypher: crypto_sha512_update)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-87) · [Адаптер LMX: crypto.lm2:26136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26136)

- [`crypto\crypto_x25519_to_eddsa`](../../docs/core_catalog/bindings/crypto.lm2#L26460)

  Преобразование в EdDSA

  **Форма вызова [`crypto_x25519_to_eddsa`](../../docs/core_catalog/bindings/crypto.lm2#L26460):**

  ```lm2
  crypto\monocypher\crypto_x25519_to_eddsa(input_eddsa input_x25519)
  ```

  **Реализация C:** [monocypher.c:2389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2389)

  Источник: [monocypher.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-198) · [Адаптер LMX: crypto.lm2:26453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26453) · [monocypher.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-199) · [Адаптер LMX: crypto.lm2:26453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26453)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_5ded4ce4c812af2e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: EdDSA](https://ru.wikipedia.org/wiki/EdDSA) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:199 (monocypher: crypto_x25519_to_eddsa)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-199) · [Адаптер LMX: crypto.lm2:26453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26453)

- [`crypto\mbedtls_lms_calculate_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L17845)

  Эта function вычисляет public key LMS из context LMS, который уже содержит private key.

  **Результат:** `0` об успехе.
  Ненулевой error code при сбое.

  **Форма вызова [`mbedtls_lms_calculate_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L17845):**

  ```lm2
  crypto\mbedtls\mbedtls_lms_calculate_public_key(input_ctx input_priv_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Перед вызовом этой function context должен быть инициализирован и содержать private key.

  </details>

  **Реализация C:** [lms.c:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Flms.c&lang=ru#line-654)

  Источник: [lms.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Flms.h&lang=ru#line-371) · [Адаптер LMX: crypto.lm2:17835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17835) · [lms.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Flms.h&lang=ru#line-389) · [Адаптер LMX: crypto.lm2:17835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17835)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b8b4c0116dbc9f6c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_lms_export_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L13683)

  Эта function экспортирует public key LMS из открытого context LMS, который уже содержит public key.

  **Результат:** `0` об успехе.
  Ненулевой error code при сбое.

  **Форма вызова [`mbedtls_lms_export_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L13683):**

  ```lm2
  crypto\mbedtls\mbedtls_lms_export_public_key(input_ctx input_key input_key_size input_key_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Перед вызовом этой function context должен быть инициализирован и содержать public key.

  Примечание. Подробную информацию о кодировке этого public key см. в IETF RFC8554 .

  </details>

  **Реализация C:** [lms.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Flms.c&lang=ru#line-276)

  Источник: [lms.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Flms.h&lang=ru#line-273) · [Адаптер LMX: crypto.lm2:13669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13669) · [lms.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Flms.h&lang=ru#line-296) · [Адаптер LMX: crypto.lm2:13669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13669)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7e6cdaf59064ac3f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_lms_generate_private_key`](../../docs/core_catalog/bindings/crypto.lm2#L17786)

  Эта function генерирует private key LMS и сохраняет его в частном context LMS.

  **Результат:** `0` об успехе.
  Ненулевой error code при сбое.

  **Форма вызова [`mbedtls_lms_generate_private_key`](../../docs/core_catalog/bindings/crypto.lm2#L17786):**

  ```lm2
  crypto\mbedtls\mbedtls_lms_generate_private_key(input_ctx input_type input_otstype input_f_rng input_p_rng input_seed input_seed_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: эта function **не предназначена для использования в рабочей среде** из-за еще нерешенных проблем с обработкой ключей с отслеживанием состояния. API для этой function может значительно измениться в будущих версиях.

  Примечание. Начальное число должно иметь не менее 256 bit энтропии.

  </details>

  **Реализация C:** [lms.c:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Flms.c&lang=ru#line-571)

  Источник: [lms.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Flms.h&lang=ru#line-340) · [Адаптер LMX: crypto.lm2:17767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17767) · [lms.h:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Flms.h&lang=ru#line-364) · [Адаптер LMX: crypto.lm2:17767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17767)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_25c5ee8003093d28).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_lms_import_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L17830)

  Эта function импортирует public key LMS в открытый context LMS.

  **Результат:** `0` об успехе.
  Ненулевой error code при сбое.

  **Форма вызова [`mbedtls_lms_import_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L17830):**

  ```lm2
  crypto\mbedtls\mbedtls_lms_import_public_key(input_ctx input_key input_key_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Перед вызовом этой function context должен быть инициализирован.

  Примечание. Подробную информацию о кодировке этого public key см. в IETF RFC8554 .

  </details>

  **Реализация C:** [lms.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Flms.c&lang=ru#line-242)

  Источник: [lms.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Flms.h&lang=ru#line-251) · [Адаптер LMX: crypto.lm2:17818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17818) · [lms.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Flms.h&lang=ru#line-270) · [Адаптер LMX: crypto.lm2:17818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17818)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_1dc953e8d87dd72f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_lms_private_free`](../../docs/core_catalog/bindings/crypto.lm2#L23645)

  Эта function деинициализирует частный context LMS.

  **Форма вызова [`mbedtls_lms_private_free`](../../docs/core_catalog/bindings/crypto.lm2#L23645):**

  ```lm2
  crypto\mbedtls\mbedtls_lms_private_free(input_ctx)
  ```

  **Реализация C:** [lms.c:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Flms.c&lang=ru#line-542)

  Источник: [lms.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Flms.h&lang=ru#line-332) · [Адаптер LMX: crypto.lm2:23640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23640) · [lms.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Flms.h&lang=ru#line-338) · [Адаптер LMX: crypto.lm2:23640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23640)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_77b463137e368745).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_lms_private_init`](../../docs/core_catalog/bindings/crypto.lm2#L23651)

  Эта function инициализирует частный context LMS.

  **Форма вызова [`mbedtls_lms_private_init`](../../docs/core_catalog/bindings/crypto.lm2#L23651):**

  ```lm2
  crypto\mbedtls\mbedtls_lms_private_init(input_ctx)
  ```

  **Реализация C:** [lms.c:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Flms.c&lang=ru#line-537)

  Источник: [lms.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Flms.h&lang=ru#line-325) · [Адаптер LMX: crypto.lm2:23640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23640) · [lms.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Flms.h&lang=ru#line-330) · [Адаптер LMX: crypto.lm2:23640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23640)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_1a5997beae8ef7a3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_lms_public_free`](../../docs/core_catalog/bindings/crypto.lm2#L23661)

  Эта function деинициализирует публичный context LMS.

  **Форма вызова [`mbedtls_lms_public_free`](../../docs/core_catalog/bindings/crypto.lm2#L23661):**

  ```lm2
  crypto\mbedtls\mbedtls_lms_public_free(input_ctx)
  ```

  **Реализация C:** [lms.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Flms.c&lang=ru#line-233)

  Источник: [lms.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Flms.h&lang=ru#line-243) · [Адаптер LMX: crypto.lm2:23656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23656) · [lms.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Flms.h&lang=ru#line-249) · [Адаптер LMX: crypto.lm2:23656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23656)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b8ea7de770932be1).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_lms_public_init`](../../docs/core_catalog/bindings/crypto.lm2#L23667)

  Эта function инициализирует публичный context LMS.

  **Форма вызова [`mbedtls_lms_public_init`](../../docs/core_catalog/bindings/crypto.lm2#L23667):**

  ```lm2
  crypto\mbedtls\mbedtls_lms_public_init(input_ctx)
  ```

  **Реализация C:** [lms.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Flms.c&lang=ru#line-228)

  Источник: [lms.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Flms.h&lang=ru#line-235) · [Адаптер LMX: crypto.lm2:23656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23656) · [lms.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Flms.h&lang=ru#line-241) · [Адаптер LMX: crypto.lm2:23656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23656)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f36194e9291824a1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_lms_sign`](../../docs/core_catalog/bindings/crypto.lm2#L17813)

  Эта function создает подпись LMS, используя context LMS, который содержит неиспользуемые private key.

  **Результат:** `0` об успехе.
  Ненулевой error code при сбое.

  **Форма вызова [`mbedtls_lms_sign`](../../docs/core_catalog/bindings/crypto.lm2#L17813):**

  ```lm2
  crypto\mbedtls\mbedtls_lms_sign(input_ctx input_f_rng input_p_rng input_msg input_msg_size input_sig input_sig_size input_sig_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: эта function **не предназначена для использования в рабочей среде** из-за еще нерешенных проблем с обработкой ключей с отслеживанием состояния. API для этой function может значительно измениться в будущих версиях.

  Примечание. Перед вызовом этой function context должен быть инициализирован и содержать private key.

  Примечание. Каждый из private key LMOTS внутри private key LMS можно использовать только один раз. Если их использовать повторно, злоумышленники смогут подделать подписи с помощью этого ключа. Все это обрабатывается прозрачно, но важно не выполнять операции копирования в context LMS, содержащих материал private key.

  </details>

  **Реализация C:** [lms.c:704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Flms.c&lang=ru#line-704)

  Источник: [lms.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Flms.h&lang=ru#line-392) · [Адаптер LMX: crypto.lm2:17791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17791) · [lms.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Flms.h&lang=ru#line-429) · [Адаптер LMX: crypto.lm2:17791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17791)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_edd338d36a379db5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_lms_verify`](../../docs/core_catalog/bindings/crypto.lm2#L13664)

  Эта function проверяет подпись LMS, используя context LMS, содержащий public key.

  **Результат:** `0` при успешной проверке.
  Ненулевой error code при сбое.

  **Форма вызова [`mbedtls_lms_verify`](../../docs/core_catalog/bindings/crypto.lm2#L13664):**

  ```lm2
  crypto\mbedtls\mbedtls_lms_verify(input_ctx input_msg input_msg_size input_sig input_sig_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Перед вызовом этой function context должен быть инициализирован и содержать public key (путем импорта или генерации).

  </details>

  **Реализация C:** [lms.c:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Flms.c&lang=ru#line-304)

  Источник: [lms.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Flms.h&lang=ru#line-300) · [Адаптер LMX: crypto.lm2:13648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13648) · [lms.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Flms.h&lang=ru#line-320) · [Адаптер LMX: crypto.lm2:13648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13648)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_20a46d5fbf27924b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_safe_cond_assign`](../../docs/core_catalog/bindings/crypto.lm2#L18338)

  Выполните безопасное условное копирование MPI, которое не покажет, было ли условие истинным или нет.

  **Результат:** `0` в случае успеха.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED, если не удалось выделить memory.
  Еще один отрицательный error code при других видах сбоев.

  **Форма вызова [`mbedtls_mpi_safe_cond_assign`](../../docs/core_catalog/bindings/crypto.lm2#L18338):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_safe_cond_assign(input_X input_Y input_assign)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Эта function эквивалентна `if( assign ) mbedtls_mpi_copy( X, Y );`, за исключением того, что она позволяет избежать утечки любой информации о том, было ли выполнено присвоение или нет (приведенный выше код может привести к утечке информации посредством прогнозирования ветвей и/или анализа шаблонов доступа к memory).

  предупреждение: если `assign` не является ни 0, ни 1, результат этой function неопределенен, и результирующее значение в `X` может не быть ни исходным значением, ни значением в `Y.`.

  </details>

  Источник: [bignum.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=ru#line-316) · [Адаптер LMX: crypto.lm2:18325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18325) · [bignum.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=ru#line-344) · [Адаптер LMX: crypto.lm2:18325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18325)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f9591b3d5804a1a8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_sign`](../../docs/core_catalog/bindings/crypto.lm2#L18885)

  Сделайте подпись, включая дополнения, если это необходимо.

  **Результат:** 0 в случае успеха или конкретный error code.

  **Форма вызова [`mbedtls_pk_sign`](../../docs/core_catalog/bindings/crypto.lm2#L18885):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_sign(input_ctx input_md_alg input_hash input_hash_len input_sig input_sig_size input_sig_len input_f_rng input_p_rng)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Для ключей type #MBEDTLS_PK_RSA алгоритмом подписи является либо PKCS#1 v1.5, либо PSS (с использованием максимально возможной длины соли вплоть до длины хеша), в зависимости от режима заполнения в базовом context RSA. Для object pk, созданного путем анализа, по умолчанию это PKCS#1 v1.5. Используйте mbedtls_pk_sign_ext(), чтобы явно выбрать другой алгоритм.

  примечание: для RSA, md_alg  может быть MBEDTLS_MD_NONE, если hash_len != 0.
  Для ECDSA, md_alg  никогда не может быть MBEDTLS_MD_NONE.

  </details>

  **Реализация C:** [pk.c:1382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-1382)

  Источник: [pk.h:820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-820) · [Адаптер LMX: crypto.lm2:18860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18860) · [pk.h:852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-852) · [Адаптер LMX: crypto.lm2:18860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18860)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ce172ca14aa133e4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_sign_ext`](../../docs/core_catalog/bindings/crypto.lm2#L12134)

  Создать подпись с учетом type подписи.

  **Результат:** 0 в случае успеха или конкретный error code.

  **Форма вызова [`mbedtls_pk_sign_ext`](../../docs/core_catalog/bindings/crypto.lm2#L12134):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_sign_ext(input_pk_type input_ctx input_md_alg input_hash input_hash_len input_sig input_sig_size input_sig_len input_f_rng input_p_rng)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Если `pk_type` имеет значение #MBEDTLS_PK_RSASSA_PSS, см. #PSA_ALG_RSA_PSS для описания используемых параметров PSS.

  примечание: для RSA, md_alg  может быть MBEDTLS_MD_NONE, если hash_len != 0.
  Для ECDSA, md_alg  никогда не может быть MBEDTLS_MD_NONE.

  </details>

  **Реализация C:** [pk.c:1395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-1395)

  Источник: [pk.h:857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-857) · [Адаптер LMX: crypto.lm2:12107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12107) · [pk.h:886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-886) · [Адаптер LMX: crypto.lm2:12107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12107)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0bf3a46353a49e4c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_sign_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L18855)

  Перезапускаемая версия `mbedtls_pk_sign`()

  **Результат:** См. `mbedtls_pk_sign`().
  #MBEDTLS_ERR_ECP_IN_PROGRESS, если достигнуто максимальное количество операций: см. `mbedtls_ecp_set_max_ops`().

  **Форма вызова [`mbedtls_pk_sign_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L18855):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_sign_restartable(input_ctx input_md_alg input_hash input_hash_len input_sig input_sig_size input_sig_len input_f_rng input_p_rng input_rs_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mbedtls_ecp_set_max_ops() для уменьшения блокировки операций ECC. Для RSA то же, что и `mbedtls_pk_sign`().

  примечание: выполняет ту же работу, что и `mbedtls_pk_sign`(), но может вернуться раньше и перезапуститься в соответствии с ограничением, установленным с помощью

  </details>

  **Реализация C:** [pk.c:1328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=ru#line-1328)

  Источник: [pk.h:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-894) · [Адаптер LMX: crypto.lm2:18827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18827) · [pk.h:923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=ru#line-923) · [Адаптер LMX: crypto.lm2:18827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18827)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b8a45646325302d2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pkcs7_signed_data_verify`](../../docs/core_catalog/bindings/crypto.lm2#L18955)

  Проверка подписи PKCS #7 по сертификату, предоставленному вызывающим абонентом.

  **Результат:** 0, если подпись проверена, или отрицательный error code в случае сбоя.

  **Форма вызова [`mbedtls_pkcs7_signed_data_verify`](../../docs/core_catalog/bindings/crypto.lm2#L18955):**

  ```lm2
  crypto\mbedtls\mbedtls_pkcs7_signed_data_verify(input_pkcs7 input_cert input_data input_datalen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Для каждого подписывающего лица в structure PKCS эта function вычисляет подпись на основе предоставленных данных, используя предоставленный сертификат и тот же алгоритм дайджеста, указанный подписывающим лицом. Затем он сравнивает эту подпись с подписью подписывающего лица; проверка успешна, если какое-либо сравнение совпадает.

  Эта function не использует сертификаты, хранящиеся в самой structure PKCS #7, и не проверяет, подписан ли сертификат доверенным центром сертификации.

  Примечание. Эта function внутренне вычисляет хэш предоставленных простых данных для проверки подписи.

  Примечание. Информацию об ограничениях поддерживаемых алгоритмов хеширования см. в примечании вверху этого документа.

  </details>

  **Реализация C:** [pkcs7.c:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkcs7.c&lang=ru#line-736)

  Источник: [pkcs7.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpkcs7.h&lang=ru#line-176) · [Адаптер LMX: crypto.lm2:18942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18942) · [pkcs7.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpkcs7.h&lang=ru#line-204) · [Адаптер LMX: crypto.lm2:18942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18942)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b646b5b8b994f287).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pkcs7_signed_hash_verify`](../../docs/core_catalog/bindings/crypto.lm2#L18972)

  Проверка подписи PKCS #7 по сертификату, предоставленному вызывающим абонентом.

  **Результат:** 0, если подпись проверена, или отрицательный error code в случае сбоя.

  **Форма вызова [`mbedtls_pkcs7_signed_hash_verify`](../../docs/core_catalog/bindings/crypto.lm2#L18972):**

  ```lm2
  crypto\mbedtls\mbedtls_pkcs7_signed_hash_verify(input_pkcs7 input_cert input_hash input_hashlen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Для каждого подписывающего лица в structure PKCS эта function проверяет подпись по предоставленному хешу, используя предоставленный сертификат и тот же алгоритм дайджеста, указанный подписывающим лицом. Проверка успешна, если какая-либо подпись верна.

  Эта function не использует сертификаты, хранящиеся в самой structure PKCS #7, и не проверяет, подписан ли сертификат доверенным центром сертификации.

  Примечание. Эта function отличается от mbedtls_pkcs7_signed_data_verify() тем, что ей напрямую передается хэш данных.

  Примечание. Информацию об ограничениях поддерживаемых алгоритмов хеширования см. в примечании вверху этого документа.

  </details>

  **Реализация C:** [pkcs7.c:747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkcs7.c&lang=ru#line-747)

  Источник: [pkcs7.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpkcs7.h&lang=ru#line-209) · [Адаптер LMX: crypto.lm2:18959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18959) · [pkcs7.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpkcs7.h&lang=ru#line-236) · [Адаптер LMX: crypto.lm2:18959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18959)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_165ef04735ac06a9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_pkcs1_sign`](../../docs/core_catalog/bindings/crypto.lm2#L19404)

  Эта function выполняет частную операцию RSA для подписания дайджеста сообщения с помощью PKCS#1.

  **Результат:** `0`, если операция подписи прошла успешно.
  error code `MBEDTLS_ERR_RSA_XXX` при сбое.

  **Форма вызова [`mbedtls_rsa_pkcs1_sign`](../../docs/core_catalog/bindings/crypto.lm2#L19404):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_pkcs1_sign(input_ctx input_f_rng input_p_rng input_md_alg input_hashlen input_hash input_sig)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это общая оболочка для выполнения подписи PKCS#1.

  md_alg и `hash_id.`

  Примечание. Размер buffer `sig` должен быть равен размеру `ctx`->N. Например, 128 byte, если используется RSA-1024 .

  примечание: для кодировки PKCS#1 v2.1 подробности см. в комментариях к mbedtls_rsa_rsassa_pss_sign().

  </details>

  **Реализация C:** [rsa.c:2551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-2551)

  Источник: [rsa.h:823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=ru#line-823) · [Адаптер LMX: crypto.lm2:19379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19379) · [rsa.h:857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=ru#line-857) · [Адаптер LMX: crypto.lm2:19379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19379)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3b0e3359c402079f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_rsassa_pkcs1_v15_sign`](../../docs/core_catalog/bindings/crypto.lm2#L19424)

  Эта function выполняет операцию подписи PKCS#1 v1.5 (RSASSA-PKCS1-v1_5-SIGN).

  **Результат:** `0`, если операция подписи прошла успешно.
  error code `MBEDTLS_ERR_RSA_XXX` при сбое.

  **Форма вызова [`mbedtls_rsa_rsassa_pkcs1_v15_sign`](../../docs/core_catalog/bindings/crypto.lm2#L19424):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_rsassa_pkcs1_v15_sign(input_ctx input_f_rng input_p_rng input_md_alg input_hashlen input_hash input_sig)
  ```

  **Реализация C:** [rsa.c:2482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-2482)

  Источник: [rsa.h:865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=ru#line-865) · [Адаптер LMX: crypto.lm2:19379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19379) · [rsa.h:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=ru#line-889) · [Адаптер LMX: crypto.lm2:19379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19379)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_77c46faeda6c458b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_rsassa_pss_sign`](../../docs/core_catalog/bindings/crypto.lm2#L19443)

  Эта function выполняет операцию подписи PKCS#1 v2.1 PSS  (RSASSA-PSS-SIGN).

  **Результат:** `0`, если операция подписи прошла успешно.
  error code `MBEDTLS_ERR_RSA_XXX` при сбое.

  **Форма вызова [`mbedtls_rsa_rsassa_pss_sign`](../../docs/core_catalog/bindings/crypto.lm2#L19443):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_rsassa_pss_sign(input_ctx input_f_rng input_p_rng input_md_alg input_hashlen input_hash input_sig)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. `hash_id`, установленный в `ctx` путем вызова mbedtls_rsa_set_padding(), выбирает хэш, используемый для операции кодирования и для function генерации mask (MGF1). Более подробную информацию об операции кодирования и function генерации mask можно найти в RFC-3447: Cryptography Standards (PKCS) #1 v2.1: RSA Cryptography Specs.

  Примечание. Эта function всегда использует максимально возможный размер соли, вплоть до длины хеша payload. Этот выбор размера соли соответствует FIPS 186-4 §5.5 (e) и RFC 8017 (PKCS#1 v2.2) §9.1.1 step 3. Кроме того, эта function обеспечивает минимальный размер соли, который равен размеру хеша минус 2 byte. Если этот минимальный размер слишком велик, учитывая размер ключа (размер соли плюс размер хеша плюс byte 2 не должны превышать размер ключа в byte), эта function возвращает
  #MBEDTLS_ERR_RSA_BAD_INPUT_DATA.

  </details>

  **Реализация C:** [rsa.c:2329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-2329)

  Источник: [rsa.h:950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=ru#line-950) · [Адаптер LMX: crypto.lm2:19379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19379) · [rsa.h:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=ru#line-991) · [Адаптер LMX: crypto.lm2:19379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19379)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8760e18315731946).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: RSA](https://ru.wikipedia.org/wiki/RSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_rsassa_pss_sign_ext`](../../docs/core_catalog/bindings/crypto.lm2#L19477)

  Эта function выполняет операцию подписи PKCS#1 v2.1 PSS  (RSASSA-PSS-SIGN).

  **Результат:** `0`, если операция подписи прошла успешно.
  error code `MBEDTLS_ERR_RSA_XXX` при сбое.

  **Форма вызова [`mbedtls_rsa_rsassa_pss_sign_ext`](../../docs/core_catalog/bindings/crypto.lm2#L19477):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_rsassa_pss_sign_ext(input_ctx input_f_rng input_p_rng input_md_alg input_hashlen input_hash input_saltlen input_sig)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. `hash_id`, установленный в `ctx` путем вызова mbedtls_rsa_set_padding(), выбирает хэш, используемый для операции кодирования и для function генерации mask (MGF1). Дополнительные сведения об операции кодирования и function генерации mask см. в RFC-3447: Cryptography Standards (PKCS) #1 v2.1: RSA Cryptography Specs.

  Примечание. Эта function обеспечивает соответствие предоставленной длины соли FIPS 186-4 §5.5 (e) и RFC 8017 (PKCS#1 v2.2) §9.1.1
  step 3. Ограничение состоит в том, что длина хеша плюс длина соли плюс byte 2 не должны превышать длину ключа. Если это ограничение не соблюдается, эта function возвращает
  #MBEDTLS_ERR_RSA_BAD_INPUT_DATA.

  </details>

  **Реализация C:** [rsa.c:2313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=ru#line-2313)

  Источник: [rsa.h:898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=ru#line-898) · [Адаптер LMX: crypto.lm2:19448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19448) · [rsa.h:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=ru#line-941) · [Адаптер LMX: crypto.lm2:19448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-19448)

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

- [`crypto\mbedtls_ecdsa_can_do`](../../docs/core_catalog/bindings/crypto.lm2#L10741)

  Эта function проверяет, может ли данная группа использоваться для ECDSA.

  **Результат:** `1`, если группу можно использовать, `0` в противном случае.

  **Форма вызова [`mbedtls_ecdsa_can_do`](../../docs/core_catalog/bindings/crypto.lm2#L10741):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_can_do(input_gid)
  ```

  <a id="worked-capi_0b17f78b1f5992b4"></a>
  **Пример на LMX · `mbedtls_ecdsa_can_do`**

  Сверим ответ `mbedtls_ecdsa_can_do` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed := crypto\mbedtls\mbedtls_ecdsa_can_do(gid)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [ecdsa.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=ru#line-226)

  Источник: [ecdsa.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdsa.h&lang=ru#line-115) · [Адаптер LMX: crypto.lm2:10727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10727) · [ecdsa.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdsa.h&lang=ru#line-123) · [Адаптер LMX: crypto.lm2:10727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10727)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0b17f78b1f5992b4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ECDSA](https://ru.wikipedia.org/wiki/ECDSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdsa_der_to_raw`](../../docs/core_catalog/bindings/crypto.lm2#L21840)

  Преобразуйте подпись ECDSA из format DER ASN.1  в необработанный format.

  **Результат:** 0 в случае успеха.
  #MBEDTLS_ERR_ASN1_BUF_TOO_SMALL, если `raw_size` слишком мал или если `bits` больше наибольшей поддерживаемой кривой.
  #MBEDTLS_ERR_ASN1_INVALID_DATA, если данные в error code `MBEDTLS_ERR_ASN1_xxx`, если

  **Форма вызова [`mbedtls_ecdsa_der_to_raw`](../../docs/core_catalog/bindings/crypto.lm2#L21840):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_der_to_raw(input_bits input_der input_der_len input_raw input_raw_size input_raw_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  der несовместим с `bits.` der имеет неверный формат.

  </details>

  **Реализация C:** [psa_util.c:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_util.c&lang=ru#line-556)

  Источник: [psa_util.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpsa_util.h&lang=ru#line-178) · [Адаптер LMX: crypto.lm2:21819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21819) · [psa_util.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpsa_util.h&lang=ru#line-200) · [Адаптер LMX: crypto.lm2:21819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21819)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_db77b32522c81716).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ECDSA](https://ru.wikipedia.org/wiki/ECDSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdsa_free`](../../docs/core_catalog/bindings/crypto.lm2#L23475)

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

  Лицензия примера — Apache-2.0.

  **Форма вызова [`mbedtls_ecdsa_free`](../../docs/core_catalog/bindings/crypto.lm2#L23475):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_free(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Свободный context

  </details>

  **Реализация C:** [ecdsa.c:807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=ru#line-807)

  Источник: [ecdsa.c:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=ru#line-804) · [ecdsa.h:642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdsa.h&lang=ru#line-642) · [Адаптер LMX: crypto.lm2:23469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23469)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8f853deb2e8076cf).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: ECDSA](https://ru.wikipedia.org/wiki/ECDSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdsa_from_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L16761)

  Эта function устанавливает context ECDSA из key pair EC.

  **Результат:** `0` об успехе.
  Код `MBEDTLS_ERR_ECP_XXX` в случае сбоя.

  **Форма вызова [`mbedtls_ecdsa_from_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L16761):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_from_keypair(input_ctx input_key)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установить context из mbedtls_ecp_keypair

  см.: ecp.h

  </details>

  **Реализация C:** [ecdsa.c:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=ru#line-784)

  Источник: [ecdsa.c:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=ru#line-781) · [ecdsa.h:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdsa.h&lang=ru#line-616) · [Адаптер LMX: crypto.lm2:16750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16750)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_a1adb12e3ba678f7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ECDSA](https://ru.wikipedia.org/wiki/ECDSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdsa_genkey`](../../docs/core_catalog/bindings/crypto.lm2#L16674)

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

  Лицензия примера — Apache-2.0.

  **Форма вызова [`mbedtls_ecdsa_genkey`](../../docs/core_catalog/bindings/crypto.lm2#L16674):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_genkey(input_ctx input_gid input_f_rng input_p_rng)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Макросы MBEDTLS_ECP_DP_XXX в зависимости от конфигурации.
  NULL, если `f_rng` не требует argument context.

  см.: ecp.h

  </details>

  **Реализация C:** [ecdsa.c:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=ru#line-767)

  Источник: [ecdsa.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdsa.h&lang=ru#line-597) · [Адаптер LMX: crypto.lm2:16661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16661) · [ecdsa.h:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdsa.h&lang=ru#line-613) · [Адаптер LMX: crypto.lm2:16661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16661)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_141e1902bb439490).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ECDSA](https://ru.wikipedia.org/wiki/ECDSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdsa_init`](../../docs/core_catalog/bindings/crypto.lm2#L23481)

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

  Лицензия примера — Apache-2.0.

  **Форма вызова [`mbedtls_ecdsa_init`](../../docs/core_catalog/bindings/crypto.lm2#L23481):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_init(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Инициализировать context

  </details>

  **Реализация C:** [ecdsa.c:799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=ru#line-799)

  Источник: [ecdsa.c:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=ru#line-796) · [ecdsa.h:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdsa.h&lang=ru#line-634) · [Адаптер LMX: crypto.lm2:23469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23469)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0959a065d2bc5b94).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ECDSA](https://ru.wikipedia.org/wiki/ECDSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdsa_raw_to_der`](../../docs/core_catalog/bindings/crypto.lm2#L21867)

  Преобразуйте подпись ECDSA из необработанного format в format DER ASN.1 .

  **Результат:** 0 в случае успеха.
  #MBEDTLS_ERR_ASN1_BUF_TOO_SMALL, если `der_size` слишком мал или если `bits` больше наибольшей поддерживаемой кривой.
  #MBEDTLS_ERR_ASN1_INVALID_DATA, если одно из чисел в подписи — 0.

  **Форма вызова [`mbedtls_ecdsa_raw_to_der`](../../docs/core_catalog/bindings/crypto.lm2#L21867):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_raw_to_der(input_bits input_raw input_raw_len input_der input_der_size input_der_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Поведение не определено, если `der` имеет значение NULL, даже если `der_size` равно 0.

  </details>

  **Реализация C:** [psa_util.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_util.c&lang=ru#line-433)

  Источник: [psa_util.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpsa_util.h&lang=ru#line-146) · [Адаптер LMX: crypto.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21844) · [psa_util.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpsa_util.h&lang=ru#line-175) · [Адаптер LMX: crypto.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21844)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0a1fbed4e22ae1dd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ECDSA](https://ru.wikipedia.org/wiki/ECDSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdsa_read_signature`](../../docs/core_catalog/bindings/crypto.lm2#L16656)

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

  Лицензия примера — Apache-2.0.

  **Форма вызова [`mbedtls_ecdsa_read_signature`](../../docs/core_catalog/bindings/crypto.lm2#L16656):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_read_signature(input_ctx input_hash input_hlen input_sig input_slen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Прочтите и проверьте подпись

  Примечание. Если длина хеша сообщения больше, чем длина порядка группы, то хеш усекается, как определено в Стандартах для группы эффективной криптографии (SECG): SEC1 Elliptic Curve Cryptography, раздел 4.1.4, step 3.

  см.: ecp.h

  </details>

  **Реализация C:** [ecdsa.c:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=ru#line-694)

  Источник: [ecdsa.c:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=ru#line-691) · [ecdsa.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdsa.h&lang=ru#line-530) · [Адаптер LMX: crypto.lm2:16636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16636)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9c3c5b0aadc4e2ca).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ECDSA](https://ru.wikipedia.org/wiki/ECDSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdsa_read_signature_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L16631)

  Эта function считывает и проверяет подпись ECDSA с возможностью перезапуска.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_ECP_BAD_INPUT_DATA, если подпись недействительна.
  #MBEDTLS_ERR_ECP_SIG_LEN_MISMATCH, если в `sig` есть действительная подпись, но ее длина меньше `siglen.`.
  #MBEDTLS_ERR_ECP_IN_PROGRESS, если достигнуто максимальное количество операций: см. `mbedtls_ecp_set_max_ops`().
  Другой error code `MBEDTLS_ERR_ECP_XXX` или `MBEDTLS_ERR_MPI_XXX` при сбое по любой другой причине.

  **Форма вызова [`mbedtls_ecdsa_read_signature_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L16631):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_read_signature_restartable(input_ctx input_hash input_hlen input_sig input_slen input_rs_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Перезапускаемое чтение и проверка подписи

  см.: `mbedtls_ecdsa_read_signature`()

  Примечание. Эта function похожа на `mbedtls_ecdsa_read_signature`(), но она может завершить работу раньше и перезапуститься в соответствии с ограничением, установленным с помощью `mbedtls_ecp_set_max_ops`(), чтобы уменьшить блокировку.

  </details>

  **Реализация C:** [ecdsa.c:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=ru#line-705)

  Источник: [ecdsa.c:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=ru#line-702) · [ecdsa.h:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdsa.h&lang=ru#line-561) · [Адаптер LMX: crypto.lm2:16607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16607)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_efa19559292f285b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ECDSA](https://ru.wikipedia.org/wiki/ECDSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdsa_restart_free`](../../docs/core_catalog/bindings/crypto.lm2#L23492)

  Освободите компоненты context перезапуска.

  **Форма вызова [`mbedtls_ecdsa_restart_free`](../../docs/core_catalog/bindings/crypto.lm2#L23492):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_restart_free(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Освободите компоненты context перезапуска.

  </details>

  **Реализация C:** [ecdsa.c:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=ru#line-834)

  Источник: [ecdsa.c:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=ru#line-831) · [ecdsa.h:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdsa.h&lang=ru#line-660) · [Адаптер LMX: crypto.lm2:23486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23486)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d54335d9d5f6c8a7).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: ECDSA](https://ru.wikipedia.org/wiki/ECDSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdsa_restart_init`](../../docs/core_catalog/bindings/crypto.lm2#L23498)

  Инициализируйте context перезапуска.

  **Форма вызова [`mbedtls_ecdsa_restart_init`](../../docs/core_catalog/bindings/crypto.lm2#L23498):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_restart_init(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Инициализировать context перезапуска

  </details>

  **Реализация C:** [ecdsa.c:820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=ru#line-820)

  Источник: [ecdsa.c:817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=ru#line-817) · [ecdsa.h:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdsa.h&lang=ru#line-652) · [Адаптер LMX: crypto.lm2:23486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23486)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6e75b8ceb002aafd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ECDSA](https://ru.wikipedia.org/wiki/ECDSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdsa_sign`](../../docs/core_catalog/bindings/crypto.lm2#L17277)

  Эта function вычисляет подпись ECDSA ранее хешированного сообщения.

  **Результат:** `0` об успехе.
  error code `MBEDTLS_ERR_ECP_XXX` или `MBEDTLS_MPI_XXX` при сбое.

  **Форма вызова [`mbedtls_ecdsa_sign`](../../docs/core_catalog/bindings/crypto.lm2#L17277):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_sign(input_grp input_r input_s input_d input_buf input_blen input_f_rng input_p_rng)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  блен равен нулю.
  NULL, если `f_rng` не требует parameter context.

  примечание: обычно предпочтительнее детерминированная версия, реализованная в mbedtls_ecdsa_sign_det_ext().

  Примечание. Если длина хэша сообщения больше, чем длина порядка группы, то хэш усекается, как определено в Стандартах для группы эффективной криптографии (SECG): SEC1 Эллиптическая кривая криптография, раздел 4.1.3, step 5.

  см.: ecp.h

  </details>

  **Реализация C:** [ecdsa.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=ru#line-371)

  Источник: [ecdsa.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdsa.h&lang=ru#line-125) · [Адаптер LMX: crypto.lm2:17253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17253) · [ecdsa.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdsa.h&lang=ru#line-162) · [Адаптер LMX: crypto.lm2:17253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17253)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_70bab30f4955b1d8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ECDSA](https://ru.wikipedia.org/wiki/ECDSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdsa_sign_det_ext`](../../docs/core_catalog/bindings/crypto.lm2#L17248)

  Эта function вычисляет подпись ECDSA ранее хешированного сообщения, детерминированной версии.

  **Результат:** `0` об успехе.
  error code `MBEDTLS_ERR_ECP_XXX` или `MBEDTLS_MPI_XXX` при сбое.

  **Форма вызова [`mbedtls_ecdsa_sign_det_ext`](../../docs/core_catalog/bindings/crypto.lm2#L17248):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_sign_det_ext(input_grp input_r input_s input_d input_buf input_blen input_md_alg input_f_rng_blind input_p_rng_blind)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Дополнительные сведения см. в разделах RFC-6979: Детерминированное использование алгоритма цифровой подписи (DSA) и алгоритма цифровой подписи на основе эллиптической кривой (ECDSA).

  блен равен нулю.
  NULL.

  Примечание. Если длина хеша сообщения больше, чем длина порядка группы, то хеш усекается, как определено в Стандартах для группы эффективной криптографии (SECG): SEC1 Elliptic Curve Cryptography, раздел 4.1.3, step 5.

  см.: ecp.h

  </details>

  **Реализация C:** [ecdsa.c:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=ru#line-461)

  Источник: [ecdsa.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdsa.h&lang=ru#line-167) · [Адаптер LMX: crypto.lm2:17221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17221) · [ecdsa.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdsa.h&lang=ru#line-207) · [Адаптер LMX: crypto.lm2:17221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17221)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_df5e2bc4f6055e11).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ECDSA](https://ru.wikipedia.org/wiki/ECDSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdsa_sign_det_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L17351)

  Эта function вычисляет подпись ECDSA ранее хешированного сообщения перезапускаемым способом.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_ECP_IN_PROGRESS, если достигнуто максимальное количество операций: см. \c mbedtls_ecp_set_max_ops().
  Другой error code `MBEDTLS_ERR_ECP_XXX`, \c MBEDTLS_ERR_MPI_XXX или `MBEDTLS_ERR_ASN1_XXX` при сбое.

  **Форма вызова [`mbedtls_ecdsa_sign_det_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L17351):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_sign_det_restartable(input_grp input_r input_s input_d input_buf input_blen input_md_alg input_f_rng_blind input_p_rng_blind input_rs_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mbedtls_ecp_set_max_ops() для уменьшения блокировки.

  блен равен нулю.
  NULL.
  NULL , если `f_rng_blind` не требует parameter context.

  примечание: эта function похожа на \c mbedtls_ecdsa_sign_det_ext(), но она может вернуться раньше и перезапуститься в соответствии с ограничением, установленным с помощью
  Примечание. Если длина хэша сообщения больше, чем длина порядка группы, то хэш усекается, как определено в Стандартах для группы эффективной криптографии (SECG): SEC1 Эллиптическая кривая криптография, раздел 4.1.3, step 5.

  см.: ecp.h

  </details>

  **Реализация C:** [ecdsa.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=ru#line-388)

  Источник: [ecdsa.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdsa.h&lang=ru#line-286) · [Адаптер LMX: crypto.lm2:17320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17320) · [ecdsa.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdsa.h&lang=ru#line-334) · [Адаптер LMX: crypto.lm2:17320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17320)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8410853f69de36e7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ECDSA](https://ru.wikipedia.org/wiki/ECDSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdsa_sign_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L17315)

  Эта function вычисляет подпись ECDSA ранее хешированного сообщения перезапускаемым способом.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_ECP_IN_PROGRESS, если достигнуто максимальное количество операций: см. \c mbedtls_ecp_set_max_ops().
  Другой error code `MBEDTLS_ERR_ECP_XXX`, \c MBEDTLS_ERR_MPI_XXX или `MBEDTLS_ERR_ASN1_XXX` при сбое.

  **Форма вызова [`mbedtls_ecdsa_sign_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L17315):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_sign_restartable(input_grp input_r input_s input_d input_buf input_blen input_f_rng input_p_rng input_f_rng_blind input_p_rng_blind input_rs_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  блен равен нулю.
  NULL, если `f_rng` не требует parameter context.
  NULL.
  NULL , если `f_rng` не требует parameter context.

  примечание: обычно предпочтительнее детерминированная версия, реализованная в mbedtls_ecdsa_sign_det_restartable().

  Примечание. Эта function похожа на `mbedtls_ecdsa_sign`(), но она может завершить работу раньше и перезапуститься в соответствии с ограничением, установленным с помощью `mbedtls_ecp_set_max_ops`(), чтобы уменьшить блокировку.

  Примечание. Если длина хэша сообщения превышает длину порядка группы, то хэш усекается, как определено в Стандартах для группы эффективной криптографии (SECG): SEC1 Эллиптическая кривая криптография, раздел 4.1.3, шаг 5.

  см.: ecp.h

  </details>

  **Реализация C:** [ecdsa.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=ru#line-244)

  Источник: [ecdsa.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdsa.h&lang=ru#line-216) · [Адаптер LMX: crypto.lm2:17282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17282) · [ecdsa.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdsa.h&lang=ru#line-271) · [Адаптер LMX: crypto.lm2:17282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17282)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e093ad92f6da291c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ECDSA](https://ru.wikipedia.org/wiki/ECDSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdsa_verify`](../../docs/core_catalog/bindings/crypto.lm2#L16946)

  Эта function проверяет подпись ECDSA ранее хешированного сообщения.

  **Результат:** `0` об успехе.
  error code `MBEDTLS_ERR_ECP_XXX` или `MBEDTLS_MPI_XXX` при сбое.

  **Форма вызова [`mbedtls_ecdsa_verify`](../../docs/core_catalog/bindings/crypto.lm2#L16946):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_verify(input_grp input_buf input_blen input_Q input_r input_s)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  блен равен нулю.

  Проверьте подпись ECDSA хешированного сообщения.

  Примечание. Если длина хеша сообщения больше, чем длина порядка группы, то хеш усекается, как определено в Стандартах для группы эффективной криптографии (SECG): SEC1 Elliptic Curve Cryptography, раздел 4.1.4, step 3.

  см.: ecp.h

  </details>

  **Реализация C:** [ecdsa.c:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=ru#line-587)

  Источник: [ecdsa.c:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=ru#line-584) · [ecdsa.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdsa.h&lang=ru#line-345) · [Адаптер LMX: crypto.lm2:16927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16927)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_aafd7febd64749d5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ECDSA](https://ru.wikipedia.org/wiki/ECDSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdsa_verify_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L16974)

  Эта function проверяет подпись ECDSA ранее хешированного сообщения перезапускаемым способом.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_ECP_IN_PROGRESS, если достигнуто максимальное количество операций: см. `mbedtls_ecp_set_max_ops`().
  error code `MBEDTLS_ERR_ECP_XXX` или `MBEDTLS_MPI_XXX` при сбое.

  **Форма вызова [`mbedtls_ecdsa_verify_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L16974):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_verify_restartable(input_grp input_buf input_blen input_Q input_r input_s input_rs_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  блен равен нулю.

  Проверьте подпись ECDSA хешированного сообщения (SEC1 4.1.4)
  Очевидно, что по сравнению с SEC1 4.1.3,  мы пропускаем шаг 2 (хеш-сообщение)

  Примечание. Если длина хеша сообщения больше, чем длина порядка группы, то хеш усекается, как определено в Стандартах для группы эффективной криптографии (SECG): SEC1 Elliptic Curve Cryptography, раздел 4.1.4, step 3.

  см.: ecp.h

  </details>

  **Реализация C:** [ecdsa.c:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=ru#line-479)

  Источник: [ecdsa.c:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=ru#line-475) · [ecdsa.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdsa.h&lang=ru#line-381) · [Адаптер LMX: crypto.lm2:16951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16951)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_2d9cc34047b48395).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ECDSA](https://ru.wikipedia.org/wiki/ECDSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdsa_write_signature`](../../docs/core_catalog/bindings/crypto.lm2#L16708)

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

  Лицензия примера — Apache-2.0.

  **Форма вызова [`mbedtls_ecdsa_write_signature`](../../docs/core_catalog/bindings/crypto.lm2#L16708):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_write_signature(input_ctx input_md_alg input_hash input_hlen input_sig input_sig_size input_slen input_f_rng input_p_rng)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  NULL, если `f_rng` равен `NULL` или не использует context.

  error code MBEDTLS_ERR_ASN1_XXX при сбое.

  предупреждение: использование одного и того же context в нескольких thread небезопасно.

  примечание: детерминированная версия используется, если
  #MBEDTLS_ECDSA_DETERMINISTIC определен. Дополнительные сведения см. в разделах RFC-6979: Детерминированное использование алгоритма цифровой подписи (DSA) и алгоритма цифровой подписи на основе эллиптической кривой (ECDSA).

  Примечание. Если длина хеша сообщения больше, чем длина порядка группы, то хеш усекается, как определено в Стандартах для группы эффективной криптографии (SECG): SEC1 Elliptic Curve Cryptography, раздел 4.1.3, step 5.

  см.: ecp.h

  </details>

  **Реализация C:** [ecdsa.c:679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=ru#line-679)

  Источник: [ecdsa.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdsa.h&lang=ru#line-425) · [Адаптер LMX: crypto.lm2:16679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16679) · [ecdsa.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdsa.h&lang=ru#line-474) · [Адаптер LMX: crypto.lm2:16679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16679)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_fb7b3ec2a8d82e19).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ECDSA](https://ru.wikipedia.org/wiki/ECDSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdsa_write_signature_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L16745)

  Эта function вычисляет подпись ECDSA и записывает ее в buffer с возможностью перезапуска.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_ECP_IN_PROGRESS, если достигнуто максимальное количество операций: см. `mbedtls_ecp_set_max_ops`().
  Еще один `MBEDTLS_ERR_ECP_XXX`, `MBEDTLS_ERR_MPI_XXX` or

  **Форма вызова [`mbedtls_ecdsa_write_signature_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L16745):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_write_signature_restartable(input_ctx input_md_alg input_hash input_hlen input_sig input_sig_size input_slen input_f_rng input_p_rng input_rs_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  NULL, если `f_rng` равен `NULL` или не использует context.
  error code MBEDTLS_ERR_ASN1_XXX при сбое.

  см.: `mbedtls_ecdsa_write_signature`()

  Примечание. Эта function похожа на `mbedtls_ecdsa_write_signature`(), но она может завершить работу раньше и перезапуститься в соответствии с ограничением, установленным с помощью `mbedtls_ecp_set_max_ops`(), чтобы уменьшить блокировку.

  </details>

  **Реализация C:** [ecdsa.c:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=ru#line-630)

  Источник: [ecdsa.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdsa.h&lang=ru#line-481) · [Адаптер LMX: crypto.lm2:16713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16713) · [ecdsa.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdsa.h&lang=ru#line-522) · [Адаптер LMX: crypto.lm2:16713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16713)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_fce0a87b317b5a9c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ECDSA](https://ru.wikipedia.org/wiki/ECDSA) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Подписи сообщений и готовых хешей

Разные формы принимают целое сообщение или уже вычисленный хеш; алгоритм задаётся явно.

| Аргументы | Назначение и применение |
| --- | --- |
| `key`, `alg`, `operation` | `key` — PSA ID ключа; `alg` выбирает схему. `operation` хранит interruptible sign/verify либо пошаговый `mac` в соответствующих функциях. |
| `input`, `input_length`, `hash`, `hash_length` | Sign/verify_message получает байты сообщения; sign/verify_hash — готовый `hash`. Длины — байты. |
| `signature`, `signature_size`, `signature_length`, `mac`, `mac_size`, `mac_length` | Sign/finish записывает результат с заданной ёмкостью; verify читает `signature`. Выходные указатели длины принимают фактический размер. |

- [`crypto\psa_mac_sign_finish`](../../docs/core_catalog/bindings/crypto.lm2#L20769)

  Завершите расчет MAC сообщения.

  **Результат:** #PSA_SUCCESS Успех.
  #PSA_ERROR_BUFFER_TOO_SMALL Размер buffer `mac` слишком мал. Вы можете определить достаточный размер buffer, вызвав PSA_MAC_LENGTH().
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE Недопустимое состояние операции (это должна быть активная операция подписи Mac), или библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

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

  Лицензия примера — Apache-2.0.

  **Форма вызова [`psa_mac_sign_finish`](../../docs/core_catalog/bindings/crypto.lm2#L20769):**

  ```lm2
  crypto\mbedtls\psa_mac_sign_finish(input_operation input_mac input_mac_size input_mac_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Приложение должно вызвать psa_mac_sign_setup() перед вызовом этой function.
  Эта function вычисляет MAC сообщения, сформированного путем объединения входных данных, переданных предыдущим вызовам psa_mac_update().

  Когда эта function завершается успешно, операция становится неактивной.
  Если эта function возвращает статус ошибки, операция переходит в состояние ошибки и должна быть прервана вызовом psa_mac_abort().

  предупреждение: приложения не должны вызывать эту function, если они ожидают определенного значения для MAC. Вместо этого вызовите psa_mac_verify_finish().
  Помните, что сравнение данных целостности или подлинности, таких как значения MAC, с такой function, как `memcmp`, рискованно, поскольку время, затраченное на сравнение, может привести к утечке информации о значении MAC, что может позволить злоумышленнику угадать действительный MAC и тем самым обойти меры безопасности.

  </details>

  **Реализация C:** [psa_crypto.c:2805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-2805)

  Источник: [crypto.h:1469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1469) · [Адаптер LMX: crypto.lm2:20748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20748) · [crypto.h:1514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1514) · [Адаптер LMX: crypto.lm2:20748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20748)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_302d9355181427fb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_mac_sign_setup`](../../docs/core_catalog/bindings/crypto.lm2#L20725)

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
  Наличие этого кода при ошибке инициализации зависит от реализации.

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

  Лицензия примера — Apache-2.0.

  **Форма вызова [`psa_mac_sign_setup`](../../docs/core_catalog/bindings/crypto.lm2#L20725):**

  ```lm2
  crypto\mbedtls\psa_mac_sign_setup(input_operation input_key input_alg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function настраивает вычисление MAC (кода аутентификации сообщения) байтовой string.
  Чтобы проверить MAC сообщения на соответствие ожидаемому значению, вместо этого используйте psa_mac_verify_setup().

  Последовательность операций по расчету MAC следующая:
  -# Выделить object операции, который будет передан всем перечисленным здесь function.
  -# Инициализируйте object операции одним из method, описанных в документации для #psa_mac_operation_t, например. #PSA_MAC_OPERATION_INIT.
  -# Вызовите psa_mac_sign_setup(), чтобы указать алгоритм и ключ.
  -# Вызовите psa_mac_update() ноль, один или несколько раз, каждый раз передавая фрагмент сообщения. Вычисленный MAC представляет собой MAC объединения этих сообщений по порядку.
  -# В конце сообщения вызовите psa_mac_sign_finish(), чтобы завершить вычисление значения MAC и получить его.

  Если ошибка возникает на любом этапе после вызова psa_mac_sign_setup(), операцию необходимо будет сбросить вызовом psa_mac_abort(). Приложение может вызвать psa_mac_abort() в любое время после инициализации операции.

  После успешного вызова psa_mac_sign_setup() приложение должно в конечном итоге завершить операцию одним из следующих method:
  - Успешный вызов psa_mac_sign_finish().
  - Вызов psa_mac_abort().

  Ключ несовместим с `alg.`. Алгоритм не поддерживается или не является алгоритмом MAC.

  </details>

  **Реализация C:** [psa_crypto.c:2757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-2757)

  Источник: [crypto.h:1315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1315) · [Адаптер LMX: crypto.lm2:20705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20705) · [crypto.h:1373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1373) · [Адаптер LMX: crypto.lm2:20705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20705)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6ae960f8bc813cac).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_sign_hash`](../../docs/core_catalog/bindings/crypto.lm2#L12466)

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
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_sign_hash`](../../docs/core_catalog/bindings/crypto.lm2#L12466):**

  ```lm2
  crypto\mbedtls\psa_sign_hash(input_key input_alg input_hash input_hash_length input_signature input_signature_size input_signature_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что для реализации алгоритма подписи с использованием хэш-подписи необходимо сначала вычислить хэш, вызвав psa_hash_setup(), psa_hash_update()
   и psa_hash_finish() или, альтернативно, вызвав psa_hash_compute().
  Затем передайте полученный хеш в качестве parameter `hash` в эту function. Вы можете использовать #PSA_ALG_SIGN_GET_HASH(`alg`)
  , чтобы определить используемый алгоритм хеширования.

  </details>

  **Реализация C:** [psa_crypto.c:3358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-3358)

  Источник: [crypto.h:2971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-2971) · [Адаптер LMX: crypto.lm2:12436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12436) · [crypto.h:3017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-3017) · [Адаптер LMX: crypto.lm2:12436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12436)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8bb76f84ec6d30e9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_sign_hash_abort`](../../docs/core_catalog/bindings/crypto.lm2#L24155)

  Прервать операцию хеширования знака.

  **Результат:** #PSA_SUCCESS Операция успешно прервана.

  #PSA_ERROR_NOT_SUPPORTED \emptydescription
  #PSA_ERROR_BAD_STATE Библиотека ранее не инициализировалась функцией psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_sign_hash_abort`](../../docs/core_catalog/bindings/crypto.lm2#L24155):**

  ```lm2
  crypto\mbedtls\psa_sign_hash_abort(input_operation)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  psa_sign_hash_get_num_ops(), если требуется перед вызовом.

  предупреждение: это бета-версия API, поэтому она может быть изменена в любой момент. Он не связан обычными обещаниями стабильности интерфейса.

  Примечание. Эта function — единственная function, которая очищает количество операций, выполненных в рамках операции. Убедитесь, что вы скопировали это значение через
  Примечание. Прерывание операции освобождает все связанные ресурсы, за исключением самой structure `operation`. После прерывания object операции можно повторно использовать для другой операции, снова вызвав \c psa_sign_hash_start().

  Примечание. Вы можете вызвать эту function в любое время после инициализации object операции. В частности, безопасным является вызов `psa_sign_hash_abort`() после того, как операция уже была завершена вызовом `psa_sign_hash_abort`() или psa_sign_hash_complete().

  </details>

  **Реализация C:** [psa_crypto.c:3755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-3755)

  Источник: [crypto.h:4753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-4753) · [Адаптер LMX: crypto.lm2:24146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-24146) · [crypto.h:4790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-4790) · [Адаптер LMX: crypto.lm2:24146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-24146)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_69c49da692b31613).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_sign_hash_complete`](../../docs/core_catalog/bindings/crypto.lm2#L21072)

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

  **Форма вызова [`psa_sign_hash_complete`](../../docs/core_catalog/bindings/crypto.lm2#L21072):**

  ```lm2
  crypto\mbedtls\psa_sign_hash_complete(input_operation input_signature input_signature_size input_signature_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  psa_sign_hash(), но эта function может вернуться раньше и возобновить работу в соответствии с ограничением, установленным с помощью psa_interruptible_set_max_ops(), чтобы сократить максимальное время, затрачиваемое на вызов function.

  psa_sign_hash_abort() в любой момент, если им больше не нужен результат.

  psa_sign_hash_abort().

  psa_sign_hash_start().

  см.: `psa_sign_hash_start`()

  предупреждение: это бета-версия API, поэтому в любой момент она может быть изменена. Он не связан обычными обещаниями стабильности интерфейса.

  Примечание. Эта function в сочетании с \c psa_sign_hash_start() эквивалентна
  Примечание. Пользователи должны вызывать эту function для одного и того же object операции несколько раз, пока она не вернет 0 или ошибку. Эта function вернет
  #PSA_OPERATION_INCOMPLETE, если есть еще над чем поработать. Альтернативно пользователи могут позвонить
  Примечание. Если эта function завершается успешно, операция становится неактивной. Если эта function возвращает статус ошибки, операция переходит в состояние ошибки и должна быть прервана вызовом

  </details>

  **Реализация C:** [psa_crypto.c:3701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-3701)

  Источник: [crypto.h:4660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-4660) · [Адаптер LMX: crypto.lm2:21042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21042) · [crypto.h:4748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-4748) · [Адаптер LMX: crypto.lm2:21042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21042)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f7b6fdd6c2f64a8c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_sign_hash_get_num_ops`](../../docs/core_catalog/bindings/crypto.lm2#L23160)

  Получите количество операций, выполненных на данный момент для операции подписания хеша. Если операция завершена, это будет означать количество операций, необходимых для всей операции. После инициализации или вызова psa_sign_hash_interruptible_abort() в операции будет возвращено значение 0.

  **Результат:** Количество операций, выполненных операцией на данный момент.

  **Форма вызова [`psa_sign_hash_get_num_ops`](../../docs/core_catalog/bindings/crypto.lm2#L23160):**

  ```lm2
  crypto\mbedtls\psa_sign_hash_get_num_ops(input_operation)
  ```

  <a id="worked-capi_c39097a504378de3"></a>
  **Пример на LMX · `psa_sign_hash_get_num_ops`**

  Сравним результат `psa_sign_hash_get_num_ops` с порогом 16, включая саму границу.

  ```lm2
  uint32_t: measured := crypto\mbedtls\psa_sign_hash_get_num_ops(operation)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Этот интерфейс гарантированно реентерабельен и поэтому может вызываться из кода драйвера.

  предупреждение: это бета-версия API, поэтому она может быть изменена в любой момент. Он не связан обычными обещаниями стабильности интерфейса.

  Это помощник, который поможет вам настроить значение, передаваемое в \c psa_interruptible_set_max_ops().

  </details>

  **Реализация C:** [psa_crypto.c:3595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-3595)

  Источник: [crypto.h:4528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-4528) · [Адаптер LMX: crypto.lm2:23150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23150) · [crypto.h:4554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-4554) · [Адаптер LMX: crypto.lm2:23150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23150)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c39097a504378de3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_sign_hash_interruptible_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L22071)

  **Форма вызова [`psa_sign_hash_interruptible_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L22071):**

  ```lm2
  crypto\mbedtls\psa_sign_hash_interruptible_operation_init()
  ```

  **Реализация в заголовке:** [crypto_struct.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=ru#line-477) · [Адаптер LMX: crypto.lm2:22066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22066)

  Источник: [crypto_struct.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=ru#line-477) · [Адаптер LMX: crypto.lm2:22066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22066)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3a560acf0821d733).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_sign_hash_start`](../../docs/core_catalog/bindings/crypto.lm2#L21037)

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
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_sign_hash_start`](../../docs/core_catalog/bindings/crypto.lm2#L21037):**

  ```lm2
  crypto\mbedtls\psa_sign_hash_start(input_operation input_key input_alg input_hash input_hash_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  psa_sign_hash(), но psa_sign_hash_complete() может вернуться раньше и возобновить работу в соответствии с ограничением, установленным с помощью \c psa_interruptible_set_max_ops(), чтобы сократить максимальное время, затрачиваемое на вызов function.

  psa_sign_hash_abort() в любой момент, если им больше не нужен результат.

  см.: `psa_sign_hash_complete`()

  предупреждение: это бета-версия API, поэтому в любой момент она может быть изменена. Он не связан обычными обещаниями стабильности интерфейса.

  Примечание. Эта function в сочетании с \c psa_sign_hash_complete() эквивалентна
  Примечание. Пользователи должны повторно вызывать `psa_sign_hash_complete`() в одном и том же context после успешного вызова этой function до тех пор, пока \c psa_sign_hash_complete() не вернет 0 или ошибку. `psa_sign_hash_complete`() вернет
  #PSA_OPERATION_INCOMPLETE, если есть еще над чем поработать. Альтернативно пользователи могут позвонить
  Примечание. Если эта function возвращает статус ошибки, операция переходит в состояние ошибки и должна быть прервана вызовом `psa_sign_hash_abort`().

  </details>

  **Реализация C:** [psa_crypto.c:3630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-3630)

  Источник: [crypto.h:4584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-4584) · [Адаптер LMX: crypto.lm2:21009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21009) · [crypto.h:4655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-4655) · [Адаптер LMX: crypto.lm2:21009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21009)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_867ffa6e3de19643).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_sign_message`](../../docs/core_catalog/bindings/crypto.lm2#L12590)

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
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_sign_message`](../../docs/core_catalog/bindings/crypto.lm2#L12590):**

  ```lm2
  crypto\mbedtls\psa_sign_message(input_key input_alg input_input input_input_length input_signature input_signature_size input_signature_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ключ.

  Примечание. Чтобы выполнить алгоритм подписи, состоящий из нескольких частей хеширования и знака, сначала используйте операцию многочастного хэширования, а затем передайте полученный хеш в psa_sign_hash(). PSA_ALG_GET_HASH(`alg`) , который можно использовать для определения используемого алгоритма хеширования.

  </details>

  **Реализация C:** [psa_crypto.c:3226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-3226)

  Источник: [crypto.h:2854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-2854) · [Адаптер LMX: crypto.lm2:12555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12555) · [crypto.h:2912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-2912) · [Адаптер LMX: crypto.lm2:12555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12555)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_a8e8c0e9c81efc16).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_verify_message`](../../docs/core_catalog/bindings/crypto.lm2#L12431)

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
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_verify_message`](../../docs/core_catalog/bindings/crypto.lm2#L12431):**

  ```lm2
  crypto\mbedtls\psa_verify_message(input_key input_alg input_input input_input_length input_signature input_signature_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ключ.

  Примечание. Чтобы выполнить алгоритм проверки подписи, состоящий из нескольких частей хэша и знака, сначала используйте операцию хеширования из нескольких частей для хеширования сообщения, а затем передайте полученный хэш в psa_verify_hash().
  PSA_ALG_GET_HASH(`alg`)  может использоваться для определения используемого алгоритма хеширования.

  </details>

  **Реализация C:** [psa_crypto.c:3285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-3285)

  Источник: [crypto.h:2920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-2920) · [Адаптер LMX: crypto.lm2:12404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12404) · [crypto.h:2964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-2964) · [Адаптер LMX: crypto.lm2:12404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12404)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3a28758fc64492e6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_verify_hash`](../../docs/core_catalog/bindings/crypto.lm2#L12370)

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
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_verify_hash`](../../docs/core_catalog/bindings/crypto.lm2#L12370):**

  ```lm2
  crypto\mbedtls\psa_verify_hash(input_key input_alg input_hash input_hash_length input_signature input_signature_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что для реализации алгоритма подписи с использованием хэш-подписи необходимо сначала вычислить хэш, вызвав psa_hash_setup(), psa_hash_update()
   и psa_hash_finish() или, альтернативно, вызвав psa_hash_compute().
  Затем передайте полученный хеш в качестве parameter `hash` в эту function. Вы можете использовать #PSA_ALG_SIGN_GET_HASH(`alg`)
  , чтобы определить используемый алгоритм хеширования.

  </details>

  **Реализация C:** [psa_crypto.c:3431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-3431)

  Источник: [crypto.h:3025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-3025) · [Адаптер LMX: crypto.lm2:12344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12344) · [crypto.h:3068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-3068) · [Адаптер LMX: crypto.lm2:12344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12344)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c7817cb9c14792d5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_verify_hash_abort`](../../docs/core_catalog/bindings/crypto.lm2#L24169)

  Прервите операцию проверки хэша.

  **Результат:** #PSA_SUCCESS Операция успешно прервана.

  #PSA_ERROR_NOT_SUPPORTED \emptydescription
  #PSA_ERROR_BAD_STATE Библиотека ранее не инициализировалась функцией psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_verify_hash_abort`](../../docs/core_catalog/bindings/crypto.lm2#L24169):**

  ```lm2
  crypto\mbedtls\psa_verify_hash_abort(input_operation)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  psa_verify_hash_get_num_ops(), если требуется перед вызовом.

  предупреждение: это бета-версия API, поэтому она может быть изменена в любой момент. Он не связан обычными обещаниями стабильности интерфейса.

  Примечание. Эта function — единственная function, которая очищает количество операций, выполненных в рамках операции.
  Убедитесь, что вы скопировали это значение через
  Примечание. Прерывание операции освобождает все связанные ресурсы, за исключением самой structure операции. После прерывания object операции можно повторно использовать для другой операции, снова вызвав \c psa_verify_hash_start().

  Примечание. Вы можете вызвать эту function в любое время после инициализации object операции.
  В частности, безопасным является вызов `psa_verify_hash_abort`() после того, как операция уже была завершена вызовом `psa_verify_hash_abort`() или psa_verify_hash_complete().

  </details>

  **Реализация C:** [psa_crypto.c:3899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-3899)

  Источник: [crypto.h:4947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-4947) · [Адаптер LMX: crypto.lm2:24160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-24160) · [crypto.h:4984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-4984) · [Адаптер LMX: crypto.lm2:24160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-24160)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_76191315bae09984).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_verify_hash_complete`](../../docs/core_catalog/bindings/crypto.lm2#L24190)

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

  **Форма вызова [`psa_verify_hash_complete`](../../docs/core_catalog/bindings/crypto.lm2#L24190):**

  ```lm2
  crypto\mbedtls\psa_verify_hash_complete(input_operation)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  psa_verify_hash(), но эта function может вернуться раньше и возобновить работу в соответствии с ограничением, установленным с помощью `psa_interruptible_set_max_ops`(), чтобы сократить максимальное время, затрачиваемое на вызов function.

  psa_verify_hash_abort() в любой момент, если им больше не нужен результат.

  psa_verify_hash_abort().

  psa_verify_hash_start().

  см.: `psa_verify_hash_start`()

  предупреждение: это бета-версия API, поэтому в любой момент она может быть изменена. Он не связан обычными обещаниями стабильности интерфейса.

  Примечание. Эта function в сочетании с \c psa_verify_hash_start() эквивалентна
  Примечание. Пользователи должны вызывать эту function для одного и того же object операции несколько раз, пока она не вернет 0 или ошибку. Эта function вернет
  #PSA_OPERATION_INCOMPLETE, если есть еще над чем поработать. Альтернативно пользователи могут позвонить
  Примечание. Если эта function завершается успешно, операция становится неактивной. Если эта function возвращает статус ошибки, операция переходит в состояние ошибки и должна быть прервана вызовом

  </details>

  **Реализация C:** [psa_crypto.c:3868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-3868)

  Источник: [crypto.h:4873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-4873) · [Адаптер LMX: crypto.lm2:24160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-24160) · [crypto.h:4944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-4944) · [Адаптер LMX: crypto.lm2:24160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-24160)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_a907a2382f559583).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_verify_hash_get_num_ops`](../../docs/core_catalog/bindings/crypto.lm2#L23175)

  Получите количество операций, выполненных на данный момент операцией проверки хеша. Если операция завершена, это будет означать количество операций, необходимых для всей операции. После инициализации или вызова \c psa_verify_hash_interruptible_abort() в операции будет возвращено значение 0.

  **Результат:** Количество операций, выполненных операцией на данный момент.

  **Форма вызова [`psa_verify_hash_get_num_ops`](../../docs/core_catalog/bindings/crypto.lm2#L23175):**

  ```lm2
  crypto\mbedtls\psa_verify_hash_get_num_ops(input_operation)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: это бета-версия API, поэтому она может быть изменена в любой момент. Он не связан обычными обещаниями стабильности интерфейса.

  Это помощник, который поможет вам настроить значение, передаваемое в \c psa_interruptible_set_max_ops().

  </details>

  **Реализация C:** [psa_crypto.c:3601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-3601)

  Источник: [crypto.h:4557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-4557) · [Адаптер LMX: crypto.lm2:23165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23165) · [crypto.h:4581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-4581) · [Адаптер LMX: crypto.lm2:23165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23165)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9e821459eab8605d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_verify_hash_interruptible_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L22079)

  **Форма вызова [`psa_verify_hash_interruptible_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L22079):**

  ```lm2
  crypto\mbedtls\psa_verify_hash_interruptible_operation_init()
  ```

  **Реализация в заголовке:** [crypto_struct.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=ru#line-515) · [Адаптер LMX: crypto.lm2:22074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22074)

  Источник: [crypto_struct.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=ru#line-515) · [Адаптер LMX: crypto.lm2:22074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22074)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b9ae587a4f4d3b72).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_verify_hash_start`](../../docs/core_catalog/bindings/crypto.lm2#L21108)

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
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_verify_hash_start`](../../docs/core_catalog/bindings/crypto.lm2#L21108):**

  ```lm2
  crypto\mbedtls\psa_verify_hash_start(input_operation input_key input_alg input_hash input_hash_length input_signature input_signature_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  psa_verify_hash(), но \c psa_verify_hash_complete() может вернуться раньше и возобновить работу в соответствии с ограничением, установленным с помощью \c psa_interruptible_set_max_ops(), чтобы сократить максимальное время, затраченное на function.

  psa_verify_hash_abort() в любой момент, если им больше не нужен результат.

  см.: `psa_verify_hash_complete`()

  предупреждение: это бета-версия API, поэтому в любой момент она может быть изменена. Он не связан обычными обещаниями стабильности интерфейса.

  Примечание. Эта function в сочетании с \c psa_verify_hash_complete() эквивалентна
  Примечание. Пользователи должны повторно вызывать `psa_verify_hash_complete`() для одного и того же object операции после успешного вызова этой function до тех пор, пока \c psa_verify_hash_complete() не вернет 0 или ошибку. `psa_verify_hash_complete`() вернет #PSA_OPERATION_INCOMPLETE, если есть еще работа. Альтернативно пользователи могут позвонить
  Примечание. Если эта function возвращает статус ошибки, операция переходит в состояние ошибки и должна быть прервана вызовом `psa_verify_hash_abort`().

  </details>

  **Реализация C:** [psa_crypto.c:3795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-3795)

  Источник: [crypto.h:4793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-4793) · [Адаптер LMX: crypto.lm2:21077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21077) · [crypto.h:4867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-4867) · [Адаптер LMX: crypto.lm2:21077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21077)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f7137050c5fcab21).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
