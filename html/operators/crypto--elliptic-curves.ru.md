# Эллиптические кривые

Эллиптические кривые — библиотеки libsodium, Mbed TLS и Monocypher.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `crypto`.

Операции над кривыми работают с точками, скалярами и параметрами группы. Перед вычислением загружают выбранную группу и проверяют входные точки; отдельные функции преобразуют ключи и точки в байтовую запись и обратно.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L2204) | Аутентифицированное шифрование, хеширование и защищённая память. |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L10863) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |
| Monocypher | [Справка](../../docs/core_catalog/bindings/systems_monocypher.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L27024) | Шифрование, хеширование, обмен ключами и цифровые подписи. |

<a id="purpose-elliptic-curves"></a>
## Эллиптические кривые

### Ristretto255

Функции работают с кодированными точками и скалярами группы Ristretto255.

| Аргументы | Назначение и применение |
| --- | --- |
| `p`, `q`, `r` | Кодированные точки Ristretto255 имеют 32 байта; add/sub читает `p`/`q` и записывает `r`, is_valid_point проверяет `p`. |
| `x`, `y`, `z`, `s`, `comp`, `recip`, `neg` | Скаляр — 32 байта; reduce получает 64 байта и записывает 32. Арифметические функции и функции одного скаляра используют отдельный выходной буфер. |

- [`crypto\crypto_core_ristretto255_add`](../../docs/core_catalog/bindings/crypto.lm2#L4474)

  **Форма вызова [`crypto_core_ristretto255_add`](../../docs/core_catalog/bindings/crypto.lm2#L4474):**

  ```lm2
  crypto\libsodium\crypto_core_ristretto255_add(input_r input_p input_q)
  ```

  **Реализация C:** [core_ristretto255.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ristretto255.c&lang=ru#line-23)

  Источник: [crypto_core_ristretto255.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_fa09f55e4f29a9af).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ristretto255_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7551)

  **Форма вызова [`crypto_core_ristretto255_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7551):**

  ```lm2
  crypto\libsodium\crypto_core_ristretto255_bytes()
  ```

  **Реализация C:** [core_ristretto255.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ristretto255.c&lang=ru#line-135)

  Источник: [crypto_core_ristretto255.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_8d86b97837ee45d8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ristretto255_is_valid_point`](../../docs/core_catalog/bindings/crypto.lm2#L2326)

  **Форма вызова [`crypto_core_ristretto255_is_valid_point`](../../docs/core_catalog/bindings/crypto.lm2#L2326):**

  ```lm2
  crypto\libsodium\crypto_core_ristretto255_is_valid_point(input_p)
  ```

  <a id="worked-capi_a1428480f3d53039"></a>
  **Пример на LMX · `crypto_core_ristretto255_is_valid_point`**

  Сохраним ответ `crypto_core_ristretto255_is_valid_point` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches 0
  int: flag crypto\libsodium\crypto_core_ristretto255_is_valid_point(p)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [core_ristretto255.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ristretto255.c&lang=ru#line-12)

  Источник: [crypto_core_ristretto255.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L28)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_a1428480f3d53039).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ristretto255_nonreducedscalarbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7561)

  **Форма вызова [`crypto_core_ristretto255_nonreducedscalarbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7561):**

  ```lm2
  crypto\libsodium\crypto_core_ristretto255_nonreducedscalarbytes()
  ```

  **Реализация C:** [core_ristretto255.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ristretto255.c&lang=ru#line-141)

  Источник: [crypto_core_ristretto255.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_c4c9d6a27845016e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ristretto255_random`](../../docs/core_catalog/bindings/crypto.lm2#L8966)

  **Форма вызова [`crypto_core_ristretto255_random`](../../docs/core_catalog/bindings/crypto.lm2#L8966):**

  ```lm2
  crypto\libsodium\crypto_core_ristretto255_random(input_p)
  ```

  **Реализация C:** [core_ristretto255.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ristretto255.c&lang=ru#line-71)

  Источник: [crypto_core_ristretto255.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_e6aa843818e6bbff).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографически стойкий генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8_%D1%81%D1%82%D0%BE%D0%B9%D0%BA%D0%B8%D0%B9_%D0%B3%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ristretto255_scalar_add`](../../docs/core_catalog/bindings/crypto.lm2#L4527)

  **Форма вызова [`crypto_core_ristretto255_scalar_add`](../../docs/core_catalog/bindings/crypto.lm2#L4527):**

  ```lm2
  crypto\libsodium\crypto_core_ristretto255_scalar_add(input_z input_x input_y)
  ```

  **Реализация C:** [core_ristretto255.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ristretto255.c&lang=ru#line-107)

  Источник: [crypto_core_ristretto255.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_8aefb97de31e4e12).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ristretto255_scalar_complement`](../../docs/core_catalog/bindings/crypto.lm2#L4183)

  **Форма вызова [`crypto_core_ristretto255_scalar_complement`](../../docs/core_catalog/bindings/crypto.lm2#L4183):**

  ```lm2
  crypto\libsodium\crypto_core_ristretto255_scalar_complement(input_comp input_s)
  ```

  **Реализация C:** [core_ristretto255.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ristretto255.c&lang=ru#line-100)

  Источник: [crypto_core_ristretto255.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_34a1560d42fd138d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ristretto255_scalar_invert`](../../docs/core_catalog/bindings/crypto.lm2#L4315)

  **Форма вызова [`crypto_core_ristretto255_scalar_invert`](../../docs/core_catalog/bindings/crypto.lm2#L4315):**

  ```lm2
  crypto\libsodium\crypto_core_ristretto255_scalar_invert(input_recip input_s)
  ```

  **Реализация C:** [core_ristretto255.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ristretto255.c&lang=ru#line-86)

  Источник: [crypto_core_ristretto255.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_cb9613ab41f1c34a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ristretto255_scalar_mul`](../../docs/core_catalog/bindings/crypto.lm2#L4534)

  **Форма вызова [`crypto_core_ristretto255_scalar_mul`](../../docs/core_catalog/bindings/crypto.lm2#L4534):**

  ```lm2
  crypto\libsodium\crypto_core_ristretto255_scalar_mul(input_z input_x input_y)
  ```

  **Реализация C:** [core_ristretto255.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ristretto255.c&lang=ru#line-121)

  Источник: [crypto_core_ristretto255.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_99289ff30783b5cc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ristretto255_scalar_negate`](../../docs/core_catalog/bindings/crypto.lm2#L4221)

  **Форма вызова [`crypto_core_ristretto255_scalar_negate`](../../docs/core_catalog/bindings/crypto.lm2#L4221):**

  ```lm2
  crypto\libsodium\crypto_core_ristretto255_scalar_negate(input_neg input_s)
  ```

  **Реализация C:** [core_ristretto255.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ristretto255.c&lang=ru#line-93)

  Источник: [crypto_core_ristretto255.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L60)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_6575a66e45724680).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ristretto255_scalar_random`](../../docs/core_catalog/bindings/crypto.lm2#L9033)

  **Форма вызова [`crypto_core_ristretto255_scalar_random`](../../docs/core_catalog/bindings/crypto.lm2#L9033):**

  ```lm2
  crypto\libsodium\crypto_core_ristretto255_scalar_random(input_r)
  ```

  **Реализация C:** [core_ristretto255.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ristretto255.c&lang=ru#line-80)

  Источник: [crypto_core_ristretto255.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f18b096d42366ae8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографически стойкий генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8_%D1%81%D1%82%D0%BE%D0%B9%D0%BA%D0%B8%D0%B9_%D0%B3%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ristretto255_scalar_reduce`](../../docs/core_catalog/bindings/crypto.lm2#L4333)

  Интервал `s`, из которого производится выборка, должен содержать не менее 317 bit, чтобы обеспечить почти единообразие `r` по сравнению с `L`.

  **Форма вызова [`crypto_core_ristretto255_scalar_reduce`](../../docs/core_catalog/bindings/crypto.lm2#L4333):**

  ```lm2
  crypto\libsodium\crypto_core_ristretto255_scalar_reduce(input_r input_s)
  ```

  **Реализация C:** [core_ristretto255.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ristretto255.c&lang=ru#line-128)

  Источник: [crypto_core_ristretto255.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L87) · [crypto_core_ristretto255.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L92)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_9d11dfc02f116f33).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ristretto255_scalar_sub`](../../docs/core_catalog/bindings/crypto.lm2#L4541)

  **Форма вызова [`crypto_core_ristretto255_scalar_sub`](../../docs/core_catalog/bindings/crypto.lm2#L4541):**

  ```lm2
  crypto\libsodium\crypto_core_ristretto255_scalar_sub(input_z input_x input_y)
  ```

  **Реализация C:** [core_ristretto255.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ristretto255.c&lang=ru#line-114)

  Источник: [crypto_core_ristretto255.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L76)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_35d8a7241f35facd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ristretto255_scalarbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7566)

  **Форма вызова [`crypto_core_ristretto255_scalarbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7566):**

  ```lm2
  crypto\libsodium\crypto_core_ristretto255_scalarbytes()
  ```

  **Реализация C:** [core_ristretto255.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ristretto255.c&lang=ru#line-153)

  Источник: [crypto_core_ristretto255.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_31dd8ac3e730cb23).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ristretto255_sub`](../../docs/core_catalog/bindings/crypto.lm2#L4481)

  **Форма вызова [`crypto_core_ristretto255_sub`](../../docs/core_catalog/bindings/crypto.lm2#L4481):**

  ```lm2
  crypto\libsodium\crypto_core_ristretto255_sub(input_r input_p input_q)
  ```

  **Реализация C:** [core_ristretto255.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ristretto255.c&lang=ru#line-43)

  Источник: [crypto_core_ristretto255.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_71473e681d50c944).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ristretto255_from_hash`](../../docs/core_catalog/bindings/crypto.lm2#L4263)

  **Форма вызова [`crypto_core_ristretto255_from_hash`](../../docs/core_catalog/bindings/crypto.lm2#L4263):**

  ```lm2
  crypto\libsodium\crypto_core_ristretto255_from_hash(input_p input_r)
  ```

  **Реализация C:** [core_ristretto255.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ristretto255.c&lang=ru#line-63)

  Источник: [crypto_core_ristretto255.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_a4f00f67c2fa2cc5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ristretto255_hashbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7556)

  **Форма вызова [`crypto_core_ristretto255_hashbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7556):**

  ```lm2
  crypto\libsodium\crypto_core_ristretto255_hashbytes()
  ```

  **Реализация C:** [core_ristretto255.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ristretto255.c&lang=ru#line-147)

  Источник: [crypto_core_ristretto255.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_5934a33e30e39748).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

### Группы, точки и ключи кривых

Загрузите параметры группы, подготовьте точку или ключ и используйте согласованное представление.

| Аргументы | Назначение и применение |
| --- | --- |
| `grp`, `grp_id`, `grpid`, `curve`, `family`, `bits`, `id`, `name`, `tls_id` | Группа задаёт параметры кривой; она выбирается внутренним `id`, именем или TLS `id`. `bits` задаёт разрядность выбранного представления. |
| `P`, `Q`, `R`, `G`, `x`, `y`, `m`, `n`, `d` | ECP операции читают точки и скаляры и записывают результат `R`. `x`/`y` — координаты точки; `d` — секретный скаляр, `m`/`n` — множители. |
| `key`, `pub`, `prv`, `secret_key`, `seed` | Keypair хранит закрытую/открытую части; `seed` задаёт воспроизводимое создание ключевого материала Monocypher. |
| `hidden`, `curve`, `tweak` | Elligator преобразует скрытые байты в точку `curve` либо ищет скрытое представление; `tweak` выбирает вариант обратного отображения. |
| `buf`, `buflen`, `ilen`, `olen`, `format` | Read/write передаёт кодированную точку или group через буфер байтов; `format` выбирает представление, `olen` получает записанную длину. |
| `rs_ctx`, `ops`, `max_ops`, `f_rng`, `p_rng` | Restart context и operation limit сохраняют вычисление между вызовами; RNG передаётся со своим состоянием. |
| `pt`, `ctx`, `dst`, `src`, `radix`, `len`, `blen` | `pt` — точка для чтения, записи, проверки или освобождения; `ctx` — состояние возобновления. Копирование группы читает `src` и изменяет `dst`. `radix` задаёт основание строк координат; `len` ограничивает чтение TLS-представления, `blen` — ёмкость записи, в байтах. |
| `verbose` | Ненулевое значение включает вывод результатов самопроверки. |

- [`crypto\crypto_elligator_key_pair`](../../docs/core_catalog/bindings/crypto.lm2#L27942)

  Простое в использовании создание key pair

  **Форма вызова [`crypto_elligator_key_pair`](../../docs/core_catalog/bindings/crypto.lm2#L27942):**

  ```lm2
  crypto\monocypher\crypto_elligator_key_pair(input_hidden input_secret_key input_seed)
  ```

  **Реализация C:** [monocypher.c:2746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2746)

  Источник: [monocypher.h:313](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L313) · [monocypher.h:314](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L314)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_cce8dc061933a130).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_elligator_key_pair](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L314)

- [`crypto\crypto_elligator_map`](../../docs/core_catalog/bindings/crypto.lm2#L27677)

  **Форма вызова [`crypto_elligator_map`](../../docs/core_catalog/bindings/crypto.lm2#L27677):**

  ```lm2
  crypto\monocypher\crypto_elligator_map(input_curve input_hidden)
  ```

  **Реализация C:** [monocypher.c:2655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2655)

  Источник: [monocypher.h:309](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L309)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_df3d146475a350d5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_elligator_map](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L309)

- [`crypto\crypto_elligator_rev`](../../docs/core_catalog/bindings/crypto.lm2#L27820)

  **Форма вызова [`crypto_elligator_rev`](../../docs/core_catalog/bindings/crypto.lm2#L27820):**

  ```lm2
  crypto\monocypher\crypto_elligator_rev(input_hidden input_curve input_tweak)
  ```

  **Реализация C:** [monocypher.c:2715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-2715)

  Источник: [monocypher.h:310](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L310)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_96bd24b8a048b54f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Репозиторий: monocypher: crypto_elligator_rev](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L310)

- [`crypto\mbedtls_ecc_group_from_psa`](../../docs/core_catalog/bindings/crypto.lm2#L14166)

  Преобразуйте идентификатор кривой ECC из кодировки PSA в Mbed TLS.

  **Результат:** Если кривая поддерживается в PSA API, , эта function возвращает соответствующий идентификатор эллиптической кривой Mbed TLS (`MBEDTLS_ECP_DP_xxx`).
  #MBEDTLS_ECP_DP_NONE, если комбинация `curve` и `bits` не поддерживается.

  **Форма вызова [`mbedtls_ecc_group_from_psa`](../../docs/core_catalog/bindings/crypto.lm2#L14166):**

  ```lm2
  crypto\mbedtls\mbedtls_ecc_group_from_psa(input_family input_bits)
  ```

  **Реализация C:** [psa_util.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_util.c&lang=ru#line-262)

  Источник: [psa_util.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/psa_util.h#L90) · [psa_util.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/psa_util.h#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_2968f8571901bc92).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecc_group_to_psa`](../../docs/core_catalog/bindings/crypto.lm2#L13273)

  Преобразуйте идентификатор кривой ECC из кодировки Mbed TLS в PSA.

  **Результат:** Если кривая поддерживается в PSA API, , эта function возвращает правильный идентификатор кривой PSA (`PSA_ECC_FAMILY_xxx`). Это справедливо, даже если кривая не поддерживается модулем ECP.
  `0`, если кривая не поддерживается в PSA API..

  **Форма вызова [`mbedtls_ecc_group_to_psa`](../../docs/core_catalog/bindings/crypto.lm2#L13273):**

  ```lm2
  crypto\mbedtls\mbedtls_ecc_group_to_psa(input_grpid input_bits)
  ```

  **Реализация C:** [psa_util.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_util.c&lang=ru#line-189)

  Источник: [psa_util.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/psa_util.h#L75) · [psa_util.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/psa_util.h#L87)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0c8a351199b1867c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_check_budget`](../../docs/core_catalog/bindings/crypto.lm2#L14788)

  Внутренний; для перезапускаемых function в других модулях. Проверьте и обновите базовый бюджет операций.

  **Результат:** `0`, если выполнение базовых операций `ops` все еще разрешено,
  #MBEDTLS_ERR_ECP_IN_PROGRESS в противном случае.

  **Форма вызова [`mbedtls_ecp_check_budget`](../../docs/core_catalog/bindings/crypto.lm2#L14788):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_check_budget(input_grp input_rs_ctx input_ops)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Проверьте, сможем ли мы сделать следующий шаг

  </details>

  **Реализация C:** [ecp.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=ru#line-248)

  Источник: [ecp.c:245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L245) · [ecp.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L380)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3c2c10cc5b99dad7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_check_privkey`](../../docs/core_catalog/bindings/crypto.lm2#L14731)

  Эта function проверяет, что `mbedtls_mpi` является действительным private key для этой кривой.

  **Результат:** `0`, если точка является действительным private key.
  #MBEDTLS_ERR_ECP_INVALID_KEY, если точка не является допустимым private key для данной кривой.
  Еще один отрицательный error code при других видах сбоев.

  **Форма вызова [`mbedtls_ecp_check_privkey`](../../docs/core_catalog/bindings/crypto.lm2#L14731):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_check_privkey(input_grp input_d)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Убедитесь, что mbedtls_mpi действителен в качестве private key.

  Примечание. Эта function использует голые компоненты, а не structure ::mbedtls_ecp_keypair, чтобы упростить использование с другими structure, такими как ::mbedtls_ecdh_context или ::mbedtls_ecdsa_context.

  </details>

  **Реализация C:** [ecp.c:3022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=ru#line-3022)

  Источник: [ecp.c:3019](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L3019) · [ecp.h:1132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L1132)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d522dfc4c5e89843).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_check_pub_priv`](../../docs/core_catalog/bindings/crypto.lm2#L14874)

  Эта function проверяет, что object пары ключей pub и `prv` имеют одну и ту же группу и одну и ту же общедоступную точку, а также что private key в prv соответствует public key.

  **Результат:** `0` в случае успеха, что означает, что ключи действительны и совпадают.
  #MBEDTLS_ERR_ECP_BAD_INPUT_DATA, если ключи недействительны или не совпадают.
  error code `MBEDTLS_ERR_ECP_XXX` или `MBEDTLS_ERR_MPI_XXX` при сбое расчета.

  **Форма вызова [`mbedtls_ecp_check_pub_priv`](../../docs/core_catalog/bindings/crypto.lm2#L14874):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_check_pub_priv(input_pub input_prv input_f_rng input_p_rng)
  ```

  **Реализация C:** [ecp.c:3357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=ru#line-3357)

  Источник: [ecp.h:1421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L1421) · [ecp.h:1441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L1441)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e63fcabf8a388777).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_check_pubkey`](../../docs/core_catalog/bindings/crypto.lm2#L14663)

  Эта function проверяет, является ли точка действительным public key на этой кривой.

  **Результат:** `0`, если точка является действительным public key.
  #MBEDTLS_ERR_ECP_INVALID_KEY, если точка не является допустимым public key для данной кривой.
  Еще один отрицательный error code при других видах сбоев.

  **Форма вызова [`mbedtls_ecp_check_pubkey`](../../docs/core_catalog/bindings/crypto.lm2#L14663):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_check_pubkey(input_grp input_pt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Он только проверяет, что точка не равна нулю, имеет действительные координаты и лежит на кривой. Он не проверяет, действительно ли оно кратно `G.`. Эта дополнительная проверка требует больше вычислительных затрат, не требуется стандартами и не должна быть необходимой, если используемая группа имеет небольшой кофактор. В частности, он бесполезен для групп NIST, все из которых имеют кофактор 1.

  Убедитесь, что точка действительна в качестве public key.

  Примечание. Эта function использует голые компоненты, а не structure ::mbedtls_ecp_keypair, чтобы упростить использование с другими structure, такими как ::mbedtls_ecdh_context или ::mbedtls_ecdsa_context.

  </details>

  **Реализация C:** [ecp.c:2998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=ru#line-2998)

  Источник: [ecp.c:2995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L2995) · [ecp.h:1102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L1102)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_385c1d451f7a7063).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_copy`](../../docs/core_catalog/bindings/crypto.lm2#L18701)

  Эта function копирует содержимое точки `Q` в точку `P.`.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED при ошибке выделения memory.
  Еще один отрицательный error code для других видов сбоев.

  **Форма вызова [`mbedtls_ecp_copy`](../../docs/core_catalog/bindings/crypto.lm2#L18701):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_copy(input_P input_Q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Копирование содержимого точки

  </details>

  **Реализация C:** [ecp.c:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=ru#line-619)

  Источник: [ecp.c:616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L616) · [ecp.h:658](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L658)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ac5e65aff796b3b1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_curve_info_from_grp_id`](../../docs/core_catalog/bindings/crypto.lm2#L12087)

  Эта function извлекает информацию о кривой из внутреннего идентификатора группы.

  **Результат:** Соответствующая кривая содержит информацию об успехе.
  NULL при сбое.

  **Фрагмент исходного примера:**

  ```c
      goto exit;
  }

  mbedtls_ecp_group_id grp_id = mbedtls_ecp_keypair_get_group_id(&ctx_sign);
  const mbedtls_ecp_curve_info *curve_info =
      mbedtls_ecp_curve_info_from_grp_id(grp_id);
  mbedtls_printf(" ok (key size: %d bits)\n", (int) curve_info->bit_size);

  dump_pubkey("  + Public key: ", &ctx_sign);

  /*
   * Compute message hash
   */
  ```

  Лицензия примера — Apache-2.0.

  **Форма вызова [`mbedtls_ecp_curve_info_from_grp_id`](../../docs/core_catalog/bindings/crypto.lm2#L12087):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_curve_info_from_grp_id(input_grp_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получить информацию о кривой для внутреннего идентификатора

  </details>

  **Реализация C:** [ecp.c:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=ru#line-430)

  Источник: [ecp.c:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L427) · [ecp.h:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L556)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d99abb5ae782f855).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_curve_info_from_name`](../../docs/core_catalog/bindings/crypto.lm2#L10930)

  Эта function извлекает информацию о кривой из удобочитаемого имени.

  **Результат:** Соответствующая кривая содержит информацию об успехе.
  NULL при сбое.

  **Форма вызова [`mbedtls_ecp_curve_info_from_name`](../../docs/core_catalog/bindings/crypto.lm2#L10930):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_curve_info_from_name(input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получить информацию о кривой из имени

  </details>

  **Реализация C:** [ecp.c:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=ru#line-466)

  Источник: [ecp.c:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L463) · [ecp.h:578](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L578)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_153584442e40bbfc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_curve_info_from_tls_id`](../../docs/core_catalog/bindings/crypto.lm2#L25559)

  Эта function извлекает информацию о кривой из значения TLS NamedCurve.

  **Результат:** Соответствующая кривая содержит информацию об успехе.
  NULL при сбое.

  **Форма вызова [`mbedtls_ecp_curve_info_from_tls_id`](../../docs/core_catalog/bindings/crypto.lm2#L25559):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_curve_info_from_tls_id(input_tls_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получите информацию о кривой из идентификатора TLS.

  </details>

  **Реализация C:** [ecp.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=ru#line-448)

  Источник: [ecp.c:445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L445) · [ecp.h:567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L567)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c7dea69156f7471b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_curve_list`](../../docs/core_catalog/bindings/crypto.lm2#L23318)

  Эта function извлекает информацию, определенную в mbedtls_ecp_curve_info(), для всех поддерживаемых кривых.

  **Результат:** Статически выделенный array. Последняя запись — 0.

  **Форма вызова [`mbedtls_ecp_curve_list`](../../docs/core_catalog/bindings/crypto.lm2#L23318):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_curve_list()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Список поддерживаемых кривых и связанная информация

  Примечание. Эта function возвращает информацию обо всех кривых, поддерживаемых библиотекой. Некоторые кривые могут поддерживаться не всеми алгоритмами. Вызовите mbedtls_ecdh_can_do() или mbedtls_ecdsa_can_do(), чтобы проверить, поддерживается ли кривая для ECDH или ECDSA.

  </details>

  **Реализация C:** [ecp.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=ru#line-398)

  Источник: [ecp.c:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L395) · [ecp.h:526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L526)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_55036666b1311c95).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_export`](../../docs/core_catalog/bindings/crypto.lm2#L14896)

  Эта function экспортирует общие parameter пары ключей.

  **Результат:** `0` об успехе,
  #MBEDTLS_ERR_MPI_ALLOC_FAILED при ошибке выделения memory.
  #MBEDTLS_ERR_ECP_FEATURE_UNAVAILABLE, если идентификатор ключа не соответствует известной группе.
  Еще один отрицательный error code при других видах сбоев.

  **Фрагмент исходного примера:**

  ```c
   * context only needs the public key (Q), and not the private key (d).
   */
  mbedtls_printf("  . Preparing verification context...");
  fflush(stdout);

  if ((ret = mbedtls_ecp_export(&ctx_sign, NULL, NULL, &Q)) != 0) {
      mbedtls_printf(" failed\n  ! mbedtls_ecp_export returned %d\n", ret);
      goto exit;
  }

  if ((ret = mbedtls_ecp_set_public_key(grp_id, &ctx_verify, &Q)) != 0) {
      mbedtls_printf(" failed\n  ! mbedtls_ecp_set_public_key returned %d\n", ret);
      goto exit;
  ```

  Лицензия примера — Apache-2.0.

  **Форма вызова [`mbedtls_ecp_export`](../../docs/core_catalog/bindings/crypto.lm2#L14896):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_export(input_key input_grp input_d input_Q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Каждый из выходных parameter может быть null pointer, если этот parameter вам не нужен.

  Экспортируйте общие parameter пары ключей.

  Примечание. Если закрытый или public key не был установлен в `key`, соответствующий вывод не указан. В этом случае будущие версии могут возвращать ошибку.

  </details>

  **Реализация C:** [ecp.c:3413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=ru#line-3413)

  Источник: [ecp.c:3410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L3410) · [ecp.h:1474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L1474)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_37548579c5b2134c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_gen_key`](../../docs/core_catalog/bindings/crypto.lm2#L13257)

  Эта function генерирует ключ ECP.

  **Результат:** `0` об успехе.
  error code `MBEDTLS_ERR_ECP_XXX` или `MBEDTLS_MPI_XXX` при сбое.

  **Форма вызова [`mbedtls_ecp_gen_key`](../../docs/core_catalog/bindings/crypto.lm2#L13257):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_gen_key(input_grp_id input_key input_f_rng input_p_rng)
  ```

  **Реализация C:** [ecp.c:3160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=ru#line-3160)

  Источник: [ecp.h:1235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L1235) · [ecp.h:1248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L1248)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ac231216d808079a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_gen_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L18490)

  Эта function генерирует пару ключей ECP.

  **Результат:** `0` об успехе.
  error code `MBEDTLS_ERR_ECP_XXX` или `MBEDTLS_MPI_XXX` при сбое.

  **Форма вызова [`mbedtls_ecp_gen_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L18490):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_gen_keypair(input_grp input_d input_Q input_f_rng input_p_rng)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Эта function использует голые компоненты, а не structure ::mbedtls_ecp_keypair, чтобы упростить использование с другими structure, такими как ::mbedtls_ecdh_context или ::mbedtls_ecdsa_context.

  </details>

  **Реализация C:** [ecp.c:3149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=ru#line-3149)

  Источник: [ecp.h:1207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L1207) · [ecp.h:1230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L1230)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6e586bb0570a4e82).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_gen_keypair_base`](../../docs/core_catalog/bindings/crypto.lm2#L18322)

  Эта function генерирует пару ключей с настраиваемой базовой точкой.

  **Результат:** `0` об успехе.
  error code `MBEDTLS_ERR_ECP_XXX` или `MBEDTLS_MPI_XXX` при сбое.

  **Форма вызова [`mbedtls_ecp_gen_keypair_base`](../../docs/core_catalog/bindings/crypto.lm2#L18322):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_gen_keypair_base(input_grp input_G input_d input_Q input_f_rng input_p_rng)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Эта function использует голые компоненты, а не structure ::mbedtls_ecp_keypair, чтобы упростить использование с другими structure, такими как ::mbedtls_ecdh_context или ::mbedtls_ecdsa_context.

  </details>

  **Реализация C:** [ecp.c:3132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=ru#line-3132)

  Источник: [ecp.h:1174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L1174) · [ecp.h:1201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L1201)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_eb58e547a7d25ae9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_gen_privkey`](../../docs/core_catalog/bindings/crypto.lm2#L14807)

  Эта function генерирует private key.

  **Результат:** `0` об успехе.
  error code `MBEDTLS_ERR_ECP_XXX` или `MBEDTLS_MPI_XXX` при сбое.

  **Форма вызова [`mbedtls_ecp_gen_privkey`](../../docs/core_catalog/bindings/crypto.lm2#L14807):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_gen_privkey(input_grp input_d input_f_rng input_p_rng)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  NULL, если `f_rng` не требует argument context.

  </details>

  **Реализация C:** [ecp.c:3108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=ru#line-3108)

  Источник: [ecp.h:1154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L1154) · [ecp.h:1169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L1169)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_54fa5b2f8a1c3cf8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_get_type`](../../docs/core_catalog/bindings/crypto.lm2#L23988)

  Получить type кривой

  **Форма вызова [`mbedtls_ecp_get_type`](../../docs/core_catalog/bindings/crypto.lm2#L23988):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_get_type(input_grp)
  ```

  **Реализация C:** [ecp.c:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=ru#line-488)

  Источник: [ecp.c:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L485) · [ecp.h:521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L521)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_a4237da61dd98f33).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_group_a_is_minus_3`](../../docs/core_catalog/bindings/crypto.lm2#L23978)

  Эта function проверяет, равен ли parameter домена A кривой -3.

  **Результат:** `1`, если A = -3 .
  `0` , иначе.

  **Форма вызова [`mbedtls_ecp_group_a_is_minus_3`](../../docs/core_catalog/bindings/crypto.lm2#L23978):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_group_a_is_minus_3(input_grp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Эта function определена только для коротких кривых Вейерштрасса.
  Его нельзя включать в сборки без короткой кривой Вейерштрасса.

  </details>

  **Реализация в заголовке:** [ecp.h:1011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=ru#line-1011)

  Источник: [ecp.h:996](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L996) · [ecp.h:1011](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L1011)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_311b81a8d51411cf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_group_copy`](../../docs/core_catalog/bindings/crypto.lm2#L18297)

  Эта function копирует содержимое группы `src` в группу `dst.`.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED при ошибке выделения memory.
  Еще один отрицательный error code при других видах сбоев.

  **Форма вызова [`mbedtls_ecp_group_copy`](../../docs/core_catalog/bindings/crypto.lm2#L18297):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_group_copy(input_dst input_src)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Копирование содержимого группового object

  </details>

  **Реализация C:** [ecp.c:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=ru#line-633)

  Источник: [ecp.c:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L630) · [ecp.h:671](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L671)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6a267afd41c910b4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_group_free`](../../docs/core_catalog/bindings/crypto.lm2#L24760)

  Эта function освобождает компоненты группы ECP.

  **Форма вызова [`mbedtls_ecp_group_free`](../../docs/core_catalog/bindings/crypto.lm2#L24760):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_group_free(input_grp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  NULL, он должен указывать на инициализированную группу ECP.

  Освободить (компоненты) группы

  </details>

  **Реализация C:** [ecp.c:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=ru#line-573)

  Источник: [ecp.c:570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L570) · [ecp.h:621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L621)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c9b456eeb8f9d74c).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_group_init`](../../docs/core_catalog/bindings/crypto.lm2#L24766)

  Эта function инициализирует групповой context ECP без загрузки каких-либо parameter домена.

  **Форма вызова [`mbedtls_ecp_group_init`](../../docs/core_catalog/bindings/crypto.lm2#L24766):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_group_init(input_grp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Инициализировать (компоненты) группы

  Примечание. После вызова этой function parameter домена для различных групп ECP можно загрузить с помощью function mbedtls_ecp_group_load() или mbedtls_ecp_tls_read_group().

  </details>

  **Реализация C:** [ecp.c:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=ru#line-514)

  Источник: [ecp.c:511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L511) · [ecp.h:596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L596)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_415c3aa9c7c2692f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_group_load`](../../docs/core_catalog/bindings/crypto.lm2#L18282)

  Эта function устанавливает групповой context ECP на основе стандартизированного набора parameter домена.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_ECP_FEATURE_UNAVAILABLE, если `id` не соответствует известной группе.
  Еще один отрицательный error code при других видах сбоев.

  **Форма вызова [`mbedtls_ecp_group_load`](../../docs/core_catalog/bindings/crypto.lm2#L18282):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_group_load(input_grp input_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите группу, используя известные parameter домена

  Примечание. index должен быть значением перечисления NamedCurve, как определено в RFC-4492: Elliptic Curve Cryptography (ECC) Cipher Suites for Transport Layer Security (TLS), обычно в форме макроса `MBEDTLS_ECP_DP_XXX`.

  </details>

  **Реализация C:** [ecp_curves.c:4754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp_curves.c&lang=ru#line-4754)

  Источник: [ecp_curves.c:4751](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp_curves.c#L4751) · [ecp.h:845](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L845)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3f97e209b25d3559).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_grp_id_list`](../../docs/core_catalog/bindings/crypto.lm2#L23329)

  Эта function извлекает список идентификаторов внутренних групп всех поддерживаемых кривых в порядке предпочтения.

  **Результат:** Статически выделенный array, оканчивающийся MBEDTLS_ECP_DP_NONE.

  **Форма вызова [`mbedtls_ecp_grp_id_list`](../../docs/core_catalog/bindings/crypto.lm2#L23329):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_grp_id_list()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Список поддерживаемых кривых, только группа ID

  Примечание. Эта function возвращает информацию обо всех кривых, поддерживаемых библиотекой. Некоторые кривые могут поддерживаться не всеми алгоритмами. Вызовите mbedtls_ecdh_can_do() или mbedtls_ecdsa_can_do(), чтобы проверить, поддерживается ли кривая для ECDH или ECDSA.

  </details>

  **Реализация C:** [ecp.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=ru#line-406)

  Источник: [ecp.c:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L403) · [ecp.h:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L540)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e9b73a06cfe2548a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_is_zero`](../../docs/core_catalog/bindings/crypto.lm2#L24795)

  Эта function проверяет, является ли точка точкой, находящейся на бесконечности.

  **Результат:** `1`, если точка равна нулю.
  `0`, если точка ненулевая.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_ecp_is_zero`](../../docs/core_catalog/bindings/crypto.lm2#L24795):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_is_zero(input_pt)
  ```

  <a id="worked-capi_f9de9a19508f4f61"></a>
  **Пример на LMX · `mbedtls_ecp_is_zero`**

  Сверим ответ `mbedtls_ecp_is_zero` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed crypto\mbedtls\mbedtls_ecp_is_zero(pt)
  int: matches observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Скажите, равна ли точка нулю

  </details>

  **Реализация C:** [ecp.c:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=ru#line-655)

  Источник: [ecp.c:652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L652) · [ecp.h:696](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L696)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f9de9a19508f4f61).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_keypair_calc_public`](../../docs/core_catalog/bindings/crypto.lm2#L18644)

  Вычислите public key из private key в key pair.

  **Результат:** `0` об успехе. object key pair можно использовать для операций, требующих public key.
  error code `MBEDTLS_ERR_ECP_XXX` или `MBEDTLS_ERR_MPI_XXX` при сбое расчета.

  **Форма вызова [`mbedtls_ecp_keypair_calc_public`](../../docs/core_catalog/bindings/crypto.lm2#L18644):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_keypair_calc_public(input_key input_f_rng input_p_rng)
  ```

  **Реализация C:** [ecp.c:3395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=ru#line-3395)

  Источник: [ecp.h:1445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L1445) · [ecp.h:1458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L1458)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6fae71d450cc8bdd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_keypair_free`](../../docs/core_catalog/bindings/crypto.lm2#L24777)

  Эта function освобождает компоненты key pair.

  **Форма вызова [`mbedtls_ecp_keypair_free`](../../docs/core_catalog/bindings/crypto.lm2#L24777):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_keypair_free(input_key)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  NULL, он должен указывать на инициализированную key pair ECP.

  Освободить (компоненты) key pair

  </details>

  **Реализация C:** [ecp.c:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=ru#line-605)

  Источник: [ecp.c:602](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L602) · [ecp.h:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L630)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ebb17a4c941fc86b).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_keypair_get_group_id`](../../docs/core_catalog/bindings/crypto.lm2#L24001)

  Запросите группу, к которой принадлежит key pair.

  **Результат:** Группа ID для группы, зарегистрированной в object key pair.
  Это `MBEDTLS_ECP_DP_NONE`, если в object key pair не установлена ​​группа.

  **Фрагмент исходного примера:**

  ```c
                                  mbedtls_ctr_drbg_random, &ctr_drbg)) != 0) {
      mbedtls_printf(" failed\n  ! mbedtls_ecdsa_genkey returned %d\n", ret);
      goto exit;
  }

  mbedtls_ecp_group_id grp_id = mbedtls_ecp_keypair_get_group_id(&ctx_sign);
  const mbedtls_ecp_curve_info *curve_info =
      mbedtls_ecp_curve_info_from_grp_id(grp_id);
  mbedtls_printf(" ok (key size: %d bits)\n", (int) curve_info->bit_size);

  dump_pubkey("  + Public key: ", &ctx_sign);

  /*
  ```

  Лицензия примера — Apache-2.0.

  **Форма вызова [`mbedtls_ecp_keypair_get_group_id`](../../docs/core_catalog/bindings/crypto.lm2#L24001):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_keypair_get_group_id(input_key)
  ```

  **Реализация C:** [ecp.c:3404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=ru#line-3404)

  Источник: [ecp.h:1462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L1462) · [ecp.h:1471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L1471)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_65d78ebfddb67f57).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_keypair_init`](../../docs/core_catalog/bindings/crypto.lm2#L24783)

  Эта function инициализирует key pair как недействительную.

  **Форма вызова [`mbedtls_ecp_keypair_init`](../../docs/core_catalog/bindings/crypto.lm2#L24783):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_keypair_init(input_key)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Инициализировать (компоненты) key pair

  </details>

  **Реализация C:** [ecp.c:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=ru#line-536)

  Источник: [ecp.c:533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L533) · [ecp.h:607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L607)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_59452823e06fad5b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_mul`](../../docs/core_catalog/bindings/crypto.lm2#L18403)

  Эта function выполняет скалярное умножение точки на integer: `R` = `m` * `P.`.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_ECP_INVALID_KEY, если `m` не является допустимым private key или `P` не является допустимым public key.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED при сбое выделения memory.
  Еще один отрицательный error code при других видах сбоев.

  **Форма вызова [`mbedtls_ecp_mul`](../../docs/core_catalog/bindings/crypto.lm2#L18403):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_mul(input_grp input_R input_m input_P input_f_rng input_p_rng)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Использование одной и той же группы в нескольких thread не является thread-safe.

  f_rng для рандомизации некоторых промежуточных результатов.

  Примечание. Чтобы предотвратить атаки по времени, эта function выполняет одну и ту же последовательность операций с базовыми field для любого допустимого `m.`. Она избегает любых index ветвей if или array в зависимости от значения `m.`. Она также использует

  </details>

  **Реализация C:** [ecp.c:2683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=ru#line-2683)

  Источник: [ecp.h:927](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L927) · [ecp.h:956](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L956)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_68954d79a98955b0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_mul_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L18351)

  Эта function выполняет перезапускаемый способ умножения точки на integer: `R` = `m` * `P` .

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_ECP_INVALID_KEY, если `m` не является допустимым private key или `P` не является допустимым public key.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED при сбое выделения memory.
  #MBEDTLS_ERR_ECP_IN_PROGRESS, если достигнуто максимальное количество операций: см. `mbedtls_ecp_set_max_ops`().
  Еще один отрицательный error code при других видах сбоев.

  **Форма вызова [`mbedtls_ecp_mul_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L18351):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_mul_restartable(input_grp input_R input_m input_P input_f_rng input_p_rng input_rs_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  см.: mbedtls_ecp_mul()

  Примечание. Эта function делает то же самое, что и `mbedtls_ecp_mul`(), но она может завершить работу раньше и перезапуститься в соответствии с ограничением, установленным с помощью `mbedtls_ecp_set_max_ops`(), чтобы уменьшить блокировку.

  </details>

  **Реализация C:** [ecp.c:2668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=ru#line-2668)

  Источник: [ecp.h:960](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L960) · [ecp.h:990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L990)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_aa8bbc0fdb333eec).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_muladd`](../../docs/core_catalog/bindings/crypto.lm2#L18377)

  Эта function выполняет умножение и сложение двух точек на integer: `R` = `m` * `P` + `n` * `Q`

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_ECP_INVALID_KEY, если `m` или `n` не являются допустимыми private key или `P` или `Q` не являются допустимыми public key.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED при сбое выделения memory.
  #MBEDTLS_ERR_ECP_FEATURE_UNAVAILABLE, если `grp` не обозначает короткую кривую Вейерштрасса.
  Еще один отрицательный error code при других видах сбоев.

  **Форма вызова [`mbedtls_ecp_muladd`](../../docs/core_catalog/bindings/crypto.lm2#L18377):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_muladd(input_grp input_R input_m input_P input_n input_Q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Использование одной и той же группы в нескольких thread не является thread-safe.

  Линейная комбинация, не постоянная по времени

  Примечание. В отличие от mbedtls_ecp_mul(), эта function не гарантирует постоянство потока и времени выполнения.

  Примечание. Эта function определена только для коротких кривых Вейерштрасса.
  Его нельзя включать в сборки без короткой кривой Вейерштрасса.

  </details>

  **Реализация C:** [ecp.c:2875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=ru#line-2875)

  Источник: [ecp.c:2871](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L2871) · [ecp.h:1016](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L1016)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c9782ed728d33098).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_muladd_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L18433)

  Эта function выполняет умножение и сложение двух точек на integer: `R` = `m` * `P` + `n` * `Q`  перезапускаемым способом.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_ECP_INVALID_KEY, если `m` или `n` не являются допустимыми private key или `P` или `Q` не являются допустимыми public key.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED при сбое выделения memory.
  #MBEDTLS_ERR_ECP_FEATURE_UNAVAILABLE, если `grp` не обозначает короткую кривую Вейерштрасса.
  #MBEDTLS_ERR_ECP_IN_PROGRESS, если достигнуто максимальное количество операций: см. `mbedtls_ecp_set_max_ops`().
  Еще один отрицательный error code при других видах сбоев.

  **Форма вызова [`mbedtls_ecp_muladd_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L18433):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_muladd_restartable(input_grp input_R input_m input_P input_n input_Q input_rs_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Перезапускаемая линейная комбинация, не постоянное время

  см.: `mbedtls_ecp_muladd`()

  Примечание. Эта function работает так же, как `mbedtls_ecp_muladd`(), но она может завершить работу раньше и перезапуститься в соответствии с ограничением, установленным с помощью `mbedtls_ecp_set_max_ops`(), чтобы уменьшить блокировку.

  Примечание. Эта function определена только для коротких кривых Вейерштрасса.
  Его нельзя включать в сборки без короткой кривой Вейерштрасса.

  </details>

  **Реализация C:** [ecp.c:2771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=ru#line-2771)

  Источник: [ecp.c:2767](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L2767) · [ecp.h:1055](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L1055)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_928b7f5ff8a5415c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_point_cmp`](../../docs/core_catalog/bindings/crypto.lm2#L24015)

  Эта function сравнивает две точки.

  **Результат:** `0`, если очки равны.
  #MBEDTLS_ERR_ECP_BAD_INPUT_DATA, если очки не равны.

  **Форма вызова [`mbedtls_ecp_point_cmp`](../../docs/core_catalog/bindings/crypto.lm2#L24015):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_point_cmp(input_P input_Q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Сравнить два пункта лениво

  Примечание. Предполагается, что точки нормализованы. В противном случае они могут сравниваться как "not equal", даже если это так.

  </details>

  **Реализация C:** [ecp.c:663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=ru#line-663)

  Источник: [ecp.c:660](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L660) · [ecp.h:707](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L707)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6f7c6a793af17ce2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_point_free`](../../docs/core_catalog/bindings/crypto.lm2#L24812)

  Эта function освобождает компоненты точки.

  **Фрагмент исходного примера:**

  ```c

  exit:

      mbedtls_ecdsa_free(&ctx_verify);
      mbedtls_ecdsa_free(&ctx_sign);
      mbedtls_ecp_point_free(&Q);
      mbedtls_ctr_drbg_free(&ctr_drbg);
      mbedtls_entropy_free(&entropy);

      mbedtls_exit(exit_code);
  }
  #endif /* MBEDTLS_ECDSA_C && MBEDTLS_ENTROPY_C && MBEDTLS_CTR_DRBG_C &&
            ECPARAMS */
  ```

  Лицензия примера — Apache-2.0.

  **Форма вызова [`mbedtls_ecp_point_free`](../../docs/core_catalog/bindings/crypto.lm2#L24812):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_point_free(input_pt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Отменить распределение (компонентов) точки

  </details>

  **Реализация C:** [ecp.c:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=ru#line-546)

  Источник: [ecp.c:543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L543) · [ecp.h:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L614)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_2946f2d8f35d5a62).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_point_init`](../../docs/core_catalog/bindings/crypto.lm2#L24818)

  Эта function инициализирует точку как ноль.

  **Фрагмент исходного примера:**

  ```c
  {
      int ret = 1;
      int exit_code = MBEDTLS_EXIT_FAILURE;
      mbedtls_ecdsa_context ctx_sign, ctx_verify;
      mbedtls_ecp_point Q;
      mbedtls_ecp_point_init(&Q);
      mbedtls_entropy_context entropy;
      mbedtls_ctr_drbg_context ctr_drbg;
      unsigned char message[100];
      unsigned char hash[32];
      unsigned char sig[MBEDTLS_ECDSA_MAX_LEN];
      size_t sig_len;
      const char *pers = "ecdsa";
  ```

  Лицензия примера — Apache-2.0.

  **Форма вызова [`mbedtls_ecp_point_init`](../../docs/core_catalog/bindings/crypto.lm2#L24818):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_point_init(input_pt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Инициализировать (компоненты) точки

  </details>

  **Реализация C:** [ecp.c:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=ru#line-504)

  Источник: [ecp.c:501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L501) · [ecp.h:589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L589)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f888b1fdf3054141).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_point_read_binary`](../../docs/core_catalog/bindings/crypto.lm2#L14772)

  Эта function импортирует точку из unsigned двоичных данных.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_ECP_BAD_INPUT_DATA, если введенные данные недействительны.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED при сбое выделения memory.
  #MBEDTLS_ERR_ECP_FEATURE_UNAVAILABLE, если импорт для данной группы не реализован.

  **Форма вызова [`mbedtls_ecp_point_read_binary`](../../docs/core_catalog/bindings/crypto.lm2#L14772):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_point_read_binary(input_grp input_P input_buf input_ilen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Импортировать точку из unsigned двоичных данных (SEC1 2.3.4  и RFC7748).

  Примечание. Эта function не проверяет, действительно ли точка принадлежит данной группе, для этого см. mbedtls_ecp_check_pubkey().

  примечание: информацию об ограничениях для сжатых точек см. в #MBEDTLS_ECP_PF_COMPRESSED.

  </details>

  **Реализация C:** [ecp.c:771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=ru#line-771)

  Источник: [ecp.c:768](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L768) · [ecp.h:767](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L767)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_779325a215395ebd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_point_read_string`](../../docs/core_catalog/bindings/crypto.lm2#L18686)

  Эта function импортирует ненулевую точку из двух string ASCII.

  **Результат:** `0` об успехе.
  error code `MBEDTLS_ERR_MPI_XXX` при сбое.

  **Форма вызова [`mbedtls_ecp_point_read_string`](../../docs/core_catalog/bindings/crypto.lm2#L18686):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_point_read_string(input_P input_radix input_x input_y)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Импортируйте ненулевую точку из string ASCII.

  </details>

  **Реализация C:** [ecp.c:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=ru#line-678)

  Источник: [ecp.c:675](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L675) · [ecp.h:722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L722)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_1163f5ae0dda74bf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_point_write_binary`](../../docs/core_catalog/bindings/crypto.lm2#L14690)

  Эта function экспортирует точку в unsigned двоичные данные.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_ECP_BUFFER_TOO_SMALL, если output buffer слишком мал для хранения точки.
  #MBEDTLS_ERR_ECP_FEATURE_UNAVAILABLE, если format точки или экспорт для данной группы не реализован.
  Еще один отрицательный error code при других видах сбоев.

  **Форма вызова [`mbedtls_ecp_point_write_binary`](../../docs/core_catalog/bindings/crypto.lm2#L14690):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_point_write_binary(input_grp input_P input_format input_olen input_buf input_buflen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Экспортировать точку в unsigned двоичные данные (SEC1 2.3.3  и RFC7748).

  </details>

  **Реализация C:** [ecp.c:693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=ru#line-693)

  Источник: [ecp.c:690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L690) · [ecp.h:737](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L737)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3d9174f5bcac12ac).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_read_key`](../../docs/core_catalog/bindings/crypto.lm2#L13216)

  Эта function считывает private key эллиптической кривой.

  **Результат:** `0` об успехе.
  Ошибка #MBEDTLS_ERR_ECP_INVALID_KEY, если ключ недействителен.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED, если не удалось выделить memory.
  #MBEDTLS_ERR_ECP_FEATURE_UNAVAILABLE, если операция для группы не реализована.
  Еще один отрицательный error code при разного рода сбоях.

  **Форма вызова [`mbedtls_ecp_read_key`](../../docs/core_catalog/bindings/crypto.lm2#L13216):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_read_key(input_grp_id input_key input_buf input_buflen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Прочтите private key.

  Примечание. Эта function не устанавливает public key в object key pair. Без public key object key pair нельзя использовать в операциях, требующих public key.
  Вызовите mbedtls_ecp_keypair_calc_public(), чтобы установить public key из private key. В качестве альтернативы вы можете вызвать mbedtls_ecp_set_public_key(), чтобы установить часть public key, а затем (необязательно) mbedtls_ecp_check_pub_priv(), чтобы проверить согласованность частной и открытой частей.

  Примечание. Если public key уже установлен в object key pair, эта function не проверяет его соответствие private key. Вызовите mbedtls_ecp_check_pub_priv() после установки открытого и private key, чтобы выполнить эту проверку.

  </details>

  **Реализация C:** [ecp.c:3196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=ru#line-3196)

  Источник: [ecp.c:3193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L3193) · [ecp.h:1284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L1284)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_036d0a4581c28da5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_restart_free`](../../docs/core_catalog/bindings/crypto.lm2#L24829)

  Освободите компоненты context перезапуска.

  **Форма вызова [`mbedtls_ecp_restart_free`](../../docs/core_catalog/bindings/crypto.lm2#L24829):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_restart_free(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  NULL, он должен указывать на инициализированный context перезапуска.

  Освободите компоненты context перезапуска.

  </details>

  **Реализация C:** [ecp.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=ru#line-230)

  Источник: [ecp.c:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L227) · [ecp.h:648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L648)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_4c9d31a9db018b8e).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_restart_init`](../../docs/core_catalog/bindings/crypto.lm2#L24835)

  Инициализируйте context перезапуска.

  **Форма вызова [`mbedtls_ecp_restart_init`](../../docs/core_catalog/bindings/crypto.lm2#L24835):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_restart_init(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Инициализировать context перезапуска

  </details>

  **Реализация C:** [ecp.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=ru#line-219)

  Источник: [ecp.c:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L216) · [ecp.h:640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L640)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_cea12488874123f4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_restart_is_enabled`](../../docs/core_catalog/bindings/crypto.lm2#L23195)

  Проверьте, включен ли перезапуск (max_ops != 0)

  **Результат:** `0`, если `max_ops` == 0 (перезапуск отключен) `1` в противном случае (перезапуск включен)

  **Форма вызова [`mbedtls_ecp_restart_is_enabled`](../../docs/core_catalog/bindings/crypto.lm2#L23195):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_restart_is_enabled()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Проверьте, включен ли перезапуск

  </details>

  **Реализация C:** [ecp.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=ru#line-118)

  Источник: [ecp.c:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L115) · [ecp.h:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L512)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e2939d27bed53d53).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L11576)

  Процедура проверки ECP.

  **Результат:** `0` об успехе.
  `1` при сбое.

  **Форма вызова [`mbedtls_ecp_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L11576):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_self_test(input_verbose)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  План осмотра

  </details>

  **Реализация C:** [ecp.c:3548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=ru#line-3548)

  Источник: [ecp.c:3545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L3545) · [ecp.h:1503](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L1503)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_09db9424730871e9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_set_max_ops`](../../docs/core_catalog/bindings/crypto.lm2#L25547)

  Установите максимальное количество основных операций, выполняемых подряд.

  **Форма вызова [`mbedtls_ecp_set_max_ops`](../../docs/core_catalog/bindings/crypto.lm2#L25547):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_set_max_ops(input_max_ops)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если для завершения вычисления требуется больше операций,
  #MBEDTLS_ERR_ECP_IN_PROGRESS будет возвращен function, выполняющей вычисления. В этом случае вызывающая сторона обязана либо выполнить повторный вызов с теми же parameter, пока она не вернет 0 или error code; или освободить context перезапуска, если операцию необходимо прервать.

  Строго требуется, чтобы все входные parameter и context перезапуска были одинаковыми при последовательных вызовах одной и той же операции, но выходные parameter не обязательно должны быть одинаковыми; их нельзя использовать до тех пор, пока function наконец не вернет 0.

  Это применимо только к function, в документации которых упоминается, что они могут возвращать #MBEDTLS_ERR_ECP_IN_PROGRESS (или
  #MBEDTLS_ERR_SSL_CRYPTO_IN_PROGRESS для function модуля SSL). Для function, которые принимают argument "restart context", передача NULL отключает перезапуск и делает function эквивалентной function с тем же именем с удаленным `_restartable`. Для function в модуле ECDH перезапуск отключен, если только function не принимает argument "ECDH context" и mbedtls_ecdh_enable_restart() ранее не вызывалась в этом context. Для function в модуле SSL перезапуск включен только для определенных сторон и обменов ключами (в настоящее время только для клиентов и ECDHE-ECDSA).

  MBEDTLS_ECP_WINDOW_SIZE.  . В качестве ориентира здесь указано наименьшее эффективное значение для различных кривых и значений этого parameter (w для краткости):
  w=6 w=5 w=4 w=3 w=2 P-256   208     208     160     136     124
  P-384   682     416     320     272     248
  P-521  1364     832     640     544     496

  Set ecp_max_ops

  предупреждение: использование прерываемых интерфейсов PSA с ключами в локальном storage и без драйвера ускорителя также вызовет эту function для установки значений, указанных через эти интерфейсы, перезаписывая ранее установленные значения. Следует соблюдать осторожность при смешивании этих двух интерфейсов.

  Примечание. "basic operation" определяется как грубый эквивалент умножения в GF(p) для кривой NIST P-256.
  Для справки: с настройками по умолчанию скалярное умножение (полный запуск `mbedtls_ecp_mul`()):
  - об основных операциях 3300 для P-256
  - об основных операциях 9400 для P-384

  Примечание. Очень низкие значения не всегда учитываются: иногда function необходимо блокировать минимальное количество операций, и это будет происходить, даже если для max_ops установлено меньшее значение.  Этот минимум зависит от размера кривой и может быть уменьшен за счет уменьшения значения
  примечание: этот параметр в настоящее время игнорируется Curve25519.

  </details>

  **Реализация C:** [ecp.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=ru#line-110)

  Источник: [ecp.c:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L107) · [ecp.h:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L447)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_53b00dc6b21c7ae9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_set_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L13238)

  Установите public key в object key pair.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_ECP_BAD_INPUT_DATA, если `key` не соответствует `grp_id.`
  #MBEDTLS_ERR_ECP_FEATURE_UNAVAILABLE, если операция для группы не реализована.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED при сбое выделения memory.
  Еще один отрицательный error code при других видах сбоев.

  **Фрагмент исходного примера:**

  ```c
  if ((ret = mbedtls_ecp_export(&ctx_sign, NULL, NULL, &Q)) != 0) {
      mbedtls_printf(" failed\n  ! mbedtls_ecp_export returned %d\n", ret);
      goto exit;
  }

  if ((ret = mbedtls_ecp_set_public_key(grp_id, &ctx_verify, &Q)) != 0) {
      mbedtls_printf(" failed\n  ! mbedtls_ecp_set_public_key returned %d\n", ret);
      goto exit;
  }

  /*
   * Verify signature
   */
  ```

  Лицензия примера — Apache-2.0.

  **Форма вызова [`mbedtls_ecp_set_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L13238):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_set_public_key(input_grp_id input_key input_Q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Эта function не проверяет, действительно ли точка принадлежит данной группе. Вызовите mbedtls_ecp_check_pubkey() для `Q` перед вызовом этой function, чтобы проверить это.

  Примечание. Эта function не проверяет, соответствует ли public key секретному ключу, который уже находится в `key`, если таковой имеется.
  Чтобы проверить согласованность результирующего object key pair, вызовите mbedtls_ecp_check_pub_priv() после установки открытого и private key.

  </details>

  **Реализация C:** [ecp.c:3172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=ru#line-3172)

  Источник: [ecp.h:1252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L1252) · [ecp.h:1280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L1280)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b09d0dae692de071).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_set_zero`](../../docs/core_catalog/bindings/crypto.lm2#L24803)

  Эта function устанавливает точку в бесконечность.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED при ошибке выделения memory.
  Еще один отрицательный error code при других видах сбоев.

  **Форма вызова [`mbedtls_ecp_set_zero`](../../docs/core_catalog/bindings/crypto.lm2#L24803):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_set_zero(input_pt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установить точку на ноль

  </details>

  **Реализация C:** [ecp.c:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=ru#line-641)

  Источник: [ecp.c:638](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L638) · [ecp.h:685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L685)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0a1bcd10ef50f846).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_tls_read_group`](../../docs/core_catalog/bindings/crypto.lm2#L18196)

  Эта function устанавливает групповой context ECP из record TLS ECParameters, как определено в RFC 4492, Section 5.4.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_ECP_BAD_INPUT_DATA, если ввод неверен.
  #MBEDTLS_ERR_ECP_FEATURE_UNAVAILABLE, если группа не распознана.
  Еще один отрицательный error code при других видах сбоев.

  **Форма вызова [`mbedtls_ecp_tls_read_group`](../../docs/core_catalog/bindings/crypto.lm2#L18196):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_tls_read_group(input_grp input_buf input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите группу из record ECParameters (RFC 4492)

  Примечание. pointer чтения `buf` обновляется и указывает сразу после record ECParameters при выходе.

  </details>

  **Реализация C:** [ecp.c:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=ru#line-913)

  Источник: [ecp.c:910](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L910) · [ecp.h:864](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L864)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_32f7543033ee379b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_tls_read_group_id`](../../docs/core_catalog/bindings/crypto.lm2#L18267)

  Эта function извлекает группу эллиптических кривых ID из record TLS ECParameters, как определено в RFC 4492, Section 5.4.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_ECP_BAD_INPUT_DATA, если ввод неверен.
  #MBEDTLS_ERR_ECP_FEATURE_UNAVAILABLE, если группа не распознана.
  Еще один отрицательный error code при других видах сбоев.

  **Форма вызова [`mbedtls_ecp_tls_read_group_id`](../../docs/core_catalog/bindings/crypto.lm2#L18267):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_tls_read_group_id(input_grp input_buf input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Считайте идентификатор группы из record ECParameters (RFC 4492) ) и преобразуйте его в mbedtls_ecp_group_id.

  Примечание. pointer чтения `buf` обновляется и указывает сразу после record ECParameters при выходе.

  </details>

  **Реализация C:** [ecp.c:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=ru#line-929)

  Источник: [ecp.c:925](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L925) · [ecp.h:884](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L884)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_80997a041782b4ac).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_tls_read_point`](../../docs/core_catalog/bindings/crypto.lm2#L14751)

  Эта function импортирует точку из record ECPoint TLS.

  **Результат:** `0` об успехе.
  error code `MBEDTLS_ERR_MPI_XXX` при сбое инициализации.
  #MBEDTLS_ERR_ECP_BAD_INPUT_DATA, если ввод неверен.

  **Форма вызова [`mbedtls_ecp_tls_read_point`](../../docs/core_catalog/bindings/crypto.lm2#L14751):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_tls_read_point(input_grp input_pt input_buf input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Импортируйте точку из record TLS ECPoint (RFC 4492)
  struct { непрозрачная точка <1..2^8-1>;
  } ECPoint;

  Примечание. При возврате из function `*buf` обновляется и указывает сразу после record ECPoint.

  </details>

  **Реализация C:** [ecp.c:846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=ru#line-846)

  Источник: [ecp.c:840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L840) · [ecp.h:796](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L796)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_2b183f04ff05328e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_tls_write_group`](../../docs/core_catalog/bindings/crypto.lm2#L14827)

  Эта function экспортирует эллиптическую кривую как record TLS ECParameters, как определено в RFC 4492, Section 5.4.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_ECP_BUFFER_TOO_SMALL, если output buffer слишком мал для хранения экспортированной группы.
  Еще один отрицательный error code при других видах сбоев.

  **Форма вызова [`mbedtls_ecp_tls_write_group`](../../docs/core_catalog/bindings/crypto.lm2#L14827):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_tls_write_group(input_grp input_olen input_buf input_blen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Запишите запись ECParameters, соответствующую группе (RFC 4492)

  </details>

  **Реализация C:** [ecp.c:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=ru#line-966)

  Источник: [ecp.c:963](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L963) · [ecp.h:905](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L905)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d10d223c023c8899).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_tls_write_point`](../../docs/core_catalog/bindings/crypto.lm2#L14715)

  Эта function экспортирует точку как record TLS ECPoint, определенную в RFC 4492, Section 5.4.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_ECP_BAD_INPUT_DATA, если введенные данные недействительны.
  #MBEDTLS_ERR_ECP_BUFFER_TOO_SMALL, если целевой buffer слишком мал для хранения экспортированной точки.
  Еще один отрицательный error code при других видах сбоев.

  **Форма вызова [`mbedtls_ecp_tls_write_point`](../../docs/core_catalog/bindings/crypto.lm2#L14715):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_tls_write_point(input_grp input_pt input_format input_olen input_buf input_blen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Экспортируйте точку как record TLS ECPoint (RFC 4492)
  struct { непрозрачная точка <1..2^8-1>;
  } ECPoint;

  </details>

  **Реализация C:** [ecp.c:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=ru#line-879)

  Источник: [ecp.c:873](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L873) · [ecp.h:818](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L818)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_292970cac4b0d0d1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_write_key`](../../docs/core_catalog/bindings/crypto.lm2#L18668)

  Эта function экспортирует private key эллиптической кривой.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_ECP_BUFFER_TOO_SMALL или
  #MBEDTLS_ERR_MPI_BUFFER_TOO_SMALL, если представление `key` больше, чем доступное пространство в `buf.`. Еще один отрицательный error code при различных видах сбоев.

  **Форма вызова [`mbedtls_ecp_write_key`](../../docs/core_catalog/bindings/crypto.lm2#L18668):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_write_key(input_key input_buf input_buflen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Напишите private key.

  устарело: обратите внимание: хотя эта function принимает output buffer, который меньше или больше ключа, большинство интерфейсов импорта ключей требуют, чтобы выходные данные имели именно номинальную длину ключа. Обычно проще всего передать номинальную длину ключа как `buflen`, предварительно проверив, что output buffer достаточно велик.
  Порядок расчета номинальной длины см. в описании parameter `buflen`.
  Чтобы избежать этой трудности, используйте вместо этого mbedtls_ecp_write_key_ext().
  mbedtls_ecp_write_key() устарел и будет удален в будущей версии библиотеки.

  Примечание. Если private key не был установлен в `key`, выходные данные не указаны. В этом случае будущие версии могут возвращать ошибку.

  </details>

  **Реализация C:** [ecp.c:3277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=ru#line-3277)

  Источник: [ecp.c:3273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L3273) · [ecp.h:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L1321)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3564a9b0b6f64d21).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_write_key_ext`](../../docs/core_catalog/bindings/crypto.lm2#L14917)

  Эта function экспортирует private key эллиптической кривой.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_ECP_BUFFER_TOO_SMALL, если представление `key` больше, чем доступное пространство в `buf.`.
  #MBEDTLS_ERR_ECP_BAD_INPUT_DATA, если в `key.` не установлен private key. Еще один отрицательный error code при различных видах сбоев.

  **Форма вызова [`mbedtls_ecp_write_key_ext`](../../docs/core_catalog/bindings/crypto.lm2#L14917):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_write_key_ext(input_key input_olen input_buf input_buflen)
  ```

  **Реализация C:** [ecp.c:3309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=ru#line-3309)

  Источник: [ecp.h:1369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L1369) · [ecp.h:1388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L1388)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_943c031142efc9fc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_write_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L14851)

  Эта function экспортирует public key эллиптической кривой.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_ECP_BUFFER_TOO_SMALL, если output buffer слишком мал для хранения точки.
  #MBEDTLS_ERR_ECP_FEATURE_UNAVAILABLE, если format точки или экспорт для данной группы не реализован.
  Еще один отрицательный error code при других видах сбоев.

  **Фрагмент исходного примера:**

  ```c
  static void dump_pubkey(const char *title, mbedtls_ecdsa_context *key)
  {
      unsigned char buf[300];
      size_t len;

      if (mbedtls_ecp_write_public_key(key, MBEDTLS_ECP_PF_UNCOMPRESSED,
                                       &len, buf, sizeof(buf)) != 0) {
          mbedtls_printf("internal error\n");
          return;
      }

      dump_buf(title, buf, len);
  }
  ```

  Лицензия примера — Apache-2.0.

  **Форма вызова [`mbedtls_ecp_write_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L14851):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_write_public_key(input_key input_format input_olen input_buf input_buflen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Напишите public key.

  Примечание. Если public key не был установлен в `key`, выходные данные не указаны. В этом случае будущие версии могут возвращать ошибку.

  </details>

  **Реализация C:** [ecp.c:3344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=ru#line-3344)

  Источник: [ecp.c:3341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L3341) · [ecp.h:1391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L1391)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8eeaa04b189036c7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
